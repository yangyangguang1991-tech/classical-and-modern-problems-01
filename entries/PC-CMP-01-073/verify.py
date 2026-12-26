"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from collections import Counter
from itertools import combinations, product
from math import comb
from math import gcd,comb as C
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

def lim(s,k):
    r=s-2
    q=F(r,k-2)
    a=F(r,k-r-1)
    L=2*(s-1)*a/(1-a)
    rho=cap(r)*a
    A=1-rho
    g=(r-1)*q
    beta=F(2,5)
    gamma=(beta+F(1,k-4))**2/4
    B=2*s*(1+a)+L+2*q+2*g
    U=(B-2*A)/(k-3)+g*gamma*(3+F(k-2,k-3))
    e1=2*q+q*L+g*(2-beta+F(r,k-3))
    e2=2*q+L-g*(1-F(r-1,k-3))
    def w(t):
        x=4*A+2*q+q*L+g*(3-beta+F(t-2,k-3))+2*t*a
        return max(x,4*A+2*q+L+4*t*a,8*t*a+L)
    def crit(t,W):
        return 2*t*A-W-((t-1)*B+(k-1)*U)/(k-t)
    return [crit(3,4*A+e1),crit(3,4*A+e2),*(crit(t,w(t)) for t in range(4,10)), A*11-w(10)-U,A-8*a]

def threshold(s):
    k=s*s+2*s+2
    while min(lim(s,k))<=0:
        k+=1
    return k

def sift(s,k):
    n=k-1
    L=[];v=0
    for i in range(s+1):
        v+=C(n,i)
        if i<s:L.append(v)
    if v%2:return 0
    z=v
    for p in range(2,k+1):
        while z%p==0:z//=p
    if z==1:return -1
    t=[w*(-1)**j for j,w in enumerate(L[::-1])]
    for i in range(1,n+1):
        g=gcd(sum(t),z)
        while g>1:
            z//=g
            g=gcd(z,g)
        if z==1:return -2
        t=[w*j%z for j,w in enumerate(t,1)]
    return z

def audit():
    table=[];odd=regular=0;rare=[];certificates=[]
    slacks=[]
    for s in range(4,201):
        lo=s*s+2*s+2
        k=threshold(s)
        margins=lim(s,k)
        assert len(margins)==10 and min(margins)>0
        slacks.append((min(margins),s,k))
        table.append([s,k, k-lo, margins.index(min(margins))])
        for t in range(lo,k):
            z=sift(s,t)
            if z==0:
                odd+=1
            elif z<0:
                rare.append([s,t])
            else:
                regular+=1
                certificates.append([s,t,str(z)])
    assert (odd,regular)==(129,786)
    assert rare==[[4,26]]
    assert odd+regular+1==916
    assert all(excess==0 for s,k,excess,j in table if s>=43)
    assert sum(F(1,i) for i in range(1,401))+F(3,2)<9
    assert sum(x[-2] for x in table)==odd+regular+1
    gap,s,k=min(slacks)
    return dict(thresholds=table,odd=odd,modular=regular,exception=rare,
                total=odd+regular+1,residual_divisors=certificates,min_margin=[s,k,str(gap)])

def exception():
    def coefficients(n,d):
        return [sum((-1)**(i-1)*pow(i,j-1,19)*sum(C(n,t) for t in range(5-i))
                    for i in range(1,5))%19 for j in range(1,d+1)]
    a=coefficients(25,17)
    b=coefficients(6,6)
    assert 0 not in a+b
    vectors=[list(range(1,19))+[0]*7, [1]*19+[0]*6]
    rows=[]
    for v in vectors:
        cnt=Counter(sum(t)%19 for i in range(5) for t in combinations(v,i))
        row=[cnt[i] for i in range(19)]
        assert sum(row)==15276 and len(set(row))>1
        rows.append(row)
    assert rows[0][0]%19 and rows[1][0]==57
    # Nonzero residue counts have one common residue modulo 19.
    assert [(h,j) for h in range(19) for j in range(2)
            if 0<18*h+19*j<=25]==[(0,1),(1,0)]
    return dict(large=a,small=b,histograms=rows)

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

def sample():
    rows=[]
    for s in range(4,10):
        n=s*s+2*s+2
        r=s-2
        for m in [n-2,n-3]:
            for b in range(m+1):
                loss=sum((r*(r-1)-(r-i)*(r-1-i))*C(b,i)*C(m-b,r-i) for i in range(r+1))
                g=F((r-1)*C(m-1,r-1),C(n-2,r))
                f=F(b,m)
                actual=F(loss,C(n-2,r))
                assert actual==m*g*(2*f-F(b*(b-1),m*(m-1)))
                assert actual<=m*g*(F(8,5)*f+(F(2,5)+F(1,n-4))**2/4)
                if f>=F(1,2):
                    assert actual<=m*g*F(8,5)*f
            rows.append([s,m,m+1])
    return rows

def formal_test():
    # Power sums of actual subset sums modulo p versus the logarithmic expansion.
    from itertools import combinations_with_replacement
    trials=0
    for p in (7,11,13):
        for n in range(3,6):
            for s in range(2,n):
                for v in combinations_with_replacement(range(p),n):
                    if not any(v):continue
                    j=next(i for i in range(1,n+1) if sum(pow(x,i,p) for x in v)%p)
                    f=sum((-1)**(i-1)*pow(i,j-1,p)*sum(C(n,t) for t in range(s-i+1))
                          for i in range(1,s+1))
                    observed=sum(pow(sum(t),j,p) for i in range(s+1) for t in combinations(v,i))
                    assert (observed-f*sum(pow(x,j,p) for x in v))%p==0
                    trials+=1
    return trials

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
    d=dict(audit=audit(),exception=exception(),weights=weights(),sample=sample(),
           formal=formal_test(),local=[local(s,j) for s in range(4,7) for j in range(2)])
    print(json.dumps(d,sort_keys=True,indent=2))
