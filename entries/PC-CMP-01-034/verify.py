"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb, isqrt, prod
import json

SCALE = 10**22

def series(x):
    """Outward log bounds on 1 <= x <= 2 using 26 positive terms."""
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    assert 0 <= t <= F(1,3)
    s = 2*sum(t**k/k for k in range(1,52,2))
    return s, s+2*t**53/53/(1-t*t)

@lru_cache(None)
def ln(x):
    x = F(x)
    assert x >= 1
    k = 0
    while x > 2:
        k += 1
        x /= 2
    a,b = series(x)
    c,d = series(F(2))
    return a+k*c,b+k*d

def boundsqrt(x):
    n = isqrt(x*SCALE*SCALE)
    return F(n,SCALE),F(n+1,SCALE)

def interval(pair, places=12):
    q = 10**places
    lo,hi = pair
    assert 0 <= lo <= hi
    l,h = (lo*q)//1,-((-hi*q)//1)
    assert h-l <= 2
    return [f'{v//q}.{v%q:0{places}d}' for v in (l,h)]

def constants():
    assert ln(5)[0]>F(8,5) and ln(F(10,3))[0]>F(119,100) and ln(10)[0]>F(23,10)
    c = {r:(ln(1+r)[0]/boundsqrt(r)[1],ln(1+r)[1]/boundsqrt(r)[0]) for r in range(1,10)}
    order = [4,5,3,6,7,2,9,1]
    for i,j in zip(order,order[1:]):
        assert c[i][0] > c[j][1]
    # Exact identity for r=8: 9=3^2, 8=4*2.
    assert 1+8 == (1+2)**2 and 8 == 4*2 and c[2][0]**2 > F(603,1000)
    assert c[8][0] < c[2][1] and c[2][0] < c[8][1]
    cross = max(ln(r)[1]*ln(1+r)[1]/r for r in range(2,9))
    blocked = max(ln(1+r)[1]**2/(r+1) for r in range(3,9))
    assert cross < F(582,1000) and blocked < F(541,1000)
    return dict(log_ratios={str(r):interval(x) for r,x in c.items()},
                unequal_upper='0.582',blocked_upper='0.541')

def compare_group(moduli):
    G = list(product(*(range(d) for d in moduli)))
    n = len(G)
    assert n==prod(moduli)
    def table(sign):
        return [[tuple((i+sign*j)%d for i,j,d in zip(x,y,moduli)) for y in G] for x in G]
    add,sub = table(1), table(-1)
    size = (1+isqrt(4*n-3))//2
    dense = []
    for k in range(size+1):
        s = 0
        for row in combinations(range(n),k):
            s += len({add[i][j] for i,j in combinations_with_replacement(row,2)}) == k*(k+1)//2
        dense.append(s)
    recur = [0]*(size+1)
    def visit(row,seen,start):
        recur[len(row)] += 1
        for j in range(start,n):
            more = {d for i in row for d in (sub[i][j],sub[j][i])}
            if len(more)==2*len(row) and more.isdisjoint(seen):
                visit(row+[j],seen|more,j+1)
    visit([],set(),0)
    assert dense==recur
    if all(d==2 for d in moduli):
        assert sum(dense)==n+1
    return dict(moduli=moduli,by_size=dense,total=sum(dense),
                candidates=sum(comb(n,i) for i in range(size+1)))

def sidon(S,n):
    return len({(i+j)%n for i,j in combinations_with_replacement(S,2)})==len(S)*(len(S)+1)//2

def ruler(q):
    n = q*q+q+1
    def search(L,T):
        if len(L)==q+1:
            assert len(T)==n-1 and sidon(L,n)
            return L
        for i in range(L[-1]+1,n):
            u = {x%n for j in L for x in (i-j,j-i)}
            if len(u)==2*len(L) and u.isdisjoint(T):
                r = search(L+[i],T|u)
                if r is not None:
                    return r
    return search([0,1],{1,n-1})

def lifts():
    tests = []
    for q in (2,3,4,5,7,8):
        S = ruler(q)
        n = q*q+q+1
        assert S and len(S)==q+1
        row = dict(q=q,M=n,base=S,transversals={})
        for r in (2,3,4,5,7):
            if (1+r)**len(S)>20000:
                continue
            counts = [0]*(len(S)+1)
            for a in product(range(-1,r),repeat=len(S)):
                P = [x+j*n for x,j in zip(S,a) if j>=0]
                assert sidon(P,r*n)
                counts[len(P)] += 1
            assert counts==[comb(len(S),k)*r**k for k in range(len(S)+1)]
            row['transversals'][str(r)] = sum(counts)
        tests.append(row)
    return tests

def orbit_checks():
    def test(X,n):
        union = {(s*x+t*y)%n for x,y in combinations(X,2) for s,t in product((-1,1),repeat=2)}
        pack = len(union)==4*comb(len(X),2)
        transversal = all(sidon([s*x%n for x,s in zip(X,signs)],n)
                          for signs in product((-1,1),repeat=len(X)))
        assert pack==transversal
        return pack
    assert test((1,3),11) and not sidon([1,10,3,8],11)
    counts = []
    for n in range(3,22,2):
        H = range(1,(n+1)//2)
        by_size = [sum(test(X,n) for X in combinations(H,k)) for k in range(len(H)+1)]
        counts.append(dict(n=n,valid=by_size,checked=2**len(H)))
    return counts

def offsets():
    """Test the reflection count in the formal offset space where four signed centres are separate."""
    n=15
    A0=(0,1,3,5,6,10)
    @lru_cache(None)
    def minus(A,B):
        return frozenset((x-y)%n for x in A for y in B)
    rows=[]
    for r in (2,3,4,6):
        pieces=[]
        for signs in combinations(range(2*len(A0)),r):
            A,B = (tuple(A0[j%len(A0)] for j in signs if j//len(A0)==k) for k in (0,1))
            if r==6 and not (len(A)==len(B)==3):
                continue
            pieces.append((A,B))
        eq=[0,0]
        for (A,B),(C,E) in combinations_with_replacement(pieces,2):
            d=len(minus(A,C)|minus(E,B))+len(minus(A,E)|minus(C,B))
            assert d>=r
            if d!=r:
                continue
            if all((A,B,C,E)):
                assert r%2==0 and n%(r//2)==0
                assert all(len(X)==r//2 and minus(X,X)==minus(A,A) for X in (A,B,C,E))
                if r==2:
                    assert (sum(A+B)-sum(C+E))%n==0
                eq[1]+=1
            else:
                assert n%r==0 and len(A+B)==len(C+E)==r
                assert bool(A)!=bool(B) and bool(C)!=bool(E)
                assert minus(A+B,A+B)==minus(C+E,C+E) and len(minus(A+B,A+B))==r
                eq[0]+=1
        rows.append(dict(length=r,pairs=comb(len(pieces)+1,2),one_sign=eq[0],mixed=eq[1]))
    assert rows[0]['mixed'] and rows[1]['one_sign'] and rows[3]['mixed']
    return rows

if __name__=='__main__':
    assert __debug__
    groups=[compare_group((n,)) for n in range(1,26)]
    groups += [compare_group(t) for t in ((2,2,2,2),(3,3),(3,3,3),(4,4),(4,6),(5,5),(2,2,6))]
    print(json.dumps(dict(constants=constants(),groups=groups,lifts=lifts(),orbits=orbit_checks(),offsets=offsets()),indent=2))
