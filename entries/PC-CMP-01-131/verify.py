"""Certificates for omitted rows and exact rational samples of the tail integral."""
import json
from fractions import Fraction as F
from math import floor,ceil


def phase(z):return z-ceil(z)+1


def terms(c,w,p,a,cap):
    return [c*w/(1+w*phase(p+i*a))-i for i in range(cap+1)]


def indispensable():
    count=0
    for c in (F(1,5),F(1,2),F(4,5),F(1)):
        for k in range(1,25):
            l,r=F(0),2*(k+2)/c
            for _ in range(28):
                w=(l+r)/2
                if c*w*w/(1+w)<k+F(1,2):l=w
                else:r=w
            assert k<c*w*w/(1+w)<k+1
            a=F(1,10**10)
            p=1-(k-F(1,2))*a
            d=terms(c,w,p,a,ceil(w)+1)
            e=terms(1-c,w,p-a,-a,ceil(w)+1)
            assert max(0,1-max(d)-max(e))<1-max(d[:k]+d[k+1:])-max(e)
            count+=1
    return count


def scaling():
    # Exact midpoint samples on 0<r<1 and the entire limiting
    # v-range with a full extra width on each side; also test r>1.
    # Compute the full maximum by inspecting every index up to w.
    rows=[]
    D,E=32,49
    for a,b in [(1,1),(1,3),(3,1),(2,3)]:
        A,B=F(a,a+b),F(b,a+b)
        for w in (32,128,512):
            # v in [-2/A,2/B]. The number of points is chosen separately
            # on each half so one mesh cell has width 1/(E*A) or 1/(E*B).
            total=F(0)
            for pos,c in [(True,B),(False,A)]:
                N=2*D*E*c.numerator*w*w
                for j in range(2*E):
                    vnum=D*(2*j+1)*c.denominator*(1 if pos else -1)
                    for i in range(D+3):
                        p=N-E*(2*i+1)*c.numerator*w
                        q=p-vnum
                        if not 0<p<=N or not 0<q<=N:continue
                        if B*(N-p)+A*(N-q)>N//w:continue
                        def maximum(x,step,C):
                            u=C.numerator*N
                            v=C.denominator
                            f=N//w
                            den=v*(f+x)
                            num=u
                            for k in range(1,(w*C.numerator)//v+1):
                                x+=step
                                if x>N:x-=N
                                if x<=0:x+=N
                                h=v*(f+x)
                                g=u-k*h
                                if g*den>num*h:num,den=g,h
                            return F(num,den)
                        val=1-maximum(p,vnum,B)-maximum(q,-vnum,A)
                        if val>0:total+=val*w/(D*E*c)
            pre=1/(6*A*B)
            ratio=total/pre
            assert abs(ratio-1)<F(3,10)
            if w==512:assert abs(ratio-1)<F(1,25)
            rows.append(dict(A=str(A),w=w,scaled=round(float(total),8),
                             limit=str(pre),ratio=round(float(ratio),8)))
    return rows

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(witnesses=indispensable(),asymptotics=scaling()),indent=2))
