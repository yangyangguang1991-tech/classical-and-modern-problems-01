"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from math import comb, isqrt
from itertools import combinations_with_replacement
import json

B = 10**30


def root(x):
    u = isqrt(int(x*B*B))
    return F(u,B),F(u+1,B)


def twice_atanh(y):
    assert 0 <= y <= F(1,3)
    s = sum(2*y**(2*j+1)/(2*j+1) for j in range(36))
    return s,s+2*y**73/(73*(1-y*y))


def log(x):
    x = F(x)
    assert x>=1
    n = 0
    while x>=2:
        x/=2
        n+=1
    return tuple(n*a+b for a,b in zip(twice_atanh(F(1,3)), twice_atanh((x-1)/(x+1))))


def decimals(a,b):
    assert b>=a>=0
    q = 10**15
    def fmt(t):
        return f'{t//q}.{t%q:015d}'
    return [fmt(int(a*q)),fmt(int(b*q)+1)]


def pressure():
    logs=[log(i) for i in range(1,102)]
    cases={}
    for label in ['full','quenched_half','annealed_half']:
        values=[]
        for r in range(1,101):
            if label=='quenched_half':
                dist = [(F(comb(r,k),2**r),k) for k in range(r+1)]
                a,b = [sum(w*logs[k][i] for w,k in dist) for i in (0,1)]
            else:
                k=F(r,2) if label=='annealed_half' else r
                a,b=log(1+k)
                dist=[(F(1),k)]
            l,h = root(r)
            mean=sum(w*F(k,1)/(1+k) for w,k in dist)
            values.append((a/h,b/l,r,mean/h,mean/l))
        values.sort(reverse=True)
        a,b,r,c,d=values[0]
        assert max(row[1] for row in values[1:])<a
        assert logs[99][1]/10<a and logs[99][0]>2
        cases[label]=dict(winner=r,value=decimals(a,b),slope=decimals(c,d),
                          runner_up=values[1][2],runner_up_value=decimals(*values[1][:2]))
    return cases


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
    print(json.dumps(dict(pressure=pressure(),exhaustive=exact(18)),indent=2))
