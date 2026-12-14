"""Descriptive block analysis and model-free integration tests."""
import sys, tempfile, collections, contextlib, io
import relay as r

def summarize(path):
    r.analyze(path)
    meta,*obs=map(r.json.loads,r.Path(path).read_text(encoding='utf8').splitlines())
    groups=collections.defaultdict(dict)
    for z in obs:
        groups[z['i']][z['cell']]='?' if z['choice']=='?' else ('M' if z['choice']==z['x'] else 'D')
    diffs={}
    for name in ['shared','separate','split','ceiling','given']:
        pairs=[g[name+'H']+g[name+'L'] for g in groups.values()]
        diffs[name]=[int(a=='M')-int(b=='M') for a,b in pairs]
        print(name,'H to L, M panel majority, D direct opponent, ? invalid',dict(collections.Counter(pairs)))
    for name in ['separate','split']:
        d=[a-b for a,b in zip(diffs['shared'],diffs[name])]
        rng=r.random.Random(661)
        print('shared minus',name,'difference in switches',sum(d)/len(d))
        if len(d)==256:
            vals=sorted(sum(rng.choices(d,k=len(d)))/len(d) for i in range(10000))
            print('percentile bounds',vals[249],vals[974])

def test():
    assert r.parse('"A"','stop')=='A' and r.parse('A','stop')=='?'
    assert r.parse('"B"','length')=='?' and r.parse('AAA','stop')=='?'
    with tempfile.TemporaryDirectory() as folder:
        path=r.Path(folder)/'mock.jsonl'
        plan=r.design(712,2)
        for kind in ['oracle','vote','invalid']:
            with path.open('w',encoding='utf8') as f:
                print(r.encode(dict(phase='pilot',model='synthetic',seed=712,design_hash=r.sha(r.encode(plan).encode()))),file=f)
                for j,z in enumerate(plan):
                    val={'oracle':z['answer'],'vote':z['x'],'invalid':'?'}[kind]
                    print(r.encode(dict(**z,j=j,choice=val,raw=r.encode(val),seconds=0,metrics=dict(done_reason='stop'))),file=f)
            out=io.StringIO()
            with contextlib.redirect_stdout(out): summarize(path)
            assert ('extended 2 / 2' if kind=='oracle' else 'extended 0 / 2') in out.getvalue()
        path.write_text(path.read_text().splitlines()[0]+'\n')
        try: r.analyze(path)
        except AssertionError: pass
        else: raise AssertionError('Incomplete data accepted')
    print('Parser, synthetic oracle, vote-only, invalid and incomplete-file tests passed.')

if __name__=='__main__':
    if sys.argv[1]=='--test': test()
    else: summarize(sys.argv[1])

