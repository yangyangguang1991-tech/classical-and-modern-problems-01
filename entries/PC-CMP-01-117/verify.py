"""Numerical tests at two kinds of representations of a seam.
No truncation of the periodic chain. No interval certification.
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
    mp.dps=88
    gamma=mp.mpf('1.5')
    tau=gamma-1/gamma
    alpha=2/tau
    d=tau/(gamma+1/gamma)
    def pieces(z,w):
        U=(0,1,-1,z+w)
        V=(0,1,-1,z-w)
        A=mul(U,V)
        prefix=mul(power(A,(m-3)//2),U)
        return prefix,mul(A,prefix)

    def calc(z,w,j=0,x=0,y=0):
        H,F=pieces(z,w)
        B=mul(F,(1,y,0,1))
        b=fixed(B)
        ell=slope(B,b)
        Q=mul(H,power(F,j))
        return z-w-1j*gamma-act(Q,b+x),slope(Q,b+x),ell

    def root(w,j=0,x=0,y=0,guess=None):
        if guess is None:
            guess=w/d+tau*1j
        return mp.findroot(lambda z:calc(z,w,j,x,y)[0],guess,
                           tol=mp.power(10,-mp.dps+13))

    def grads(z,w,j,x,y):
        E,q,ell=calc(z,w,j,x,y)
        Ez=mp.diff(lambda t:calc(t,w,j,x,y)[0],z)
        return q/Ez,ell,Ez

    def ref(w):
        z=root(w)
        q,l,_=grads(z,w,0,0,0)
        return z,q,l,mp.arg(l)/(alpha*w),-mp.arg(q)/(alpha*w)

    init=mp.pi/(alpha*(m+d))
    center=mp.findroot(lambda w:ref(w)[3],(init,init+init**3))
    z0,q0,l0,auc,p=ref(center)
    r=abs(l0)
    e=mp.mpf('1e-27')
    c=(ref(center+e)[3]-ref(center-e)[3])/(2*e)
    P=p/c
    F=pieces(z0,center)[1]
    C=-F[2]/(F[2]*fixed(F)+F[3])/(1-l0)
    kappa=-2*mp.im(C)
    d0=alpha*center*c
    assert 0<r<1 and P>0 and kappa>0 and abs(auc)<mp.mpf('1e-70')

    def seam(j):
        # Simultaneously solve the complex eigenvalue equation and both phases.
        w0=center+P/j
        guess=root(w0)
        def system(u,v,w,y):
            z=u+1j*v
            E=calc(z,w,j,0,y)[0]
            q,l,_=grads(z,w,j,0,y)
            return E.real,E.imag,mp.arg(q),mp.arg(l)
        a,b,w,y=mp.findroot(system,(guess.real,guess.imag,w0,d0*P/(j*kappa)),
                              tol=mp.mpf('1e-71'),maxsteps=18)
        z=a+1j*b
        assert w>center and 0<y<2*w
        zr,qr,lr,A,pw=ref(w)
        theta=alpha*w*A

        def local(J,x,y):
            E=calc(z,w,J,x,y)[0]
            q,l,Ez=grads(z,w,J,x,y)
            err=max(abs(E),abs(mp.arg(q)),abs(mp.arg(l)))
            zw=-mp.diff(lambda t:calc(z,t,J,x,y)[0],w)/Ez
            a,b=[],[]
            for i in range(3):
                s=[]
                for sign in (-1,1):
                    t=[w,x,y]
                    t[i]+=sign*e
                    W,X,Y=t
                    Z=root(W,J,X,Y,z)
                    Q,L,_=grads(Z,W,J,X,Y)
                    s.append((mp.arg(Q),mp.arg(L)))
                a.append((s[1][0]-s[0][0])/(2*e))
                b.append((s[1][1]-s[0][1])/(2*e))
            v=mp.lu_solve(mp.matrix([a[1:],b[1:]]),mp.matrix([-a[0],-b[0]]))
            ell=l.real
            ux=ell/(1-ell)
            uy=ell/(1-ell)**2
            # At stationarity, the Hessian divided by the first real weight.
            h=mp.matrix([a[1:],[ux*a[i]+uy*b[i] for i in (1,2)]])
            symmetry=abs(h[0,1]-h[1,0])/ell
            assert h[0,0]<0 and mp.det(h)>0
            inc=-q.real*(v.T*h*v)[0]
            return q,l,err,zw.imag,symmetry,inc,v

        Q,L,err,u,s,right,vr=local(j,0,y)
        q,l,err2,v,t,left,vl=local(j+1,y,y)
        resid=max(err,err2,abs(q/(Q*L)-1),abs(l/L-1),abs(u-v))
        assert resid<mp.mpf('1e-62') and max(s,t)<mp.mpf('1e-34')
        jump=right-left
        factor=abs(q0)*abs(lr)**j*j*j*(1-r)*d0**2/kappa
        assert jump>0 and vr[0]>0 and vl[0]>0
        # Formula for gain at seam, using the larger index side.
        shift=j+1-pw/A
        asym=abs(qr)*abs(lr)**(j+1)*theta**2/(2*kappa)*(shift**2+r/(1-r)**2)
        # Fixed-energy exact Moebius response, checked directly at j=6 below.
        H,F=pieces(zr,w)
        C=-F[2]/(F[2]*fixed(F)+F[3])/(1-lr)
        D=fixed(mul(F,(1,y,0,1)))-fixed(F)
        gain=mp.im(qr*lr**j*D/(1-C*(1-lr**j)*D))
        assert gain>0
        row=dict(j=j,w=out(w),y=out(y),index_ratio=out((w-center)*j/P),
                 offset_ratio=out((j-pw/A)*(1-r)/r),jump=out(jump),
                 jump_ratio=out(jump/factor),gain_ratio=out(gain/asym),
                 phase_error=out(resid),symmetry_error=out(max(s,t)))
        if j==6:
            with mp.workdps(115+int(-mp.log10(gain))):
                actual=mp.im(root(w,j,0,y,z)-root(w,guess=zr))
                assert actual>0
                diff=abs(actual/gain-1)
                assert diff<mp.mpf('1e-38')
                row.update(gain=out(actual),direct_error=out(diff),digits=mp.dps)
        return row

    tests=[seam(j) for j in (6,24,96,384)]
    for a,b in zip(tests,tests[1:]):
        assert mp.mpf(a['w'])>mp.mpf(b['w'])
    return dict(m=m,center=out(center),P=out(P),p=out(p),c=out(c),
                r=out(r),kappa=out(kappa),tests=tests)


if __name__=='__main__':
    print(json.dumps([check(m) for m in (21,31)],indent=2))
