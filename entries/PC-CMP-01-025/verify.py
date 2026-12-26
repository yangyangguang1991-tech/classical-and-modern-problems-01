"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from math import isqrt, factorial
import json

B = 10**30


def root(x):
    u = isqrt(int(x*B*B))
    return F(u,B),F(u+1,B)


def exp(x):
    assert 0<=x<=2
    s = sum(x**k/factorial(k) for k in range(40))
    return s,s+x**40/factorial(40)/(1-x/41)


def decimals(a,b):
    assert b>=a>=0
    q = 10**15
    def fmt(t):
        return f'{t//q}.{t%q:015d}'
    return [fmt(int(a*q)),fmt(int(b*q)+1)]


def optimum():
    lo,hi = F(1), F(2)
    for _ in range(80):
        x = (lo+hi)/2
        a,b = exp(x)
        if b<1+2*x:
            lo=x
        else:
            assert a>1+2*x
            hi=x
    u,v = 2*root(lo)[0]/(1+2*hi),2*root(hi)[1]/(1+2*lo)
    return {'x_star':decimals(lo,hi),'c0':decimals(u,v),'inverse':decimals(1/v,1/u),
            'inverse_square':decimals(1/v**2,1/u**2)}


def windows():
    # All cyclic starting positions, every colour, integer variance bounds.
    results=[]
    for l,j,num,den in [(13,8,1,4),(31,20,1,5),(101,75,1,8),(257,200,1,10)]:
        g=next(a for a in range(2,l) if len({pow(a,t,l) for t in range(l-1)})==l-1)
        n=l*(l-1)
        t=(l*j*(den+num)+den-1)//den
        colour=[(i-pow(g,i,l))%l for i in range(n)]
        assert t<=n
        for c in range(l):
            pos=[i for i,x in enumerate(colour) if c==x]
            assert len(pos)==l-1
            assert len({(x-y)%n for x in pos for y in pos if x!=y})==(l-1)*(l-2)
        load=[colour[:t].count(c) for c in range(l)]
        sums=[0]*l
        squares=[0]*l
        good=[]
        for a in range(n):
            good.append(sum(x>=j for x in load))
            for c,x in enumerate(load):
                sums[c]+=x
                squares[c]+=x*x
            load[colour[a]]-=1
            load[colour[(a+t)%n]]+=1
        assert all(s==t*(l-1) for s in sums)
        assert all(h<=t*(l-1)+t*(t-1) for h in squares)
        results.append(dict(prime=l,generator=g,J=j,length=t,starts=n,
                            min_good=min(good),max_good=max(good)))
    return results


if __name__=='__main__':
    print(json.dumps(dict(constants=optimum(),windows=windows()),indent=2))
