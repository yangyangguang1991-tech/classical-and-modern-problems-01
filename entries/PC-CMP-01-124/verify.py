"""Exact polygon tests for the affine lattice short-window formula."""
from fractions import Fraction as F
from itertools import product
from numbers import Rational
import json

def clip(poly,dist):
    out=[]
    for p,q in zip(poly,poly[1:]+poly[:1]):
        x,y=dist(*p),dist(*q)
        if x>=0:out.append(p)
        if (x>=0)!=(y>=0):
            t=x/(x-y)
            out.append(tuple(a+t*(b-a) for a,b in zip(p,q)))
    return out

def area(poly):
    return abs(sum((x*w-y*z for (x,y),(z,w) in zip(poly,poly[1:]+poly[:1])),F(0)))/2

def check(a,b,q,m):
    D=q+1/q-2
    R=max(abs(a),abs(b))
    assert 4*R*(q-1)<1 and R*D<b-a
    h=F(1,m)
    def vertex(t,r,p):
        # endpoints in physical coordinates (xi, y) at y=1 and y=q
        x=(1-p)*(-t)+p*(-r/q)
        y=(1-p)+p*q
        return -x*y
    box=[(a,a),(b,a),(b,b),(a,b)]
    total=F(0)
    for sign,edge in ((1,b),(-1,a)):
        poly=box
        for j in range(1,m):
            poly=clip(poly,lambda t,r:sign*(vertex(t,r,F(j,m))-edge))
        value=area(poly)
        endpoints=box
        for p in {h,1-h}:
            endpoints=clip(endpoints,lambda t,r:sign*(vertex(t,r,p)-edge))
        assert area(endpoints)==value
        pred=max(sign*edge,0)**2 * D**2*h**2*(1-h)*(1+h*D/2)/(1+h*(1-h)*D)**2
        assert value==pred and isinstance(value,F)
        total+=value
    if m<=8:
        # Any sequence of excursions to different sides should have zero area.
        all_patterns=F(0)
        for sides in product((-1,1),repeat=m-1):
            poly=box
            for j,s in enumerate(sides,1):
                edge=b if s==1 else a
                poly=clip(poly,lambda t,r:s*(vertex(t,r,F(j,m))-edge))
                if not poly:break
            all_patterns+=area(poly)
        assert all_patterns==total
    return total

def main():
    cases=[]
    windows=[(-1,1),(0,2),(-2,0),(-2,-1),(1,2),(-1,2),(-2,1),(F(-1,3),F(1,2))]
    ms=list(range(2,17))+[23,37,64]
    count=patterns=0
    for q in [F(101,100),F(41,40),F(21,20),F(11,10)]:
        for m in ms:
            values=[check(F(a),F(b),q,m) for a,b in windows]
            assert values[0]*2==values[1]==values[2]
            assert values[3]==values[4] and values[5]==values[6]
            cases.append(dict(q=str(q),m=m,areas=list(map(str,values))))
            count+=len(windows)
            if m<=8:patterns+=2**(m-1)*len(windows)
    J=200
    partial=sum((F(m-1,m**5) for m in range(2,J+1)),F(0))
    # Remaining terms < sum_{m>J} m^-4 < integral_J^infty x^-4 dx.
    seventh=sum((F(m-1,m**5)*(F(1,6)-F(3,2*m)+F(2,m*m)) for m in range(2,J+1)),F(0))
    assert seventh+F(1,3*J**3)<0
    lower=partial*10**9
    upper=(partial+F(1,3*J**3))*10**9
    return dict(windows=[[str(x),str(y)] for x,y in windows],checks=count,
                side_patterns=patterns,seventh_sum_bounds_1e9=[int(seventh*10**9)-1,int((seventh+F(1,3*J**3))*10**9)],series_interval_1e9=[int(lower),int(upper)+1],cases=cases)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(main(),indent=2))
