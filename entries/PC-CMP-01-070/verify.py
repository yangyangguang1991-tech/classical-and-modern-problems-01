"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from collections import Counter
from itertools import combinations, product
from math import comb
from math import comb as C
from fractions import Fraction as F
from functools import lru_cache

@lru_cache(None)
def cap(r):
    if r>44:
        return F(3,2)+sum(F(1,i) for i in range(1,2*r+1))
    best=F(0)
    for u in range(1,2*r+2):
        def need(v):
            return max(v,C(v,2),C(u,2)-(u-v)*r)
        best=max(best,sum(F(1,need(v)-need(v-1)) for v in range(1,u+1)))
    return best

def weights():
    rows=[]
    for r in range(2,10):
        # Enumerate increasing degree lists satisfying every prefix constraint.
        # Dynamic programming keeps only the strongest weight for each state.
        best={(0,0):F(0)}
        coarse=F(3,2)+sum(F(1,i) for i in range(1,2*r+1))
        largest=F(0)
        for j in range(1,2*r+2):
            new={}
            for (last,total),value in best.items():
                for d in range(max(1,last),r+1):
                    if total+d<C(j,2):continue
                    key=d,total+d
                    new[key]=max(new.get(key,F(0)),value+F(1,d))
            if new:
                largest=max(largest,max(new.values()))
            best=new
        assert largest==cap(r)<=coarse
        rows.append([r,str(largest),str(coarse)])
    return rows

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
    low=sum(v*w*(2*s-1-w) for (h,w),v in hist.items() if h<s)
    top=sum(v*(w-s)*(w-s+1) for (h,w),v in hist.items() if h==s)
    assert D+2*J==len(C)*k*(k-1)*comb(k-2,r)-low+top
    assert missing*comb(k-2,r)==2*J+low-top
    return dict(low=low,top=top,s=s,word=list(word),points=len(X),centers=len(C),levels=[[h,w,v] for (h,w),v in sorted(hist.items())],
                mutual=D,single=J,missing=missing,groups=classes)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions for these checks.")
    d=dict(weights=weights(),local=[local(s,j) for s in range(4,7) for j in range(2)])
    print(json.dumps(d,sort_keys=True,indent=2))
