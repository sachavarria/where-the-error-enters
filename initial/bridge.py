"""Generate a prospective bridge design only. Emits JSONL to stdout."""
import relay as r
import sys

def generate(seed,n):
    if seed in (712,9137): raise ValueError('Use fresh blocks')
    rng=r.random.Random(seed+12003)
    per={}
    for z in r.design(seed,n):
        if not z['cell'].startswith('given'): continue
        x=z['x']
        y='A' if x=='B' else 'B'
        values=[(x,z['p']*100),(y,z['q'])]
        if z['first']: values.reverse()
        for rule,table,rev in r.itertools.product([0,1],repeat=3):
            order='BA' if rev else 'AB'
            intro=('The state is equally likely to be A or B. Two sensors make independent errors given the state. '
                   'Each is equally accurate in either state. An error flips the letter.')
            details=('Shown letter | Accuracy\n'+'\n'.join(f'{k} | {v:.2f}%' for k,v in values) if table else
                     '\n'.join(f'A sensor shows {k} and its accuracy is {v:.2f}%.' for k,v in values))
            cue=('With opposing readings, choose the letter shown by the more accurate sensor.' if rule else
                 'With opposing readings, one sensor shows A and the other sensor shows B.')
            prompt=f'{intro}\n{details}\n{cue}\nWhich state is more probable? Reply with a JSON string, either "{order[0]}" or "{order[1]}".'
            per.setdefault(z['i'],[]).append(dict(i=z['i'],cell=z['cell'],rule=rule,table=table,enum=list(order),prompt=prompt,answer=z['answer']))
    for block in per.values():
        rng.shuffle(block)
        yield from block

if __name__=='__main__':
    for row in generate(int(sys.argv[1]),int(sys.argv[2])): print(r.encode(row))

