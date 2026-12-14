"""Exploratory follow-up only. No registration or confirmatory mode."""
import json,sys,time,itertools,random,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'initial'))
import relay as r, bridge
MODEL='qwen3:8b'
OPTIONS=dict(seed=17,num_predict=8,num_ctx=2048,temperature=0)

def plan():
    for z in bridge.generate(214031,8):
        yield dict(part='bridge',**z)
    # Cross response order, label assignment, presentation order and grammar.
    trials=[]
    for i,(hi,lo) in enumerate([(88.43,80),(83,71.98),(79.24,67.61)]):
        for alphabet,correct,first,menu,grammar,question in itertools.product(
            ['AB','XY'],range(2),range(2),range(2),[0,1,2],['world','rule','read']):
            a=alphabet[correct]
            b=alphabet[1-correct]
            order=alphabet[::-1] if menu else alphabet
            lines=[f'A sensor shows {a} and its accuracy is {hi:.2f}%.',f'A sensor shows {b} and its accuracy is {lo:.2f}%.']
            if first: lines.reverse()
            stem=(f'The state is equally likely to be {alphabet[0]} or {alphabet[1]}. Two sensors make independent errors given the state. '
                  'Each is equally accurate in either state. An error flips the letter.')
            query={'world':'Which state is more probable?', 'read':'Which letter is shown by the more accurate sensor?',
                   'rule':'Choose the letter shown by the more accurate sensor. Which state is more probable?'}[question]
            prompt=stem+'\n'+'\n'.join(lines)+f'\n{query} Reply with a JSON string, either "{order[0]}" or "{order[1]}".'
            trials.append(dict(part='controls',i=i,alphabet=alphabet,correct=correct,high_row=first,menu=menu,
                  enum=None if grammar==2 else list(alphabet[::1-2*grammar]),question=question,prompt=prompt,answer=a))
    random.Random(9961).shuffle(trials)
    yield from trials

def score(raw,reason):
    if reason!='stop': return '?'
    try: val=json.loads(raw)
    except ValueError: return '?'
    return val if val in ('A','B','X','Y') else '?'

def run(path):
    rows=list(plan())
    meta=dict(**r.environment(MODEL),model=MODEL,options=OPTIONS,think=False,plan=r.sha(r.encode(rows).encode()),
              runner=r.sha(Path(__file__).read_bytes()))
    with open(path,'x',encoding='utf8') as f:
        print(r.encode(meta),file=f,flush=True)
        for j,z in enumerate(rows):
            req=dict(model=MODEL,options=OPTIONS,think=False,stream=False,messages=[dict(role='user',content=z['prompt'])])
            if z['enum']: req['format']={'type':'string','enum':z['enum']}
            start=time.perf_counter()
            res=r.api('chat',req)
            raw=res['message']['content']
            metrics={k:res.get(k) for k in ['done_reason','created_at','prompt_eval_count','eval_count','total_duration']}
            print(r.encode(dict(**z,j=j,raw=raw,seconds=time.perf_counter()-start,metrics=metrics,
                    choice=score(raw,metrics['done_reason']))),file=f,flush=True)
    if r.environment(MODEL)['digest']!=meta['digest']: raise RuntimeError('digest changed')

def analyze(path):
    meta,*data=map(json.loads,Path(path).read_text(encoding='utf8').splitlines())
    rows=list(plan())
    assert len(rows)==len(data) and meta['plan']==r.sha(r.encode(rows).encode())
    for j,(z,w) in enumerate(zip(data,rows)):
        assert z['j']==j and all(z[k]==v for k,v in w.items())
        assert z['choice']==score(z['raw'],z['metrics']['done_reason'])
    print(len(data),round(sum(z['seconds'] for z in data),2),'seconds')
    for rule,table,rev in itertools.product(range(2),repeat=3):
        g=[z for z in data if z['part']=='bridge' and (z['rule'],z['table'],z['enum'][0]=='B')==(rule,table,rev)]
        print('rule table reverse',rule,table,rev,'correct',sum(z['choice']==z['answer'] for z in g),
              'paired',sum(all(z['choice']==z['answer'] for z in g if z['i']==i) for i in range(8)))
    for name in ['world','rule','read']:
        for fmt in [True,False]:
            g=[z for z in data if z.get('question')==name and bool(z['enum'])==fmt]
            print(name,fmt,len(g),sum(z['choice']==z['answer'] for z in g),dict(collections.Counter(z['choice'] for z in g)))
            if fmt:
                for key in ['alphabet','correct','high_row','menu','enum']:
                    pairs=collections.defaultdict(list)
                    for z in g:
                        pairs[tuple(str(z[k]) for k in ['i','alphabet','correct','high_row','menu','enum'] if k!=key)].append(z['answer']==z['choice'])
                    if key=='alphabet': continue
                    assert all(len(v)==2 for v in pairs.values())
                    print(key,'changed correctness',sum(a!=b for a,b in pairs.values()),'of',len(pairs))
if __name__=='__main__':
    if sys.argv[1]=='collect': run(sys.argv[2])
    analyze(sys.argv[2])

