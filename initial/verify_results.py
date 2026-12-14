"""Offline checks of development logs. Run from repository root."""
import relay as r
from collections import Counter
from bridge import generate
def load(name):
    meta,*rows=map(r.json.loads,r.Path(name+'.jsonl').read_text(encoding='utf8').splitlines())
    assert meta['script']==r.sha(r.Path('relay.py').read_bytes())
    return rows
for name in ['qwen','granite']:
    for phase in ['pilot','mirror','replay']:
        f=name+'_'+phase
        r.analyze(f+'.jsonl')
        print(f,Counter(z['choice'] for z in load(f)))
    audit=load(name+'_order')
    print(name,'audit',sum(z['choice']==z['key'] for z in audit),len(audit))
r.analyze('qwen_qualification.jsonl')
base={(z['i'],z['cell']):z for z in load('qwen_qualification') if z['cell'].startswith('given')}
after=load('qwen_comparison')
assert len(base)==len(after)==len(set((z['i'],z['cell']) for z in after))==64
for z in after:
    w=base[z['i'],z['cell']]
    assert w['answer']==z['answer']
    x=w['x']
    y='A' if x=='B' else 'B'
    lines=[f"{x} = {w['p']*100:.2f}%",f"{y} = {w['q']:.2f}%"]
    if w['first']: lines.reverse()
    assert lines==z['prompt'].splitlines()[1:3]
for rows in [base.values(),after]:
    print('correct',sum(z['choice']==z['answer'] for z in rows),Counter(z['choice'] for z in rows))
assert len(list(generate(1357,128)))==2048

