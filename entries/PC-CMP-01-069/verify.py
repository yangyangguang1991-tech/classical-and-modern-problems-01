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

def reduced_table():
    rows=[]
    left=[]
    ratios=[]
    for s in range(2,11):
        gap={2:3,3:7}.get(s,61556*s//17745)
        assert 2*gap<7*s
        for k in range(s*s+2*s+2,13*s):
            N=sum(comb(k,j) for j in range(s,-1,-2))
            m=k-gap
            need=comb(m,s)
            cap=N&-N
            if need<=cap:left.append([s,k-1,N])
            if s>=4:ratios.append(F(need,cap))
            rows.append([s,k,m,need,cap])
    assert len(rows)==192 and min(ratios)==F(715,4)
    assert left==[[3,23,2048]]
    return dict(total=len(rows),left=left,min_ratio_from_four=str(min(ratios)))

def table():
    groups=[]
    left=[]
    for s in range(2,19):
        r=s-2
        counts=[]
        for n in range(s*s+2*s+1,21*s-1):
            k=n+1
            N=sum(comb(n,i) for i in range(s+1))
            assert N==sum(comb(k,j) for j in range(s,-1,-2))
            N2=1
            while N%(2*N2)==0:N2*=2
            assert N2==N&-N
            M=comb(k-2,r)
            U=sum(i*comb(k,i) for i in range(r,-1,-2))
            rho=2*sum((F(1,j) for j in range(1,2*r+1)),F(0))*r/(k-r-1)
            loss=F(2*s*(k-1)*comb(k-1,r)+2*(s-1)*U,k*M)/(1-rho)
            m=k-{2:3,3:7}.get(s,5*s)
            assert k-int(loss)>=m and m>=s
            if s>=4:assert U<=2*r*M
            if s==3:assert loss==F(6*(k-1)**2+4*k,k*(k-5))<8
            if s==2:assert loss<4
            count=comb(m,s)
            counts.append((F(count,N2),k,N2,count))
            if count<=N2:left.append([s,n,N])
        ratio,k,v,count=min(counts)
        groups.append(dict(s=s,total=len(counts),at_k=k,power=v,needed=count,min_ratio=str(ratio)))
    assert left==[[3,23,2048]]
    assert sum(x['total'] for x in groups)==1088
    assert min(F(x['min_ratio']) for x in groups[2:])==F(15,4)
    return dict(groups=groups,left=left,total=1088)

def golay():
    g=sum(1<<i for i in (0,1,5,6,7,9,11))
    # x^i mod g in F2[x]. The 11 low bits label a syndrome.
    A=[1]
    for i in range(1,23):
        z=A[-1]<<1
        A.append(z^g if z>2047 else z)
    sums=[reduce(xor,c,0) for j in range(4) for c in combinations(A,j)]
    assert sorted(sums)==list(range(2048))
    by=Counter()
    for chi in range(1,2048):
        p=1+sum((-1)**((a&chi).bit_count()) for a in A)
        assert p*(p*p-64)==0
        by[p]+=1
    assert dict(by)=={-8:253,0:1288,8:506}
    return dict(columns=A,syndromes=len(sums),powers={str(k):v for k,v in sorted(by.items())},kernels=factorial(23)//10200960)

def elementary(s,k):
    # A multiset of signs with a bounded number of minus ones. Test both Newton
    # recursion and independent multiplication of the generating polynomial.
    for minus in range(k//2+1):
        if (k-2*minus)**2<k*(k-7*s):break
        p=[k-2*minus if j%2 else k for j in range(s+1)]
        E=[1]
        for u in range(1,s+1):
            v=sum(((-1)**(j-1)*p[j]+2*(j%2==0))*E[u-j] for j in range(1,u+1))
            assert v%u==0
            E.append(v//u)
            assert E[-1]>E[-2] and s*(E[-1]-E[-2])**2>(k+2)*E[-2]**2
        # coefficient of (1+z)^(k-minus) (1-z)^minus /(1-z^2)
        A=[sum((-1)**i*comb(minus,i)*comb(k-minus,u-i) for i in range(u+1)) for u in range(s+1)]
        assert E==[sum(A[u::-2]) for u in range(s+1)]
    return minus


def signs():
    tests=0
    for s in range(2,24):
        for k in (13*s,13*s+1,21*s,30*s+9):
            assert 4*k*(k-7*s)>(2*k-9*s)**2 and (2*k-11*s)**2>16*s*(k+2)
            tests+=elementary(s,k)
    return dict(tests=tests)

def graph_counts():
    A=[1]
    for n in range(1,11):
        A.append(sum((-1)**(j-1)*comb(n,j)*2**(j*(n-j))*A[n-j] for j in range(1,n+1)))
    # Generate all triangular matrices in each order, deduplicate by labelled edges.
    exact=[]
    for n in range(1,6):
        seen=set()
        for p in permutations(range(n)):
            options=list(combinations(p,2))
            for flag in range(1<<len(options)):
                edges=tuple(sorted((i,j) for h,(i,j) in enumerate(options) if flag>>h&1))
                seen.add(edges)
        assert len(seen)==A[n]
        exact.append(len(seen))
    notch=[]
    for n in range(3,10):
        M=(1<<n)-1;f=[0]*M;f[0]=1
        for i in range(1,n):
            f=[v+f[(j-(1<<i))%M] for j,v in enumerate(f)]
        assert all(f[j]==(j%2==0) and f[j]+f[j-1]==1+(j==0) for j in range(M))
        notch.append([n,M,factorial(n-1)])
    return dict(recurrence=A,exhaustive=exact,notch=notch)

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
    data=dict(bounds=bounds(),refined=refined_bounds(),table=table(),reduced=reduced_table(),golay=golay(),signs=signs(),graphs=graph_counts(),
              local=[local(s,i) for s in range(2,6) for i in range(2)],charge=charge())
    print(json.dumps(data,sort_keys=True,indent=2))
