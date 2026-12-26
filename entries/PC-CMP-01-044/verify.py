"""Finite examples and arithmetic checks. Run with assertions enabled."""
from itertools import product, combinations
from math import comb
import json


def graphs():
    rows=[]
    for n in range(3,8):
        E=[(0,)*n]+[tuple(int(i==j) for j in range(n)) for i in range(n)]
        def add(a,b):
            return tuple(x+y for x,y in zip(a,b))
        def sub(a,b):
            return tuple(x-y for x,y in zip(a,b))
        V={E[0]}|{add(u,v) for u,v in combinations(E,2)}
        D={sub(u,v) for u,v in product(V,V)}
        pairs=[(i,j,sub(x,y)) for i,x in enumerate(E) for j,y in enumerate(E) if i!=j]
        adj=[set() for _ in pairs]
        for a,b in combinations(range(len(pairs)),2):
            i,j,x=pairs[a]
            l,m,y=pairs[b]
            if sub(x,y) not in D:
                assert i==m or j==l
                adj[a].add(b)
                adj[b].add(a)
        triangles=0
        for a in range(len(adj)):
            for b in adj[a]:
                if b<=a:
                    continue
                for c in adj[a]&adj[b]:
                    if c<=b:
                        continue
                    assert not adj[a]&adj[b]&adj[c]
                    tri=[pairs[t] for t in (a,b,c)]
                    assert all(i*j for i,j,x in tri)
                    assert {i for i,j,x in tri}=={j for i,j,x in tri}
                    triangles+=1
        assert triangles==2*comb(n,3)
        rows.append(dict(n=n,compatible=sum(map(len,adj))//2,triangles=triangles))
    return rows


if __name__=='__main__':
    print(json.dumps(graphs(),indent=2))
