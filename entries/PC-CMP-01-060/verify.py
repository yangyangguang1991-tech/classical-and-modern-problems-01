"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from itertools import combinations
from collections import Counter
from math import comb
certificates={"6":[[4,2,-11],[1,1,22],[2,1,-23],[2,2,-122],[4,0,154],[3,3,-28],[5,0,-31],[3,2,40]],"10":[[4,0,15],[5,0,-3],[5,1,-10]],"13":[[4,0,21],[5,0,-2],[5,1,-17],[6,0,-1]],"15":[[0,1,-1],[1,1,-6],[4,0,467],[5,0,-29],[5,1,-429]]}
def direct(n,a,b):
    V=[s for t in range(4) for s in combinations(range(n),t)]
    x=[-1]*a+[1]*b+[0]*(n-a-b)
    assert len(x)==n
    cols=Counter()
    rhs=1
    for s in V:
        w=x.copy()
        for i in s:w[i]+=1
        if not any(w):
            rhs-=1
            continue
        if max(map(abs,w))==1 and w.count(1)<=3 and w.count(-1)<=3:continue
        y=tuple(sorted(w))
        cols[min(y,tuple(-i for i in reversed(y)))]+=1
    return cols,rhs
def fast(n,a,b):
    cols=Counter()
    for i in range(min(a,3)+1):
        for j in range(min(b,3-i)+1):
            for h in range(min(n-a-b,3-i-j)+1):
                if not j and max(a-i,b+h)<=3:continue
                p,q=a-i,b+h-j
                if not j:p,q=max(p,q),min(p,q)
                y=tuple([-2]*j+[-1]*q+[0]*(n-p-q-j)+[1]*p) if j else tuple([-1]*p+[0]*(n-p-q)+[1]*q)
                cols[y]+=comb(a,i)*comb(b,j)*comb(n-a-b,h)
    return cols,1-int(a<=3 and not b)
def short(y):
    return [y.count(t) for t in (-2,-1,1,2)]
def verify(n,cert):
    total=Counter()
    rhs=0
    rows=[]
    for a,b,weight in cert:
        col,t=direct(n,a,b)
        assert (col,t)==fast(n,a,b)
        rhs+=t*weight
        for key,v in col.items():total[key]+=weight*v
        rows.append(dict(row=[a,b],weight=weight,rhs=t,coeffs=[[short(y),v] for y,v in sorted(col.items())]))
    assert rhs>0 and max(total.values())<=0
    return dict(n=n,rows=rows,rhs=rhs,totals=[[short(y),v] for y,v in sorted(total.items())])

if __name__=='__main__':
    results=[verify(int(n),v) for n,v in certificates.items()]
    assert [a['rhs'] for a in results]==[1,2,1,2]
    print(json.dumps(results,indent=2))
