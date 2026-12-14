"""Analytic design check. All probabilities conditioned on initial report 1."""
import itertools,math
def gains(a,b,world=.75,witness=.85):
    def channel(i,j,p): return p if i==j else 1-p
    # Prior 1/2 cancels normalization P(report=1)=1/2.
    joint={(x,m):channel(x,m,a)*channel(m,1,b) for x,m in itertools.product(range(2),repeat=2)}
    assert math.isclose(sum(joint.values()),1)
    out=[]
    for target in (0,1):
        for probe,c in enumerate([world,witness]):
            p=[[sum(v*channel(state[probe],y,c) for state,v in joint.items() if state[target]==t)
                for y in range(2)] for t in range(2)]
            px=list(map(sum,p))
            py=list(map(sum,zip(*p)))
            mi=sum(p[t][y]*math.log2(p[t][y]/(px[t]*py[y])) for t,y in itertools.product(range(2),repeat=2))
            improvement=sum(map(max,zip(*p)))-max(px)
            assert mi>=-1e-10 and improvement>=-1e-10
            out.append((px[1],mi,improvement))
    return out
if __name__=='__main__':
    for a,b in [(.95,.70),(.70,.95)]:
        for row in gains(a,b): print(a,b,*(round(x,6) for x in row))
    for a,b in itertools.product([.6,.7,.8,.9,.95],repeat=2):
        g=gains(a,b,.8,.8)
        assert math.isclose(g[0][0],a*b+(1-a)*(1-b))
        assert math.isclose(g[2][0],b)
