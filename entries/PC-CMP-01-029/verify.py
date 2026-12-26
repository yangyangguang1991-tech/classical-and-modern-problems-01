"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from math import isqrt, factorial
from itertools import combinations_with_replacement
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


def exact(n):
    # Descending subset counts use a zeta transform. Test every Sidon mask
    # separately by two characterizations, including diagonal sums.
    counts=[]
    for mask in range(1<<n):
        s=[i for i in range(n) if mask>>i&1]
        sums=[i+j for i,j in combinations_with_replacement(s,2)]
        diffs=[i-j for i in s for j in s if i>j]
        ok=len(sums)==len(set(sums))
        assert ok==(len(diffs)==len(set(diffs)))
        counts.append(int(ok))
    exact_sizes=[sum(ok for m,ok in enumerate(counts) if m.bit_count()==j) for j in range(n+1)]
    largest=[m.bit_count()*ok for m,ok in enumerate(counts)]
    for i in range(n):
        for m in range(1<<n):
            if m>>i&1:
                counts[m]+=counts[m^(1<<i)]
                largest[m]=max(largest[m],largest[m^(1<<i)])
    assert sum(counts)==sum(c*2**(n-j) for j,c in enumerate(exact_sizes))
    assert counts[-1]==sum(exact_sizes)
    # Check every lift and the expected size from the modular lower bound.
    lifts=[]
    for l,g in [(3,2),(5,2)]:
        step=l*(l-1)
        for r in range(1,n//step+1):
            cols=[next(a for a in range(step) if a%(l-1)==i and a%l==pow(g,i,l))
                  for i in range(l-1)]
            blocks=[sum(1<<(a+k*step) for k in range(r)) for a in cols]
            hit=0
            for m in range(1<<n):
                value=1
                num=0
                for b in blocks:
                    size=(b&m).bit_count()
                    value*=1+size
                    num+=int(size>0)
                assert counts[m]>=value and largest[m]>=num
                hit+=num
            assert hit==(l-1)*((1<<n)-(1<<(n-r)))
            lifts.append([l,r])
    return dict(M=n,sidon_by_size=exact_sizes,sidon_total=counts[-1],
                sum_of_Z_over_all_R=sum(counts),sum_of_maxima=sum(largest),
                samples=len(counts),lifts=lifts)


if __name__=='__main__':
    print(json.dumps(dict(constants=optimum(),exhaustive=exact(18)),indent=2))
