"""Infinite-chain tests, arbitrary precision, not interval proofs."""
from mpmath import mp
import json

def mul(A,B):
    a,b,c,d=A
    j,k,l,m=B
    return a*j+b*l,a*k+b*m,c*j+d*l,c*k+d*m

def power(A,n):
    E=(1,0,0,1)
    while n:
        if n%2: E=mul(E,A)
        n//=2
        if n: A=mul(A,A)
    return E

def act(A,x):
    a,b,c,d=A
    return (a*x+b)/(c*x+d)

def slope(A,x):
    return 1/(A[2]*x+A[3])**2

def fixed(A):
    a,b,c,d=A
    r=mp.sqrt((d-a)**2+4*b*c)
    pts=[(a-d+j*r)/(2*c) for j in (-1,1)]
    p=min(pts,key=lambda x:abs(slope(A,x)))
    assert abs(slope(A,p))<1
    return p

def output(x):
    return mp.nstr(x,17)

def check(m):
    mp.dps=112
    gamma=mp.mpf(3)/2
    tau=gamma-1/gamma
    s=1/gamma**2
    d=(1-s)/(1+s)
    alpha=2/tau
    n=m-2
    def matrices(z,w):
        def site(h):
            return 0,1,-1,z-h
        U,V=site(-w),site(w)
        pair=mul(U,V)
        T=mul(power(pair,(n-1)//2),U)
        F=mul(pair,T)
        a=fixed(F)
        l=slope(F,a)
        return T,F,V,site,a,l
    def solver(w,which='base',j=None,t=None,guess=None):
        def eq(z):
            T,F,V,site,a,l=matrices(z,w)
            if which=='base':
                tail=a
            elif which=='left':
                tail=act(power(F,j),act(V,act(site((2*t-1)*w),a)))
            elif which=='right':
                tail=act(power(F,j),a+2*w*t)
            else:
                raise ValueError(which)
            return z-w-1j*gamma-act(T,tail)
        z=mp.findroot(eq,1j*tau+w/d if guess is None else guess,
                      tol=mp.power(10,-mp.dps+12))
        assert abs(eq(z))<mp.power(10,-mp.dps+16)
        return z,eq
    def drift(w):
        z,_=solver(w)
        return -mp.arg(matrices(z,w)[-1])/(alpha*w)
    def width(h):
        init=mp.pi/(alpha*(m+d+h))
        return mp.findroot(lambda v:drift(v)-h,(init,init+init**3),tol=mp.mpf('1e-67'))
    def ref(w):
        z,eq=solver(w)
        T,F,V,site,a,l=matrices(z,w)
        q=slope(T,a)/mp.diff(eq,z)
        p=-mp.arg(q)/(alpha*w)
        C=-F[2]/(F[2]*a+F[3])/(1-l)
        def value(x,t):
            U=site(w*(2*t-1))
            D=act(V,act(U,a))-a
            Dp=2*w*slope(mul(V,U),a)
            phase=mp.exp(-1j*alpha*w*x)/(2*alpha*w*w*s*s)
            return mp.im(phase*D/(1-C*D)),mp.im(phase*Dp/(1-C*D)**2)
        def opt(x):
            t=mp.findroot(lambda t:value(x,t)[1],mp.mpf('0.55'))
            assert 0<t<1
            return value(x,t)[0],t
        xc=mp.findroot(lambda x:opt(x)[0],mp.mpf('1.58'))
        return z,q,l,p,xc,opt
    wc=width(0)
    z,q,l,p,xc,opt=ref(wc)
    r=abs(l)
    assert 0<p<xc<2 and abs(mp.arg(l))<mp.mpf('1e-54')
    eps=mp.mpf('1e-20')
    cm=(drift(wc-eps)-drift(wc+eps))/(2*eps)
    eps2=eps/10
    c2=(drift(wc-eps2)-drift(wc+eps2))/(2*eps2)
    assert cm>0 and abs(cm/c2-1)<mp.mpf('1e-29')
    # Separate site-by-site recursion, including the energy derivative of the infinite tail.
    T,F,V,site,a,l=matrices(z,wc)
    v=a
    slope_site=1
    for i in range(m,0,-1):
        v=1/(z-(-1)**i*wc-v)
        slope_site*=v*v
    assert abs(v-a)<mp.mpf('1e-90')
    dv=0
    for _ in range(15):
        for i in range(m,0,-1):
            v=1/(z-(-1)**i*wc-v)
            dv=v*v*(dv-1)
    pn=1
    for i in range(n,0,-1):
        v=1/(z-(-1)**i*wc-v)
        dv=v*v*(dv-1)
        pn*=v*v
    err=max(abs(pn/(1-dv)/q-1),abs(slope_site/l-1),abs(z-wc-1j*gamma-v))
    assert err<mp.mpf('1e-80')
    ans=dict(m=m,n=n,center=output(wc),p=output(p),x=output(xc),t=output(opt(xc)[1]),
             rho=output(r),c=output(cm),left=output((xc-p)*mp.log(r)/cm),
             right=output(p*mp.log(r)/cm),site_error=output(err),tests=[])
    for k in (10,100,1000):
        for side,sign,shift in [('left',1,xc-p),('right',-1,p)]:
            h=sign*shift/k
            w=width(h)
            z,q,l,pp,xx,opt=ref(w)
            a=abs(h)
            if side=='left':
                j=int(mp.ceil((xx-pp)/a))+1
                val,t=opt(pp+j*a)
                leading=2*abs(q)*alpha*w*w*s*s*val
            else:
                j=int(mp.ceil(pp/a))+1
                angle=alpha*w*(j*a-pp)
                t=mp.mpf('0.15')*a
                # Exact fixed-energy expression for a single change at the end of j short blocks.
                T,F,V,site,a0,L=matrices(z,w)
                C=-F[2]/(F[2]*a0+F[3])/(1-L)
                leading=abs(q)*mp.im(mp.exp(1j*angle)*2*w*t/(1-C*(1-l**j)*2*w*t))
            assert leading>0 and 0<t<1 and (wc-w)*sign>0
            lg=mp.log(leading)+j*mp.log(abs(l))
            target=shift*mp.log(r)/cm
            row=dict(k=k,j=j,side=side,w=output(w),t=output(t),
                     scaled_index=output(abs(w-wc)*cm*j/shift),
                     scaled_log=output(abs(w-wc)*lg/target))
            if k==10:
                # Only here subtract two extremely close imaginary parts directly.
                with mp.workdps(115+int(-mp.log10(leading*abs(l)**j))):
                    z0,_=solver(w,guess=z)
                    zz,_=solver(w,side,j,t,guess=z0)
                    gain=mp.im(zz-z0)
                    assert gain>0
                    error=abs(gain/(leading*abs(l)**j)-1)
                    assert error<mp.mpf('1e-42')
                    row.update(digits=mp.dps,actual_gain=output(gain),relative_error=output(error))
            ans['tests'].append(row)
    return ans

if __name__=='__main__':
    print(json.dumps([check(m) for m in (21,31)],indent=2))
