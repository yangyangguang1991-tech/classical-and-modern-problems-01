"""Rational enclosures for the subunit correction."""
from fractions import Fraction as F
from math import floor, ceil, lcm
from collections import Counter
from itertools import product
import json

def coefficient():
    # Certified intervals for zeta(2)*C, independent of floating-point logs.
    # For eps=1-L, integrate (eps-x)/(1-x)*sum_j -log(1-x/j) by power series.
    out=[]
    for a,b in ((400,590),(495,495),(575,420),(499,500),(400,600)):
        A,B=F(a,1000),F(b,1000)
        e=1-A-B
        m=12
        z=F(0)
        for D in (A,B):
            for i in range(m):
                for j in range(1,m+1):
                    z+=e**(i+j+2)/((i+j+1)*(i+j+2)*j*D**j)
        upper=z/((1-e**m)*(1-(e/min(A,B))**m))
        assert 0<=upper-z<F(1,10**24)
        if e:
            # Simple lower and upper bounds seen directly from the integral.
            lead=e**3*(1/A+1/B)/6
            assert lead<=z<=upper<=lead/((1-e)*(1-e/min(A,B)))
        D=10**19
        out.append(dict(a=a,b=b,lo=floor(z*D),hi=ceil(upper*D),scale=D))
    return out

if __name__=='__main__':
    assert __debug__
    print(json.dumps(coefficient(),indent=2))
