"""Post-pilot stress test. Same comparisons expressed as residual entropy."""
from pilot import io, design, random, math, sys

def plan():
    rows=[]
    for z in design():
        if z['level']!='gains' or z['repeat']:
            continue
        p=.6462 if z['family']=='rates' else (.5,.82)[z['side']]
        entropy=-p*math.log2(p)-(1-p)*math.log2(1-p)
        lines=z['prompt'].splitlines()
        lines[0]=lines[0].split('Maximize')[0]+'Minimize expected remaining uncertainty about the true state (Shannon entropy in bits).'
        for i in (1,2):
            stem,g=lines[i].split('Expected information gain = ')
            lines[i]=stem+f'Expected remaining uncertainty = {entropy-float(g.split()[0]):.5f} bits.'
        if z['rule']:
            lines[3]='Choose the instrument with the smaller expected remaining uncertainty.'
        assert min(lines[1:3],key=lambda s:float(s.split()[-2])).startswith(z['key']+':')
        rows.append(dict(z,level='residual',prompt='\n'.join(lines)))
    random.Random(8104).shuffle(rows)
    return rows

if __name__=='__main__':
    assert __debug__ and io.gate(io.check('pilot-validation.jsonl',io.validation(8102)))
    rows=plan()
    if sys.argv[1]=='collect':
        io.collect(sys.argv[2],rows,'post-pilot residual entropy')
    data=io.check(sys.argv[2],rows)
    for family in ('rates','messages'):
        for rule in range(2):
            sub=[z for z in data if z['family']==family and z['rule']==rule]
            print(family,rule,len(sub),'correct',sum(z['strict']==z['key'] for z in sub),
                  'invalid',sum(z['strict']=='?' for z in sub),'different parses',sum(z['strict']!=z['alt'] for z in sub))
