"""Rational cluster tests for unequal thresholds and omitted points."""
from fractions import Fraction as F
import json
from itertools import product


def runs():
    n=0
    for j in range(1,41):
        b=lambda i:F(1,i)
        assert (b(j)-2*b(j+1)+b(j+2))/(b(1)-b(2))==F(4,j*(j+1)*(j+2))
        assert sum(F(4,i*(i+1)*(i+2)) for i in range(1,j+1))==1-F(2,(j+1)*(j+2))
        for k in range(1,11):
            a=[F(1+(d*k+3)%11,1000) for d in range(j)]
            top=min(v/(1-d*v) for d,v in enumerate(a))
            for h in [top,top*F(999,1000),top*F(1001,1000)]:
                assert all((1+(d+1)*h)/(1+d*h)<=1+v for d,v in enumerate(a))==(h<=top)
                n+=1
    passed=missed=0
    for a,b in [(-1,2),(3,4),(-4,-1),(-1,1)]:
        for q in [F(21,20),F(11,10),F(6,5)]:
            D=(q-1)**2/q
            R=max(abs(a),abs(b))
            for boundary in [b,a]:
                for i,j in product(range(1,12),repeat=2):
                    x=boundary*(1-F(i,16)*D)
                    y=boundary*(1-F(j,16)*D)
                    if not (a<x<b and a<y<b):
                        continue
                    for m in range(2,12):
                        vals=[]
                        for k in range(1,m):
                            p=F(k,m)
                            vals.append((1+(q-1)*p)*((1-p)*x+p*y/q))
                        outside=[i for i,v in enumerate(vals) if v>=b or v<=a]
                        if outside:
                            assert len(outside)==outside[-1]-outside[0]+1
                            edge=b if max(vals)>=b else a
                            assert abs(x-edge)<=R*D and abs(y-edge)<=q*R*D
                            missed+=1
                        passed+=1
    assert missed
    return dict(run_lengths=40,threshold_tests=n,chords=passed,with_holes=missed)


if __name__=='__main__':
    assert __debug__
    print(json.dumps(runs(),indent=2))
