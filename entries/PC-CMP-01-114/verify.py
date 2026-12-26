"""Frozen one-window trial arms at exact numerical crossings, gamma=2.
The two roots have separate real parts. The period-two tails are not truncated.
"""
from mpmath import mp
import json


def response(z,w,v):
    # Unseen tail begins with -w, +w. Compute both phases and derivatives.
    a=z*z-w*w
    s=mp.sqrt(1-4/a)
    c=(1-s)/2
    Y=[None]*len(v)
    periodic=[]
    for sign in (-1,1):
        y=z+sign*w
        periodic.append((y*c,c-2*z*y/(a*a*s),sign*c+2*w*y/(a*a*s)))
    m,dz,dw=periodic[0]
    for j in reversed(range(1,len(v))):
        m=1/(z-w*v[j]-m)
        dz=-m*m*(1-dz)
        dw=m*m*(v[j]+dw)
        Y[j]=(m,dz,dw)
    return z-w-2j-m,1-dz,-1-dw,Y,periodic


def solve(w,v):
    z=mp.mpc(5*w/3,'1.5')
    for _ in range(22):
        f,dz,dw,Y,P=response(z,w,v)
        if abs(f)<128*mp.eps:
            slope=-dw/dz
            def deriv(row):
                m,dm,wm=row
                return m,(dm*slope+wm)/m
            return z,slope,[None]+list(map(deriv,Y[1:]))+list(map(deriv,P)),abs(f)
        z-=f/dz
    raise ArithmeticError('root convergence')


def trial(n):
    mp.dps=n+86
    alpha=mp.mpf(4)/3
    d=mp.mpf(3)/5
    b=mp.mpf(8)/15
    tc=mp.sqrt(5)/(2+mp.sqrt(5))
    uc=2*d*tc
    R=[(-1)**j for j in range(n)]+[2*tc-1]
    L=R[:]
    L[-2:]=[-1,1]
    def width(x):
        return mp.pi/(alpha*(n+b+d-x))
    def eq(x):
        w=width(x)
        return mp.im(solve(w,L)[0]-solve(w,R)[0])*4**n/w**2
    u=mp.findroot(eq,(uc,uc+10/n),tol=mp.mpf('1e-45'),maxsteps=24)
    w=width(u)
    zl,dl,al,rl=solve(w,L)
    zr,dr,ar,rr=solve(w,R)
    delta=zl-zr
    prod=mp.mpc(1)
    logder=mp.mpc(0)
    D=mp.mpc(1)
    Dp=mp.mpc(0)
    W=[mp.mpc(0)]*(n+2)
    factors=[]
    terms=[]
    for j in range(1,n+1):
        prod*=al[j][0]*ar[j][0]
        ell=al[j][1]+ar[j][1]
        logder+=ell
        D+=prod
        Dp+=prod*logder
        terms.append(prod*w*(L[j]-R[j]))
        factors.append(ell)
    for j in range(n,0,-1):
        W[j]=W[j+1]+terms[j-1]
    # D has an infinite tail with two alternating factors u0,u1.
    u0,u1=[al[j][0]*ar[j][0] for j in (n+1,n+2)]
    l0,l1=[al[j][1]+ar[j][1] for j in (n+1,n+2)]
    q=u0*u1
    tail=prod*(u0+q)/(1-q)
    D+=tail
    Dp+=tail*(logder+(u0*l0+q*(l0+l1))/(u0+q)+q*(l0+l1)/(1-q))
    pred=delta/w+(sum(e*x for e,x in zip(factors,W[1:]))-delta*Dp)/D
    H=sum(map(abs,W))
    err=max(abs(pred/(dl-dr)-1),abs(W[1]/(D*delta)-1))
    ratio=mp.im(dl-dr)/(H*mp.mpf(5)/4*alpha)
    assert err<mp.mpf('1e-48') and abs(eq(u))<mp.mpf('1e-42')
    assert mp.im(dl-dr)>0 and mp.re(delta)>0 and 0.8<ratio<1.2
    return dict(n=n,dps=mp.dps,**{k:mp.nstr(y,17) for k,y in dict(
        phase=u,width=w,real_gap=mp.re(delta),slope_gap=mp.im(dl-dr),
        slope_ratio=ratio,relative_error=err,scaled_height_error=abs(eq(u)),
        root_error=max(rl,rr)).items()})


if __name__=='__main__':
    print(json.dumps([trial(n) for n in (31,51,81,121,181)],indent=2))
