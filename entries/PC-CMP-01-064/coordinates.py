"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from collections import Counter
from itertools import combinations
from math import factorial

def volume(k):
    return k*(k*k-3*k+8)//6

def automorphisms():
    """Count the permutation group by a block and an exterior point."""
    from itertools import permutations
    g=sum(1<<i for i in (11,10,6,5,4,2,0))
    rows=[g<<i for i in range(12)]
    words={0}
    for r in rows:
        words.update({r^x for x in words})
    positions=set(range(23))
    def bits(x):
        return tuple(i for i in range(23) if x>>i&1)
    supports=list(map(bits,rows))
    blocks=[bits(x) for x in sorted(words) if x.bit_count()==7]
    assert len(blocks)==253
    through={}
    for b in blocks:
        for a in combinations(b,4):
            assert a not in through
            through[a]=set(b)
    assert len(through)==8855
    B=blocks[0]
    p=min(positions-set(B))
    def signatures(block,q):
        exterior=positions-set(block)-{q}
        sig={i:[] for i in exterior}
        for t in combinations(block,3):
            a=through[tuple(sorted(t+(q,)))]
            for i in a&exterior:
                sig[i].append(t)
        assert len(sig)==15 and all(len(v)==7 for v in sig.values())
        return sig
    source=signatures(B,p)
    def targets(block,q):
        data=signatures(block,q)
        lookup={frozenset(ts):i for i,ts in data.items()}
        assert len(lookup)==15
        return lookup
    def lift(order,q,lookup):
        perm=dict(zip(B,order))
        perm[p]=q
        for i,ts in source.items():
            key=frozenset(tuple(sorted(perm[j] for j in triple)) for triple in ts)
            if key not in lookup:
                return False
            perm[i]=lookup[key]
        assert len(set(perm.values()))==23
        return all(sum(1<<perm[j] for j in t) in words for t in supports)
    lookup=targets(B,p)
    stabilizer=sum(lift(order,p,lookup) for order in permutations(B))
    assert stabilizer==2520
    orbit=0
    for block in blocks:
        for q in positions-set(block):
            lookup=targets(block,q)
            assert lift(block,q,lookup) or lift((block[1],block[0])+block[2:],q,lookup)
            orbit+=1
    assert orbit==4048 and stabilizer*orbit==10200960
    return dict(stabilizer=stabilizer,orbit=orbit,order=stabilizer*orbit)

def golay():
    g=sum(1<<i for i in [11,10,6,5,4,2,0])
    C=[0]
    for i in range(12):
        C+= [w^(g<<i) for w in C]
    assert len(set(C))==4096 and min(x.bit_count() for x in C[1:])==7
    assert len(C)*volume(24)==2**23
    D={}
    for j in range(23):
        H=[x for x in C if x.bit_count()==7 and x>>j&1]
        span={0}
        for x in H: span|={x^u for u in span}
        assert span=={x for x in C if (x^(x&(1<<j))).bit_count()%2==0}
        assert len(span)==2048 and len(H)==77
        D[j]=span
    pairs=Counter(len(D[j]&D[i]) for i,j in combinations(range(23),2))
    assert pairs=={1024:253}
    record=automorphisms()
    L=factorial(23)//record['order']
    N=2048*L
    return dict(automorphisms=record,linear=L,affine=N,intersections=pairs,
                tori=[N*(1+23*(4**(a-1)-1)) for a in (1,2,3)])


if __name__=='__main__':
    print(json.dumps(golay(),indent=2))
