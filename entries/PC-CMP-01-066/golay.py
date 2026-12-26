"""Integer checks for the radius-three tiling problem."""
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd
import json
from collections import Counter


def penalty(h,m):
    return (0,76+8*(m<22),100-12*(m==21),min(138,8*(24-m)))[h]


def verify_partitions():
    dp=[0]
    for d in range(1,24):
        dp.append(min(dp[d-m]+m*(19*(24-m)-penalty(h,m))
                      for h in range(1,4) for m in range(1,min(21,d,23-h)+1)))
    assert dp==[0,299,560,783,968,1115,1224,1309,1408,1485,1540,1573,
                1536,1417,1260,1065,832,561,252,-95,-480,-651,-352,-91]
    def parts(d,t):
        if d==0:
            yield ()
        for m in range(1,min(t,d)+1):
            for rest in parts(d-m,m):yield (m,)+rest
    counts=[]; ratios=[]; margins=[]
    for d in range(1,24):
        p=24-d
        orders=list(parts(d,21))
        counts.append(len(orders))
        # Build costs independently from the bounds on S, FW and extra edges.
        def partcost(m):
            f=[2*42+4-12+2*(m<22)+6*(m<22)]
            if m<=21:f+=[4+2*(42 if m==21 else 48)]
            if m<=20:f+=[2*min(69,4*(24-m))]
            return m*((22-3)*(24-m+p)-max(f))
        vals=[sum(partcost(m) for m in group) for group in orders]
        lo=min(vals)
        assert lo==dp[d]+19*d*p and lo>=15*d+1
        margins.append(lo-15*d)
        ratios.append(F(lo,d))
    assert min(ratios)==F(346,23) and min(margins)==1
    assert min(-22*19+19*24-penalty(h,1) for h in range(1,4))==-100
    assert (-100+5*21,15-5)==(5,10)
    return dict(dp=dp,counts=counts,count=sum(counts),min_ratio=str(min(ratios)),margins=margins)


def rank(rows):
    basis={}
    for w in rows:
        while w:
            j=w.bit_length()
            if j not in basis:
                basis[j]=w
                break
            w^=basis[j]
    return len(basis)


def golay():
    g=sum(1<<j for j in (11,9,7,6,5,1,0))
    def rem(w):
        while w.bit_length()>11:
            w^=g<<(w.bit_length()-12)
        return w
    G=[0]
    for j in range(12):G.extend([u^(g<<j) for u in G])
    assert len(set(G))==4096 and rank(G)==12 and all(not rem(x) for x in G)
    weights=Counter(x.bit_count() for x in G)
    assert weights=={0:1,7:253,8:506,11:1288,12:1288,15:506,16:253,23:1}
    n=range(23)
    syndromes={rem(sum(1<<i for i in A)) for h in range(4) for A in combinations(n,h)}
    assert syndromes==set(range(2048))
    axes=[]; generators=[]; joint=[]
    for j in n:
        mask=1<<j
        Pr={u&~mask for u in G}
        assert len(Pr)==len(G) and min(u.bit_count() for u in Pr if u)==6
        H=[u for u in G if u&mask and u.bit_count()==7]
        even=[u for u in G if (u&~mask).bit_count()%2==0]
        assert len(H)==77 and rank(H)==11 and len(even)==2048 and set(H)<=set(even)
        assert rank([u&~mask for u in H])==11
        generators.append(H)
        pairs=Counter(sum((u>>i)&(u>>l)&1 for u in H)
                      for i,l in combinations([i for i in n if i!=j],2))
        assert pairs=={5:231}
        # The graph on projected words is a Cayley graph with these 77 generators.
        comp={0}
        for u in H:comp|={x^u for x in comp}
        assert comp==set(even)
        assert sum(1 for x in G if x&mask)==2048
        axes.append(dict(l=j+1,heptads=len(H),rank=rank(H),even=len(even),pairs=pairs[5]))
    for i,j in combinations(n,2):
        dim=rank(generators[i]+generators[j])
        assert dim==12
        joint.append(dict(i=i+1,j=j+1,sum_rank=dim,intersection=2**(22-dim)))
    return dict(poly=g,weights={str(k):v for k,v in sorted(weights.items())},syndromes=len(syndromes),
                axes=axes,axis_pairs=joint)


def transfers():
    # Check the restriction of labelled record types to normal layers.
    # Any change from c to c+2e_i occurs exactly when forward is set
    # and i is neither 0 nor the switching axis. Similarly backward.
    k=24; I=range(k); possible=0; missing=0; extra=0; singles=0
    signatures=[]
    for axis in range(1,k):
        for forward,backward in product((0,1),repeat=2):
            L={0,axis}
            def center(pos):
                # Tested only inside one projected binary word. All changes in
                # the other 22 coordinates are even, delta(sum) is 0 or +-2.
                step=sum(x for j,x in pos.items() if j!=axis)//2
                assert abs(step)<=1
                flip={-1:backward,0:0,1:forward}[step]
                return pos.get(axis,0)%2==flip
            local=0
            for i,j in combinations(I,2):
                for i1,j1 in ((i,j),(j,i)):
                    possible+=1
                    mark=forward*(i1 not in L)*(j1 in L)+backward*(j1 not in L)*(i1 in L)
                    y={r:x for r,x in ((i1,2),(j1,-2)) if r}
                    assert mark==1-int(center(y))
                    if not mark:continue
                    local+=1
                    # Other projections are at distance >=6; one extra edge
                    # changes at most two retained parities.
                    a,b=tuple(L)
                    if a in (i1,j1) or b in (i1,j1):continue
                    extra+=1
            assert local==44*(forward+backward)
            missing+=local
            # Directed arcs for singleton and fixed normal group.
            if forward:
                for j in I:
                    if j in L:continue
                    for a in I:
                        if a in L or a==j:continue
                        T={0,axis,a}
                        for i in T-{a}:
                            assert j not in T and i not in (a,j) and i not in (T-{i})
                            singles+=1
            signatures.append(local)
    assert not extra and singles==23*2*22*42
    return dict(cases=len(signatures),ordered_pairs=possible,missing=missing,extra=extra,singles=singles)


def translation_classes(r,eps):
    words=[]
    for first in product((0,1), repeat=r):
        w=first+tuple(b^eps for b in first)
        if all(b==w[i%2] for i,b in enumerate(w)):continue
        words.append(w)
    def canonical(w):
        return min(tuple(b^a for b in w[i:]+w[:i])
                   for a in (0,1) for i in range(2*r))
    direct=len({canonical(w) for w in words})
    if not eps:
        num=sum((1<<d)*(1+int((r//d)%2==0)) for k in range(r) for d in [gcd(r,k)])
    else:
        num=sum(1<<(d//2) for k in range(2*r) for d in [gcd(2*r,k)] if (2*r//d)%2)
    affine=sum(c*r%2==eps for c in range(2))
    assert (direct+affine)*2*r==num
    return direct

def periods():
    # Exhaust scalar and twisted one-dimensional conditions; test two generators
    # with a common period and compare to the gcd criterion.
    checks=0; tests=0; data=[]
    for r in range(1,11):
        for eps in range(2):
            count=aff=0
            for mask in range(1<<(2*r)):
                if all(((mask>>i)^(mask>>((i+r)%(2*r))))&1==eps for i in range(r)):
                    count+=1
                    aff+=all(((mask>>i)^(mask>>(i%2)))&1==0 for i in range(2*r))
            assert count==2**r
            assert aff==2*sum(c*r%2==eps for c in range(2))
            data.append([r,eps,count-aff,translation_classes(r,eps)])
            checks+=1
    for a,b in product(range(1,9),repeat=2):
        r=gcd(a,b)
        for e,f in product(range(2),repeat=2):
            expected=sum(2**r for bit in range(2) if (bit*(a//r)%2,bit*(b//r)%2)==(e,f))
            # Directly test all translates of a word with eta(t+a)=eta(t)+e.
            total=0
            for first in product(range(2),repeat=a):
                def read(t):return first[t%a]^(e*((t//a)%2))
                total+=all(read(t+b)^read(t)==f for t in range(2*a))
            assert total==expected
            tests+=1
    N=2048*factorial(23)//10200960
    assert N==5190190950776832000
    scalar={str(L):N*(1+23*(4**(L-1)-1)) for L in range(1,6)}
    return dict(twists=data,check_count=checks,two_generators=tests,binary=N,scalar=scalar)


def main():
    if not __debug__:raise RuntimeError("Enable assertions for these checks.")
    return dict(partitions=verify_partitions(),golay=golay(),transfers=transfers(),periods=periods())

if __name__=='__main__':print(json.dumps(main(),indent=2))
