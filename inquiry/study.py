"""Exploratory choice experiment, no confirmatory mode."""
import interface as ui
import sys,itertools,random,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from acquisition import gains
def design():
    blocks=[]
    for h,l in [(95,70),(90,65),(94,62)]:
        for u,v in [(75,85),(85,75)]:
            for a,b in [(h,l),(l,h)]:
                for target in [0,1]:
                    blocks.append(('factorial',a,b,u,v,target))
    blocks.extend([('conflict',90,90,83,97,0),('conflict',80,90,75,99,0)])
    rows=[]
    for i,(family,a,b,u,v,t) in enumerate(blocks):
        target=['true state','fixed witness record'][t]
        g=gains(a/100,b/100,u/100,v/100)[2*t:2*t+2]
        for metric,flip,row,menu in itertools.product([1,2],range(2),range(2),range(2)):
            labels=['Blue','Gold'][::1-2*flip]
            amounts=[p[metric] for p in g]
            key=None if abs(amounts[0]-amounts[1])<1e-9 else amounts.index(max(amounts))
            goal=['','maximize the expected reduction in Shannon entropy (bits) of the '+target,
                  'maximize the expected probability of correctly guessing the '+target+' using the best guess after seeing the result'][metric]
            stem=(f'The true state is a fair bit. A witness records it once with {a}% accuracy. A messenger copies that fixed record with {b}% accuracy. '
                  'You see only the messenger output, 1. Each error independently flips its input with the same probability for either bit. '
                  'You may buy exactly one new reading at equal cost. Its error is independent of all previous errors. Choose the instrument to '+goal+'.')
            lines=[f'new measurement of the true state with {u}% accuracy',f'new copy of the same fixed witness record with {v}% accuracy']
            prompt=ui.render(stem,lines,labels,[0,1][::1-2*row],['Blue','Gold'][::1-2*menu])
            rows.append(dict(i=i,family=family,a=a,b=b,u=u,v=v,t=t,metric=metric,flip=flip,row=row,menu=menu,
                             prompt=prompt,labels=labels,prior=g[0][0],values=amounts,optimal=key))
    random.Random(8045).shuffle(rows)
    return rows
def describe(data,score):
    for z in data: z['picked']=z['labels'].index(z[score]) if z[score] in z['labels'] else None
    for family,m in itertools.product(['factorial','conflict'],[1,2]):
        group=[z for z in data if z['metric']==m and z['family']==family]
        g=[z for z in group if z['optimal']!=None]
        valid=[z for z in g if z['picked']!=None]
        print(family,m,'unique',len(g),'ties',len(group)-len(g),'invalid total',sum(z['picked']==None for z in group),
            'optimal',sum(z['picked']==z['optimal'] for z in g),'world',sum(z['picked']==0 for z in g),
            'regret valid',sum(max(z['values'])-z['values'][z['picked']] for z in valid)/max(1,len(valid)))
        for name,f in [('world',lambda z:0),('witness',lambda z:1),('direct',lambda z:z['t']),('reliable',lambda z:int(z['v']>z['u'])),('row1',lambda z:z['row']),('Blue',lambda z:z['flip'])]:
            print(name,sum(f(z)==z['optimal'] for z in g),end=' ')
        print()
        if family=='factorial':
            for t in [0,1]:
                pairs=collections.defaultdict(list)
                for z in g:
                    if z['t']==t:
                        pairs[max(z['a'],z['b']),z['u'],z['flip'],z['row'],z['menu']].append(z)
                pairs=[p for p in pairs.values() if len(p)==2 and p[0]['optimal']!=p[1]['optimal']]
                print('target',t,'switch pairs',len(pairs),'both',sum(all(z['picked']==z['optimal'] for z in p) for p in pairs))
    pairs=collections.defaultdict(list)
    for z in data:
        if z['family']=='conflict': pairs[z['i'],z['flip'],z['row'],z['menu']].append(z)
    print('conflict both',sum(all(z['picked']==z['optimal'] for z in p) for p in pairs.values()))
if __name__=='__main__':
    rows=design()
    if sys.argv[1]=='collect':
        assert ui.gate(ui.check('validation.jsonl',ui.validation(4201)))
        ui.collect(sys.argv[2],rows,'exploratory')
    data=ui.check(sys.argv[2],rows)
    for score in ['strict','alt']: describe(data,score)
