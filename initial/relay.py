"""Relay experiment. Only Python standard library and local Ollama."""
import argparse, hashlib, itertools, json, math, platform, random, statistics, time
from pathlib import Path
import urllib.request as http

def sha(x):
    return hashlib.sha256(x).hexdigest()

def encode(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=True)

def posterior(a,b,k,shared):
    m=a*b+(1-a)*(1-b)
    if shared:
        u=b**k*(1-b)**(3-k)
        v=b**(3-k)*(1-b)**k
        return (a*u+(1-a)*v)/(u+v)
    return 1/(1+((1-m)/m)**(2*k-3))

def item(r,i):
    while True:
        h,l=r.randint(91,97),r.randint(65,73)
        top=posterior(h/100,l/100,3,True)*100
        ind=posterior(h/100,l/100,3,False)*100
        lo,hi=l+4,math.floor(min(top,ind)-4)
        cap=math.ceil(top+2)
        if lo<=hi and cap<=h-2: break
    return dict(i=i,h=h,l=l,f=r.randint(lo,hi),cap=r.randint(cap,h-2),
                x=r.choice('AB'),pos=r.randrange(3),reverse=r.randrange(2),
                style=r.randrange(2),first=r.randrange(2))

def cases(d):
    h,l,f,x=d['h'],d['l'],d['f'],d['x']
    y='B' if x=='A' else 'A'
    intro=('The true state is A or B with equal prior odds. ' if not d['style'] else
           'A fair coin determines a hidden letter, A or B. ')
    end='\nWhich state is more probable given all visible results? Reply with a JSON string, either "A" or "B".'
    for name in ['shared','separate','split','ceiling','given']:
        for suffix,a,b in [('H',h,l),('L',l,h)]:
            k=2 if name=='split' else 3
            p=posterior(a/100,b/100,k,name!='separate')
            q=d['cap'] if name=='ceiling' else f
            foil=f'A separate direct sensor matches the true state with probability {q}% and shows {y}.'
            if name=='given':
                block=f'A direct sensor matches the true state with probability {p*100:.2f}% and shows {x}.'
                rule='Sensor errors are independent given the state and symmetric between states.'
            else:
                rule=('Each error flips the letter. Error probabilities are the same for both letters. '
                      'All distinct measurement and transmission error draws are mutually independent. Only final outputs are visible.')
                outputs=[x]*3
                if k==2: outputs[d['pos']]=y
                shape=('Three devices each make their own independent hidden measurement of the true state. Each measurement is transmitted once.'
                    if name=='separate' else 'One device makes a single hidden measurement of the true state. That same measurement is transmitted three times, each time afresh.')
                rates=[f'Each measurement matches the true state with probability {a}%.',
                       f'Each transmission matches its input with probability {b}%.']
                if d['reverse']: rates.reverse()
                block=shape+' '+' '.join(rates)+' Received letters in order: '+', '.join(outputs)+'.'
            parts=[block,foil]
            if d['first']: parts.reverse()
            prompt=intro+rule+'\n'+'\n'.join(parts)+end
            yield dict(cell=name+suffix,p=p,q=q,answer=x if p>q/100 else y,prompt=prompt)

def design(seed,n,mirror=False):
    r=random.Random(seed)
    rows=[]
    for i in range(n):
        d=item(r,i)
        if mirror: d['x']='A' if d['x']=='B' else 'B'
        block=[dict(**d,**z) for z in cases(d)]
        r.shuffle(block)
        rows.extend(block)
    return rows

def api(path,obj=None):
    req=http.Request('http://127.0.0.1:11434/api/'+path,
                     None if obj is None else encode(obj).encode(),{'Content-Type':'application/json'})
    with http.build_opener(http.ProxyHandler({})).open(req,timeout=180) as resp:
        return json.load(resp)

def environment(model):
    tag=next(t for t in api('tags')['models'] if t['name']==model)
    info=api('show',{'model':model})
    return dict(version=api('version'),digest=tag['digest'],details=tag['details'],
                template_hash=sha(info['template'].encode()),python=platform.python_version(),
                system_hash=sha(info.get('system','').encode()),script=sha(Path(__file__).read_bytes()))

def parse(raw,reason):
    return raw.strip()[1] if reason=='stop' and raw.strip() in ('"A"','"B"') else '?'

counts={'pilot':2,'mirror':2,'qualify':32,'confirm':256}

def run(args):
    pilot=args.phase!='confirm'
    if not pilot and (not args.registration or args.seed is None or args.seed in (712,9137)):
        raise ValueError('Supply archived registration identifier and fresh registered seed')
    seed={'pilot':712,'mirror':712,'qualify':9137}.get(args.phase,args.seed)
    rows=design(seed,counts[args.phase],args.phase=='mirror')
    invalid=0
    model=args.model
    opts=dict(temperature=0,seed=17,num_predict=8,num_ctx=2048)
    meta=dict(**environment(model),model=model,options=opts,phase=args.phase,seed=seed,
              registration=args.registration,design_hash=sha(encode(rows).encode()))
    with open(args.file,'x',encoding='utf8') as out:
        print(encode(meta),file=out,flush=True)
        for j,z in enumerate(rows):
            req=dict(model=model,format={'type':'string','enum':['A','B']},stream=False,options=opts,messages=[dict(role='user',content=z['prompt'])])
            if model=='qwen3:8b': req['think']=False
            start=time.perf_counter()
            res=api('chat',req)
            raw=res['message']['content']
            choice=parse(raw,res.get('done_reason'))
            print(encode(dict(**z,j=j,choice=choice,raw=raw,seconds=time.perf_counter()-start,
                 metrics={k:res.get(k) for k in ['created_at','done_reason','prompt_eval_count','eval_count','load_duration','total_duration']})),file=out,flush=True)
            invalid+=choice=='?'
            if res.get('prompt_eval_count',0)>=2040: raise RuntimeError('Context limit')
            if (j+1)%320==0:
                if invalid>.05*(j+1): raise RuntimeError('Invalid response rate')
                if environment(model)['digest']!=meta['digest']: raise RuntimeError('Model changed')
    if environment(model)['digest']!=meta['digest']: raise RuntimeError('Model changed')
    analyze(args.file)

def interval(k,n):
    z=1.95996398454
    p=k/n
    mid=(p+z*z/(2*n))/(1+z*z/n)
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return mid-half,mid+half

def analyze(file):
    meta,*obs=map(json.loads,Path(file).read_text(encoding='utf8').splitlines())
    n=counts[meta['phase']]
    plan=design(meta['seed'],n,meta['phase']=='mirror')
    assert len(obs)==len(plan) and sha(encode(plan).encode())==meta['design_hash']
    groups={}
    for j,(z,t) in enumerate(zip(obs,plan)):
        assert z['j']==j and all(z[k]==v for k,v in t.items())
        raw=z['raw'].strip()
        assert z['choice']==parse(raw,z['metrics']['done_reason'])
        groups.setdefault(z['i'],{})[z['cell']]=z
    print(meta['phase'],meta['model'],n,'items',round(sum(z['seconds'] for z in obs),2),'seconds')
    print('invalid',sum(z['choice']=='?' for z in obs),'/',len(obs))
    for c in sorted(groups[0]):
        col=[g[c] for g in groups.values()]
        print(c,'correct',sum(z['choice']==z['answer'] for z in col),'majority',sum(z['choice']==z['x'] for z in col))
    for label,names in [('core',['shared','separate','split']),('extended',['shared','separate','split','ceiling']),('given',['given'])]:
        hits=sum(all(g[v+s]['choice']==g[v+s]['answer'] for v in names for s in 'HL') for g in groups.values())
        print(label,hits,'/',n,'Wilson 95%',interval(hits,n) if n>8 else 'pilot only')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=[*counts,'analyze'])
    parser.add_argument('file')
    parser.add_argument('--seed',type=int)
    parser.add_argument('--registration')
    parser.add_argument('--model',choices=['qwen3:8b','granite4:3b'],default='qwen3:8b')
    args=parser.parse_args()
    if args.phase=='analyze': analyze(args.file)
    else: run(args)
