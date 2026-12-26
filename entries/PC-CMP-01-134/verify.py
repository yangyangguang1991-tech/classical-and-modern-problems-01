"""Exact tests of finite-window envelopes and crossing criteria."""
from fractions import Fraction as F
from math import ceil,floor
from random import Random
from functools import lru_cache
import json

@lru_cache(None)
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

def finite():
    # Necessary phase envelope. The tests include both original
    # labels 0 and 1 for the shifted first line.
    passed=failed=both=0
    for w in [12,27,61,128,257]:
        delta=F(1,w);a=1+delta
        for H in [F(-1,32),-delta/4,F(0),delta/4,F(1,32)]:
            for u in [0,2,4]:
                d=1+H*a-u*delta/(4*a)
                assert 0<d<2
                for v in [0,1,3,5,8]:
                    x=delta*v/4
                    for q0 in [2,3,7,11,w//2,w-1]:
                        for b in [-2,-1,0,1,2]:
                            t=(1+delta*b/3)/q0
                            q=ceil((1-x)/t)
                            allpass=True
                            for j in range(w+2):
                                z=a-(x+j*t)%1
                                if z*(d+j-H*z)<1:
                                    allpass=False
                                    break
                            if not allpass:
                                failed+=1;continue
                            passed+=1
                            both+=int(d>=1)
                            if 2<=q<=w:
                                assert (1-2*delta)/q<=t<=F(1,q)+delta/(q-1)+2*abs(H)/(q*q*(q-1))
    assert 0<both<passed
    return dict(accepted=passed,rejected=failed,reindexed=both)

def targeted():
    # Use the same lattice and horizontal displacement twice. Only the
    # intercept of the first line changes. Lines j outside [-1,w+1] are
    # irrelevant: the negative lines stay negative and j>w+1 gives >1.
    good=bad=points=0
    for w in [2,4,7,9,12,16,24,32]:
        Q=96*w*(w+1)
        for h in (F(1,8),F(1,4),F(3,8)):
            X=h;H=X*w/Q
            for v in (F(1,16),F(1,8),F(1,4)):
                p=1-v/w
                for a in (F(0),-F(1,4*w*w),-F(1,2*w*w)):
                    for beta,want in ((1-F(1,2*w),True),(F(1,2),False)):
                        assert beta-1<X<beta
                        assert min(beta,1-beta,abs(X-beta),abs(X-beta+1))>3*F(1+w,Q)
                        count=0
                        for j in range(-1,w+2):
                            z=F(1,w)+1-(-p-j*a)%1
                            top=z+(ceil(F(Q,w)-z)-1)
                            for y in (z,top):
                                count+=0<y*(beta+j-H*y)<1
                                points+=1
                        assert (count==0)==want
                        if want:good+=1
                        else:bad+=1
    return dict(voids=good,hits=bad,endpoints=points)


def high():
    # Exact extrema at the first and last point for a concave quadratic,
    # or around its positive zero. Test directly by enumeration at small Q.
    r=Random(3704)
    same=outside=inside=voids=boundary=0
    for w,Q in [(1,101),(2,117),(4,381),(9,987),(15,1287)]:
        for _ in range(145):
            X=F(r.randrange(-299,300),100)
            beta=F(r.randrange(1,100),100)
            alpha=F(r.randrange(101),101)
            p=F(r.randrange(103),103)
            band=9*F(1+w,Q)
            if min(beta,1-beta,abs(X-beta),abs(X+1-beta))<=band:continue
            H=X*w/Q
            if any(H and (beta+j)/H>F(1,w) and (beta+j)/H<F(Q,w) and
                   ((beta+j)/H-F(1,w)-p-j*alpha)%1==0 for j in range(-4,w+5)):
                boundary+=1
                continue
            test=beta-1<X<beta
            count=0
            for j in range(-4,w+5):
                a=beta+j
                z=F(1,w)+1-(-p-j*alpha)%1
                if j>=0:test&=z*(a-H*z)>=1
                last=ceil(F(Q,w)-z)-1
                # Locate extrema on the sampled segments independently.
                if a*H>0 and H:
                    v=floor(a/H-z)
                    cand={0,last,v-1,v,v+1,v+2}
                else:cand={0,last}
                actual=any(0<(z+i)*(a-H*(z+i))<1 for i in cand if 0<=i<=last)
                if w<=4:
                    direct=any(0<(z+i)*(a-H*(z+i))<1 for i in range(last+1))
                    assert direct==actual
                count+=actual
            assert (not count)==test
            same+=1;voids+=not count
            if beta-1<X<beta:inside+=1
            else:outside+=1
    assert outside and inside and voids
    return dict(same=same,inside=inside,outside=outside,voids=voids,boundary=boundary)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(envelopes=finite(),high=high(),targeted=targeted()),indent=2))
