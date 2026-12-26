"""Line tests, rational enclosures and transition coefficients."""
from fractions import Fraction as F
from math import floor, ceil, lcm
from collections import Counter
from itertools import product
import json

def forcing():
    tests=last=0
    for i in range(40,60):
        A=F(i,100)
        B=F(99-i,100)
        for h in [F(j,100) for j in range(1,51,2)]+[F(1,2),F(1,1000000)]:
            assert (A+B+h)**2-(1+h-A)**2-4*h*A>=F(2101,10000)
            t=1+F(1,10001)
            for j in range(1,18):
                d=h*t-A/t+F(j,17)
                assert d<=1+h*t-A/t
                for u in (F(1,7),F(9,11),F(1)):
                    z=t-1+u
                    if d>0 and d*d>=4*h*B:
                        last+=1
                        assert 4*h*h<d*d+4*h*A<(A+B+h)**2
                        # Locate the last point with f>-A by monotonicity past the vertex.
                        lo,hi=0,ceil(8/h)
                        while hi-lo>1:
                            mid=(lo+hi)//2
                            w=z+mid
                            if w*(d-h*w)>-A:lo=mid
                            else:hi=mid
                        z+=lo
                        assert (z+1)*(d-h*(z+1))<=-A
                    assert -A<z*(d-h*z)<B and h*z<8
                    tests+=1
    return dict(tests=tests,last=last)

def low():
    # p=P/D, step=V/D, beta=b/10^6, H=H0/10^6, (A,B)=(a,b1)/1000.
    total=good=miss=outside=crossed=border=0
    fail_example=None
    inspected=0
    for w in (10001,12347,17027):
        D=100000*w
        for a,b1 in ((401,589),(495,495),(570,427)):
            for H0 in (-73,0,61):
                for x in (101,901,2323,4529,8067,9761,10300):
                    P=D-w*x//10
                    b=500*(1000+b1-a)
                    # Put first crossing on both sides of the feasibility threshold.
                    target=(D-P)*1000//(w*b1)
                    for V in sorted(set([1,207,532,1181,2219,11991,15327,target-1,target+1,target+20])):
                        for direction in (-1,1):
                            a0,b0,hh,bb=(a,b1,H0,b) if direction==1 else (b1,a,-H0,10**6-b)
                            p0,step=(P,V) if direction==1 else (P-V,-V)
                            def bit(j):
                                Z=((p0+j*step-1)%D)+1+D//w
                                m=Z*((bb+j*10**6)*D-hh*Z)
                                return m>=b0*1000*D*D if j>=0 else m<=-a0*1000*D*D
                            first=bit(0) and bit(-1)
                            k=(D-P)//V+1
                            wrapped=k if direction==1 else -k-1
                            reduced=first and bit(wrapped) and V<=12000
                            actual=True
                            for j in range(w+2):
                                inspected+=1
                                if not bit(j) or not bit(-1-j):
                                    actual=False
                                    if first and V<=12000:
                                        assert j==k
                                        if fail_example is None:
                                            fail_example=[w,a,b1,H0,x,P,D,b,V,direction,k]
                                    break
                            assert reduced==actual
                            if first and not actual:miss+=1
                            if V>12000:outside+=1
                            if abs(target-V)==1:border+=1
                            if first and actual and k<=w:crossed+=1
                            if actual:good+=1
                            total+=1
    assert miss and good and crossed and outside and fail_example
    return dict(tests=total,good=good,first_only=miss,large_step=outside,passed_wrap=crossed,
                threshold_pairs=border,index_pairs=inspected,failure=fail_example)

def high():
    # Work with positive and negative near-axis directions, at w/Q = 1/100003.
    # Test bracketing of the real zero outside the surviving strip, and both endpoints inside.
    rows=Counter()
    w=10001
    R=100003
    for a,b in ((401,589),(495,495),(590,400)):
        A,B=F(a,1000),F(b,1000)
        beta=(1+B-A)/2
        for X in [F(j,7) for j in range(-55,56,3)]:
            if min(abs(X-beta),abs(X+1-beta))<=F(16,R):continue
            H=X/R
            for p,step in product((F(999,1000),F(9999,10000)),(F(1,2000*w),-F(1,2500*w))):
                def first(j):
                    return F(1,w)+((p+j*step-1)%1 or 1)
                def value(j,z):
                    return z*(beta+j-H*z)
                if beta-1<X<beta:
                    for j in range(-12,13):
                        z0=first(j)
                        z1=z0+ceil(R-z0)-1
                        for z in (z0,z1,F(R)):
                            y=value(j,z)
                            assert (y>=B if j>=0 else y<=-A)
                            rows['endpoints']+=1
                    rows['inside']+=1
                else:
                    j=0 if X>beta else -1
                    root=(beta+j)/H
                    z=first(j)
                    z+=floor(root-z)
                    assert F(1,w)<z<=root<z+1<R
                    y,t=value(j,z),value(j,z+1)
                    assert abs(y)+abs(t)<=abs(beta+j)+abs(H)<A+B
                    assert (-A<y<B) or (-A<t<B)
                    rows['brackets']+=1
    assert rows['brackets'] and rows['inside']
    return dict(rows)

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
    print(json.dumps(dict(forcing=forcing(),low=low(),high=high(),coefficient=coefficient()),
                     sort_keys=True,indent=2))
