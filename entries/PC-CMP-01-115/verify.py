"""Numerical checks of the positive-width cascade.
mpmath 1.3.0. All tails are infinite. No interval or optimality claims.
"""
import json
from mpmath import mp

def mat(A,B):
    a,b,c,d=A
    u,v,w,x=B
    return a*u+b*w,a*v+b*x,c*u+d*w,c*v+d*x

def mul(A,n):
    T=(1,0,0,1)
    while n:
        if n&1:
            T=mat(T,A)
        n//=2
        if n:
            A=mat(A,A)
    return T

def apply(A,x):
    a,b,c,d=A
    return (a*x+b)/(c*x+d)

def fixed(A):
    a,b,c,d=A
    x=mp.mpc(0,-.5)
    for _ in range(8):
        x=apply(A,x)
    # select the quadratic root nearest to the attractive iterate
    root=mp.sqrt((d-a)**2+4*b*c)
    return min([(a-d+sign*root)/(2*c) for sign in (1,-1)],key=lambda y:abs(y-x))

def derivative(A,x):
    # products of the Jacobi transformations have determinant 1
    return 1/(A[2]*x+A[3])**2

def parts(z,w,m):
    def site(h):
        return (0,1,-1,z-h)
    U,V=site(-w),site(w)
    H=mul(mat(U,V),(m-1)//2)
    F=mat(H,U)
    G=lambda t:mat(mat(F,V),site(w*(2*t-1)))
    P=lambda t:mat(H,site(w*(2*t-1)))
    return F,G,P

def ref(z,w,m):
    F,G,P=parts(z,w,m)
    a=fixed(F)
    lam=derivative(F,a)
    C=-F[2]/(F[2]*a+F[3])/(1-lam)
    return a,lam,C,F,G,P

def stationary(m,w,kind=0,drift=None,guess=None):
    # kind=0 for F, -1 for a short P, j>0 for j-1 F blocks and one long P
    # suffix fixed point derivative from complex z, done via a first-order jet
    def eq(x,y,t0,*rest):
        t=rest[0] if kind else 0
        v=rest[-1] if drift is not None else w
        z=mp.mpc(x,y)
        def mm(A,B):
            U,V=A
            X,Y=B
            return mat(U,X),tuple(a+b for a,b in zip(mat(U,Y),mat(V,X)))
        def power(A,n):
            O=((1,0,0,1),(0,0,0,0))
            while n:
                if n&1:
                    O=mm(O,A)
                n//=2
                if n:
                    A=mm(A,A)
            return O
        def site(h):
            return (0,1,-1,z-h),(0,0,0,1)
        U,V=site(-v),site(v)
        H=power(mm(U,V),(m-1)//2)
        F=mm(H,U)
        P=lambda a:mm(H,site(v*(2*a-1)))
        if kind==0:
            M=F
        elif kind<0:
            M=P(t)
        else:
            M=mm(power(F,kind),mm(V,site(v*(2*t-1))))
        T=P(t0)
        a=fixed(M[0])
        def zpart(Q,b):
            (u,r,c,d),(u1,r1,c1,d1)=Q
            return (u1*b+r1-apply(Q[0],b)*(c1*b+d1))/(c*b+d)
        l=derivative(M[0],a)
        az=zpart(M,a)/(1-l)
        f=z-v-2j-apply(T[0],a)
        p=derivative(T[0],a)
        fz=1-zpart(T,a)-p*az
        q=p/fz
        out=[mp.re(f),mp.im(f),mp.im(q)/abs(q)/v]
        if kind:
            out.append(mp.im(l)/abs(l)/v)
        if drift is not None:
            out.append(mp.arg(l)/v*3/4+drift)
        return tuple(out)
    if guess is None:
        seed=[5*w/3,mp.mpf(3)/2,mp.mpf(4)/9]
        if kind:
            seed.append(mp.mpf('0.53'))
        if drift is not None:
            seed.append(w)
    else:
        seed=guess
    solution=mp.findroot(eq,seed,tol=mp.power(10,-mp.dps+18),maxsteps=14)
    return tuple(solution)

def run(m,ks,short_test=False):
    mp.dps=110
    alpha=mp.mpf(4)/3
    def reference(w):
        x,y,t0=stationary(m,w)
        z=mp.mpc(x,y)
        return t0,z,ref(z,w,m)[1]
    def drift(w):
        return -mp.arg(reference(w)[2])/(w*alpha)
    def at_h(h):
        b=mp.pi/(alpha*(m+mp.mpf(3)/5+h))
        return stationary(m,b,drift=h)[-1]
    wc=at_h(0)
    t0,z,lam=reference(wc)
    assert 0<t0<1 and abs(mp.arg(lam))<mp.mpf('1e-32')
    def data(w):
        b,z,lam=reference(w)
        a,lam,C,F,G,P=ref(z,w,m)
        def test(x):
            phi=mp.exp(-1j*alpha*w*x)
            def spec(t):
                B=G(t)
                u=apply(B,a)-a
                A=u/(lam*(1-C*u))
                Bp=2*w*derivative(B,a)/(lam*(1-C*u)**2)
                return mp.im(phi*A)/(2*alpha*w**2/16),mp.im(phi*Bp)/(2*alpha*w**2/16)
            t=mp.findroot(lambda t:spec(t)[1],mp.mpf('0.54'),tol=mp.mpf('1e-39'))
            return spec(t)[0],t
        def balance(x,h):
            return test(x)[0]-abs(lam)*test(x+h)[0]
        return test,balance
    test,balance=data(wc)
    xc=mp.findroot(lambda x:test(x)[0],mp.mpf('1.37'),tol=mp.mpf('1e-35'))
    tc=test(xc)[1]
    assert 0<tc<1 and 1<xc<2
    delta=mp.mpf('1e-19')
    c=(drift(wc-delta)-drift(wc+delta))/(2*delta)
    assert c>0
    # Compare cross-ratio linearization with site-by-site recursion
    a,lam,C,F,G,P=ref(z,wc,m)
    u=apply(G(tc),a)-a
    x=a+u
    for _ in range(2):
        for j in range(m,0,-1):
            x=1/(z-wc*(-1)**j-x)
    error=abs((x-a)/(lam**2*u/(1-C*(1-lam**2)*u))-1)
    assert error<mp.mpf('1e-12')
    def cleanup(q):
        return mp.nstr(q,16)
    info=dict(m=m,center=cleanup(wc),t0=cleanup(t0),rho=cleanup(abs(lam)),xc=cleanup(xc),tc=cleanup(tc),
              drift_speed=cleanup(c),spacing=cleanup(xc/c),cross_ratio_error=cleanup(error),tests=[])
    right=[]
    for delta_text in ('1e-7','1e-9','1e-11'):
        step=mp.mpf(delta_text)
        ww=wc+step
        root=stationary(m,ww)
        u,v,tt,tail=stationary(m,ww,kind=-1,guess=(*root,0))
        a_right=(v-root[1])/step**2
        assert 0<tail<1 and 0<tt<1 and a_right>0
        right.append(dict(delta=delta_text,tail_t=cleanup(tail),gain_over_delta_squared=cleanup(a_right)))
    assert abs(mp.mpf(right[-2]['gain_over_delta_squared'])/a_right-1)<mp.mpf('1e-6')
    info['right']=right
    for k in ks:
        # solve the asymptotic branch equation using the analytic drift, not an expansion of w
        def diffw(w):
            h=drift(w)
            test,balance=data(w)
            return balance(k*h,h)
        w=mp.findroot(diffw,(at_h(xc/k),at_h((xc+.01)/k)),tol=mp.mpf('1e-34'))
        h=drift(w)
        assert h>0 and w<wc
        info['tests'].append(dict(k=k,w=cleanup(w),x=cleanup(k*h),distance_scaled=cleanup((wc-w)*k*c/xc)))
    if short_test:
        # Direct stationary branches. Compare true heights at two test points, not the predicted crossing.
        # Geometric scaling in k avoids using polynomial floating residuals as evidence of equality.
        checks=[]
        k=5
        for dx in ('-0.003','0.003'):
            w=at_h((xc+mp.mpf(dx))/k)
            b,zz,L=reference(w)
            r=abs(L)
            test,bal=data(w)
            h=drift(w)
            # determine q by differentiating the determinant at the fixed-tail root
            def f(z):
                a,LL,C,F,G,P=ref(z,w,m)
                return z-w-2j-apply(P(b),a)
            a,LL,C,F,G,P=ref(zz,w,m)
            q=mp.re(derivative(P(b),a)/mp.diff(f,zz))
            vals=[test(j*h) for j in (k,k+1)]
            mp.dps=int((k+3)*m*mp.log10(4))+75
            b1,zz1,L1=reference(w)
            for j,(val,t) in zip((k,k+1),vals):
                xx,yy,a0,at=stationary(m,w,kind=j,guess=(zz1.real,zz1.imag,b1,t))
                assert 0<a0<1 and 0<at<1
                exact=(yy-mp.im(zz1))/(q*2*alpha*w**2/16*r**j)
                assert abs(exact-val)<mp.mpf('1e-10')
                checks.append(dict(j=j,dx=dx,scaled_gain=cleanup(exact),predicted=cleanup(val),
                                   error=cleanup(abs(exact-val)),t=cleanup(at),w=cleanup(w)))
            gain=mp.mpf(checks[-2]['scaled_gain'])-r*mp.mpf(checks[-1]['scaled_gain'])
            assert mp.sign(gain)==mp.sign(mp.mpf(dx))
            mp.dps=110
        info['direct']=checks
    return info

if __name__=='__main__':
    print(json.dumps([run(31,(5,12,50,200,1000),True),run(41,(6,50,500))],indent=2))
