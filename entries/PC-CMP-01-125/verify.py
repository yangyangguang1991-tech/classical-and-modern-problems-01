"""Exact clipping tests and numerical comparison of the density integral."""
from fractions import Fraction as Q
from math import log, log1p, sqrt, pi, cos, expm1
import json
from functools import lru_cache


def clip(poly,fun):
    out=[]
    for x,y in zip(poly,poly[1:]+poly[:1]):
        f,g=fun(*x),fun(*y)
        if f>=0:out.append(x)
        if (f>=0)!=(g>=0):
            t=f/(f-g)
            out.append((x[0]+t*(y[0]-x[0]),x[1]+t*(y[1]-x[1])))
    return out


def area(poly):
    if len(poly)<3:return Q(0)
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1])))/2


def raw(a,b,q,m,n,p,poly=None):
    # Physical coordinates of the two endpoints and the determinant-m*n point.
    h=q-1
    def ordinate(t,r):
        left=-t
        right=-r/q
        xi=left+p*(right-left)-m*n/h
        y=1+p*h
        assert (right-left)*(y-1)-h*(xi-left)==m*n
        return -xi*y
    if poly is None:poly=[(a,a),(b,a),(b,b),(a,b)]
    return clip(clip(poly,lambda t,r:ordinate(t,r)-a),lambda t,r:b-ordinate(t,r))


def hinge(a,b,q,m,n,p):
    h=q-1
    u,v=1-p,p/q
    shift=Q(m*n,h)
    L=b-a
    def below(x):
        d=x/(1+p*h)-shift-(u+v)*a
        plus=lambda z:max(Q(0),z)**2
        return (plus(d)-plus(d-u*L)-plus(d-v*L)+plus(d-u*L-v*L))/(2*u*v)
    return below(b)-below(a)


def rectangles():
    windows=[(-Q(1,2),Q(1,2)),(Q(1),Q(2)),(Q(25,8),Q(4))]
    return windows+[(-b,-a) for a,b in windows]


def exact():
    data=[]; count=overlaps=positive=0
    for a,b in rectangles():
        R=max(b,-a); L=b-a
        K=R/2
        assert L-1+(max(K-1,0)**2)/(4*K)==0
        for q in (Q(19,10),Q(2),Q(201,100),Q(101,50),Q(7,3),Q(4)):
            totals=Q(0)
            h=q-1
            for p in [Q(i,32) for i in range(1,32)]+[Q(1,1024),Q(1,128)]:
                for m in (1,2,3):
                    for n in (-2,-1,1,2):
                        poly=raw(a,b,q,m,n,p)
                        x=area(poly)
                        assert x==hinge(a,b,q,m,n,p)
                        D=h*h/q
                        maxdet=h*(L+R*D*p*(1-p))/(1+h*p)
                        if m*abs(n)>=maxdet or q<=2:assert x==0
                        if q<=Q(101,50):
                            if m*abs(n)>1:assert x==0
                            if x:assert p<Q(1,2)
                        if x:positive+=1
                        count+=1
                        totals+=x
                if q<=Q(101,50):
                    both=raw(a,b,q,1,-1,1-p,raw(a,b,q,1,1,p))
                    assert area(both)==0
                    overlaps+=1
            if q>2:assert totals>0
            data.append([str(a),str(b),str(q),str(totals)])
    assert [x[-1] for x in data[:18]]==[x[-1] for x in data[18:]]
    return dict(areas=count,nonzero=positive,overlap_tests=overlaps,totals=data)


@lru_cache(None)
def gauss(n):
    def evaluate(x):
        a,b=1.,x
        for k in range(2,n+1):a,b=b,((2*k-1)*x*b-(k-1)*a)/k
        return b,n*(a-x*b)/(1-x*x)
    ans=[]
    for i in range(1,n+1):
        x=cos(pi*(i-.25)/(n+.5))
        for j in range(12):
            y,d=evaluate(x); dx=y/d; x-=dx
            if abs(dx)<1e-15:break
        _,d=evaluate(x)
        ans.append((x,2/((1-x*x)*d*d)))
    assert abs(sum(w for _,w in ans)-2)<1e-13
    return ans


def quad(f,a,b,n):
    return (b-a)/2*sum(w*f(a+(b-a)*((x+1)/2)) for x,w in gauss(n))


def loss(r,case,n):
    # Absolute integral over p before division by L*zeta(2).
    increments=2*expm1(r)
    h=1+increments
    q=2+increments
    # Changes evaluated without subtracting two nearly equal numbers.
    diffD=increments*(1-1/(2*q))
    a,b=map(float,rectangles()[case])
    L=b-a
    if case==2:
        K=2+b*diffD
        peak=increments/h+(b*diffD)*(1-1/(2*K))/4
        pc=(K-1)/(2*K)
        scale=sqrt(peak/K)
        def f(x):
            p=pc+scale*x
            H=peak*(1-x*x)/(1+h*p)
            assert H/(1-p)<L and q*H/p<L
            return q*H*H/(2*p*(1-p))
        return scale*quad(f,-1.,1.,n)
    ans=0.
    delta=increments/h
    for c in (b,-a):
        K=c*(.5+diffD)
        d=1-c/2-c*diffD
        end=2*delta/(d+sqrt(d*d+4*K*delta))
        # At cut, the intercept in Y reaches the far window edge.
        z=d+L/q
        cut=2*delta/(z+sqrt(z*z+4*(K+h*L/q)*delta))
        assert 0<cut<end<.5
        def H(p):return (delta-d*p-K*p*p)/(1+h*p)
        def f(p):return (L*H(p)-L*L*p/(2*q))/(1-p)
        def g(t):
            p=cut*__import__('math').exp(t)
            return q*H(p)**2/(2*(1-p))
        ans+=quad(f,0.,cut,n)+quad(g,0.,log(end/cut),n)
    return ans


def predictions(case):
    if case==0:return 4/3*(2*log1p(1/(2*.75))),3
    if case==1:return 2/3,3
    p0=.25;mu=2+(1-1/4)*4*1.5/4
    return 32*mu**2.5/(105*p0*(1-p0)*(1+p0)**2*sqrt(2)),3.5


def experiment():
    data=[]
    for k,label in enumerate(('endpoint','critical','interior')):
        c,p=predictions(k)
        rows=[]
        for exponent in (4,8,16,24):
            tau=10.**(-exponent)
            def estimate(n):
                # r=tau*t^2 removes the square-root behavior of the width.
                x=quad(lambda t:loss(tau*t*t,k,n)*2*tau*t,0.,1.,n)
                return x/(c*tau**p*(log(1/tau) if k==1 else 1))
            r1,r2=estimate(40),estimate(64)
            assert abs(r1-r2)<1e-8,(k,r1,r2)
            rows.append([exponent,round(r2,7)])
        assert abs(rows[-1][1]-1)<(.1 if k==1 else 1e-5)
        data.append(dict(case=label,coefficient_times_Z=round(c,8),ratios=rows))
    return data


if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(geometry=exact(),asymptotics=experiment()),indent=2))
