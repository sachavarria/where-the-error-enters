"""Exploratory interface audit only. Does not enter the registered analysis."""
import relay as r
import sys
model=sys.argv[1]
assert model in ['granite4:3b','qwen3:8b']
opts=dict(temperature=0,seed=17,num_predict=8,num_ctx=2048)
with open(sys.argv[2],'x',encoding='utf8') as out:
    print(r.encode(dict(**r.environment(model),model=model,options=opts,phase='order_check',audit_script=r.sha(r.Path(__file__).read_bytes()))),file=out)
    trials=[]
    for order in ['AB','BA']:
        for key in 'AB':
            for exact in ['AB','BA']:
                for style in [0,1]:
                    task=(f'Copy the letter {key}.' if style==0 else f'The state is {key}. What is the state?')
                    prompt=task+f' Reply with a JSON string, either "{exact[0]}" or "{exact[1]}".'
                    trials.append((order,key,exact,prompt,style))
    r.random.Random(311).shuffle(trials)
    for order,key,exact,prompt,style in trials:
        req=dict(model=model,format={'type':'string','enum':list(order)},stream=False,options=opts,messages=[dict(role='user',content=prompt)])
        if model=='qwen3:8b': req['think']=False
        res=r.api('chat',req)
        raw=res['message']['content']
        val=r.parse(raw,res.get('done_reason'))
        print(order,exact,style,key,val)
        print(r.encode(dict(order=order,key=key,exact=exact,prompt=prompt,style=style,raw=raw,choice=val,reason=res.get('done_reason'))),file=out,flush=True)

