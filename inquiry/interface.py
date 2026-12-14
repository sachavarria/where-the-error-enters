"""One-shot local interface. No output grammar. UTF-8 JSON Lines."""
import itertools,json,random,sys,time,re
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'initial'))
import relay as r
MODEL='qwen3:8b'
OPTIONS=dict(num_ctx=2048,num_predict=24,temperature=0,seed=17)
def parse(raw,reason):
    s=raw.strip()
    strict=s if reason=='stop' and s in ['Blue','Gold'] else '?'
    m=re.fullmatch(r'(?:\*\*)?(Blue|Gold)(?:\*\*)?[.!]?',s,re.I)
    return strict,m[1].title() if m and reason=='stop' else '?'
def render(stem,lines,labels,order,menu):
    opts=[labels[j]+': '+lines[j] for j in order]
    return stem+'\n'+'\n'.join(opts)+'\nReturn only the selected color ('+' or '.join(menu)+'). No explanation.'
def validation(seed):
    rng=random.Random(seed)
    rows=[]
    for task,flip,row,menu,k in itertools.product(['copy','gain'],range(2),range(2),range(2),range(4)):
        labels=['Blue','Gold'][::1-2*flip]
        order=[0,1][::1-2*row]
        high=rng.randint(56,98)
        low=rng.randint(11,48)
        if task=='copy':
            stem='Choose the instrument marked READY.'
            lines=['READY','WAIT']
        else:
            stem='Choose the instrument with the larger expected gain. The gains are already calculated.'
            lines=[f'expected gain {v/100:.2f} bits' for v in [high,low]]
        prompt=render(stem,lines,labels,order,['Blue','Gold'][::1-2*menu])
        rows.append(dict(task=task,flip=flip,row=row,menu=menu,k=k,prompt=prompt,key=labels[0]))
    rng.shuffle(rows)
    return rows
def collect(path,rows,phase):
    meta=dict(**r.environment(MODEL),phase=phase,model=MODEL,options=OPTIONS,think=False,
              interface=r.sha(Path(__file__).read_bytes()),plan=r.sha(r.encode(rows).encode()))
    with open(path,'x',encoding='utf8') as f:
        print(r.encode(meta),file=f,flush=True)
        for j,z in enumerate(rows):
            start=time.perf_counter()
            ans=r.api('chat',dict(model=MODEL,options=OPTIONS,think=False,stream=False,messages=[dict(role='user',content=z['prompt'])]))
            raw=ans['message']['content']
            strict,alt=parse(raw,ans['done_reason'])
            print(r.encode(dict(**z,j=j,raw=raw,strict=strict,alt=alt,seconds=time.perf_counter()-start,
                **{k:ans.get(k) for k in ['done_reason','created_at','prompt_eval_count','eval_count']})),file=f,flush=True)
    assert meta['digest']==r.environment(MODEL)['digest']
def check(path,rows):
    meta,*data=map(json.loads,Path(path).read_text(encoding='utf8').splitlines())
    assert len(data)==len(rows) and meta['plan']==r.sha(r.encode(rows).encode())
    for j,(z,w) in enumerate(zip(data,rows)):
        assert z['j']==j and all(z[k]==v for k,v in w.items())
        assert parse(z['raw'],z['done_reason'])==(z['strict'],z['alt'])
    return data
def gate(data):
    # >=90% by task, label, position and menu and >=95% valid overall.
    ok=sum(z['strict']!='?' for z in data)>=.95*len(data)
    for field in ['task','key','row','menu']:
        for value in sorted(set(z[field] for z in data)):
            g=[z for z in data if z[field]==value]
            hits=sum(z['strict']==z['key'] for z in g)
            print(field,value,hits,len(g))
            ok &= hits>=.90*len(g)
    return ok
if __name__=='__main__':
    rows=validation(4201)
    if sys.argv[1]=='collect': collect(sys.argv[2],rows,'interface')
    print('qualified',gate(check(sys.argv[2],rows)))
