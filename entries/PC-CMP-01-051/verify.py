"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from collections import Counter
from itertools import product, combinations
from math import isqrt, factorial, comb
from fractions import Fraction as F

def volume(k):
    return k*(k*k-3*k+8)//6

def values(a,m):
    return [sum(t)%m for i in (1,3) for t in combinations(a,i)]


def small_cases():
    # No nonzero requirement on the sum of a second-order character.
    small=[k for k in range(5,25) if volume(k)%2 or k%2==0 or isqrt(3*k-8)**2==3*k-8]
    assert sorted(set(range(5,25))-set(small))==[7,15,23]
    cubic={}
    for k in (9,14,16,18):
        hit=[]
        for a in range(1,k+1):
            for b in range(k+1-a):
                c=k-a-b
                def mul(X,Y):
                    x,y=X
                    s,t=Y
                    return x*s-y*t,x*t+y*s-y*t
                X=(a-c,b-c)
                Y=(a-b,c-b)
                if all(i-3*j+6*h+2*r==0 for i,j,h,r in zip(mul(X,mul(X,X)),mul(X,Y),X,(k,0))):
                    hit.append([a,b,c,mul(X,Y)[0]])
        cubic[k]=hit
    assert cubic=={9:[],14:[[5,3,6,7],[5,6,3,7]],16:[[4,6,6,4]],18:[]}
    M=F(471,100)
    x=F(452,100)
    u=F(149,100)
    z=F(413,100)
    t=F(263,100)
    d=F(29,2)
    assert M*M>3*M+8 and x*x<F(41,2)
    assert (3*M+2*M/x)**2<d*d+24*u*u
    assert d-2*M/x>3*z and d-2*u*u-2*M/x>3*t
    assert (z*z-6)**2+24*t*t>288>270>(3*M+2*M/z)**2
    ratios={}
    for k in (14,16,17,18,20,21,22,24):
        N=volume(k)
        X=k*N-k*k
        Y=(2*k*k-k)*N-k**4
        ratios[k]=str(F(Y,X))
        assert 2*Y>=41*X
        if k!=24:
            assert isqrt(3*k-8)**2!=3*k-8
    k=19
    N=volume(k)
    X=k*N-k*k
    Y=(2*k*k-k)*N-k**4
    assert (X,Y)==(18411,564243) and Y>30*X+3*49**2
    aux={}
    for k,p in ((6,13),(10,13),(12,29)):
        assert volume(k)%p==0 and k<p-1
        aux[k]=[(3*k*k-3*k+6-3*k*2**j+2*3**j)%p for j in range(1,k+1)]
        assert 0 not in aux[k]
    assert set(small)==set(aux)|set(ratios)|set(cubic)|{5,8,11,13,19}
    return dict(small=small,cubic=cubic,ratios=ratios,aux=aux)


def modchecks():
    checks=[]
    for k in range(25,936):
        v=volume(k)
        q=v//(v & -v)
        assert q>=39
        assert 39*((2*k*k-5*k)*v-5*k**4+8*k**3)>v*(3*k-8)*(7*k-40)
        checks.append((q,k))
    assert F(9,5)-F(702,558)>F(21,39)
    def coeff(k,p):
        return [(3*k*k-3*k+6-3*k*2**j+2*3**j)%p for j in range(1,k+1)]
    C=coeff(13,23)
    assert [j+1 for j,w in enumerate(C) if not w]==[9,11]
    assert 0 not in coeff(13,13)[:11]
    lifts={}
    for k in (11,24):
        hit=[]
        for b in range(1,k):
            if (k-2*b)**2 not in (0,3*k-8):continue
            for j,l in product(range(k-b),range(b+1)):
                a=[0]*(k-b-j)+[2]*j+[1]*(b-l)+[3]*l
                counts=Counter(t%4 for t in values(a,4))
                if counts[0]==counts[2] and counts[1]==counts[3]:
                    hit.append([b,j,l,(k-b-2*j)**2+(b-2*l)**2])
        lifts[k]=hit
    assert lifts[11]==[] and max(a[-1] for a in lifts[24])==16
    examples=[q for q in combinations(range(1,15),4) if len(set(values([0,*q],15)))==15]
    assert len(examples)==2
    return dict(odd_min=min(checks),**small_cases(),coeff13=coeff(13,13),coeff23=C,
                mod4=lifts,bases15=examples)


def split(a,b):
    q=[1]+[0]*8+[a,0,b,0,0]
    roots=[]
    for t in range(23):
        while len(q)>1:
            w=[1]
            for v in q[1:]: w.append((v+t*w[-1])%23)
            if w.pop(): break
            roots.append(t)
            q=w
    return roots


def test299():
    roots={(a,b):split(a,b) for a,b in product(range(23),repeat=2)}
    roots={str(k):a for k,a in roots.items() if len(a)==13}
    R=sorted({(x*x)%23 for x in range(1,23)})
    assert roots=={'(0, 0)':[0]*13,'(0, 1)':[0,0]+sorted(23-x for x in R),'(0, 22)':[0,0]+R}
    reps=[{x%23:x for x in range(r,299,13)} for r in range(13)]
    initial=[0,reps[1][0],reps[2][1]]
    counts=Counter()
    def visit(A,U,V):
        i=len(A)
        counts[i]+=1
        for u in U:
            a=reps[i][u]
            extra={a}|{(x+y+a)%299 for x,y in combinations(A,2)}
            if len(extra)==1+i*(i-1)//2 and V.isdisjoint(extra):
                visit(A+[a],U-{u},V|extra)
    visit(initial,set(R[1:]),set(values(initial,299)))
    assert list(counts.items())==list(enumerate([1,10,86,601,2008,2027,83],3))
    # An independent search uses residue pairs, reverse order of the free
    # arguments and reconstructs the full set of sums at every node.
    cross=Counter()
    def reverse(free,U,A):
        cross[len(A)]+=1
        for y in U:
            B=A+[(free[0],y)]
            vals={(sum(i for i,j in T)%13,sum(j for i,j in T)%23)
                  for d in (1,3) for T in combinations(B,d)}
            if len(vals)==len(B)+comb(len(B),3):
                reverse(free[1:],U-{y},B)
    reverse(list(range(12,2,-1)),set(R[1:]),[(0,0),(1,0),(2,1)])
    assert list(cross.items())==list(enumerate([1,10,86,556,2113,2365,54],3))
    return dict(roots=roots,initial=initial,forward=counts,reverse=cross)

def shapes(n,h=99):
    if n==0: yield ()
    for k in range(min(n,h),0,-1):
        for p in shapes(n-k,k):
            yield (2**k,)+p
def candidates(shape):
    C=list(product(*(range(m) for m in shape)))
    index={x:i for i,x in enumerate(C)}
    addition=[[index[tuple((a+b)%m for a,b,m in zip(x,y,shape))] for x in C] for y in C]
    g=index[(1,)+(0,)*(len(shape)-1)]
    pool=[p for p in range(1,64) if p!=g]
    tally=Counter()
    examples=[]
    orders=Counter()
    def grow(start,seen,pairs,ls):
        tally[len(ls)]+=1
        if len(ls)==7:
            assert seen.bit_count()==64
            sums=[tuple(sum(v)%m for v,m in zip(zip(*(C[j] for j in t)),shape))
                  for d in (1,2,3) for t in combinations(ls,d)]
            assert len(set(sums)|{(0,)*len(shape)})==64
            if shape[0]==4: orders[sum(addition[j][j]!=0 for j in ls)]+=1
            if len(examples)<1:examples.append([C[t] for t in ls])
            return
        for idx in range(start,len(pool)+len(ls)-6):
            v=pool[idx]
            if seen>>v&1: continue
            row=addition[v]
            add=0
            for a in pairs:
                b=1<<row[a]
                if b&seen:break
                add|=b
            else:
                grow(idx+1,seen|add,pairs+[v]+[row[t] for t in ls],ls+[v])
    grow(0,1|(1<<g),[0,g],[g])
    return dict(shape=shape,depths=[tally[i] for i in range(1,8)],example=examples,order4=dict(orders))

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


if __name__=="__main__":
    assert __debug__
    S=[candidates(s) for s in shapes(6) if s[0]>2]
    assert [x['depths'][-1] for x in S]==[0]*9+[2688]
    assert S[-1]['order4']=={6:2688}
    kernels=2688*32//6*factorial(7)//(32*16*20160)
    assert kernels==7
    print(json.dumps(dict(proof=modchecks(),size299=test299(),size64=S,mixed_kernels=kernels,golay=golay()),indent=2))
