"""Finite examples and arithmetic checks. Run with assertions enabled."""
import itertools as it
import json
import math
from collections import Counter

def four():
    rows=[]
    for perm in it.permutations((2,4,8)):
        h=(1,)+perm
        values=sorted(sum(a*b for a,b in zip(u,h))%15 for u in it.product((0,1),repeat=4) if sum(u)<4)
        assert values==list(range(15))
        rows.append(h)
    return dict(weights=rows,cosets=15*len(rows))


def exact_covers(widths):
    # Direct exact cover. No use of the parity coding or its decomposition.
    points=list(it.product(*(range(n) for n in widths)))
    pidx={x:i for i,x in enumerate(points)}
    options=[[] for x in points]
    for p in points:
        ix=[pidx[tuple((v+b)%k for v,b,k in zip(p,w,widths))]
            for w in it.product((0,1),repeat=len(widths))]
        mask=sum(1<<i for i in ix)
        for i in ix:
            options[i].append(mask)
    def count(left):
        if not left:
            return 1
        i=(left&-left).bit_length()-1
        return sum(count(left^m) for m in options[i] if left&m==m)
    return count((1<<len(points))-1)


def patterns_in_box(x,y):
    return sum((-1)**i*math.comb(x,i)*(2**(x-i)-1)**y for i in range(x+1))


def nonlayered(L):
    # A nonempty part for each of the two projections, possibly unused levels.
    def parts(k):
        return [(a,b,math.comb(k,a)*math.comb(k-a,b))
                for a in range(1,k) for b in range(1,k-a+1)]
    total=0
    for (p,q,r),(s,t,u),(v,w,z) in it.product(*(parts(k) for k in L)):
        total+=r*u*z*patterns_in_box(s,v)*patterns_in_box(p,w)*patterns_in_box(q,t)
    return 8*total


def cube_formula(L):
    if len(L)==1:
        return 2
    if len(L)==2:
        return 2*sum(2**t for t in L)-4
    layered=8
    for i in range(3):
        j,k=L[:i]+L[i+1:]
        layered+=2*cube_formula((j,k))**L[i]-4*2**(j*k)
    return layered+nonlayered(L)


def small_tori():
    results={}
    for d in range(1,4):
        for L in it.combinations_with_replacement(range(1,5),d):
            if math.prod(L)>10 and L not in [(2,2,3),(2,2,4),(2,3,3)]:
                continue
            w=tuple(2*t for t in L)
            found=exact_covers(w)
            assert found==cube_formula(L)
            results['x'.join(map(str,w))]=found
    assert results['4x4x4']==744
    return results


def sequence_checks():
    count=0
    for n in range(1,10):
        for w in it.product((0,1),repeat=n):
            for r in range(1,n+1):
                for a in range(2):
                    actual=all(w[(j+r)%n]==w[j]^a for j in range(n))
                    if actual:
                        count+=1
            for d in range(1,n+1):
                assert all(w[(j+d)%n]==w[j] for j in range(n))==all(
                    w[(j+math.gcd(n,d))%n]==w[j] for j in range(n))
    for n in range(1,10):
        for r in range(1,n+1):
            for a in range(2):
                g=math.gcd(n,r)
                found=sum(all(w[(j+r)%n]==w[j]^a for j in range(n)) for w in it.product((0,1),repeat=n))
                assert found==(0 if a and (n//g)%2 else 2**g)
    return dict(cyclic_compatibilities=count,seven={str(i):64+224*(2**i-2) for i in range(1,11)})


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions for these checks.")
    print(json.dumps(dict(four=four(),
                          tori=small_tori(),nonlayered={str(i):nonlayered([i]*3) for i in range(1,6)},
                          sequences=sequence_checks()),indent=2))
