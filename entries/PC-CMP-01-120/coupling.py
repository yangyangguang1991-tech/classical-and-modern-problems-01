"""Uniform coupling calculations for the two reference switching sequences.
No exponentially small differences are obtained by subtraction of rounded data.
"""
from mpmath import mp
import json
from functools import lru_cache
from pathlib import Path
from runpy import run_path
prev=run_path(str(Path(__file__).with_name('intersections.py')))
mul,power,slope,act,fixed=[prev[name] for name in ('mul','power','slope','act','fixed')]
def out(a):
    return mp.nstr(a,17)

def solve(gamma,m,keys):
    tau=gamma-1/gamma
    alpha=2/tau
    d=tau/(gamma+1/gamma)
    def mat(z,w):
        U=(0,1,-1,z+w)
        V=(0,1,-1,z-w)
        pair=mul(U,V)
        H=mul(power(pair,(m-3)//2),U)
        F=mul(pair,H)
        return H,F,V
    def E(z,w):
        H,F,V=mat(z,w)
        return z-w-1j*gamma-act(H,fixed(F))
    @lru_cache(None)
    def ref(w):
        z=mp.findroot(lambda v:E(v,w),w/d+1j*tau,tol=mp.mpf('1e-45'))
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
        t=mp.findroot(lambda u:vals(u)[1],mp.mpf('0.55'),tol=mp.mpf('1e-39'))
        assert 0<t<1
        return vals(t)[0]
    init=mp.pi/(alpha*(m+d))
    center=mp.findroot(lambda w:ref(w)[6],(init,init+init**3))
    z,a,l,C,V,q,h,p=ref(center)
    x=mp.findroot(lambda t:opt(center,t),mp.mpf('1.5'))
    eps=mp.mpf('1e-16')
    c=-(ref(center+eps)[6]-ref(center-eps)[6])/(2*eps)
    U=(x-p)/c
    W=x/c
    R=W/U
    r=abs(l)
    def Y(w,T):
        h=ref(w)[6]
        return opt(w,T)-abs(ref(w)[2])*opt(w,T+h)
    def ratio(w):
        h,p=ref(w)[6:]
        xi=mp.findroot(lambda t:Y(w,t),x,tol=mp.mpf('1e-40'))
        return xi/(xi-p)
    D=-U*(ratio(center+eps)-ratio(center-eps))/(2*eps)
    rows={}
    for k in keys:
        def equation(w):
            h,p=ref(w)[6:]
            return Y(w,p+k*h)
        guess=center-U/k
        ak=mp.findroot(equation,(guess,guess+U/k**2/3),tol=mp.mpf('1e-40'))
        assert abs(equation(ak))<mp.mpf('1e-35')
        h,p=ref(ak)[6:]
        L=k+p/h
        assert abs(L-k*R-D)<10/k
        ell=int(mp.nint(L))
        def tail(w):return Y(w,ell*ref(w)[6])
        guess=center-W/ell
        bl=mp.findroot(tail,(guess,guess+W/ell**2/3),tol=mp.mpf('1e-40'))
        assert abs(tail(bl))<mp.mpf('1e-35')
        rows[k]=dict(k=k,L=L,ell=ell,phase=L-k*R-D,scaled=k*k*(bl-ak)/(ell-L)/(U*U/W),
                     logscale=-mp.log(abs(ref(ak)[2]))/-mp.log(r))
    return dict(R=R,D=D,U=U,W=W,r=r,rows=rows)


def test():
    mp.dps=56
    keys=(16,64,256,1024)
    dg=mp.mpf('1e-7')
    cases=[]
    for gv in ('1.48','1.5','1.52'):
        g=mp.mpf(gv)
        main,hi,lo=[solve(t,21,keys) for t in (g,g+dg,g-dg)]
        dr=(hi['R']-lo['R'])/(2*dg)
        assert dr>0
        rows=[]
        for k in keys:
            data=main['rows'][k]
            dL=(hi['rows'][k]['L']-lo['rows'][k]['L'])/(2*dg)
            assert dL>0
            row=dict(k=k,ell=data['ell'],L=out(data['L']),scaled=out(data['scaled']),phase=out(data['phase']),
                     logscale=out(data['logscale']),derivative=out(dL/(dr*k)))
            if k==1024:
                assert all(abs(mp.mpf(row[t])-1)<mp.mpf('0.01') for t in ('scaled','logscale','derivative'))
            rows.append(row)
        cases.append(dict(gamma=gv,m=21,R=out(main['R']),D=out(main['D']),dR=out(dr),rows=rows))
    return cases


if __name__=='__main__':
    print(json.dumps(dict(cases=test()),indent=2))
