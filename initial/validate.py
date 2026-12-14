from relay import *

def brute(a,b,k,shared):
    def likelihood(state):
        total=0
        for hidden in itertools.product([0,1],repeat=1 if shared else 3):
            weight=math.prod(a if bit==state else 1-a for bit in hidden)
            for j in range(3):
                bit=hidden[0 if shared else j]
                weight*= b if bit==int(j<k) else 1-b
            total+=weight
        return total
    return likelihood(1)/(likelihood(0)+likelihood(1))

for h in range(91,98):
    for l in range(65,74):
        for a,b in [(h/100,l/100),(l/100,h/100)]:
            for k,shared in itertools.product(range(4),[False,True]):
                assert math.isclose(brute(a,b,k,shared),posterior(a,b,k,shared),abs_tol=1e-12)
for z in design(12345,1000):
    assert (z['answer']==z['x'])==(z['cell'] in ('sharedH','separateH','separateL','givenH'))
    assert abs(z['p']-z['q']/100)>.01999
for a,b in [(.95,.70),(.70,.95)]:
    p=posterior(a,b,3,True)
    print(a,b,p,posterior(a,b,3,False),p/(p+4*(1-p)))
n=256
cut=next(i for i in range(n+1) if interval(i,n)[0]>.10)
for rate in [.1,.15,.16,.17,.18,.20]:
    print('cut',cut,'rate',rate,'power',sum(math.comb(n,i)*rate**i*(1-rate)**(n-i) for i in range(cut,n+1)))
print('All tests passed')
