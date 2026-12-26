"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations, product, permutations
from collections import Counter
from functools import reduce
from operator import xor
import json

def largest_charge(r):
    if r==0:return F(0)
    def pairs(t):return t*(t-1)//2
    def charge(u):
        def lower(v):return max(v,pairs(v),pairs(u)-(u-v)*r)
        seq=[lower(i)-lower(i-1) for i in range(1,u+1)]
        assert 1<=seq[0]<=seq[-1]<=r and seq==sorted(seq)
        return sum(F(1,d) for d in seq)
    return max(charge(u) for u in range(1,2*r+2))

def refined_bounds():
    out=[]
    for s in range(4,20):
        k=s*s+2*s+2
        r=s-2
        charge=largest_charge(r)
        rho=charge*r/(k-r-1)
        budget=F(2*s*(k-1)**2,k*(k-r-1))+F(2*(s-1)*r*(k-1)*81,80*(k-r)*(k-r-1))
        ratio=budget/(s*(1-rho))
        assert 0<ratio<F(347,100)
        out.append((s,str(charge),str(ratio)))
    assert max((F(v),s) for s,c,v in out)==(F(61556,17745),7)
    # Independent maximization over increasing integer tuples by dynamic programming.
    for r in range(1,19):
        states={(0,1):F(0)}
        highest=F(0)
        for v in range(1,2*r+2):
            new={}
            for (total,m),value in states.items():
                for d in range(m,r+1):
                    if total+d<v*(v-1)//2:continue
                    key=(total+d,d)
                    trial=value+F(1,d)
                    if trial>new.get(key,0):new[key]=trial
            states=new
            highest=max(highest,max(states.values()))
        assert highest==largest_charge(r)
    return out

def bounds():
    assert sum(F(1,i) for i in range(1,41))<5
    limits=[]
    for s in range(4,20):
        k=s*s+2*s+2
        r=s-2
        H=sum(F(1,j) for j in range(1,2*r+1))
        rho=2*H*F(comb(k-2,r-1),comb(k-2,r))
        assert rho==2*r*H/(k-r-1)<1
        budget=2*s*(1+F(r,k-r-1))+F(4*(s-1)*r,k)
        assert budget<5*s*(1-rho)
        ratio=budget/(s*(1-rho))
        limits.append(dict(s=s,k=k,rho=str(rho),ratio=str(ratio)))
    worst=max(limits,key=lambda x:F(x['ratio']))
    assert worst['s']==7 and F(worst['ratio'])<F(4833,1000)
    return limits

def local(s,mode):
    # Use a cyclic layer word of length 3 via the sum in a finite
    # quotient, without allocating the full rectangle of 6^(2s) points.
    # The homomorphism records off-axis parity, sum mod 6, final parity.
    n=2*s+1;k=n+1;r=s-2;mask=(1<<(n-1))-1
    word=(0,0,0) if mode==0 else (0,1,1)
    def inc(x,i,h=1):
        p,z,b=x
        if i==n:return p,z,b^(h&1)
        if i==0:return x
        return p^((h&1)<<(i-1)),(z+h)%6,b
    def step(x,A,h=1):
        for i in A:x=inc(x,i,h)
        return x
    def center(x):
        p,z,b=x
        return p in (0,mask) and (b^(p==mask))==word[z//2]
    X=[(p,z,b) for p in range(mask+1) for z in range(p.bit_count()%2,6,2) for b in range(2)]
    C=[x for x in X if center(x)]
    I=range(k)
    V=[v for h in range(s,-1,-2) for v in combinations(I,h)]
    plus={};minus={}
    for c in C:
        for A in V:
            plus[step(c,A,-1)]=A
            minus[step(c,A)]=tuple(i for i in A if i)
    assert len(X)==len(C)*len(V)==len(plus)==len(minus)
    hist=Counter()
    D=J=FW=missing=disagree=0
    for x in X:
        active={}
        for i in I:
            v=plus[inc(x,i,-1)]
            a=tuple(j for j in v if j)
            if len(a)==s-2:a=(0,)+a
            if len(a)==s-1 and i not in a:active[i]=a
        W=len(active);h=len(plus[x]);hist[h,W]+=1
        if h<s:
            assert set(active)<=set(plus[x])
            FW+=W
        for i,j in combinations(active,2):
            u=(j in active[i])+(i in active[j])
            assert u>0
            if u==2:D+=2
            if u==1:J+=1
    classes=[]
    for c in C:
        groups=Counter(minus[inc(c,i,2)] for i in I)
        classes.append(sorted(groups.values()))
        disagree+=k*k-sum(m*m for m in groups.values())
        missing+=sum(not center(inc(inc(c,i,2),j,-2)) for i,j in product(I,repeat=2))
    assert disagree==missing
    assert D+2*J==sum(v*w*(w-1) for (h,w),v in hist.items())
    assert D+2*J>=len(C)*k*(k-1)*comb(k-2,r)-2*(s-1)*FW
    assert J<=len(C)*s*(k-1)*comb(k-1,r)
    assert len(set(tuple(a) for a in classes))==1+mode
    return dict(s=s,word=list(word),points=len(X),centers=len(C),levels=[[h,w,v] for (h,w),v in sorted(hist.items())],
                mutual=D,single=J,missing=missing,groups=classes)

def charge():
    caps={r:largest_charge(r) for r in range(1,7)}
    # Enumerate all subsets of possible directed edges on up to six
    # vertices with one direction per pair. Minimum d_i=max(1,outdegree).
    out=[]
    for u in range(1,7):
        E=list(combinations(range(u),2));best=F(0);count=0
        for flag in range(1<<len(E)):
            score=[0]*u
            for pos,(i,j) in enumerate(E):score[j if (flag>>pos)&1 else i]+=1
            r=max(1,max(score))
            val=sum(F(1,max(1,a)) for a in score)
            assert val<=caps[r]
            assert val<=2*sum(F(1,j) for j in range(1,2*r+1))
            best=max(val,best)
            count+=1
        out.append([u,count,str(best)])
    return out

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions for these checks.")
    data=dict(bounds=bounds(),refined=refined_bounds(),
              local=[local(s,i) for s in range(2,6) for i in range(2)],charge=charge())
    print(json.dumps(data,sort_keys=True,indent=2))
