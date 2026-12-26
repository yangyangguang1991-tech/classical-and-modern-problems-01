"""Certified separations for fixed-size Sidon counts."""
from itertools import combinations,product
from math import isqrt,comb
from fractions import Fraction as F
from functools import lru_cache
import json

def sqrt(x):
    x=F(x)
    q=10**19
    t=isqrt((x*q*q)//1)
    return F(t,q),F(t+1,q)

def series(x):
    x=F(x)
    assert 1<=x<=2
    t=(x-1)/(x+1)
    v=2*sum(t**i/i for i in range(1,48,2))
    return v,v+2*t**49/(49*(1-t*t))

@lru_cache(None)
def log(x):
    x=F(x)
    assert x>=1
    j=0
    while x>2: x/=2; j+=1
    return tuple(a+j*b for a,b in zip(series(x),series(2)))

def H(x):
    assert 0<x<1
    return tuple(x*a+(1-x)*b for a,b in zip(log(1/x),log(1/(1-x))))

def ent(l,h):
    assert F(1,2)<l<=h<1
    return H(h)[0],H(l)[1]

def out(interval,places=14):
    l,h=interval
    q=10**places
    l,h=(q*l)//1,-((-q*h)//1)
    assert 0<=l<=h<=l+2
    return [f'{x//q}.{x%q:0{places}d}' for x in (l,h)]

def mix(a,r,u,y):
    dl,dh=sqrt(r+u)
    xl,xh=a*dl-y,a*dh-y
    K=H(y/(1-u))
    L=ent(xl/u,xh/u)
    return tuple(((1-u)*K[i]+y*log(r)[i]+u*L[i]+x*log(r+1)[i])/d for i,x,d in [(0,xl,dh),(1,xh,dl)])

def rates(a,j):
    jl,jh=sqrt(j)
    T=ent(a*jl,a*jh)
    return T[0]/jh+a*log(j)[0],T[1]/jl+a*log(j)[1]

def gaps(r,u,y,left,right,thresholds):
    assert (r+2)*left**2>1 and (r+1)*right**2<1
    assert y<1-u and y>0
    rows=[]
    for j in range(1,r+2):
        dl,dh=sqrt(r+u)
        jl,jh=sqrt(j)
        ql,qh=sqrt(j*(r+u))
        w=(r+1)*u+(r+1-j)*y
        bl,bh=w*jl-j*dh,w*jh-j*dl
        for i in range(64):
            a=left+(right-left)*i/64
            b=a+(right-left)/64
            low=j*y+min(bl*a,bl*b)-(r+1-j)*qh*b**2
            high=j*y+max(bh*a,bh*b)-(r+1-j)*ql*a**2
            assert F(1,2)<a*jl<=b*jh<1
            assert F(1,2)<(a*dl-y)/u<=(b*dh-y)/u<1
            assert (high<0 if j<=r else low>0)
        a=right if j<=r else left
        x=mix(a,r,u,y)
        l=rates(a,j)
        diff=x[0]-l[1],x[1]-l[0]
        assert diff[0]>F(thresholds[j-1])
        rows.append(dict(r=r,j=j,endpoint=str(a),difference=out(diff)))
    return rows

def construction():
    # q=7, M=57, Singer difference set. Count at two truncations by two methods.
    S=[0,1,3,13,32,36,43,52]
    M=57
    assert {(a-b)%M for a in S for b in S if a!=b}==set(range(1,M))
    ans=[]
    for r,u in ((1,F(91,100)),(2,F(98,100))):
        N=-(-(M*(r+u))//1)
        pool=max(([(a+t)%M+1 for a in S] for t in range(M)),key=lambda v:sum(x<=N-r*M for x in v))
        pool.sort()
        m=(u*len(S))//1
        blocks=[[None]+[x+t*M for t in range(r+(i<m))] for i,x in enumerate(pool)]
        assert max(x for B in blocks for x in B[1:])<=N
        count=[0]*(len(S)+1)
        for xs in product(*blocks):
            A=[x for x in xs if x is not None]
            assert len({x-y for x,y in combinations(sorted(A),2)})==comb(len(A),2)
            count[len(A)]+=1
        b=len(S)-m
        for t,row in enumerate(count):
            assert row==sum(comb(b,t-i)*comb(m,i)*r**(t-i)*(r+1)**i for i in range(min(m,t)+1))
        ans.append(dict(N=N,long=m,base=pool,counts=count))
    return ans

if __name__=='__main__':
    assert __debug__
    cases=[
        (1,'0.6454','0.649','0.9985','0.00125862','0.00000011'),
        (1,'0.649','0.6515','0.9285','0.05930826','0.0002502'),
        (1,'0.6515','0.6521','0.861','0.1139291','0.00001935'),
        (2,'0.50402','0.50420','0.999','0.000820735','0.00000000447'),
        (2,'0.50420','0.504242','0.9865','0.01106464','0.000001078'),
        (2,'0.504242','0.504243','0.9835','0.01351896','0.000000574'),
        (1,'0.649','0.6515','0.91','0.07444','0.0002348'),
        (2,'0.50420','0.50424','0.98','0.01638','0.000000821')
    ]
    rows=[]
    for r,l,h,u,y,t in cases:
        result=gaps(r,F(u),F(y),F(l),F(h),[t]*(r+1))
        rows.append(dict(left=l,right=h,u=u,y=y,minimum=t,comparisons=result))
    a=F(13,20)
    value=mix(a,1,F('0.9075'),F('0.07644868'))
    assert value[0]>F('0.64938536196') and rates(a,2)[1]<F('0.64897717095')
    assert rates(a,1)[1]<rates(a,2)[0]
    sample=dict(mix=out(value),group=out(rates(a,2)))
    print(json.dumps(dict(ranges=rows,sample=sample,constructions=construction()),indent=2))
