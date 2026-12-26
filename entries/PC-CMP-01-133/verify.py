"""Exact rotation checks and integral enclosures."""
from fractions import Fraction as F
from math import ceil,floor
from random import Random
from functools import lru_cache
import json

@lru_cache(None)
def harmonic(k):
    return sum(F(1,i) for i in range(1,k+1))

def merged(intervals):
    total=F(0)
    end=F(0)
    for left,right in sorted(intervals):
        left=max(left,end)
        right=min(right,1)
        if left<right:
            total+=right-left
            end=right
    return total

def avoid(w,xa,xb,ha,hb,outer):
    # For x,h fixed, the forbidden t-intervals are obtained directly
    # from each line, without the first-crossing reduction.
    d=1/w
    cuts=[]
    for j in range(1,ceil(w)+1):
        r=1/(j+1-(hb if outer else ha))-d
        if r<=0:continue
        left=(1-r-(xb if outer else xa))/j
        right=(1-(xa if outer else xb))/j
        for i in range(j+1):
            lo=left+F(i,j)
            hi=right+F(i,j)
            if hi>0 and lo<1 and hi>lo:cuts.append((lo,hi))
    return 1-merged(cuts)

def sections():
    out=[]
    for w in map(F,(12,F(31,2),24,F(91,3),50,80,128)):
        m=floor(w);b=floor(w/6);d=1/w
        low=[];high=[]
        for i in (0,1,4,7,8):
            x=d*i/8
            c=d-x
            for j in (0,1,2):
                h=c*j/(2+2*c)
                a=avoid(w,x,x,h,h,True)
                lhs=c*(harmonic(m)-1)
                rhs=c*harmonic(m-1)+x*(1+6*b/w+harmonic(m)-harmonic(b))+(1-x)/m
                assert lhs<=a<=rhs
                low.append((a-lhs)*w)
                high.append((rhs-a)*w)
        out.append(dict(w=str(w),tests=len(low),min_lower_slack=str(min(low)),min_upper_slack=str(min(high))))
    return out

def rigorous(w,N):
    # Riemann enclosure with the forbidden intervals enlarged for lower
    # bounds on feasibility and intersected for upper bounds.
    w=F(w)
    d=1/w
    a=b=F(0)
    cells=0
    for ix in range(N):
        xa=ix*d/N;xb=xa+d/N
        for ih in range(N):
            ha=ih*d/N;hb=ha+d/N
            if ha>(d-xa)/(1+d-xa):continue
            cells+=1
            hi=avoid(w,xa,xb,ha,hb,False)
            lo=avoid(w,xa,xb,ha,hb,True) if hb<=(d-xb)/(1+d-xb) else 0
            assert 0<=lo<=hi<=1
            a+=lo;b+=hi
    a*=w/N**2;b*=w/N**2
    assert 0<a<b
    # The integral is enclosed with simple rational majorants and minorants.
    m,b6=floor(w),floor(w/6)
    direct_a=(harmonic(m)-1)/(3*(1+d))
    direct_b=harmonic(m-1)/3+(1+6*b6/w+harmonic(m)-harmonic(b6))/6+w/(2*m)
    assert max(direct_a,a)<=min(direct_b,b)
    return dict(w=int(w),mesh=N,nonempty_cells=cells,scaled_lower_1e6=floor(10**6*a),
                scaled_upper_1e6=ceil(10**6*b),harmonic_lower_1e6=floor(10**6*direct_a),
                harmonic_upper_1e6=ceil(10**6*direct_b))

def test_lines(w,x,h,t):
    # Direct integer modular reduction with (0,1] endpoint convention.
    from math import lcm
    Z=lcm(x.denominator,t.denominator)
    a=int(Z*x);b=int(Z*t)
    J=ceil(w)
    for j in range(J+1):
        p=Z-((a+b*j)%Z)
        if (p*w.numerator+Z*w.denominator)*((j+1)*h.denominator-h.numerator)<Z*w.numerator*h.denominator:
            return j
    return None

def rotations():
    yes=negative=fail=survive=border=0
    example=None
    for w in map(F,(12,F(51,4),23,F(109,3),64,107,255,512)):
        d=1/w
        for ix in (0,1,3,4):
            x=d*ix/4
            c=d-x
            for ih in (0,1,2):
                h=c*ih/(2+2*c)
                for q in range(2,floor(w)+1):
                    for it in (0,1,4):
                        t=(1+c*it/4)/q
                        assert test_lines(w,x,h,t) is None
                        yes+=1
                    if not x:continue
                    for k in (1,3,13):
                        v=x/k;t=(1-v)/q
                        if ceil((1-x)/t)!=q:continue
                        hit=test_lines(w,x,h,t)
                        negative+=1
                        if hit is not None:
                            fail+=1
                            if hit>q and w>=24 and q>=2 and q<=w/6 and example is None:
                                example=dict(w=str(w),x=str(x),h=str(h),q=q,t=str(t),first_fail=hit)
                        else:
                            survive+=1
                            if q<=w/6:
                                assert v/q<=6*x/w
                                border+=1
    assert example and survive and fail and border
    return dict(sufficient=yes,negative=negative,excluded=fail,survived=survive,short_range=border,example=example)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(sections=sections(),rotations=rotations(),integral=[rigorous(w,12) for w in (12,24,48)]),indent=2))
