"""Rational row and basis tests for the one-sided endpoint."""
import json
from fractions import Fraction as F
from math import floor,ceil


def force():
    hits=0
    for A in [F(1,100),F(1,5),F(1,2),F(4,5),F(99,100),F(1)]:
        B=1-A
        W=1000/(A*B) if B else 10000
        for h in [F(1,31),F(1,4),F(2,5),F(1,2)]:
            if h>F(2,5) and B==0: continue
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


def switch():
    left=right=0
    for w in (10001,27318,1000000):
        for h in (F(1,31),F(1,5),F(1,3),F(2,5),F(3,5)):
            x=h/w
            for j in range(1,8):
                b=F(j,8)
                beta=h+x*b
                for k in range(1,11):
                    y0=b+(1-b)*k/10
                    a=(y0-b)/w
                    for i in range(1,17):
                        lam=1-F(i,16*w)
                        if lam*(1+beta-lam*h)<1:continue
                        y1=(1+beta)/x-lam*w
                        xi0=(x*y0-beta)/w
                        xi1=(x*y1-1-beta)/w
                        xp,wp=xi1-xi0,y1-y0
                        theta=1-lam-a
                        if xp==0:continue
                        assert xp==theta*x and wp==1/x+theta*w and x*wp-xp*w==1
                        assert w<wp<2/x and abs(xp)*wp<F(3,w)
                        D=xp*y0-wp*xi0
                        assert D==1+theta*beta-a
                        if xp>0:
                            assert not xp*wp<=D%1<=xp*wp+xp
                            right+=1
                        else:left+=1
                        # Independently search the actual adjacent lines of v'.
                        # Their parameters are obtained from P0+j*v and step v'.
                        Q=8/abs(xp)
                        def hit(j):
                            yy=y0+j*w
                            xx=xi0+j*x
                            d=xp*yy-wp*xx
                            candidates=[floor((1-yy)/wp)+1,ceil((d/xp-yy)/wp)-1,
                                        floor((d/xp-yy)/wp)+1]
                            return any(1<yy+t*wp<Q and 0<-(yy+t*wp)*(xx+t*xp)<1 for t in candidates)
                        assert any(hit(j) for j in range(-2,4))
    assert min(left,right)>0
    return dict(negative=left,positive=right)


def endpoint():
    count=escaped=0
    for w in [10001,20000,118477]:
        t=1+F(1,w)
        for H in [F(-1,32),F(-1,40000),F(0),F(1,32)]:
            for j in range(17):
                d=H*t+1-F(j,8*w)
                for k in range(17):
                    z=t-F(k,8*w)
                    if 0<z*(d-H*z)<1: continue
                    assert 1/t+H*t<=d<=1+H*t and t-z<=F(2,w)
                    escaped+=1
            for j in range(13):
                d=H*t+1-F(j,13)
                for k in range(1,13):
                    z=F(1,w)+F(k,12)
                    if d<=0:
                        assert 0<(z+1)*(d-H*(z+1))<1
                    elif not 0<z*(d-H*z)<1:
                        assert 1/t+H*t<=d<=1+H*t and t-z<=F(2,w)
                    count+=1
    return dict(interior=count,boundary=escaped)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(hits=force(),basis=switch(),one_sided=endpoint()),indent=2))
