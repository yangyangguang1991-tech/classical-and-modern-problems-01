"""Infinite-tail phase intersections and coefficient tests at gamma=3/2.
Tests of asymptotic expansions at finite parameters, not interval bounds.
"""
from mpmath import mp
import json


def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def power(M,n):
    X=(1,0,0,1)
    while n:
        if n%2:
            X=mul(X,M)
        n//=2
        if n:
            M=mul(M,M)
    return X


def slope(M,v):
    return 1/(M[2]*v+M[3])**2


def act(M,v):
    return (M[0]*v+M[1])/(M[2]*v+M[3])


def fixed(M):
    a,b,c,d=M
    r=mp.sqrt((d-a)**2+4*b*c)
    v=min(((a-d+t*r)/(2*c) for t in (-1,1)),key=lambda z:abs(slope(M,z)))
    assert abs(slope(M,v))<1
    return v


def out(x):
    return mp.nstr(x,17)


def check(m):
    mp.dps=76
    gamma=mp.mpf('1.5')
    tau=gamma-1/gamma
    alpha=2/tau
    d=tau/(gamma+1/gamma)
    s=1/gamma**2
    def mat(z,w):
        U=(0,1,-1,z+w)
        V=(0,1,-1,z-w)
        pair=mul(U,V)
        H=mul(power(pair,(m-3)//2),U)
        F=mul(pair,H)
        a=fixed(F)
        l=slope(F,a)
        C=-F[2]/(F[2]*a+F[3])/(1-l)
        return H,F,V,a,l,C

    def E(z,w):
        H,F,V,a,l,C=mat(z,w)
        return z-w-1j*gamma-act(H,a)

    def ref(w):
        z=mp.findroot(lambda v:E(v,w),w/d+1j*tau,tol=mp.power(10,-mp.dps+12))
        H,F,V,a,l,C=mat(z,w)
        q=slope(H,a)/mp.diff(lambda v:E(v,w),z)
        return z,q,abs(l),-mp.arg(l)/(alpha*w),-mp.arg(q)/(alpha*w)

    def A(z,w,t):
        H,F,V,a,l,C=mat(z,w)
        D=act(mul(V,(0,1,-1,z+w-2*w*t)),a)-a
        return D/(1-C*D)

    def opt(z,w,x):
        H,F,V,a,l,C=mat(z,w)
        phase=mp.exp(-1j*alpha*w*x)
        def vals(t):
            N=mul(V,(0,1,-1,z+w-2*w*t))
            D=act(N,a)-a
            val=mp.im(phase*D/(1-C*D))
            grad=mp.im(phase*slope(N,a)/(1-C*D)**2)
            return val,grad
        t=mp.findroot(lambda u:vals(u)[1],mp.mpf('0.55'),tol=mp.power(10,-mp.dps+13))
        return vals(t)[0],t

    def diffb(w,j,first,zv=None):
        if zv is None:
            z,q,r,h,p=ref(w)
        else:
            z=zv
            l=mat(z,w)[4]
            h=-mp.arg(l)/(alpha*w)
            r=abs(l)
            p=0
        x=j*h+(p if first else 0)
        return opt(z,w,x)[0]-r*opt(z,w,x+h)[0]

    init=mp.pi/(alpha*(m+d))
    wc=mp.findroot(lambda w:ref(w)[3],(init,init+init**3))
    z0,q0,r,_,p=ref(wc)
    xc=mp.findroot(lambda x:opt(z0,wc,x)[0],mp.mpf('1.5'))
    c=-mp.diff(lambda w:ref(w)[3],wc)
    beta=mp.im(mp.diff(lambda z:mat(z,wc)[4],z0)/mat(z0,wc)[4])
    D=-q0*mp.exp(-1j*alpha*wc*(xc-p))*A(z0,wc,opt(z0,wc,xc)[1])
    assert D.real>0 and abs(D.imag/D.real)<mp.mpf('1e-58') and beta>0
    eta=beta*D.real/(alpha*wc*c)
    U=(xc-p)/c
    W=xc/c
    result=dict(m=m,center=out(wc),r=out(r),U=out(U),W=out(W),beta=out(beta),
                D=out(D.real),eta=out(eta),rows=[])
    def seam(j,first):
        function=lambda w:diffb(w,j,first)
        near=wc-(U if first else W)/j
        x=mp.findroot(function,(near,near+(wc-near)/(2*j)),tol=mp.mpf('1e-55'))
        assert abs(function(x))<mp.mpf('1e-48')
        dw=mp.mpf('1e-23')
        derivative=(function(x+dw)-function(x-dw))/(2*dw)
        assert derivative<0
        return x,derivative

    def coeff(w,k):
        z,q,rho,h,pw=ref(w)
        H,F,V,a,l,C=mat(z,w)
        x=pw+k*h
        _,t=opt(z,w,x)
        assert 0<t<1
        R=q*(l/rho)**k*A(z,w,t)
        def P(v):
            HH,_,_,aa,_,_=mat(v,w)
            return slope(HH,aa)*A(v,w,t)
        Ln=-H[2]/(H[2]*a+H[3])
        B=k*mp.diff(lambda v:mat(v,w)[4],z)/l+mp.diff(P,z)/P(z)
        B-=mp.diff(lambda v:E(v,w),z,2)/(2*mp.diff(lambda v:E(v,w),z))
        B+=(Ln-C)/q
        return R,mp.im(R**2*B),t

    def direct(w,j,t):
        # Matrix powers at the actual new energy, with the reference tail after one long segment.
        z=ref(w)[0]
        def eq(v):
            H,F,V,a,l,C=mat(v,w)
            N=mul(mul(H,power(F,j)),mul(V,(0,1,-1,v+w-2*w*t)))
            return v-w-1j*gamma-act(N,a)
        return mp.findroot(eq,z,tol=mp.power(10,-mp.dps+12))

    for k in (4,16,64,256):
        a,da=seam(k,True)
        za,qa,ra,ha,pa=ref(a)
        l=int(mp.nint(k+pa/ha))
        b,db=seam(l,False)
        zb,qb,rb,hb,pb=ref(b)
        R,d2,t=coeff(a,k)
        Rp,d2p,tp=coeff(a,k+1)
        S=-(d2-ra**2*d2p)/(abs(qa)*da)
        Rb,_,tb=coeff(b,k)
        eps=mp.mpf('1e-19')
        T=-(diffb(b,l,False,zb+eps*Rb)-diffb(b,l,False,zb-eps*Rb))/(2*eps*db)
        assert S>0 and T>0 and l>k and a<wc and b<wc
        row=dict(k=k,l=l,a=out(a),b=out(b),first_ratio=out(k*(wc-a)/U),
                 tail_ratio=out(l*(wc-b)/W),shift1=out(S/((1+r)*eta)),shift2=out(T/eta),
                 log10_scale=out(k*mp.log10(ra)))
        if k==4:
            # Recompute at high precision before any close subtractions.
            with mp.workdps(175):
                z,q,rr,_,_=ref(a)
                R,d2,t=coeff(a,k)
                Rp,d2p,tp=coeff(a,k+1)
                e1=mp.im(direct(a,k,t)-z-rr**k*R)/(rr**(2*k)*d2)-1
                e2=mp.im(direct(a,k+1,tp)-z-rr**(k+1)*Rp)/(rr**(2*k+2)*d2p)-1
                zb,qb,rb,_,_=ref(b)
                rbk=rb**k
                _,_,tb=coeff(b,k)
                zn=direct(b,k,tb)
                change=diffb(b,l,False,zn)-diffb(b,l,False,zb)
                e3=-change/(db*rbk*T)-1
                assert max(abs(e1),abs(e2),abs(e3))<mp.mpf('1e-21')
                row.update(direct_error=out(max(abs(e1),abs(e2))),tail_error=out(abs(e3)))
        result['rows'].append(row)
    return result


def crossing():
    # Tune the two leading phase equalities at a separation of order rho^4.
    m=21
    k,l=4,16
    mp.dps=100
    def pieces(z,w):
        U=(0,1,-1,z+w)
        V=(0,1,-1,z-w)
        A=mul(U,V)
        H=mul(power(A,(m-3)//2),U)
        F=mul(A,H)
        return H,F,V
    def base(z,w,g):
        H,F,V=pieces(z,w)
        return z-w-1j*g-act(H,fixed(F))
    def tune(w,g):
        tau=g-1/g
        alpha=2/tau
        z=mp.findroot(lambda z:base(z,w,g),w*(g+1/g)/tau+1j*tau)
        H,F,V=pieces(z,w)
        a=fixed(F)
        lam=slope(F,a)
        C=-F[2]/(F[2]*a+F[3])/(1-lam)
        q=slope(H,a)/mp.diff(lambda t:base(t,w,g),z)
        p=-mp.arg(q)/(alpha*w)
        h=-mp.arg(lam)/(alpha*w)
        def benefit(j):
            phase=mp.exp(-1j*alpha*w*(p+j*h))
            def values(t):
                N=mul(V,(0,1,-1,z+w-2*w*t))
                D=act(N,a)-a
                return mp.im(phase*D/(1-C*D)),mp.im(phase*slope(N,a)/(1-C*D)**2)
            t=mp.findroot(lambda u:values(u)[1],mp.mpf('0.55'))
            return values(t)[0]
        return benefit(k)-abs(lam)*benefit(k+1),(l-k)*h-p-mp.mpf('1e-5')*abs(lam)**k
    a,g=mp.findroot(tune,(mp.mpf('0.064895'),mp.mpf('1.5')),tol=mp.mpf('1e-87'))
    assert max(map(abs,tune(a,g)))<mp.mpf('1e-81')
    mp.dps=134
    tau=g-1/g
    z0=mp.findroot(lambda z:base(z,a,g),a*(g+1/g)/tau+1j*tau)
    F=pieces(z0,a)[1]
    rho=abs(slope(F,fixed(F)))
    step=rho**4*mp.mpf('5e-9')
    guesses={}
    def solve(w,i,j):
        def data(z,t,u,x):
            H,F,V=pieces(z,x)
            A=mul(mul(H,power(F,i)),mul(V,(0,1,-1,z+x-2*x*t)))
            B=mul(power(F,j),mul(V,(0,1,-1,z+x-2*x*u)))
            b=fixed(B)
            return z-x-1j*g-act(A,b),slope(A,b),slope(B,b)
        def system(r,v,t,u):
            z=r+1j*v
            err,q,L=data(z,t,u,w)
            ez=mp.diff(lambda y:data(y,t,u,w)[0],z)
            return err.real,err.imag,mp.arg(q/ez),mp.arg(L)
        with mp.workdps(135):
            guess=guesses.get((i,j),(z0.real,z0.imag,mp.mpf('0.53'),mp.mpf('0.54')))
            r,v,t,u=mp.findroot(system,guess,tol=mp.mpf('1e-121'),maxsteps=15)
            guesses[i,j]=(r,v,t,u)
            assert 0<t<1 and 0<u<1
            z=r+1j*v
            err=max(map(abs,system(r,v,t,u)))
            assert err<mp.mpf('1e-114')
            zw=-mp.diff(lambda x:data(z,t,u,x)[0],w)/mp.diff(lambda y:data(y,t,u,w)[0],z)
        zz=mp.findroot(lambda x:data(x,t,u,w)[0],z,tol=mp.power(10,-mp.dps+10))
        return zz.imag,zw.imag,err,t,u
    mp.dps=291
    w=a
    for count in range(5):
        left=solve(w,k,l)
        right=solve(w,k+1,l+1)
        assert right[1]>left[1]
        w-=(right[0]-left[0])/(right[1]-left[1])
    left=solve(w,k,l)
    right=solve(w,k+1,l+1)
    mid1=solve(w,k,l+1)
    mid2=solve(w,k+1,l)
    gap1=left[0]-mid1[0]
    gap2=right[0]-mid2[0]
    assert min(gap1,gap2)>0
    rel=abs((right[0]-left[0])/min(gap1,gap2))
    assert rel<mp.mpf('1e-20')
    assert a<w<a+step*3
    gtxt,wtxt=mp.nstr(g,270),mp.nstr(w,263)
    # Re-read the actual decimal strings and evaluate a different expression
    # for the self energy by passing the tail through each segment separately.
    with mp.workdps(355):
        gg,ww=mp.mpf(gtxt),mp.mpf(wtxt)
        def projected(i,j):
            rr,ii,t,u=guesses[i,j]
            def equation(zz):
                H,F,V=pieces(zz,ww)
                end=lambda x:mul(V,(0,1,-1,zz+ww-2*ww*x))
                tail=fixed(mul(power(F,j),end(u)))
                entrance=act(end(t),tail)
                for _ in range(i):
                    entrance=act(F,entrance)
                return zz-ww-1j*gg-act(H,entrance)
            z=mp.findroot(equation,rr+1j*ii,tol=mp.mpf('1e-337'))
            assert abs(equation(z))<mp.mpf('1e-327')
            return z.imag
        A,B,C,D=[projected(i,j) for i,j in ((k,l),(k+1,l+1),(k,l+1),(k+1,l))]
        saved=max(abs(A-B)/min(gap1,gap2),abs((A-C)/gap1-1),abs((B-D)/gap2-1))
        assert saved<mp.mpf('1e-65') and A>C and B>D
    return dict(m=m,k=k,l=l,gamma=gtxt,a=mp.nstr(a,104),w=wtxt,readback_error=out(saved),
                shift=out(w-a),gap1=out(gap1),gap2=out(gap2),slope_jump=out(right[1]-left[1]),
                equality_error=out(rel),phase_error=out(max(t[2] for t in (left,right,mid1,mid2))),
                settings=[[out(x[3]),out(x[4])] for x in (left,right,mid1,mid2)])


if __name__=='__main__':
    print(json.dumps(dict(coefficients=[check(m) for m in (21,31)],crossing=crossing()),indent=2))
