"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from math import isqrt, gcd, factorial
from itertools import combinations, product
from collections import Counter
from fractions import Fraction

def det_mod(A,p):
    A=[r[:] for r in A]
    d=1
    for j in range(len(A)):
        for i in range(j,len(A)):
            if A[i][j]%p:break
        else:return 0
        if i!=j:
            d=-d
            A[i],A[j]=A[j],A[i]
        d=d*A[j][j]%p
        t=pow(A[j][j],-1,p)
        for i in range(j+1,len(A)):
            A[i]=[(v-A[i][j]*t*u)%p for v,u in zip(A[i],A[j])]
    return d%p


def det(A):
    a=[list(map(Fraction,r)) for r in A]
    v=1
    for j in range(len(a)):
        i=next(i for i in range(j,len(a)) if a[i][j])
        if i!=j:
            a[j],a[i]=a[i],a[j]
            v=-v
        v*=a[j][j]
        for i in range(j+1,len(a)):
            a[i]=[x-a[i][j]*y/a[j][j] for x,y in zip(a[i],a[j])]
    assert int(v)==v
    return int(v)


def check_ck():
    QR=sorted({j*j%23 for j in range(1,23)})
    tab=[]
    for p,q,T,rows,D in [(13,23,list(range(13)),list(range(1,13)),16),
                         (23,13,[0,0]+QR,list(range(1,12))+[14],-1168)]:
        buckets=[[] for i in range(p)]
        for size in (1,3):
            for t in combinations(range(13),size):
                buckets[sum(T[i] for i in t)%p].append(t)
        assert {len(b) for b in buckets}=={q}
        A=[[sum(i in v for v in b) for i in range(1,13)] for b in buckets]
        mat=[[x-y for x,y in zip(A[j],A[0])] for j in rows]
        assert det(mat)==D and det_mod(mat,q)==D%q!=0
        tab.append(dict(p=p,q=q,rows=rows,T=T,det=D,mod=D%q,matrix=mat))
    # Check the projected polynomials anew by repeated evaluation and division.
    hits=[]
    for a,b in product(range(23),repeat=2):
        f=[0]*14
        f[2],f[4],f[13]=b,a,1
        roots=[]
        for t in range(23):
            while len(f)>1 and sum(y*pow(t,i,23) for i,y in enumerate(f))%23==0:
                g=[0]*(len(f)-1)
                g[-1]=f[-1]
                for i in range(len(g)-2,-1,-1):g[i]=(f[i+1]+t*g[i+1])%23
                f=g
                roots.append(t)
        if len(f)==1:hits.append([a,b,roots])
    assert hits==[[0,0,[0]*13],[0,1,[0,0]+sorted(23-x for x in QR)],[0,22,[0,0]+QR]]
    assert [j for j in slots(13,13) if j<=11]==[] and [j for j in slots(23,13) if j<=13]==[9,11]
    return dict(tables=tab,polynomials=hits)


def primes():
    for p in range(5,1729):
        if any(p%r==0 for r in range(2,isqrt(p)+1)):continue
        u=min(40,p//2)
        for s in range(-u,u+1):
            if (s*s-3*s+8)%p==0 and 2*abs(s)*(p-abs(s))<41*(p-1):yield p,s


def slots(p,s):
    return [j for j in range(1,p) if (3*s*s-3*s+6-3*s*pow(2,j,p)+2*pow(3,j,p))%p==0]


def vectors(p,s,stop):
    # v_j is the j-th power sum divided by j! over F_p.
    C=[(3*s*s-3*s+6-3*s*pow(2,j,p)+2*pow(3,j,p))%p for j in range(p)]
    v=[s%p]
    nz=set()
    def visit(j):
        if j==stop:
            yield v.copy()
            return
        z=sum((3*s-3*pow(2,a,p))*v[a]*v[j-a] for a in nz if j-a in nz)
        z+=sum(v[a]*v[b]*v[j-a-b] for a in nz for b in nz if j-a-b in nz)
        z%=p
        if C[j]:
            choices=[-z*pow(C[j],-1,p)%p]
        elif z:
            return
        elif (p,j)==(73,13):
            assert gcd(j,p-1)==1
            choices=[0,1]
        else:
            choices=range(p)
        for x in choices:
            if x:nz.add(j)
            v.append(x)
            yield from visit(j+1)
            v.pop()
            if x:nz.remove(j)
    yield from visit(1)


def convolution(c,d):
    p=len(c)
    a=[0]*p
    for i,x in enumerate(c):
        if x:
            for j,y in enumerate(d):a[(i+j)%p]+=x*y
    return a


def B(c):
    p=len(c)
    y=convolution(c,convolution(c,c))
    t=convolution(c,[c[(i*pow(2,-1,p))%p] for i in range(p)])
    return [y[i]-3*t[i]+2*c[i*pow(3,-1,p)%p]+6*c[i] for i in range(p)]


def residue_checks(p,s):
    J=slots(p,s)
    budget=(41*(p-1)//2-1-abs(s)*(p-abs(s)))//(2*(p-1))
    if J:
        least=10 if p==23 else (p-2+len(J))//len(J)
        assert least>budget
    cap=(41*(p-1)//2-1+s*s)//p
    assert isqrt(cap)<=6 and 2*isqrt(cap)<p
    info=dict(p=p,s=s,slots=J,capacity=budget,cap=cap)
    if p in (139,193) and J:
        assert (p,s,cap,min(J)) in [(139,-15,21,20),(193,-18,22,72)]
        assert (cap+abs(s))//2<min(J)
        assert 19*(p-1)+2*(p-2)>41*(p-1)//2 and 20*(p-1)<=41*(p-1)//2
        if p==139:assert all((2*j-20-s)%p for j in range(21))
        info.update(method='Vandermonde',high=[])
        return info
    # Inversion on the multiplicative group.
    M=[[factorial(j)*pow(i,p-1-j,p)%p for j in range(1,p)] for i in range(1,p)]
    def invert(v):
        nz=[(j-1,t) for j,t in enumerate(v) if j and t]
        return [-sum(row[j]*t for j,t in nz)%p for row in M]
    low_count=0
    low=[]
    for v in vectors(p,s,p):
        low_count+=1
        d=invert(v)
        c=[(s-sum(d))%p]+d
        if 2*sum(x*(p-x) for x in c)<41*(p-1):
            assert all(t%p==0 for t in B(c))
            low.append(c)
    assert low==[[s%p]+[0]*(p-1)]
    high_count=0
    high=[]
    for v in vectors(p,s,p-1):
        high_count+=1
        d=invert(v)
        for b in range(-isqrt(cap),isqrt(cap)+1):
            c=[b]+[(x+b-s+p//2)%p-p//2 for x in d]
            if sum(c)==s and sum(x*x for x in c)<=cap and len(set(B(c)))==1:
                high.append(c)
    if (p,s) in ((23,-10),(59,28)):
        sign=1 if p==23 else -1
        rr={i*i%p for i in range(1,p)}
        two=[[sign]+[-sign*int((i in rr)==r) for i in range(1,p)] for r in (False,True)]
        assert sorted(high)==sorted(two)
    else:
        assert not high
    info.update(method='recursion',low_count=low_count,high_count=high_count,high=high)
    return info

def k_list(max_k):
    limit=max_k*max_k-3*max_k+8
    leaves=0
    def recur(v,r):
        nonlocal leaves
        if r==4:
            leaves+=1
            a=4*v-23
            if a<49:return
            x=isqrt(a)
            if x*x==a:
                assert x%2
                k=(x+3)//2
                if v%59 or (k>=146 and k%59==28):yield k
            return
        p=(2,3,23,59)[r]
        while v<=limit:
            yield from recur(v,r+1)
            v*=p
            if p==23 and v%529==0:return
    K=sorted(recur(1,0))
    return K,leaves


def crosscheck(limit):
    for k in range(5,limit+1):
        t=k*k-3*k+8
        if t%59==0 and (k<146 or k%59!=28):continue
        if t%529==0:continue
        for q in (2,3,23,59):
            while t%q==0:t//=q
        if t==1:yield k


def cm():
    small=3000000
    large=10**50
    K,leaves=k_list(large)
    assert K==list(crosscheck(small))==[5,7,8,11,13,14,16,24,43,59,95,146,151,3627,22507]
    assert K==k_list(small)[0]
    assert {k for k in K if k%4==1}=={5,13}
    assert 34*(34-6)**2>(3*34+2*21)**2
    assert Fraction(133,5)>23 and 23-8>0 and (23-8)**2>9*23
    return dict(K=K,direct_limit=small,power_limit=large,leaves=leaves)


if __name__=="__main__":
    assert __debug__
    table=[residue_checks(p,s) for p,s in primes()]
    assert len(table)==23
    assert set(row['p'] for row in table if row['high'])=={23,59}
    # At p=23 use the two distinct cosets of squares.
    weights=Counter()
    p=23
    for j in range(4):
        for b in product(range(p),repeat=3-j):
            a=[0]*j+[1]+list(b)
            size=sum(sum(x*pow(i,t,p) for x,t in zip(a,(0,2,11,13)))%p!=0 for i in range(1,p))
            weights[size]+=1
    assert min(weights)==10
    print(json.dumps(dict(separation=check_ck(),residues=table,weight23=weights,search=cm()),indent=2))
