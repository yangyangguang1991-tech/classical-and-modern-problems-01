import json
from itertools import combinations,product
from math import isqrt,prod,comb

def groups(moduli):
    G=list(product(*(range(m) for m in moduli)))
    N=prod(moduli)
    n=(1+isqrt(2*N-1))//2
    assert 1+2*n*(n-1)==N
    def add(x,y): return tuple((a+b)%m for a,b,m in zip(x,y,moduli))
    def mul(j,x): return tuple((j*a)%m for a,m in zip(x,moduli))
    reps=[x for x in G if x<mul(-1,x)]
    pairs={(x,y):{add(mul(i,x),mul(j,y)) for i,j in product((1,-1),repeat=2)} for x,y in combinations(reps,2)}
    good=[]
    for L in combinations(reps,n):
        if len(set.union(*(pairs[P] for P in combinations(L,2)))) != N-1:
            continue
        A=set(L)|{mul(-1,x) for x in L}
        assert {mul(3,x) for x in A}==A
        B={mul(2,x) for x in A}
        for x in G[1:]:
            assert ((x in B)+(4*n-5)*(x in A)-(2*n-2)**2)%3==0
        good.append(L)
    return dict(moduli=moduli,n=n,checked=comb(len(reps),n),covers=len(good),witness=good[:1])

if __name__=='__main__':
    assert __debug__
    rows=[groups(d) for d in [(5,),(13,),(25,),(5,5),(41,)]]
    assert [z['covers'] for z in rows]==[1,2,0,15,0]
    print(json.dumps(rows,indent=2))
