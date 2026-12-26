"""Finite examples and arithmetic checks. Run with assertions enabled."""
from itertools import combinations, product
from collections import Counter
import json


def coordinates(x):
    return tuple(i for i,v in enumerate(x) if v)


def word(rows,u):
    return tuple(sum(x*y for x,y in zip(u,col))%3 for col in zip(*rows))


poly=(2,0,1,2,1,1)
rows=[(0,)*i+poly+(0,)*(5-i) for i in range(6)]


def check():
    words={word(rows,u) for u in product(range(3),repeat=6)}
    weights=Counter(len(coordinates(x)) for x in words)
    assert len(words)==729 and weights=={0:1,5:132,6:132,8:330,9:110,11:24}
    def remainder_next(v):
        u=[0]+list(v)
        return tuple((u[i]-poly[i]*u[5])%3 for i in range(5))
    cols=[(1,0,0,0,0)]
    for i in range(10):
        cols.append(remainder_next(cols[-1]))
    assert remainder_next(cols[-1])==cols[0]
    assert all(word(cols,r)==(0,)*5 for r in rows)
    V=[(0,)*11]
    for t in (1,2):
        for axes in combinations(range(11),t):
            for signs in product((1,2),repeat=t):
                v=[0]*11
                for i,a in zip(axes,signs):
                    v[i]=a
                V.append(tuple(v))
    assert len(V)==243
    assert len({word(cols,x) for x in V})==243
    return dict(weights=dict(sorted(weights.items())),syndromes=len(V))


if __name__=='__main__':
    print(json.dumps(check(),indent=2))
