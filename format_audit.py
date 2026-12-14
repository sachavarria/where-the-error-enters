"""Post hoc wrapper sensitivity and independent rerun without JSON grammar."""
import diagnose as d
import re,sys,json,time,collections
from pathlib import Path
r=d.r
def decode(raw,reason):
    if reason!='stop': return '?'
    s=raw.strip()
    m=re.fullmatch(r'```json\s*("[ABXY]")\s*```',s)
    return d.score(m.group(1) if m else s,reason)
def rows():
    return [z for z in d.plan() if z['part']=='controls' and not z['enum']]
def collect(path):
    opts=dict(d.OPTIONS,num_predict=256)
    with open(path,'x',encoding='utf8') as f:
        print(r.encode(dict(**r.environment(d.MODEL),model=d.MODEL,options=opts,think=False,
                 audit=r.sha(Path(__file__).read_bytes()))),file=f,flush=True)
        for z in rows():
            start=time.perf_counter()
            res=r.api('chat',dict(model=d.MODEL,think=False,options=opts,stream=False,messages=[dict(role='user',content=z['prompt'])]))
            print(r.encode(dict(**z,raw=res['message']['content'],seconds=time.perf_counter()-start,
                  reason=res['done_reason'],created=res['created_at'],tokens=res['eval_count'])),file=f,flush=True)
def report(path):
    meta,*items=map(json.loads,Path(path).read_text().splitlines())
    items=[z for z in items if z.get('part')=='controls' and not z['enum']]
    assert len(items)==144
    for z,w in zip(items,rows()):
        assert all(z[k]==val for k,val in w.items())
        reason=z['reason'] if 'reason' in z else z['metrics']['done_reason']
        z['lenient']=decode(z['raw'],reason)
        z['strict']=d.score(z['raw'],reason)
    for q in ['world','rule','read']:
        g=[z for z in items if z['question']==q]
        for key in ['strict','lenient']:
            print(path,q,key,'correct',sum(z[key]==z['answer'] for z in g),'of 48',dict(collections.Counter(z[key] for z in g)))
if __name__=='__main__':
    if sys.argv[1]=='collect': collect(sys.argv[2])
    report('diagnostic.jsonl')
    report(sys.argv[2])

