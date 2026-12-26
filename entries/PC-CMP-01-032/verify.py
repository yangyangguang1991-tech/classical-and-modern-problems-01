"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from math import isqrt,comb
import json
import sys

UNIT=10**32


def lo(x):
    return F(int(x*UNIT),UNIT)


def upper(x):
    return lo(x)+F(1,UNIT)


def interval(a,b,places=14):
    assert 0<=a<=b
    m=10**places
    def fmt(k):
        return f'{k//m}.{k%m:0{places}d}'
    return [fmt(int(m*a)),fmt(int(m*b)+1)]


def ln(x):
    x=F(x)
    assert x>=1
    k=0
    while x>=2:
        x/=2
        k+=1
    def terms(y):
        s=sum(2*y**(2*j+1)/(2*j+1) for j in range(44))
        return s,s+2*y**89/(89*(1-y*y))
    a,b=terms((x-1)/(x+1))
    l,h=terms(F(1,3))
    return lo(a+k*l),upper(b+k*h)


def exp(x):
    assert 0<x<=12
    t=s=F(1)
    for k in range(1,101):
        t*=x/k
        s+=t
    return lo(s),upper(s+t*x/101/(1-x/102))


def root(x):
    n=isqrt(int(x*UNIT*UNIT))
    return F(n,UNIT),F(n+1,UNIT)


logs=[ln(i+1) for i in range(102)]


def poisson(x):
    # exp(x) f(x) and exp(x) f'(x). For the upper tail log(k+1)<=k.
    t=F(1)
    s0=s1=b0=b1=0
    for k in range(101):
        l,h=logs[k]
        s0+=t*l
        s1+=t*h
        b0+=t*(logs[k+1][0]-h)
        b1+=t*(logs[k+1][1]-l)
        t*=x/(k+1)
    tail=101*t/(1-x/100)
    return s0,s1+tail,b0,b1+tail


def sign(x,mode):
    if mode=='poisson':
        a,b,c,d=poisson(x)
        l,h=2*x*c-b,2*x*d-a
    else:
        a,b=ln(1+x)
        l,h=2*x/(1+x)-b,2*x/(1+x)-a
    assert h<0 or l>0
    return l>0


def certify(mode):
    a,b=F(1),F(10)
    assert sign(a,mode) and not sign(b,mode)
    for _ in range(64):
        x=(a+b)/2
        if sign(x,mode):
            a=x
        else:
            b=x
    y0,y1=root(a)[0],root(b)[1]
    out=dict(x=interval(a,b))
    if mode=='poisson':
        g0=poisson(a)[0]/exp(a)[1]/y1
        g1=poisson(b)[1]/exp(b)[0]/y0
        # E[P/(1+P)] = 1-(1-exp(-x))/x, increasing in x.
        low=1-(1-1/exp(a)[1])/a
        high=1-(1-1/exp(b)[0])/b
        out['slope']=interval(low/y1,high/y0)
    else:
        g0=ln(1+a)[0]/y1
        g1=ln(1+b)[1]/y0
        out['coefficient']=interval((exp(F(1))[0]*g0/2)**2,(exp(F(1))[1]*g1/2)**2)
    out['value']=interval(g0,g1)
    return out


def enumerate_sidon(m):
    # Count modulo translation first.  Each partial set contains zero.
    hist=[1]+[0]*m
    full=(1<<m)-1
    def visit(s,diffs,choices):
        hist[len(s)]+=m-s[-1]
        while choices:
            bit=choices&-choices
            choices-=bit
            v=bit.bit_length()-1
            new=sum(1<<(v-u) for u in s)
            assert not (new&diffs)
            taken=diffs|new
            # Old forbidden differences with v, new differences with each old point.
            blocked=taken<<v
            for u in s:
                blocked|=new<<u
            visit(s+[v],taken,choices&~blocked)
    visit([0],0,full-1)
    i=max(k for k,c in enumerate(hist) if c)
    return hist[:i+1]


def direct_check(m, expected):
    # Separate check without translation reduction or a forbidden-position mask.
    hist=[0]*(m+1)
    def visit(s,diffs,start):
        hist[len(s)]+=1
        for v in range(start,m):
            new=0
            for u in reversed(s):
                bit=1<<(v-u)
                if diffs&bit:
                    break
                new|=bit
            else:
                visit(s+[v],diffs|new,v+1)
    visit([],0,0)
    assert hist==expected+[0]*(len(hist)-len(expected))


def lift(l,g,r):
    m=l*(l-1)*r
    hist=enumerate_sidon(m)
    if '--direct' in sys.argv:
        direct_check(m,hist)
    step=l*(l-1)
    base=[a for a in range(step) if a%l==pow(g,a,l)]
    assert len(base)==l-1
    dif={(a-b)%step for a in base for b in base if a!=b}
    assert len(dif)==(l-1)*(l-2) and 0 not in dif
    lower=[comb(l-1,t)*r**t for t in range(l)]
    assert all(lim<=hist[i] for i,lim in enumerate(lower))
    return dict(l=l,g=g,r=r,M=m,counts=hist,lift_counts=lower)


if __name__=='__main__':
    print(json.dumps(dict(poisson=certify('poisson'),continuous=certify('continuous'),
        checks=[lift(l,g,r) for l,g,r in [(3,2,3),(5,2,2),(5,2,3),(7,3,1)]]),indent=2))
