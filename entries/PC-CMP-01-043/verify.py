"""Finite examples and arithmetic checks. Run with assertions enabled."""
from itertools import combinations, permutations, product
from collections import Counter
from math import factorial
import json


def coordinates(x):
    return tuple(i for i,v in enumerate(x) if v)


def add(x,y):
    return tuple((a+b)%3 for a,b in zip(x,y))


def scale(x,s):
    return tuple((s*a)%3 for a in x)


def word(rows,u):
    return tuple(sum(x*y for x,y in zip(u,col))%3 for col in zip(*rows))


def translation_check(words):
    # Use coordinate zero for the switch. In the quotient by parity
    # outside zero, a translation is a ternary shift and a parity bit.
    # A stabilizing shift sends 0 in layer zero into the target layer.
    def replace(x,value):
        return (value%3,)+x[1:]
    options=[words,{replace(x,x[0]+1) for x in words},
             {replace(x,-x[0]) for x in words},{replace(x,sum(x)) for x in words}]
    indices=[]
    for B in options:
        layers=(words,B)
        fixed=0
        for bit in range(2):
            for shift in layers[bit]:
                if all(add(x,shift) in layers[j^bit]
                       for j in range(2) for x in layers[j]):
                    fixed+=1
        assert (2*3**11)%fixed==0
        indices.append(2*3**11//fixed)
    return tuple(indices)


def design(words):
    # Any ordered image of 0,1,2,3 forces that of 9.
    # After choosing the image of 4, the remaining images are forced.
    blocks={coordinates(x) for x in words if len(coordinates(x))==5}
    fourth={}
    for block in blocks:
        for j in block:
            key=tuple(i for i in block if i!=j)
            assert key not in fourth
            fourth[key]=j
    assert len(blocks)==66 and len(fourth)==330
    order=[(0,1,2,3),(0,1,2,4),(0,1,3,4),(0,1,2,8),(0,1,3,7)]
    assert [fourth[q] for q in order]==[9,7,8,10,5]
    # Sign ratios on each weight-five block are fixed up to a common sign.
    links=[]
    for i in range(1,11):
        x=next(t for t in words if t[0]==1 and t[i] and len(coordinates(t))==5)
        links.append((i,x))
    unique={}
    for t in words:
        if len(coordinates(t))==5:
            unique[coordinates(t)] = scale(t,t[coordinates(t)[0]])
    reps=0
    lifts=0
    orbit=set()
    exchanges=0
    for init in permutations(range(11),4):
        v=list(init)+[-1]*7
        v[9]=fourth[tuple(sorted(init))]
        for p in set(range(11))-set(v):
            m=v.copy()
            m[4]=p
            for q in order[1:]:
                assert min(m[i] for i in q)>=0
                m[fourth[q]]=fourth[tuple(sorted(m[i] for i in q))]
            if len(set(m))!=11 or -1 not in m:
                continue
            m[6]=(set(range(11))-set(m)).pop()
            if any(tuple(sorted(m[i] for i in b)) not in blocks for b in blocks):
                continue
            reps+=1
            signs=[1]*11
            for i,x in links:
                y=unique[tuple(sorted(m[j] for j in coordinates(x)))]
                signs[i]=y[m[i]]*y[m[0]]*x[i]%3
            good=True
            for x in rows:
                y=[0]*11
                for i in range(11):
                    y[m[i]]=x[i]*signs[i]%3
                if tuple(y) not in words:
                    good=False
                    break
            if good:
                lifts+=2
                orbit.add(m[0])
                if m[0]==0 and all((sum(signs[j]*x[j] for j in range(11))+sum(x))%3==0 for x in rows):
                    exchanges+=1
    assert (reps,lifts,len(orbit))==(7920,15840,11)
    assert exchanges==360
    base=2**11*factorial(11)//lifts*243
    # Compare orbit-stabilizer with a direct translation calculation.
    counts=(base,base*22,base*33,base*66)
    indices=(243,486,1458,1458)
    assert all(n%d==0 for n,d in zip(counts,indices))
    orbits=tuple(n//d for n,d in zip(counts,indices))
    assert sum(orbits)==147087360
    assert translation_check(words)==indices
    return dict(exchanges=exchanges,orbit_sizes=indices,translation_classes=orbits,
                total_classes=sum(orbits),blocks=len(blocks),quadruples=len(fourth),candidates=11*10*9*8*6,
                permutations=reps,monomial=lifts,orbit=len(orbit),affine=base,
                switched=base*121,all_centers=base*122)


poly=(2,0,1,2,1,1)
rows=[(0,)*i+poly+(0,)*(5-i) for i in range(6)]


def check():
    words={word(rows,u) for u in product(range(3),repeat=6)}
    weights=Counter(len(coordinates(x)) for x in words)
    assert len(words)==729 and weights=={0:1,5:132,6:132,8:330,9:110,11:24}
    def remainder_next(v):
        u=[0]+list(v)
        return tuple((u[i]-poly[i]*u[5])%3 for i in range(5))
    cols=[(1,0,0,0,0)]
    for i in range(10):
        cols.append(remainder_next(cols[-1]))
    assert remainder_next(cols[-1])==cols[0]
    assert all(word(cols,r)==(0,)*5 for r in rows)
    # All linear completions on the six-dimensional punctured input.
    domain=list(product(range(3),repeat=6))
    table={u:word(rows,u) for u in domain}
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b))%3
    completion=[]
    for i in range(11):
        critical=[u for u,x in table.items() if len(coordinates(x))-(x[i]!=0)==4]
        allowed=[b for b in domain if all(dot(u,b)!=0 for u in critical)]
        old=tuple(r[i] for r in rows)
        assert len(critical)==60 and set(allowed)=={old,scale(old,2),(1,)*6,(2,)*6}
        completion.append(dict(i=i,critical=len(critical),linear=len(allowed),
                               affine=3*len(allowed),other=3*len(allowed)-1))
    V=[(0,)*11]
    for i in range(11):
        for t in (1,-1):
            e=[0]*11
            e[i]=t
            V.append(tuple(e))
            for j in range(i):
                for u in (1,-1):
                    v=e.copy()
                    v[j]=u
                    V.append(tuple(v))
    assert len(V)==243
    q=list(product(range(3),repeat=5))
    def val(v):
        return word(cols,v)
    assert set(map(val,V))==set(q)
    def parity(v):
        return sum(v[1:])%2
    for i in range(11):
        for parity_bit in (0,1):
            shifted={tuple((s-a*cols[i][r])%3 for r,s in enumerate(val(v)))
                     for v in V for a in [(sum(v[j] for j in range(11) if i!=j)+parity_bit)%2]}
            assert len(shifted)==243
    # Tiling, including every translate and both signs, directly on quotient of size 486.
    G=list(product(q,(0,1)))
    def image(v,d=1):
        return scale(val(v),d),parity(v)*d%2
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def shift(g,h):
        return add(g[0],h[0]),(g[1]+h[1])%2
    def act(A,b):
        return {g:sum(b[shift(g,h)] for h in A) for g in G}
    def T(d):
        return [image(v,d) for v in V if len(coordinates(v))<=1]
    def inner(b,e):
        return sum(b[g]*e[g] for g in G)
    def histogram(b):
        return dict(sorted(Counter(b.values()).items()))
    ex=[]
    for z in (0,1,2):
        f={g:int(g[0]==scale(cols[0],g[1]*z)) for g in G}
        for d in (1,2,4,5,7):
            assert set(act([image(v,d) for v in V],f).values())=={1}
        F,B,R,H,L=[act(T(d),f) for d in (1,2,3,4,6)]
        X=act(T(1),B)
        U=act(T(1),R)
        assert all(X[g]==2+R[g]+F[g]-3*f[g] and U[g]==19*B[g]+H[g]+3*F[g] for g in G)
        assert all(F[g]*R[g]==R[g] and L[g]==23*f[g] for g in G)
        assert inner(X,F)==2*(4*23-3) and inner(X,X)==2*(4*243+23**2+4*23-9)+inner(f,L)
        assert 23*sum(R.values())-inner(R,R)==6*(46-inner(f,R))+46-inner(f,L)
        ex.append(dict(switch=z,centers=sum(f.values()),r=inner(f,R)//2,
                       r2=inner(f,L)//2,X=histogram(X),R=histogram(R)))
    spectrum=[]
    for w in range(12):
        for h in range(12):
            for b in range(max(0,w+h-11),min(w,h)+1):
                if w==h==0:
                    continue
                t=23-3*w-4*h+6*b
                t2=23-3*w
                t3=23-4*h
                ok=(t2*t2==20+t2 and t*t==20+t2 and t3==t*(t2-1)+3)
                expect=(w in (6,9) and (h==0 or (h==10 and b==w-1)))
                assert ok==expect
                if ok:
                    spectrum.append([w,h,b,t,t2,t3])
    assert len({(2047-2**i)^(2047-2**j) for i,j in combinations(range(11),2)})==55
    return dict(weights=dict(sorted(weights.items())),syndromes=len(V),quotient=len(G),
                completions=completion,
                examples=ex,spectrum=spectrum,stabilizer=design(words))


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
