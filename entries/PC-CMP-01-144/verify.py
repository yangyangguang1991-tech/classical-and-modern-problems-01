"""Rational tests of the height contribution and transition coefficient."""
import json
from fractions import Fraction as F
from itertools import product
from collections import Counter


def scan():
    w=10000
    S=10**8
    delta=S//w
    def point(z,d,H,target):
        return z*(S*d-H*z)>=target*S*S
    def full(p,a,b,H,A,B):
        for t,step,d,sign,D in ((p,a,b,1,B),(p-a,-a,S-b,-1,A)):
            for j in range(w*D//S+2):
                z=delta+1+(t-1+step*j)%S
                if not point(z,d+j*S,sign*H,D):
                    return False
        return True
    def short(p,a,b,H,A,B):
        q=p-a
        assert 0<p<=S and 0<q<=S
        if not (point(delta+p,b,H,B) and point(delta+q,S-b,-H,A)):
            return 'first'
        if a>0:
            x,d,h,D=S-p,b,H,B
        else:
            x,d,h,D=S-q,S-b,-H,A
        k=x//abs(a)+1
        z=delta+k*abs(a)-x
        assert delta<z<=delta+abs(a)
        # Direct wrap test, independent of code for the full phase walk.
        return 'ok' if point(z,d+k*S,h,D) else 'wrap'
    cnt=Counter()
    for A,r,t,fx,a,H in product((200000,500000,1000000,2000000),(0,10,25,49),
                                  (0,1,2,4),(0,1,2,3,4),(-9700,-5500,-2000,-300,-3,1,5,30,400,8900),(-100,0,100)):
        eps=A*r//100
        B=S-A-eps
        b=B+eps*t//4
        p=S-eps*fx//4
        if p-a>S:
            continue
        result=short(p,a,b,H,A,B)
        assert full(p,a,b,H,A,B)==(result=='ok'),(p,a,b,H,A,B,result)
        cnt[result]+=1
        cnt['positive' if a>0 else 'negative']+=1
    assert min(cnt['first'],cnt['wrap'],cnt['ok'])>0
    # Only the positive side is checked here. q need not meet the second initial-line bound.
    half=0
    for A,r,l in product((200000,500000,1000000,2000000),(0,10,25,49),(1,10,100,1000)):
        eps=A*r//100
        B=S-A-eps
        b=S-A
        p=S
        a=S//2+l
        marks=[point(delta+1+(p-1+j*a)%S,b+j*S,0,B) for j in range(3)]
        if marks==[True,True,False]:
            half+=1
    assert half>0
    return dict(w=w,scale=S,tests=cnt['positive']+cnt['negative'],outcomes=dict(cnt),half_step=half)


def crossing():
    # Check the crossing bound for integral R and T. Bound the infinite remainder by its entire mass.
    checked=0
    for T,k,offset,span in product((2,7,43),(1,5,17,49),(0,2,8,15),(1,3,8)):
        R=k*T
        a,b=F(offset,16),F(offset+span,16)
        arcs=[(a,min(b,1))]
        if b>1:
            arcs.append((0,b-1))
        total=F(0)
        last=k*k+2*k+1
        for j in range(k,last):
            for lo,hi in arcs:
                total+=F(R,j+lo)-F(R,j+hi)
        assert total+F(R,last)<=F(span*T,16)+F(2*T*T,R)
        checked+=1
    pairs=0
    for D,h,v in product([F(1,2),F(97,100),F(1)],[F(1,1000),F(1,100000)],range(1,64)):
        t=F(v,64)
        def f(z):
            return z*(D-h*z)
        left,right=f(D/h-t),f(D/h+1-t)
        assert left==t*(D-h*t) and -right==(1-t)*(D+h*(1-t))
        assert D-h<=left-right<=D+h
        pairs+=1
    return dict(reciprocal=checked,zero_neighbors=pairs)


def coefficients():
    # zeta(2)=2*Li_2(1/2)+log(2)^2. Each series has a geometric upper tail.
    n=80
    log=sum(F(1,j*2**j) for j in range(1,n+1))
    li=sum(F(1,j*j*2**j) for j in range(1,n+1))
    zlo=2*li+log*log
    zhi=2*(li+F(1,2**n*(n+1)**2))+(log+F(1,2**n*(n+1)))**2
    out=[]
    scale=10**16
    last=0
    for r in [F(0),F(1,1000),F(1,10),F(1,4),F(1,3),F(49,100)]:
        lo=sum(r**(j-1)/(j*(j+1)*(j+2)) for j in range(1,65))
        hi=lo+r**64/((1-r)*65*66*67)
        l=lo*scale//zhi
        h=-(-hi*scale//zlo)
        assert 0<h-l<=2 and last<l
        last=h
        out.append(dict(r=str(r),lower=l,upper=h))
    return dict(scale=scale,H_star=out,F_terms=64,zeta_terms=n)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(scan=scan(),crossing=crossing(),coefficient=coefficients()),indent=2))
