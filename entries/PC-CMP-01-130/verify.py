"""Forcing tests for two positive sides at unit length."""
import json
from fractions import Fraction as F
from math import floor,ceil


def force():
    hits=0
    for A in [F(1,100),F(1,5),F(1,2),F(4,5),F(99,100)]:
        B=1-A
        W=1000/(A*B)
        for h in [F(1,31),F(1,4),F(2,5),F(1,2)]:
            for w in [W+1,W*10]:
                t=1+1/w
                x=h/w
                Q=8/x
                c=h*t-A/t
                for j in range(11):
                    d=c+1-F(j,11)
                    assert c<d<=c+1
                    if d>0:assert d*d+4*h*A<(1+h)**2
                    for i in range(1,10):
                        z=1/w+F(i,9)
                        found=False
                        while z*w<Q:
                            if -A<z*(d-h*z)<B:
                                found=True
                                break
                            z+=1
                        assert found
                        hits+=1
    return hits

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(hits=force()),indent=2))
