"""Integer checks for the radius-three tiling problem."""
import json
from fractions import Fraction as F
from itertools import combinations

def weight(k,h,m):
    s=k-m
    if h==1:
        return 4*(k-5)+2*(s>=3)+6*(s>=4)
    if h==2:
        return 4*(k-5)+19-12*(s==3)
    return min(6*(k-1),8*s)

def groups(k):
    a=k-5
    # Optimize the total penalty for a given sum of group sizes.
    g=[0]; witnesses=[[]]
    for d in range(1,k):
        cost,wit=min((g[d-m]+m*(a*(k-m)-weight(k,h,m)),witnesses[d-m]+[[h,m]])
                     for h in (1,2,3)
                     for m in range(1,min(d,k-3,k-1-h)+1))
        g.append(cost);witnesses.append(wit)
    best,p,wit=min((F(g[k-p],k-p)+a*p,p,witnesses[k-p]) for p in range(1,k))
    # Cross-check by enumerating each ordinary integer partition exactly once.
    def visit(rem,limit,cost):
        if not rem:
            yield cost
        for m in range(1,min(limit,rem)+1):
            w=max(weight(k,h,m) for h in (1,2,3) if m<=k-1-h)
            yield from visit(rem-m,m,cost+m*(a*(k-m)-w))
    for d in range(1,k):
        assert g[d]==min(visit(d,k-3,0))
    assert best*(k-3)>4*k+4
    assert all(weight(k,h,1)-2*a<=4*k+4 for h in (1,2,3))
    return dict(k=k,min_ratio=str(best),slack=str(best*(k-3)-(4*k+4)),
                p=p,groups=wit,dp=g)

def parameters():
    for s in range(3,8):
        r=4 if s==3 else 6
        for p in range(1,s+1):
            assert 2*s-r>=2
            assert (28-s)*(2*s-r)+(s-p)*(2*p-6)>=2*28-20
    for k in (28,29,30):
        x=k-28
        assert (k-5)*(2*k-20)-30*(k-1)==2*x*x+52*x+18
    return [groups(k) for k in range(17,28)]

def vector(v,n):
    return tuple(v.count(i) for i in range(1,n+1))

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def forbidden(x):
    return max(map(abs,x))<=1 and x.count(1)<=3 and x.count(-1)<=3

def local_checks(k=8):
    I=range(k)
    n=k-1
    u=[vector([i],n) for i in I]
    # pair rules and cases at a singleton
    edges=[(i,A,sub(vector(A,n),u[i])) for i in I for A in combinations(I,2) if i not in A]
    assert len(set(e[-1] for e in edges))==len(edges)
    for i,A,x in edges:
        for l,y in enumerate(u):
            if not forbidden(sub(x,y)):
                assert l==i and l
    good=0
    for (i,A,x),(j,B,y) in combinations(edges,2):
        if not forbidden(sub(x,y)):
            good+=1
            assert i!=j and ((j in A and j!=0) or (i in B and i!=0))
    # Maximum compatible extra edges at y=d+H-2j, with j excluded.
    maxima={}
    for H in ((1,),(1,2)):
        for j in (0,*H):
            y=sub(vector(H,n),vector([j,j],n))
            candidates=[sub(tuple(r+t for r,t in zip(y,u[b])),u[a])
                        for b in I for a in I if b!=a and j not in (a,b)]
            candidates=[z for z in candidates if not forbidden(z)]
            def size(possible):
                best=0
                for i,x in enumerate(possible):
                    best=max(best,1+size([z for z in possible[i+1:] if not forbidden(sub(z,x))]))
                return best
            bound=size(candidates)
            maxima[str((H,j))]=bound
            assert bound<=((1 if j==0 else 0) if len(H)==1 else (2 if j==0 else 1))
    # The sums T for the exceptional choices of a cannot use a or any u in U.
    tested=0
    for h in (1,2,3):
        H=tuple(range(1,h+1))
        for m in range(1,k-h):
            U=tuple(range(h+1,h+1+m))
            for a in (H if h<3 else U):
                for T in combinations(I,3):
                    z=sub(vector(T,n),vector([*H,a],n))
                    tested+=1
                    if forbidden(z):continue
                    if any(forbidden(sub(z,sub(vector([i,i],n),vector(H,n)))) for i in U):continue
                    assert a not in T and not set(T).intersection(U)
                    if h<3:assert k-m>=4
    return dict(k=k,labels=len(edges),compatible_pairs=good,extra_maxima=maxima,checked_triples=tested)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions for these checks.")
    print(json.dumps(dict(local=local_checks(),middle=parameters()),indent=2))
