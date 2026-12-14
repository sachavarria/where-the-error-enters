"""Offline independent joint enumeration and paired analysis, run from inquiry/."""
import math,collections,itertools,json
import study,transfer,interface as ui
from pathlib import Path
from fractions import Fraction as F
assert __debug__
def reference(z):
    # Enumerate error events, conditioning by filtering the messenger bit.
    out=[]
    for probe in [0,1]:
        p=[[F(0),F(0)] for _ in range(2)]
        for x,e,f,g in itertools.product(range(2),repeat=4):
            m=x^e
            if m^f!=1: continue
            y=(x,m)[probe]^g
            prob=F(1,2)
            for error,rate in zip((e,f,g),(z['a'],z['b'],z['v'] if probe else z['u'])):
                prob*=F(100-rate if error else rate,100)
            p[(x,m)[z['t']]][y]+=prob
        norm=sum(map(sum,p))
        assert norm==F(1,2)
        def H(v): return -sum(float(q)*math.log2(q) for q in v if q)
        prior=[sum(row)/norm for row in p]
        assert abs(prior[1]-z['prior'])<1e-12
        gain=H(prior)-sum(float(sum(col)/norm)*H([q/sum(col) for q in col]) for col in zip(*p))
        delta=sum(map(max,zip(*p)))/norm-max(prior)
        out.append((gain,float(delta))[z['metric']-1])
    assert all(abs(u-v)<1e-12 for u,v in zip(out,z['values']))
    assert z['optimal']==(None if abs(out[0]-out[1])<1e-9 else out.index(max(out)))
def checked(name,plan):
    header=json.loads(Path(name).read_text().splitlines()[0])
    assert header['interface']==ui.r.sha(Path('interface.py').read_bytes())
    assert header['digest']==json.loads(Path('../diagnostic.jsonl').read_text().splitlines()[0])['digest']
    data=ui.check(name,plan)
    assert all(z['raw']==z['strict']==z['alt'] and z['strict'] in ['Blue','Gold'] for z in data)
    return data
assert ui.gate(checked('validation.jsonl',ui.validation(4201)))
data=checked('choices.jsonl',study.design())
for z in data: reference(z)
study.describe(data,'strict')
for m in [1,2]:
    g=[z for z in data if z['metric']==m and z['family']=='factorial']
    for k in ['flip','row','menu']:
        pairs=collections.defaultdict(list)
        for z in g: pairs[tuple(z[i] for i in ['i','flip','row','menu'] if i!=k)].append(z['picked'])
        print(m,k,'action changes',sum(x!=y for x,y in pairs.values()),len(pairs))
    pairs=collections.defaultdict(list)
    for z in g:
        if z['u']==75 and z['t']==0:
            pairs[max(z['a'],z['b']),z['flip'],z['menu'],z['row']].append(z)
    for x,y in pairs.values():
        assert abs(x['prior']-y['prior'])<1e-10 and x['optimal']!=y['optimal']
    print('world switch transitions',collections.Counter(tuple(z['picked'] for z in sorted(p,key=lambda z:-z['a'])) for p in pairs.values()))
controls=checked('supplied.jsonl',list(transfer.plan()))
assert all(z['strict']==z['key'] for z in controls)
print('verified',len(data),'choices and',len(controls),'supplied comparisons')
