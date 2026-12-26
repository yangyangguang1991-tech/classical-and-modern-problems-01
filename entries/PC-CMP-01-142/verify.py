"""Integer wrap tests and an enclosure for the logarithmic coefficient."""
from fractions import Fraction as F
from math import factorial
from itertools import product
import json


def lines():
    # Exact test of the line reduction with a separate brute-force score for all lines.
    count=equal=passed=early=0
    for w in (29,53,107,229,503):
        L=97*w
        for x in (1,11,32,61,81,96):
            for t in range(x,12*97,11):
                for b in (1,21,49,93):
                    hnum=b
                    # h=b/L. p_j = 1 - ((x+j*t) mod L)/L.
                    def good(j):
                        return (L+97-(x+j*t)%L)*((j+1)*L-hnum)>=L*L
                    slow=all(good(j) for j in range(w+1))
                    idx={0,w}
                    for m in range(1,(x+w*t)//L+1):
                        k=(m*L-x-1)//t
                        if (m*L-x)%t==0:
                            equal+=1
                        idx.update((k,k+1))
                    fast=all(good(j) for j in idx)
                    assert slow==fast
                    count+=1
                    passed+=slow
                    early+=not slow and good(0)
    assert min(passed,early,equal)>0
    return dict(tests=count,passed=passed,roundoff_boundaries=equal,later_failures=early)


def reduction():
    tests=allowed=tail=equal=0
    for den in (11,19,29):
        for i,j in product(range(1,den+1),range(1,den+1)):
            # s=1 represents an admitted m=1 boundary. Do not double-count s=0.
            for u in range(den+1,21*den,7):
                ok=True
                for m in range(1,(u+den-1)//den):
                    t=(m-1)*i-m*j
                    if t%u==0:
                        equal+=1
                        # Literal fractional part is 0 and the first bad line counts.
                    if m*(t%u)<u-den*m:
                        ok=False
                        break
                if j>=i:
                    fast=True
                    tail+=1
                else:
                    k=(i+(i-j)-1)//(i-j)
                    assert (k-1)*(i-j)<i<=k*(i-j)
                    fast=u<=k*(den+k*(i-j)-i)
                assert ok==fast,(i,j,den,u)
                tests+=1
                allowed+=ok
    return dict(tests=tests,accepted=allowed,nonpositive_drift=tail,integer_ties=equal)


def coeff():
    # The n-th coefficient is integrated exactly before any rounding.
    R=52
    K=20000
    unit=10**27
    # zeta(s)-1 for s>=2 by directed truncation and an integral comparison,
    # stopping early if one term is below 1/unit.
    def zeta_tail(s):
        lo=hi=0
        for k in range(2,K+1):
            den=k**s
            v=unit//den
            if not v:
                k-=1
                break
            lo+=v
            hi+=v+1
        under=F(1,(s-1)*(k+1)**(s-1))
        over=F(1,(s-1)*k**(s-1))
        return F(lo,unit)+under,F(hi,unit)+over
    def coef(n):
        return sum(F((-1)**(i-1)*factorial(i-1)*factorial(n-i+1),
                     i*factorial(n+1)) for i in range(1,n+1))
    partial=F(0)
    for j in range(1,41):
        partial+=F(2,(2*j-1)*3**(2*j-1))
    loglo=partial
    loghi=partial+F(9,4*81*3**81)
    # zeta(2)=2 Li_2(1/2)+log(2)^2.
    dilog=sum(F(1,2**i*i*i) for i in range(1,81))
    zlo=2*dilog+loglo**2
    zhi=2*(dilog+F(1,2**80*81**2))+loghi**2
    a=b=F(0)
    cs=[]
    for n in range(1,R+1):
        c=coef(n)
        cs.append(c)
        x,y=zeta_tail(n+2)
        a+=min(c*x,c*y)
        b+=max(c*x,c*y)
    assert cs[:3]==[F(1,2),F(1,4),F(17,72)] and all(0<x<=F(1,2) for x in cs)
    error=F(4,2**R)
    Jlo=2*loglo-1+zlo/2-b-error
    Jhi=2*loghi-1+zhi/2-a+error
    Clo=Jlo/(2*zhi)
    Chi=Jhi/(2*zlo)
    assert Jhi-Jlo<F(1,10**12) and Chi-Clo<F(1,10**12)
    result=dict(R=R,K=K,digits=12,coefficients=[str(v) for v in cs[:8]])
    for s,x,y in [('J',Jlo,Jhi),('multiplier',Clo,Chi)]:
        result[s]=[int(10**12*x),int(10**12*y)+1]
    return result

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(lines=lines(),reduction=reduction(),coefficient=coeff()),indent=2))
