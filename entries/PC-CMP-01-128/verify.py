"""Rational forcing and integer row scans above unit length."""
import json
from fractions import Fraction as F
from math import ceil, floor

def phase(x):
    return x-ceil(x)+1

def force():
    tested=small=last=0
    for L in [F(1001,1000),F(11,10),F(3,2),F(2),F(11),F(201)]:
        W=100*(1+L)**2/(L-1)
        C=4*(1+L)
        eps=min(F(1,4),(L-1)/8)
        for w in [W+1,10*W]:
            t=1+1/w
            for h in [eps/3,eps,F(1,13),F(1,4),F(49,100),F(1,2)]:
                Q=C*w/h
                for i in [0,1,4,9,15,16]:
                    A=L*i/16
                    B=L-A
                    low=h*t-A/t
                    for beta in [F(0),F(1,5),F(3,5),F(999,1000),low%1,(low+F(1,10**8))%1]:
                        d=beta+floor(low-beta)+1
                        assert low<d<=low+1
                        def in_window(z):
                            return 1<z*w<Q and -A<z*(d-h*z)<B
                        for p in [F(1,10000),F(1,3),F(3,4),F(1)]:
                            first=p+1/w
                            if h<=eps:
                                small+=1
                                assert in_window(first)
                            if d<=0 or d*d<4*h*B:
                                assert in_window(first)
                            else:
                                assert 4*h*h<d*d+4*h*A<(L+h)**2
                                # Find the final sample with mark > -A by exact bisection.
                                lo,hi=0,ceil(C/h)
                                while hi-lo>1:
                                    mid=(lo+hi)//2
                                    z=first+mid
                                    if z*(d-h*z)>-A:
                                        lo=mid
                                    else:
                                        hi=mid
                                assert in_window(first+lo)
                                assert (first+hi)*(d-h*(first+hi))<=-A
                                last+=1
                            tested+=1
    return dict(tests=tested,small_first=small,root_last=last)


def lines():
    # Direct scans on finite lattices. Compare every mark with a
    # first-height test on safe interior lines and test crossings outside.
    hits=voids=outside=0
    Q=97
    for A,B in [(F(0),F(11,10)),(F(11,10),F(0)),(F(1,5),F(9,10)),
                (F(3,4),F(3,4)),(F(2),F(2)),(F(0),F(7,2))]:
        L=A+B
        for w in [F(1,4),F(1),F(3),F(23,4)]:
            cap=ceil(L*w)+3
            for i in range(1,23):
                p=F(i,23)
                alpha=F((i*i)%29,29)
                beta=F((i*7)%23,23)
                for X in [beta-F(2,3),beta-F(1,3),beta+F(1,3),beta-F(4,3)]:
                    inside=beta-1<X<beta
                    def first(n):return 1+w*phase(p+n*alpha)
                    def hit(n,y):return -A<y*(beta+n-X*y/Q)/w<B
                    if inside:
                        assert min(beta-X,1-beta+X)*Q>L*w
                        anyhit=False
                        for n in range(-cap-1,cap+1):
                            y=first(n)
                            # clear denominators once, then enumerate in integer arithmetic
                            den=4*23*29
                            k=int(y*den)
                            step=int(w*den)
                            assert F(k,den)==y and F(step,den)==w
                            u,v,base=beta+n,X,w*Q*den*den
                            mult=23*3*20*4
                            aa,bb,cc,dd=-A*base*mult,B*base*mult,u*Q*den*mult,v*mult
                            assert all(q.denominator==1 for q in (aa,bb,cc,dd))
                            a,b,c,d=map(int,(aa,bb,cc,dd))
                            brute=any(a<z*(c-d*z)<b for z in range(k,Q*den,step))
                            assert brute==hit(n,y)
                            anyhit|=brute
                        hits+=anyhit
                        voids+=not anyhit
                    else:
                        n=0 if X>beta else -1
                        root=Q*(beta+n)/X
                        if not 1+w<root<Q-w or 1+abs(X)*w/Q>=L:continue
                        y=first(n)
                        low=y+w*floor((root-y)/w)
                        if low==root:continue
                        assert hit(n,low) or hit(n,low+w)
                        outside+=1
    assert min(hits,voids,outside)>0
    return dict(interior_hit=hits,interior_void=voids,crossing=outside)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(forcing=force(),lines=lines()),indent=2))
