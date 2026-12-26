"""Thresholds, rational enclosures and first-exit coefficients."""
from fractions import Fraction as F
from math import floor, ceil, lcm
from collections import Counter
from itertools import product
import json

WINDOWS=((448,448),(300,591),(250,644),(200,710),(150,780),(100,855),
         (60,914),(20,971),(10,987),(10,990))
BOTH=sorted(set(WINDOWS+tuple((b,a) for a,b in WINDOWS)))


def thresholds(a,b):
    A,B=F(a,1000),F(b,1000)
    e=1-A-B
    assert 0<=e<min(A,B)/2 and A*B>e*(1+e)
    x,y=[min((D-e)*(2-e-D)/(2*(D+e)),F(11,20)) for D in (A,B)]
    l,h=sorted((x,y))
    assert 5*h**2>1 and 4*l*(l+h)>1
    margin=F(1,10000)
    l-=margin
    h-=margin
    assert 5*h**2>1 and 4*l*(l+h)>1
    q=1
    while (1/h+2*F(1,4**q))**2>=5:
        q+=1
    return x-margin,y-margin,q


def records():
    cases=[]
    for a,b in WINDOWS:
        x,y,q=thresholds(a,b)
        cases.append([a,b,floor(x*10**9),floor(y*10**9),q,4*q+4])
    tested=all_one=0
    # Every word with digits 1..3 of length 7. Test the two endpoint signs
    # and three completions. Represent both ratios by positive integer pairs.
    catalog=[thresholds(a,b) for a,b in WINDOWS]
    for digits in product((1,2,3),repeat=7):
        for l,r in ((1,999),(381,571),(990,20)):
            left=[(l,1000)]
            for d in digits[:-1]:
                i,j=left[-1]
                left.append((j,d*j+i))
            right=[(r,1000)]
            for d in reversed(digits[1:]):
                i,j=right[-1]
                right.append((j,d*j+i))
            H=[]
            for (i,j),d,(k,y) in zip(left,digits,reversed(right)):
                H.append(F(j*y,d*j*y+i*y+j*k))
            for index in range(1,len(H)-1):
                i,j=left[index]
                z,t=right[6-index]
                assert H[index-1]==F(i,j)*(1-F(i,j)*H[index])
                assert H[index+1]==F(z,t)*(1-F(z,t)*H[index])
                if digits[index]>=2:
                    for u,v,q in catalog:
                        assert H[index]<=u or min(H[index-1],H[index+1])<=v
                        assert H[index]<=v or min(H[index-1],H[index+1])<=u
                        tested+=2
    for u,v,q in catalog:
        for a,b in product((F(0),F(1),F(13,31)),repeat=2):
            for i in range(2*q):
                a,b=1/(1+a),1/(1+b)
            assert 1/(1+a+b)<max(u,v)
            all_one+=1
    return dict(sizes=cases,triples=tested,central=all_one)


def forcing():
    tests=last=0
    for a,b in BOTH:
        A,B=F(a,1000),F(b,1000)
        x,y,q=thresholds(a,b)
        for h in [x*F(j,17) for j in range(1,18)]+[F(1,1000000)]:
            t=1+F(1,10**7)
            assert (A+B+h)**2>(1+h*t-A/t)**2+4*h*A
            for j in (1,3,5,7,11,13,15,16,17):
                d=h*t-A/t+F(j,17)
                for u in (F(1,7),F(9,11),F(1)):
                    z=t-1+u
                    if d>0 and d*d>=4*h*B:
                        last+=1
                        assert 4*h*h<d*d+4*h*A<(A+B+h)**2
                        lo,hi=0,ceil(8/h)
                        while hi-lo>1:
                            mid=(lo+hi)//2
                            zz=z+mid
                            if zz*(d-h*zz)>-A:
                                lo=mid
                            else:
                                hi=mid
                        z+=lo
                        assert (z+1)*(d-h*(z+1))<=-A
                    assert -A<z*(d-h*z)<B and h*z<8
                    tests+=1
    return dict(tests=tests,last=last)


def low():
    # Work with the smaller signed step in either direction and compare
    # the two first lines plus first wrap with an explicit scan through w+1.
    totals=Counter()
    example=None
    vmax=[0,1]
    for w in (1789,5023):
        D=100000*w
        for a,b1 in BOTH:
            if a+b1==1000:
                continue
            e=1000-a-b1
            for H0 in (-71,0,59):
                for h in (1,4,7,9,11):
                    P=D-(e*h*D//10000)
                    b=500*(1000+b1-a)
                    target=(D-P)*1000//(w*b1)
                    for V in sorted(set([1,503,7001,20321,39997,60137,80473,93003,99700,102477,
                                         target-1,target+1,target+3000,2*target+37])):
                        if V<=0:
                            continue
                        def bit(j):
                            Z=((P+j*V-1)%D)+1+D//w
                            mark=Z*((b+j*10**6)*D-H0*Z)
                            return mark>=b1*1000*D*D if j>=0 else mark<=-a*1000*D*D
                        first=bit(0) and bit(-1)
                        k=(D-P)//V+1
                        reduced=first and bit(k) and V<99000
                        actual=True
                        for j in range(w+2):
                            totals['index_pairs']+=1
                            if not bit(j) or not bit(-1-j):
                                actual=False
                                if first and V<99000:
                                    if example is None:
                                        example=[w,a,b1,H0,P,D,b,V,k,j]
                                    assert j==k
                                break
                        assert reduced==actual,(w,a,b1,H0,h,V,k,j)
                        if first and not actual:
                            totals['first_only']+=1
                        if actual:
                            totals['passed']+=1
                            if k<=w:totals['wrap']+=1
                            if V>12000:totals['beyond_old']+=1
                            if V>vmax[0]:vmax=[V,100000]
                        if abs(target-V)==1:totals['near']+=1
                        totals['tests']+=1
    assert example and totals['beyond_old'] and totals['wrap']
    return dict(totals,example=example,max_v=vmax)


def high():
    # Work with positive and negative near-axis directions, at w/Q = 1/100003.
    # Test bracketing of the real zero outside the surviving strip, and both endpoints inside.
    rows=Counter()
    w=10001
    R=100003
    for a,b in BOTH:
        A,B=F(a,1000),F(b,1000)
        beta=(1+B-A)/2
        for X in [F(j,7) for j in range(-55,56,3)]:
            if min(abs(X-beta),abs(X+1-beta))<=F(16,R):continue
            H=X/R
            for p,step in product((F(99999,100000),F(999999,1000000)),(F(1,2000*w),-F(1,2500*w))):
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
    out=[]
    for a,b in WINDOWS:
        A,B=F(a,1000),F(b,1000)
        e=1-A-B
        m=72
        z=F(0)
        # Exact integration of the two truncated series. Sum by total degree.
        for D in (A,B):
            terms=[F(0)]+[F(1,j)/D**j for j in range(1,m+1)]
            for d in range(1,2*m):
                v=sum(terms[max(1,d-m+1):min(d,m)+1])
                z+=v*e**(d+2)/((d+1)*(d+2))
        upper=z/((1-e**m)*(1-(e/min(A,B))**m))
        assert 0<=upper-z<F(1,10**24)
        if e:
            lead=e**3*(1/A+1/B)/6
            assert lead<=z<=upper<=lead/((1-e)*(1-e/min(A,B)))
        D=10**19
        out.append(dict(a=a,b=b,lo=floor(z*D),hi=ceil(upper*D),scale=D))
    return out


if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(records=records(),forcing=forcing(),low=low(),high=high(),
                          coefficient=coefficient()),sort_keys=True,indent=2))
