"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from itertools import combinations
from collections import Counter
from math import comb
from fractions import Fraction as Q
class P(dict):
    def __init__(self,x):
        super().__init__(x if isinstance(x,dict) else {(0,0):x})
    def __add__(self,b):
        o=Counter(self);o.update(P(b))
        return P({k:v for k,v in o.items() if v})
    __radd__=__add__
    def __mul__(self,b):
        o=Counter()
        for (i,j),x in self.items():
            for (l,k),y in P(b).items():o[i+l,j+k]+=x*y
        return P({k:v for k,v in o.items() if v})
    __rmul__=__mul__
    def __neg__(self): return self*(-1)
    def __sub__(self,b): return self+(-b)
    def __rsub__(self,b):return b+(-self)
    def __pow__(self,n):return P(1) if n==0 else self*(self**(n-1))

def wide(t,u):
    r=t+u
    left=((t*(t+2)*u-r*(r-1))*(u+1)-r*(u-t+1))*(r+1)*(r+2)*(u+5)**3
    right=t*(t+2)*(t-1)*(r+3)**2*(((u-t+2)*(u+1)+t)*(u+5)+2*(t-2)*(u+1))
    return left-right
def narrow(t,u):
    r=t+u
    left=(t*(t+2)*u-r*(r-1))*(r+1)*(r+2)*(2*t+1)*(2*t+3-u)**3
    right=t*(t+2)*u*(t-1)*(2*t+2)**2*((t-u+1)*(2*t+2)+(1-t+u)*(u-1))
    return left-right
def evaluate():
    t=P({(1,0):1})
    u=P({(0,1):1})
    F=wide(t,u)
    n=max(j for i,j in F)
    x=t+2
    y=x-1+(x*x-1)*u
    g=sum(a*x**i*y**j*(1+u)**(n-j) for (i,j),a in F.items())
    z=narrow(t+u+3,u+1)
    assert n==8
    assert g[0,8]==71680 # upper endpoint Y = infinity
    tables=[]
    for name,p in [('wide',g),('narrow',z)]:
        assert min(p.values())>0 and p[0,0]>0
        tables.append(dict(region=name,count=len(p),minimum=min(p.values()),constant=p[0,0],
                           maximum=max(p.values()),coeffs=[[i,j,a] for (i,j),a in sorted(p.items())]))
    return tables

def crosscheck(t,u):
    r=t+u
    nu=Q(r*(r-1),t*(t+2)*u)
    mu=max(Q(0),Q(r*(u-t+1),t*(t+2)*u*(u+1)))
    z=Q(0)
    for h in range(t+1):
        raw=comb(r,h)
        raw-=nu*(t+2)*(comb(r-2,h-1) if h else 0)
        if h<t:raw-=mu*(t+2)*comb(r-1,h)
        val=Q((t-h)*(u-h),t*u)-(mu*(t+2)*Q(r-h,r) if h<t else 0)
        assert raw==comb(r,h)*val
        z+=max(0,raw)/Q(comb(r+t-h,t))
    if u>=t-1:
        q=Q(t-2,r+3)
        B=Q(t-1,u*(r+1)*(r+2))*(u-t+2+Q(t,u+1)+2*q/(1-q))/(1-q)**2
        den=t*(t+2)*u*(u+1)*(r+1)*(r+2)*(u+5)**3
        assert (1-nu-mu-B)*den==wide(t,u)
    else:
        q=Q(u-1,2*t+2)
        B=Q(t-1,(r+1)*(r+2)*(2*t+1))*((t-u+1)+(1-t+u)*q)/(1-q)**3
        den=t*(t+2)*u*(r+1)*(r+2)*(2*t+1)*(2*t+3-u)**3
        assert (1-nu-mu-B)*den==narrow(t,u)
    assert z<=B and nu+mu+B<1

def boundary_tests():
    # Exhaust all subsets at both constructive dimensions in the quotient.
    counts=[]
    for t in range(2,9):
        for n in (t+1,2*t+1):
            mask=(1<<n)-1
            classes=[]
            for x in range(mask+1):
                if x.bit_count()>t:continue
                classes.append(x%mask if n==t+1 else min(x,mask^x))
            assert sorted(classes)==list(range(mask if n==t+1 else 1<<(n-1)))
            counts.append([t,n,len(classes)])
    return counts

if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    k=0
    for t in range(2,17):
        for u in range(1,t*t):
            crosscheck(t,u)
            k+=1
    print(json.dumps(dict(polynomials=evaluate(),crosschecks=k,constructions=boundary_tests()),indent=2))
