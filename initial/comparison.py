"""Exploratory manipulation of the numerical comparison. No confirmatory use."""
import relay as r
import sys
model='qwen3:8b'
opts=dict(temperature=0,seed=17,num_predict=8,num_ctx=2048)
with open(sys.argv[1],'x',encoding='utf8') as out:
    print(r.encode(dict(**r.environment(model),model=model,phase='comparison',options=opts,audit_script=r.sha(r.Path(__file__).read_bytes()))),file=out)
    for z in r.design(9137,32):
        if not z['cell'].startswith('given'): continue
        x=z['x']
        y='A' if x=='B' else 'B'
        lines=[f"{x} = {z['p']*100:.2f}%",f"{y} = {z['q']:.2f}%"]
        if z['first']: lines.reverse()
        prompt='Select the letter with the higher percentage.\n'+'\n'.join(lines)+'\nReply with a JSON string, either "A" or "B".'
        req=dict(model=model,think=False,stream=False,options=opts,format={'type':'string','enum':['A','B']},messages=[dict(role='user',content=prompt)])
        res=r.api('chat',req)
        raw=res['message']['content']
        val=r.parse(raw,res.get('done_reason'))
        print(r.encode(dict(i=z['i'],cell=z['cell'],prompt=prompt,answer=z['answer'],raw=raw,choice=val,reason=res.get('done_reason'))),file=out,flush=True)

