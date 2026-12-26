"""Finite examples and arithmetic checks. Run with assertions enabled."""
import itertools as it
import json
import math
from collections import Counter

WEIGHTS = {
    'cba...1': 696112885440,
    'cb....1': 358820565120,
    'caa....': 195766926570,
    'caa...1': -164623541400,
    'caa...2': 493870624200,
    'caa..11': -246935312100,
    'ca....1': -338651762760,
    'ca....2': 246935312100,
    'ca...11': -164623541400,
    'c.....1': -118998350964,
    'c.....2': 49387062420,
    'c....11': -41155885350,
    'bba...1': -586266566040,
    'bba...2': 164623541400,
    'bb.....': 49655479410,
    'bb....2': 41155885350,
    'baaa...': 428212410680,
    'baaa..1': 1684146009240,
    'baa....': -1559222603265,
    'baa..11': 197159887080,
    'baa.111': 290203099920,
    'ba.....': 1219539729066,
    'ba....1': 64003570740,
    'ba....2': -430368213420,
    'ba...11': -564672960720,
    'b......': 2695053069,
    'b.....1': 67695262380,
    'b.....2': -33873504696,
    'b....11': -90811364760,
    'b....12': 22193899560,
    'aaaaa.1': 198621917640,
    'aaaaa.2': 164623541400,
    'aaaaa11': 100713750840,
    'aaaa..1': -2126910111120,
    'aaaa..2': 1107671738940,
    'aaaa.11': 192544131240,
    'aaaa.12': -696112885440,
    'aaaa111': 363278440080,
    'aaa...1': -1590021215820,
    'aaa...2': 300262142520,
    'aaa..11': 926436643020,
    'aaa.111': 63163116360,
    'aa....1': -761377773075,
    'aa....2': 80952328260,
    'aa...11': -299335668480,
    'a.....1': 61434300846,
    'a....11': -49655479410,
    '......2': 31737485329,
}
ALPHABET = "cba.123"
def convert(u):
    return tuple(ALPHABET.index(x)-3 for x in u)


def orbit(x):
    a = sorted(x)
    return ''.join(ALPHABET[j+3] for j in min(a, [-i for i in a[::-1]]))


def signs(x):
    return (sum(i>0 for i in x),sum(i<0 for i in x))


def certificate():
    cube = [t for t in it.product(range(2),repeat=7) if sum(t)<=3]
    assert len(cube)==64
    forbidden = {tuple(a-b for a,b in zip(p,q)) for p in cube for q in cube if p!=q}
    assert len(forbidden)==sum(max(signs(x))<=3 and any(x)
                              for x in it.product(range(-1,2),repeat=7))
    totals=Counter()
    constant=0
    for k,m in WEIGHTS.items():
        x=convert(k)
        constant-=m
        for v in cube:
            y=tuple(i+j for i,j in zip(x,v))
            if not any(y):
                constant+=m
            elif y not in forbidden:
                totals[orbit(y)]+=m
    assert constant==0 and min(totals.values())>=0
    positive={k:t for k,t in sorted(totals.items()) if t>0}
    needed=['b....11','b...111','ba....2','ba...12','c....12','c.....3']
    assert min(positive[k] for k in needed)==790192998720
    assert len(WEIGHTS)==48 and len(positive)==67
    # A second calculation with all multiplicities obtained from binomial products.
    again=Counter()
    for k,m in WEIGHTS.items():
        counts=Counter(convert(k))
        for selected in it.product(*(range(c+1) for c in counts.values())):
            if sum(selected)>3:
                continue
            y=[]
            q=m
            for (val,c),r in zip(counts.items(),selected):
                q*=math.comb(c,r)
                y.extend([val+1]*r+[val]*(c-r))
            if max(map(abs,y))>1 or max(signs(y))>3:
                again[orbit(y)]+=q
            elif not any(y):
                again['.......']+=q
        again['.......']-=m
    assert totals==again
    return dict(rows=len(WEIGHTS),terms=len(WEIGHTS)*len(cube),forbidden=len(forbidden),
                residual=constant,all_orbits=len(totals),positive=positive,
                target_coefficients={k:positive[k] for k in needed})


def patterns():
    dim=7
    opts=[[-1]+[j for j in range(dim) if i!=j] for i in range(dim)]
    pos={(i,l):tuple(2*(i==a)-(a==l) for a in range(dim))
         for i,ls in enumerate(opts) for l in ls}
    conflict=set()
    for i,j in it.combinations(range(dim),2):
        for l,h in it.product(opts[i],opts[j]):
            diff=tuple(x-y for x,y in zip(pos[i,l],pos[j,h]))
            if orbit(diff) in ('ba....2','ba...12','c....12','c.....3'):
                conflict.add((i,j,l,h))
    survivors=[]
    pairs=list(it.combinations(range(dim),2))
    for a in it.product(*opts):
        if any((i,j,a[i],a[j]) in conflict for i,j in pairs):
            continue
        survivors.append(a)
    assert set(survivors)=={tuple(-1 if i==l else l for i in range(dim)) for l in range(-1,dim)}
    return dict(total=7**7,conflicts=len(conflict),survivors=survivors)


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions for these checks.")
    print(json.dumps(dict(certificate=certificate(),patterns=patterns()),indent=2))
