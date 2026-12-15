"""Run from inquiry/ with assertions enabled."""
from pilot import design, io, itertools
import json
from pathlib import Path
assert __debug__
assert io.gate(io.check('pilot-validation.jsonl',io.validation(8102)))
data=io.check('pilot.jsonl',design())
for file in ('pilot-validation','pilot','residual','choices'):
    meta=json.loads(Path(file+'.jsonl').read_text().splitlines()[0])
    assert meta['digest']=='500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41'
    assert meta['options']==io.OPTIONS and not meta['think']
print('invalid',sum(z['strict']=='?' for z in data),'parse differences',sum(z['strict']!=z['alt'] for z in data))
assert all(z['strict']==z['alt']!='?' for z in data)
print('family level reminder correct first-menu correct-switch opposite-switch color row menu repeat-disagreements')
for group in itertools.product(['rates','messages'],['story','outcomes','gains'],range(2)):
    d={}
    for z in data:
        if (z['family'],z['level'],z['rule'])==group:
            k=tuple(z[f] for f in ('side','flip','row','menu','repeat'))
            d[k]=z['labels'].index(z['strict'])
    base={k:v for k,v in d.items() if not k[-1]}
    assert len(base)==16
    def pairs(i):
        for k,v in base.items():
            other=k[:i]+(1,)+k[i+1:]
            if k[i]==0 and other in d:
                yield v,d[other]
    print(*group,sum(v==1-k[0] for k,v in base.items()),
          sum(v==k[1]^k[3] for k,v in base.items()),
          list(pairs(0)).count((1,0)),list(pairs(0)).count((0,1)),
          *(sum(a!=b for a,b in pairs(i)) for i in range(1,5)))
