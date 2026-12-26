"""Compare signed near coincidences of two analytic reference sequences.
Finite-precision checks of the reference expansion only. Requires mpmath 1.3.
"""
from pathlib import Path
from runpy import run_path
import json
from fractions import Fraction
from math import gcd
from mpmath import mp
solve=run_path(str(Path(__file__).with_name('coupling.py')))['solve']

def sample(g):
    m=21
    gamma=mp.mpf(g)
    initial=solve(gamma,m,[])
    R,D=initial['R'],initial['D']
    A=initial['U']**2/initial['W']
    picks={}
    for k in range(128,32769):
        y=k*R+D
        d=mp.nint(y)-y
        sign=1 if d>0 else -1
        if sign not in picks or abs(k*d)<picks[sign][0]:
            picks[sign]=(abs(k*d),k)
    keys=[picks[sg][1] for sg in (-1,1)]
    data=solve(gamma,m,keys)
    rows=[]
    for k,sg in zip(keys,(-1,1)):
        r=data['rows'][k]
        L=r['L']
        ell=r['ell']
        e0=k*(ell-k*R-D)
        e=k*(ell-L)
        u=e*r['scaled']
        assert e*sg>0 and u*sg>0 and abs(r['scaled']-1)<mp.mpf('0.026')
        assert abs(e-e0)<mp.mpf('0.002')
        rows.append(dict(k=k,ell=ell,sign=sg,affine=mp.nstr(e0,16),phase=mp.nstr(e,16),
                         signed=mp.nstr(u,16),gap=mp.nstr(u*A,16),phase_adjust=mp.nstr(e-e0,16)))
    # Pigeonhole check on the actual rounded reference constants, in rational arithmetic.
    x=Fraction(mp.nstr(R,40))
    d=Fraction(mp.nstr(D,40))
    def norm(x):
        return abs(x-round(x))
    checks=[]
    for Q in (128,512,2048,8192):
        q=min(range(1,Q+1),key=lambda q:norm(q*x))
        a=round(q*x)
        assert gcd(a,q)==1 and abs(q*x-a)<=Fraction(1,Q)
        j=min(range(1,q+1),key=lambda t:norm(t*Fraction(a,q)+Q*x+d))
        assert norm((Q+j)*x+d)<=Fraction(1,2*q)+Fraction(1,Q)
        checks.append([Q,q,Q+j])
    return dict(gamma=g,R=mp.nstr(R,16),D=mp.nstr(D,16),A=mp.nstr(A,16),rows=rows,mesh=checks)

if __name__=='__main__':
    mp.dps=56
    print(json.dumps(dict(cases=[sample(g) for g in ('1.48','1.5','1.52')]),indent=2))
