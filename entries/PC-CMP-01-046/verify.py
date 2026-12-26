"""Finite examples and arithmetic checks. Run with assertions enabled."""
from itertools import product, combinations, permutations
from collections import Counter
from math import comb
import json


def graphs():
    rows=[]
    for n in range(3,8):
        E=[(0,)*n]+[tuple(int(i==j) for j in range(n)) for i in range(n)]
        def add(a,b):
            return tuple(x+y for x,y in zip(a,b))
        def sub(a,b):
            return tuple(x-y for x,y in zip(a,b))
        V={E[0]}|{add(u,v) for u,v in combinations(E,2)}
        D={sub(u,v) for u,v in product(V,V)}
        pairs=[(i,j,sub(x,y)) for i,x in enumerate(E) for j,y in enumerate(E) if i!=j]
        adj=[set() for _ in pairs]
        for a,b in combinations(range(len(pairs)),2):
            i,j,x=pairs[a]
            l,m,y=pairs[b]
            if sub(x,y) not in D:
                assert i==m or j==l
                adj[a].add(b)
                adj[b].add(a)
        triangles=0
        for a in range(len(adj)):
            for b in adj[a]:
                if b<=a:
                    continue
                for c in adj[a]&adj[b]:
                    if c<=b:
                        continue
                    assert not adj[a]&adj[b]&adj[c]
                    tri=[pairs[t] for t in (a,b,c)]
                    assert all(i*j for i,j,x in tri)
                    assert {i for i,j,x in tri}=={j for i,j,x in tri}
                    triangles+=1
        assert triangles==2*comb(n,3)
        rows.append(dict(n=n,compatible=sum(map(len,adj))//2,triangles=triangles))
    return rows


def groups():
    ans=[]
    for mod in ((7,),(16,),(8,2),(4,4),(4,2,2),(2,2,2,2)):
        G=list(product(*(range(a) for a in mod)))
        n=3 if mod==(7,) else 5
        def add(x,y):
            return tuple((a+b)%m for a,b,m in zip(x,y,mod))
        sets=[]
        for S in combinations(G[1:],n):
            images=[G[0],*S]+[add(x,y) for x,y in combinations(S,2)]
            if len(set(images))==len(G):
                sets.append(S)
        # An ordered tuple has the same kernel iff the group addition table
        # in the fixed order of all error words is identical.
        keys=set()
        addition={x:{y:add(x,y) for y in G} for x in G}
        for S in sets:
            for p in permutations(S):
                perm=[G[0],*p]+[addition[x][y] for x,y in combinations(p,2)]
                inv={x:i for i,x in enumerate(perm)}
                keys.add(bytes(inv[addition[x][y]] for x in perm for y in perm))
        ans.append(dict(mod=mod,tested=comb(len(G)-1,n),splittings=len(sets),kernels=len(keys)))
    assert [r['splittings'] for r in ans]==[2,0,0,0,8,168]
    assert [r['kernels'] for r in ans]==[2,0,0,0,5,1]
    return ans


def table():
    A=[[None]*4 for i in range(4)]
    for k in range(3):
        for S in combinations(range(1,6),k):
            u,v,w,x,y=[int(a in S) for a in range(1,6)]
            r=(u+v+w+3*x+2*y)%4
            c=2*((v+x)%2)+(w+x)%2
            assert A[r][c] is None
            A[r][c]=''.join(map(str,S)) or 'empty'
    assert A==[['empty','24','34','14'],['1','3','2','45'],['5','13','12','23'],['15','35','25','4']]
    return A


def five():
    # Quotient represented by the 5 parities and sum outside j mod 2L.
    # Every parity pattern occurs with L possible sum classes.
    ans=[]
    for L in (1,2,3,4,5,6):
        period=2*L
        distinct=set()
        tested=0
        for j in range(5):
            J=1<<j
            mask=31^J
            def off(v):
                return (v&mask).bit_count()
            points=[(a,s) for a in range(32) for s in range(off(a)%2,period,2)]
            index={p:i for i,p in enumerate(points)}
            V=[a for a in range(32) if a.bit_count()<=2]
            def image(u):
                return u,off(u)
            def act(g,h):
                return index[g[0]^h[0],(g[1]+h[1])%period]
            F=[image(a) for a in range(32) if a.bit_count()<=1]
            VX=[[act(x,image(v)) for v in V] for x in points]
            DX=[[act(x,(a^b,s-t)) for (a,s),(b,t) in permutations(F,2)] for x in points]
            for a in range(32):
                if a&J or a>(a^mask):
                    continue
                h=off(a)
                for seq in range(1<<L):
                    f=[]
                    for b,s in points:
                        phi=(seq>>(((s-h)//2)%L))&1
                        ell=int(bool(b&J))
                        f.append(int(((b&mask)==a and ell==phi) or
                                     ((b&mask)==(a^mask) and ell!=phi)))
                    assert sum(f)==2*L
                    for i in range(len(points)):
                        assert sum(f[u] for u in VX[i])==1
                        assert sum(f[u] for u in DX[i])==2*(1-f[i])
                    tested+=1
                    if seq in (0,(1<<L)-1):
                        distinct.add(('constant',tuple(sorted(set(b for u,(b,s) in zip(f,points) if u)))))
                    else:
                        distinct.add((j,bytes(f)))
        assert len(distinct)==16+40*((1<<L)-2)
        ans.append(dict(L=L,parameters=tested,points=32*L,distinct=len(distinct)))
    return ans


def finite_torus():
    # Independent reconstruction on (Z/4)^5 of all 96 members of the classified family
    # and comparison with the union of the six subgroups and their cosets.
    X=list(product(range(4),repeat=5))
    V=[v for v in product((0,1),repeat=5) if sum(v)<=2]
    def idx(x):
        return sum((v%4)<<(2*i) for i,v in enumerate(x))
    cubes={x:sum(1<<idx([a+b for a,b in zip(x,v)]) for v in V) for x in X}
    witnesses=set()
    for j in range(5):
        cells={}
        for pt in X:
            a,b,c,d=pt[:j]+pt[j+1:]
            r=((a+b+c+3*d+2*pt[j])%4,(b+d)%2,(c+d)%2)
            cells[r]=cells.get(r,0)|(1<<idx(pt))
        assert len(cells)==16
        witnesses.update(cells.values())
    reps={}
    for pt in X:
        u=tuple((a-pt[4])%2 for a in pt[:4])
        reps[u]=reps.get(u,0)|(1<<idx(pt))
    witnesses.update(reps.values())
    assert len(witnesses)==96
    family=set()
    for j in range(5):
        for a in product((0,1),repeat=4):
            if a[0]:continue
            for u,v in product((0,1),repeat=2):
                centers=cover=0
                for x in X:
                    p=x[:j]+x[j+1:]
                    b=tuple(t%2 for t in p)
                    if b!=a and b!=tuple(1-t for t in a):continue
                    if (x[j]%2)==((u,v)[((sum(p)-sum(a))//2)%2]^(b!=a)):
                        assert not cover&cubes[x]
                        cover|=cubes[x]
                        centers|=1<<idx(x)
                assert cover==(1<<1024)-1
                family.add(centers)
    assert family==witnesses
    # Separate upper enumeration. Use the two-step alternatives but not
    # the parity-layer classification or the syndrome maps.
    # On Z/4 a positive two-step and a negative one coincide.
    # A center of type zero has only type-zero two-step
    # neighbors. A nonzero type j passes to 2e_i-e_j by the local rule and
    # reversal, and two such steps in the same i give 2e_j.
    blocks=[]
    counts=[]
    for j in (-1,0,1,2,3,4):
        steps=[tuple((2*(h==i)-(h==j))%4 for h in range(5)) for i in range(5) if i!=j]
        step_group={(0,)*5}
        for step in steps:
            step_group={tuple((v+w*t)%4 for v,w in zip(x,step))
                        for x in step_group for t in range(4)}
        assert len(step_group)==32
        seen=set()
        for x in X:
            if x in seen:continue
            coset={tuple((v+w)%4 for v,w in zip(x,u)) for u in step_group}
            seen.update(coset)
            occupied=0
            for point in coset:
                assert not (occupied&cubes[point])
                occupied|=cubes[point]
            assert occupied.bit_count()==512
            blocks.append((occupied,sum(1<<idx(p) for p in coset)))
        counts.append(len(seen))
    recovered={a|b for (c,a),(d,b) in combinations(blocks,2) if not c&d}
    assert len(blocks)==192 and recovered==witnesses
    return dict(recovered=len(recovered),blocks=len(blocks),pairs=comb(len(blocks),2),
                through_zero=sum(w%2 for w in recovered))


def golay():
    g=sum(1<<i for i in (11,10,6,5,4,2,0))
    G={0}
    for i in range(12):
        G|={x^(g<<i) for x in G}
    dist=Counter(x.bit_count() for x in G)
    assert dist=={0:1,7:253,8:506,11:1288,12:1288,15:506,16:253,23:1}
    P={x>>1 for x in G}
    assert len(P)==len(G)==4096
    D=[x for x in P if x.bit_count()==6]
    span={0}
    for a in D:
        span|={x^a for x in span}
    assert len(D)==77 and span=={x for x in P if x.bit_count()%2==0}
    assert len(span)==2048
    counts=Counter(sum((x>>i)&(x>>j)&1 for x in D) for i,j in combinations(range(22),2))
    assert counts=={5:231}
    # Independently enumerate the remainders of all weight <=3 errors.
    errs=set()
    for k in range(4):
        for S in combinations(range(23),k):
            v=sum(1<<i for i in S)
            while v.bit_length()>=12:
                v^=g<<(v.bit_length()-12)
            assert v not in errs
            errs.add(v)
    assert len(errs)==2048
    return dict(weights=dict(sorted(dist.items())),projected=len(P),vectors=len(D),
                span=len(span),pair_coverage=dict(counts),syndromes=len(errs))


if __name__=='__main__':
    print(json.dumps(dict(graphs=graphs(),groups=groups(),table=table(),five=five(),
                          mod4=finite_torus(),golay=golay()),indent=2))
