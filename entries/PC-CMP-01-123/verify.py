"""Two calculations of the nonlinear phase coefficient."""
from pathlib import Path
import json,runpy
from mpmath import mp
def coeff(g,B=0):
    s=1/g**2
    H=(1+s)/(1-s)
    b=2*s/(1-s**2)
    y=mp.sqrt(1+s)
    c=mp.mpf(1)/6-H**2/2
    def val(d):
        p=d/(1+d)
        return 2*p*c-2*H*p*(1-p)-mp.mpf(4)/3*p*(1-p)*(1-2*p)
    P0=B+2-b
    P2=(B+2)*c-val(-s**2)+val(-s)
    l=1/(1+y)
    H0=(1+s)*(1+s*l)
    a=(1-s)*s*l*(1-l)/H0
    T2=-a*(1-s)**2*l*l/H0-a**3/3
    X0=1+2*s/(1+s)-a
    X2=c+val(s)-T2
    assert abs(X0-(2-2*y/(H*(1+y))))<mp.mpf('1e-34')
    R=X0/(X0-P0)
    return R,-2*mp.pi**2*(R*P2-(R-1)*X2),P0,P2,X0,X2

def ideal(g,B,m):
    s=g**(-2);tau=g-1/g;H=(1+s)/(1-s)
    r=-1j/g
    def base(e):
        z=1j*(g+1/g)+tau*e
        a=(-z+mp.sqrt(z*z+4))/2
        v=mp.log(a/r)
        J=2*mp.im(mp.log((1-a*r)/(1-a*a)))
        h=(mp.pi-(m+1)*mp.im(v)-J)/e
        P=((B+2)*mp.im(v)-mp.arg((1-(a*r)**2)/(1+a*a)))/e
        def X(l):return mp.arg(-a*r*(1-a*a)*(1+(s-1j*(1-s)*e)*l)/(1+s-1j*(1-s)*e*l))/e
        l=mp.findroot(lambda u:mp.diff(X,u),mp.mpf('0.45'))
        return h,P,X(l)
    e=mp.findroot(lambda u:base(u)[0],(mp.pi/m,mp.pi/(m-1)))
    h,P,X=base(e)
    R=X/(X-P)
    der=[mp.diff(lambda u:base(u)[j],e) for j in range(3)]
    D=R+(R*der[1]-(R-1)*der[2])/der[0]
    return e,P,X,R,D,(D-R)*m**3

prev=runpy.run_path(str(Path(__file__).with_name('intersections.py')))
mul,power,slope,act=[prev[name] for name in ('mul','power','slope','act')]

def fixed(M):
    # Select the attracting root by the *larger* denominator, to avoid
    # division by a rounded zero at the repelling fixed point.
    a,b,c,d=M
    r=mp.sqrt((d-a)**2+4*b*c)
    v=max(((a-d+t*r)/(2*c) for t in (-1,1)),key=lambda z:abs(c*z+d))
    assert abs(slope(M,v))<1
    return v

def exact(gamma,B,m):
    tau=gamma-1/gamma
    alpha=2/tau
    d=tau/(gamma+1/gamma)
    def mat(z,w):
        U=(0,1,-1,z+w)
        V=(0,1,-1,z-w)
        pair=mul(U,V)
        H=mul(power(pair,(m-B-3)//2),U)
        F=mul(power(pair,(m-1)//2),U)
        return H,F,V
    def E(z,w):
        H,F,V=mat(z,w)
        return z-w-1j*gamma-act(H,fixed(F))
    from functools import lru_cache
    @lru_cache(None)
    def ref(w):
        z=mp.findroot(lambda v:E(v,w),w/d+1j*tau,tol=mp.mpf('1e-58'))
        H,F,V=mat(z,w)
        a=fixed(F)
        l=slope(F,a)
        C=-F[2]/(F[2]*a+F[3])/(1-l)
        q=slope(H,a)/mp.diff(lambda v:E(v,w),z)
        return z,a,l,C,V,q,-mp.arg(l)/(alpha*w),-mp.arg(q)/(alpha*w)
    def opt(w,x):
        z,a,l,C,V,q,h,p=ref(w)
        phase=mp.exp(-1j*alpha*w*x)
        def vals(t):
            N=mul(V,(0,1,-1,z+w-2*w*t))
            D=act(N,a)-a
            return mp.im(phase*D/(1-C*D)),mp.im(phase*slope(N,a)/(1-C*D)**2)
        t=mp.findroot(lambda u:vals(u)[1],mp.mpf('0.55'),tol=mp.mpf('1e-55'))
        assert 0<t<1
        return vals(t)[0]
    init=mp.pi/(alpha*(m+d))
    center=mp.findroot(lambda w:ref(w)[6],(init,init+init**3))
    z,a,l,C,V,q,h,p=ref(center)
    x0=coeff(gamma,B)[4]
    x=mp.findroot(lambda t:opt(center,t),(x0,x0+mp.mpf('0.01')))
    eps=mp.mpf('1e-20')
    c=-(ref(center+eps)[6]-ref(center-eps)[6])/(2*eps)
    U=(x-p)/c
    R=x/(x-p)
    def Y(w,T):
        h=ref(w)[6]
        return opt(w,T)-abs(ref(w)[2])*opt(w,T+h)
    def ratio(w):
        h,p=ref(w)[6:]
        xi=mp.findroot(lambda t:Y(w,t),(x,x+mp.mpf('0.01')),tol=mp.mpf('1e-52'))
        return xi/(xi-p)
    D=-U*(ratio(center+eps)-ratio(center-eps))/(2*eps)
    assert R>1 and c>0
    return alpha*center,p,x,R,D,(D-R)*m**3

def fmt(x):return mp.nstr(x,18)
def case(gs,B,ms):
    g=mp.mpf(gs)
    target=coeff(g,B)
    rows=[]
    for m in ms:
        y=exact(g,B,m)
        v=ideal(g,B,m)
        err=abs(v[-1]-y[-1])
        rows.append(dict(m=m,epsilon=fmt(y[0]),p=fmt(y[1]),x=fmt(y[2]),R=fmt(y[3]),
                         D=fmt(y[4]),scaled=fmt(y[5]),alternating=fmt(v[5])))
        if m==ms[-1]:
            assert err<mp.mpf('1e-17') and abs(y[-1]/target[1]-1)<mp.mpf('0.012')
    return dict(gamma=gs,B=B,Rlim=fmt(target[0]),limit=fmt(target[1]),rows=rows)

def check_identity(g,e,t):
    tau=g-1/g
    s=g**(-2)
    z=1j*(g+1/g)+tau*e
    a=(-z+mp.sqrt(z*z+4))/2
    r=-1j/g
    u=1/(1/r+tau*e*(1-t))
    v=1/(1/r+a-u)
    D=v-a
    h1=D/(1-a/(1-a*a)*D)
    l=1-t
    h2=tau*e*a*r*(1-a*a)*(1+(s-1j*(1-s)*e)*l)/(1+s-1j*(1-s)*e*l)
    assert abs(h1/h2-1)<mp.mpf('1e-60')

if __name__=='__main__':
    mp.dps=84
    cases=[case(g,0,(21,81,321)) for g in ('1.48','1.5','1.52')]+[case('1.17',2,(81,161,641))]
    for c in cases:
        for e in ('0.01','0.1','0.2'):
            for t in ('0','0.4','1'):
                check_identity(mp.mpf(c['gamma']),mp.mpf(e),mp.mpf(t))
    print(json.dumps(dict(cases=cases,identities=36),indent=2))
