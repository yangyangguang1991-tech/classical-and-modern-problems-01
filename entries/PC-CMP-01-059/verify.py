"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from itertools import product, combinations_with_replacement as cwr, combinations
from math import factorial

def evaluate(T,m,p):
    f=[0]*m
    for t in T:f[t]+=1
    for i,j,k in combinations(T,3):f[(i+j+k)%m]+=1
    d=m//p
    return f if f[:-d]==f[d:] else None

def mod3():
    def q(a,b,c):
        return ((a*a-a+2)*b-a*c+a*c*c+b*b*c-c*b)%3
    a=[[x,y,z] for x,y,z in product(range(3),repeat=3) if (x+y+z)%3 and not q(x,y,z) and not q(x,z,y)]
    assert a==[[1,0,0],[2,0,0]]
    return a

def classify(p,e):
    m=p**e
    hits=[]
    tried=0
    n=0
    reps=set()
    for T in cwr(range(m),6):
        if all(t%p==0 for t in T):continue
        tried+=1
        f=evaluate((0,)+T,m,p)
        if f is None:continue
        if p==3 and e>=2:
            for t in T:
                if t%3:assert T.count(t)==T.count((t+m//3)%m)==T.count((t+2*m//3)%m)
        if p==7:assert T==tuple(range(1,7))
        u=factorial(6)
        for t in set(T):u//=factorial(T.count(t))
        n+=u
        hits.append([list(T),f[:m//p],u])
        reps.add(min(tuple(sorted(v*t%m for t in T)) for v in range(1,m) if v%p))
    return dict(order=m,tested=tried,sorted_count=len(hits),labelled=n,orbits=list(sorted(reps)),zeros=hits)

def p7():
    hits=[]
    for T in cwr(range(7),6):
        if all(sum(pow(t,h,7) for t in T)%7==0 for h in (1,2,3,5)):
            hits.append(T)
    assert hits==[(0,)*6,tuple(range(1,7))]
    return hits

def obstruction():
    examples=[]
    for p,e,T in [(2,4,(0,1,9,2,14,7,15)),(3,3,(0,3,6,12,8,17,26))]:
        m=p**e
        f=evaluate(T,m,p)
        assert f
        rem=[T.count(t)-T.count(t%(m//p)+m-m//p) for t in range(m-m//p)]
        supports=sorted({j%(p*p) for j,c in enumerate(rem) if c})
        assert len({j%p for j in supports})==1 and len(supports)>1
        examples.append(dict(p=p,e=e,T=T,counts=f,supports=supports))
    return examples

if __name__=='__main__':
    assert __debug__
    cases=[classify(3,e) for e in (1,2,3)]+[classify(7,1)]
    print(json.dumps(dict(mod3=mod3(),seven=p7(),examples=obstruction(),cases=cases),indent=2))
