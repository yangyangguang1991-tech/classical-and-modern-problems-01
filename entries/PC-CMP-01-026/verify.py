"""Finite examples and arithmetic checks. Run with assertions enabled."""
import json
from collections import deque
from itertools import combinations_with_replacement
from random import Random


def prime(n):
    return n>1 and all(n%k for k in range(2,int(n**.5)+1))


def assign(points,J,p,g,a,c,B):
    column=set(B)
    rows=[[] for _ in range(p)]
    for m in points:
        e=pow(g,m,p)
        i=(m-a*e)%p
        j=(m-c*e)%p
        rows[i].append((j,m))
    if min(map(len,rows))<J:
        return
    start=2*p
    end=start+1
    adj=[[] for _ in range(2*p+2)]
    rem={}
    def add(x,y,w):
        assert (x,y) not in rem
        rem[x,y]=w
        rem[y,x]=0
        adj[x].append(y)
        adj[y].append(x)
    for j in B:
        add(j+p,end,J)
    for i,row in enumerate(rows):
        want=len(row)-J
        if sum(j in column for j,m in row)<want:
            return
        add(start,i,want)
        for j,m in row:
            if j in column:
                add(i,j+p,1)
    total=0
    while True:
        q=deque([start])
        pred={start:None}
        while q and end not in pred:
            x=q.popleft()
            for y in adj[x]:
                if y not in pred and rem[x,y]:
                    pred[y]=x
                    q.append(y)
        if end not in pred:
            break
        y=end
        while y!=start:
            x=pred[y]
            rem[x,y]-=1
            rem[y,x]+=1
            y=x
        total+=1
    if total!=len(B)*J:
        return
    groups=[[] for _ in rows]+[[] for _ in B]
    for i,row in enumerate(rows):
        for j,m in row:
            if j in column and rem[j+p,i]:
                groups[p+B.index(j)].append(m)
            else:
                groups[i].append(m)
    assert sorted(sum(groups,[]))==points
    for group in groups:
        assert len(group)==J
        sums=[x+y for x,y in combinations_with_replacement(group,2)]
        assert len(set(sums))==len(sums)
    return groups


def example(I,J,h,kind):
    m=I*J+h
    p=next(n for n in range(3,I) if prime(n) and n*(n-1)>=m)
    g=next(x for x in range(2,p) if len({pow(x,t,p) for t in range(p-1)})==p-1)
    rng=Random(1000000*I+1000*J+h)
    if kind=='targeted':
        holes=[x for x in range(1,m+1) if (x-pow(g,x,p))%p==0][:h]
    elif kind=='preassigned':
        holes=[x for x in range(1,m+1) if (x-pow(g,x,p))%p==0][:J]
        assert len({x+y for x,y in combinations_with_replacement(holes,2)})==J*(J+1)//2
    else:
        holes=sorted(rng.sample(range(1,m+1),h))
    assert len(holes)==h
    E=sorted(set(range(1,m+1))-set(holes))
    for t in range(1,5001):
        a,c=rng.sample(range(1,p),2)
        B=sorted(rng.sample(range(p),I-p))
        groups=assign(E,J,p,g,a,c,B)
        if groups:
            return dict(I=I,J=J,h=h,kind=kind,p=p,g=g,attempt=t,slopes=[a,c],B=B,
                        holes=holes,groups=groups)
    raise ValueError((I,J,h,kind))


if __name__=='__main__':
    print(json.dumps([example(*x) for x in [(24,14,0,'full'),(38,20,20,'preassigned'),
        (50,23,24,'targeted'),(60,32,67,'random')]],indent=2))
