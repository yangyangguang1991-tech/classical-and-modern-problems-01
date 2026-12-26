"""Crossing bounds and rational enclosures for the positive correction."""
import json
from fractions import Fraction as F
from itertools import product


def crossing():
    # Check the crossing bound for integral R and T. Bound the infinite remainder by its entire mass.
    checked=0
    for T,k,offset,span in product((2,7,43),(1,5,17,49),(0,2,8,15),(1,3,8)):
        R=k*T
        a,b=F(offset,16),F(offset+span,16)
        arcs=[(a,min(b,1))]
        if b>1:
            arcs.append((0,b-1))
        total=F(0)
        last=k*k+2*k+1
        for j in range(k,last):
            for lo,hi in arcs:
                total+=F(R,j+lo)-F(R,j+hi)
        assert total+F(R,last)<=F(span*T,16)+F(2*T*T,R)
        checked+=1
    pairs=0
    for D,h,v in product([F(1,2),F(97,100),F(1)],[F(1,1000),F(1,100000)],range(1,64)):
        t=F(v,64)
        def f(z):
            return z*(D-h*z)
        left,right=f(D/h-t),f(D/h+1-t)
        assert left==t*(D-h*t) and -right==(1-t)*(D+h*(1-t))
        assert D-h<=left-right<=D+h
        pairs+=1
    return dict(reciprocal=checked,zero_neighbors=pairs)


def coefficients():
    # zeta(2)=2*Li_2(1/2)+log(2)^2. Each series has a geometric upper tail.
    n=80
    log=sum(F(1,j*2**j) for j in range(1,n+1))
    li=sum(F(1,j*j*2**j) for j in range(1,n+1))
    zlo=2*li+log*log
    zhi=2*(li+F(1,2**n*(n+1)**2))+(log+F(1,2**n*(n+1)))**2
    out=[]
    scale=10**16
    last=0
    for r in [F(0),F(1,1000),F(1,10),F(1,4),F(1,3),F(49,100)]:
        lo=sum(r**(j-1)/(j*(j+1)*(j+2)) for j in range(1,65))
        hi=lo+r**64/((1-r)*65*66*67)
        l=lo*scale//zhi
        h=-(-hi*scale//zlo)
        assert 0<h-l<=2 and last<l
        last=h
        out.append(dict(r=str(r),lower=l,upper=h))
    return dict(scale=scale,H_star=out,F_terms=64,zeta_terms=n)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(crossing=crossing(),coefficient=coefficients()),indent=2))
