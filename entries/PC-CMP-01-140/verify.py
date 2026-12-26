"""Rational basis and row tests uniform in the short width."""
from fractions import Fraction as F
from itertools import product
import json


def change():
    tests=ok=positive=negative=0
    for w,b,c,d,l,e in product([1000003,4000037],[1,3,5,6],[0,1,7,64,99],
                                [-400,-80,-30,-5,-1,0,1], [1,3,5,50,100,200,251], [1,5,9]):
        h=F(b,10)
        x=h/w
        A=F(c,w)
        beta=h+x*d
        lam=1-F(l,w)
        P=lam*(1+beta-h*lam)
        R=(1-lam)*(1+beta+h*(1-lam))
        tests+=1
        if P<1-A or R<A:
            continue
        ok+=1
        assert beta>=h-2*h*(1-lam) and 1-lam<=F(252,w)
        assert h*(1-F(504,w))<=beta<=h+x
        y0=d+(1-d)*F(e,10)
        y1=(1+beta)/x-w*lam
        x0=(x*y0-beta)/w
        x1=(x*y1-1-beta)/w
        a=(y0-d)/w
        theta=1-lam-a
        X,W=x1-x0,y1-y0
        assert (X,W)==(theta*x,1/x+w*theta)
        assert x*W-X*w==1 and w<W<2/x and abs(X)*W<=F(506,w)
        p=X*y0-W*x0
        assert p==1+theta*beta-a
        if X>0:
            positive+=1
            assert not X*W*(1-504/W)<=p%1<=X*(W+1)
        if X<0:
            negative+=1
    assert min(positive,negative)>0
    return dict(tests=tests,retained=ok,positive=positive,negative=negative)


def first():
    # Each selected d lies in the reindexed unit interval, test the first two points.
    tests=passed=neg=0
    for w,c,H in product((1000003,3000017),(0,1,27,64,500,2000),(-311,-12,-1,0,1,12,311)):
        delta=F(1,w)
        A=c*delta
        B=1-A
        H=F(H,10000)
        top=1+delta
        lower=H*top-A/top
        for length,j in product([delta/2,F(1,20),F(1,4),F(2,3),1-2*delta,
                                 1-delta,1-delta/2,1-delta/10,1],
                                [delta/10,delta/2,delta,2*delta,F(1,10),F(1,2),1-delta/10]):
            d=lower+length
            tests+=1
            z=top-j
            a=z*(d-H*z)
            b=(1+z)*(d-H*(1+z))
            neg+=d<=0
            if -A<a<B or -A<b<B:
                continue
            assert a>=B and d>0 and B/top+H*top<=d<=lower+1 and j<=2*delta
            passed+=1
    assert min(passed,neg)>0
    return dict(tests=tests,passed=passed,negative_labels=neg)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(basis=change(),first=first()),indent=2))
