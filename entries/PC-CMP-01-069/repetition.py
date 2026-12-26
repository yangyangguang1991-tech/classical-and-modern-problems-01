"""Finite examples and arithmetic checks. Run with assertions enabled."""
import itertools
import json
import math
from collections import Counter


def P(k):
    return math.prod(2**k-2**j for j in range(k))


def number(s,mixed):
    m=2*s-2
    top=2**(2*m+1)*P(m) if mixed else P(2*s)
    v,r=divmod(top,math.factorial(2*s+1-int(mixed)))
    assert r==0
    return v


def orders(n,top=None):
    if n==0:
        yield ()
        return
    for k in range(min(n,top or n),0,-1):
        for rest in orders(n-k,k):
            yield (2**k,)+rest


def enumerate_small(s):
    n=2*s+1
    result=[]
    for mod in orders(2*s):
        el=list(itertools.product(*(range(k) for k in mod)))
        index={v:i for i,v in enumerate(el)}
        tab=[[index[tuple((x+y)%m for x,y,m in zip(a,b,mod))] for b in el] for a in el]
        neg=[row.index(0) for row in tab]
        cand=hit=0
        for A in itertools.combinations(range(1,len(el)),n):
            cand+=1
            sums={0:()}
            for k in range(1,s+1):
                for u in itertools.combinations(A,k):
                    v=0
                    for a in u:
                        v=tab[v][a]
                    sums[v]=u
            if len(sums)!=len(el):
                continue
            hit+=1
            dbl=Counter(tab[a][a] for a in A)
            if mod[0]==2:
                assert dbl=={0:n}
                assert all(sums[neg[a]]==(a,) for a in A)
            else:
                assert mod[0]==4 and all(x==2 for x in mod[1:])
                d,=[a for a in A if not tab[a][a]]
                assert dbl=={0:1,d:2*s}
                if s>1:
                    for a in A:
                        assert set(sums[neg[a]])=={a,d}
        reference=(number(s,False) if mod[0]==2 else
                   number(s,True) if mod[0]==4 and all(x==2 for x in mod[1:]) else 0)
        assert hit==reference
        result.append(dict(moduli=mod,candidates=cand,bases=hit))
    return result


def normal(s,mixed):
    n=2*s+1
    N=1<<(2*s)
    if mixed:
        A=[2,1]+[1+(1<<k) for k in range(2,2*s)]+[N-1]
        def add(a,b):
            return ((a^b)&~3)|((a+b)&3)
    else:
        A=[1<<j for j in range(2*s)]+[N-1]
        def add(a,b):
            return a^b
    assert len(A)==len(set(A))==n
    full=2*N-1
    sums=[0]*(2*N)
    rep=[-1]*N
    for mask in range(2*N):
        if mask:
            bit=mask&-mask
            sums[mask]=add(sums[mask-bit],A[bit.bit_length()-1])
        if mask.bit_count()<=s:
            a=sums[mask]
            assert rep[a]==-1
            rep[a]=mask
    assert min(rep)>=0
    hsets=0
    for i,a in enumerate(A):
        T=rep[add(a,add(a,a))]
        if s>=2:
            assert T==((1<<i)|int(mixed))
        assert add(sums[T],a)==0
        if T&(1<<i):
            for subset in itertools.combinations([k for k in range(n) if (T>>k)&1==0],s):
                H=sum(1<<k for k in subset)
                assert rep[sums[full^H]]==H
                assert add(sums[H],sums[H])==sums[full]
                hsets+=1
    # Two columns of a given quotient can be interchanged iff
    # this preserves the complete integer-relation kernel. Test via Cayley edges.
    swaps=0
    if s<=5:
        for i,j in itertools.combinations(range(n),2):
            def swap(m):
                return m^((1<<i)|(1<<j)) if ((m>>i)^(m>>j))&1 else m
            perm=[sums[swap(m)] for m in rep]
            ok=all(perm[add(x,g)]==add(perm[x],perm[g]) for x in range(N) for g in A)
            assert ok==(not mixed or i!=0)
            swaps+=ok
    return dict(s=s,mixed=mixed,subsets_checked=N,identities=hsets,
                automorphic_transpositions=swaps if s<=5 else None,
                predicted_bases=number(s,mixed),labeled_kernels=n if mixed else 1)


if __name__=='__main__':
    assert __debug__
    data=dict(small=enumerate_small(1)+enumerate_small(2),
              representatives=[normal(s,m) for s in range(1,9) for m in (False,True)])
    print(json.dumps(data,indent=2))
