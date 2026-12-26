"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import json

SCALE = 10**22

def series(x):
    """Outward log bounds on 1 <= x <= 2 using 26 positive terms."""
    assert 1 <= x <= 2
    t = (x-1)/(x+1)
    assert 0 <= t <= F(1,3)
    s = 2*sum(t**k/k for k in range(1,52,2))
    return s, s+2*t**53/53/(1-t*t)

@lru_cache(None)
def ln(x):
    x = F(x)
    assert x >= 1
    k = 0
    while x > 2:
        k += 1
        x /= 2
    a,b = series(x)
    c,d = series(F(2))
    return a+k*c,b+k*d

def boundsqrt(x):
    n = isqrt(x*SCALE*SCALE)
    return F(n,SCALE),F(n+1,SCALE)

def interval(pair, places=12):
    q = 10**places
    lo,hi = pair
    assert 0 <= lo <= hi
    l,h = (lo*q)//1,-((-hi*q)//1)
    assert h-l <= 2
    return [f'{v//q}.{v%q:0{places}d}' for v in (l,h)]

def entropy(x):
    assert 0 < x < 1
    return tuple(x*a+(1-x)*b for a,b in zip(ln(1/x),ln(1/(1-x))))

def rate(a,r):
    l,h = boundsqrt(r)
    assert F(1,2) < a*l <= a*h < 1
    return (entropy(a*h)[0]/h+a*ln(r)[0],
            entropy(a*l)[1]/l+a*ln(r)[1])

def constants():
    assert ln(5)[0]>F(8,5) and ln(F(10,3))[0]>F(119,100) and ln(10)[0]>F(23,10)
    c = {r:(ln(1+r)[0]/boundsqrt(r)[1],ln(1+r)[1]/boundsqrt(r)[0]) for r in range(1,10)}
    order = [4,5,3,6,7,2,9,1]
    for i,j in zip(order,order[1:]):
        assert c[i][0] > c[j][1]
    # Exact identity for r=8: 9=3^2, 8=4*2.
    assert 1+8 == (1+2)**2 and 8 == 4*2 and c[2][0]**2 > F(603,1000)
    assert c[8][0] < c[2][1] and c[2][0] < c[8][1]
    cross = max(ln(r)[1]*ln(1+r)[1]/r for r in range(2,9))
    blocked = max(ln(1+r)[1]**2/(r+1) for r in range(3,9))
    assert cross < F(582,1000) and blocked < F(541,1000)
    tab,win = [],[]
    for i in (60,65,70):
        a = F(i,100)
        assert 3*a*a>1
        row = [rate(a,r) for r in (1,2)]
        j = 0 if i==70 else 1
        assert row[j][0]>row[1-j][1]
        win.append(row[j])
        tab.append(dict(a=str(a),intervals=[interval(t) for t in row],winner=j+1))
    chord = tuple((u+v)/2 for u,v in zip(win[0],win[2]))
    assert chord[0]>F(663,1000) and win[1][1]<F(649,1000)
    return dict(log_ratios={str(r):interval(x) for r,x in c.items()},
                unequal_upper='0.582',blocked_upper='0.541',rate=tab,chord=interval(chord),
                midpoint_gap=interval((chord[0]-win[1][1],chord[1]-win[1][0])))

if __name__=='__main__':
    assert __debug__
    print(json.dumps(constants(),indent=2))
