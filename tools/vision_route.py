import json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def route(intent):
    modes=json.loads((ROOT/'profiles/vision/modes.yaml').read_text(encoding='utf-8'))['modes']
    words=set(re.findall(r"[a-z0-9]+",intent.casefold()))
    return [m['id'] for m in modes if words.intersection(m['keywords'])]+['VISION']
if __name__=='__main__': print(json.dumps({'identity':'VISION','suggested_modes':route(' '.join(sys.argv[1:]))}))
