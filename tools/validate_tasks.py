import json,sys
from pathlib import Path
from jsonschema import Draft202012Validator,FormatChecker
ROOT=Path(__file__).resolve().parents[1]
def validate(tasks):
    schema=json.loads((ROOT/'orchestration/task.schema.json').read_text())
    v=Draft202012Validator(schema,format_checker=FormatChecker())
    if not isinstance(tasks,list): raise ValueError('Expected list')
    for t in tasks: v.validate(t)
    by_id={t['id']:t for t in tasks}
    if len(by_id)!=len(tasks): raise ValueError('Duplicate task')
    visiting=set();done=set()
    def walk(tid):
        if tid in visiting: raise ValueError('Cycle')
        if tid in done: return
        visiting.add(tid)
        for dep in by_id[tid]['dependencies']:
            if dep not in by_id: raise ValueError('Unknown dependency')
            walk(dep)
            if by_id[tid]['status'] in ('running','pending_verification','verified') and by_id[dep]['status']!='verified': raise ValueError('Unverified dependency')
        visiting.remove(tid);done.add(tid)
    for tid in by_id: walk(tid)
    return True
if __name__=='__main__': validate(json.loads(Path(sys.argv[1]).read_text()));print('Task graph valid')
