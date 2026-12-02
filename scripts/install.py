"""Opt-in local installer, no network, managed files only."""
import argparse,hashlib,json,os,tempfile,uuid,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
from build_adapters import render
TARGETS={'codex':'.codex/AGENTS.md','claude':'.claude/CLAUDE.md','gemini':'.gemini/GEMINI.md'}
MARK=b'<!-- RTX managed installation v3 -->\n'
def digest(data):return hashlib.sha256(data).hexdigest()
def safe(home,relative):
    path=home/relative
    if not path.resolve().is_relative_to(home) or any(p.is_symlink() for p in [path,*path.parents] if p!=home and p.is_relative_to(home)):raise ValueError('Unsafe path')
    return path
def atomic(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(dir=path.parent,prefix='.rtx-')
    try:
        with os.fdopen(fd,'wb') as f:f.write(data)
        os.replace(name,path)
    finally:
        if os.path.exists(name):os.unlink(name)
def install(home,target,profile,apply=False):
    home=home.resolve();path=safe(home,TARGETS[target]);old=path.read_bytes() if path.exists() else None
    if old is not None and not old.startswith(MARK):raise ValueError('Unmanaged file; refused')
    data=MARK+render(profile).encode();result={'target':str(path),'sha256':digest(data),'action':'preview' if not apply else 'unchanged' if old==data else 'install'}
    if not apply or old==data:return result
    receipt=safe(home,'.rtx-backups/'+uuid.uuid4().hex+'/receipt.json')
    if old is not None:atomic(receipt.parent/'previous.bin',old)
    atomic(receipt,json.dumps({'target':target,'new_hash':digest(data),'old_hash':digest(old) if old is not None else None}).encode())
    atomic(path,data);result['receipt']=str(receipt);return result
def rollback(home,receipt,apply=False):
    home=home.resolve()
    if receipt.is_symlink():raise ValueError('Unsafe receipt')
    receipt=receipt.resolve();folder=safe(home,'.rtx-backups')
    if not receipt.is_relative_to(folder) or receipt.name!='receipt.json':raise ValueError('Invalid receipt')
    rec=json.loads(receipt.read_text());path=safe(home,TARGETS[rec['target']])
    if digest(path.read_bytes())!=rec['new_hash']:raise ValueError('Target changed; refused')
    old=None if rec['old_hash'] is None else (receipt.parent/'previous.bin').read_bytes()
    if old is not None and digest(old)!=rec['old_hash']:raise ValueError('Backup mismatch')
    if apply:
        if old is None:path.unlink()
        else:atomic(path,old)
    return {'target':str(path),'action':'rollback' if apply else 'preview rollback'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--target',choices=TARGETS);p.add_argument('--profile',choices=['default','vision'],default='default');p.add_argument('--apply',action='store_true');p.add_argument('--rollback',type=Path);a=p.parse_args()
    if bool(a.target)==bool(a.rollback):p.error('Select exactly one of --target or --rollback')
    print(json.dumps(rollback(Path.home(),a.rollback,a.apply) if a.rollback else install(Path.home(),a.target,a.profile,a.apply),indent=2))
if __name__=='__main__':main()
