"""Exploratory pilot, information objective only. Run from inquiry/."""
import itertools, math, random, sys
from pathlib import Path
import interface as io
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from acquisition import gains

def oracle(a,b,msg,u,v):
    def p(x,y,r):
        return (r if x==y else 100-r)/100
    states=list(itertools.product(range(2),repeat=2))
    mass={(x,m):p(x,m,a)*math.prod(p(m,int(s),b) for s in msg) for x,m in states}
    norm=sum(mass.values())
    prior=sum(mass[1,m] for m in (0,1))/norm
    H=lambda q:-q*math.log2(q)-(1-q)*math.log2(1-q)
    out=[]
    for j,r in enumerate((u,v)):
        terms=[]
        for y in (0,1):
            weights=[mass[s]*p(s[j],y,r)/norm for s in states]
            terms.append((sum(weights),sum(weights[2:])/sum(weights)))
        gain=H(prior)-sum(w*H(q) for w,q in terms)
        eff=b/100 if len(msg)==1 else (.5 if msg=='10' else .9)
        assert abs(gain-gains(a/100,eff,u/100,v/100)[j][1])<1e-12
        out.append((gain,terms))
    return prior,out

def design():
    rows=[]
    for family,side,level,rule,flip,row,menu in itertools.product(
            ['rates','messages'],range(2),['story','outcomes','gains'],*([range(2)]*4)):
        a,b,msg,u,v=([(93,67,'1',75,85),(67,93,'1',75,85)] if family=='rates'
                     else [(90,75,'10',75,90),(90,75,'11',75,90)])[side]
        prior,out=oracle(a,b,msg,u,v)
        assert (out[0][0]>out[1][0])==bool(side)
        stem=(f'The true state is a fair bit. A witness records it once with {a}% accuracy. '
              f'Each messenger independently copies that fixed record with {b}% accuracy. '
              f'You see only the messenger bit sequence {msg} (one bit per messenger). '
              'All errors are independent symmetric flips. Buy exactly one new reading at equal cost. '
              'Maximize expected information gain about the true state (reduction in Shannon entropy in bits).')
        lines=[f'new measurement of the true state with {u}% accuracy',
               f'new copy of the same fixed witness record with {v}% accuracy']
        if level=='outcomes':
            stem+=f' Current probability of state 1 is {prior:.5f}.'
        for j,(g,terms) in enumerate(out):
            if level=='gains':
                lines[j]+=f'. Expected information gain = {g:.5f} bits.'
            if level=='outcomes':
                for y,(w,q) in enumerate(terms):
                    lines[j]+=f'. P(reading={y})={w:.5f}, P(state=1 given reading={y})={q:.5f}'
        labels=['Blue','Gold'][::1-2*flip]
        prompt=io.render(stem,lines,labels,[0,1][::1-2*row],['Blue','Gold'][::1-2*menu])
        if rule:
            prompt=prompt.replace('\nReturn','\nChoose the instrument with the larger expected information gain.\nReturn')
        z=dict(family=family,side=side,level=level,rule=rule,flip=flip,row=row,menu=menu,
               labels=labels,key=labels[1-side],prompt=prompt,repeat=0)
        rows.append(z)
        if row==menu==0 and rule==0:
            rows.append(dict(z,repeat=1))
    random.Random(8103).shuffle(rows)
    return rows

if __name__=='__main__':
    assert __debug__
    assert io.gate(io.check('pilot-validation.jsonl',io.validation(8102)))
    rows=design()
    if sys.argv[1]=='collect':
        io.collect(sys.argv[2],rows,'exploratory information pilot')
    data=io.check(sys.argv[2],rows)
    print(len(data),'responses')
