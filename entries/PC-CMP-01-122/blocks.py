"""Exact dyadic block counts for decimal approximations to the phase.
The constants and the reference branches are numerical. No identification of
a real switch from a rounded phase. Requires mpmath 1.3.0.
"""
from pathlib import Path
from runpy import run_path
from mpmath import mp
from fractions import Fraction
from collections import Counter
import json

solve=run_path(str(Path(__file__).with_name('coupling.py')))['solve']

def dot(a,b):
    return a[0]*b[0]+a[1]*b[1]
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def sub(a,b,q):
    return a[0]-q*b[0],a[1]-q*b[1]
def plus(a,b):
    return (a[0]+b[0],a[1]+b[1])
def scaled(a,q):
    return a[0]*q,a[1]*q
def gauss(a,b):
    while True:
        if dot(a,a)>dot(b,b):a,b=b,a
        r=round(Fraction(dot(a,b),dot(a,a)))
        if not r:return (a,b) if det(a,b)>0 else (a,scaled(b,-1))
        b=sub(b,a,r)
s=10**64
M=4
def dyadic(h,x,b,c):
    # k in [Q,2Q), P=(Q^2*(s*l-x*k-b),s*k), |P1|<=(M+1)*Q*s
    Q=1<<h
    assert abs(c)<s
    a,v=gauss((Q**2*s,0),(-Q**2*x,s))
    shift=(-Q**2*b,0)
    d=det(a,v)
    assert d==(Q*s)**2
    def indices(f,r):
        bound=(M+1)*Q*s*abs(r[1])+2*Q*s*abs(r[0])
        return range(-((bound+f)//d),(bound-f)//d+1)
    hits=[]
    for i in indices(det(shift,v),v):
        for j in indices(det(a,shift),a):
            u,t=plus(shift,plus(scaled(a,i),scaled(v,j)))
            k,r=divmod(t,s)
            assert r==0
            if not Q<=k<2*Q:continue
            ell,r=divmod(u+Q*Q*(x*k+b),Q*Q*s)
            assert r==0
            z=k*(ell*s-k*x-b)-c
            if -M*s<z<M*s:
                hits.append((k,ell,z))
    return sorted(hits)
def direct(h,x,b,c):
    hits=[]
    for k in range(1<<h,2<<h):
        l0=(k*x+b)//s
        for l in (l0,l0+1):
            z=k*(l*s-k*x-b)-c
            if -M*s<z<M*s:hits.append((k,l,z))
    return hits
def fixed(v):return int(mp.nint(v*s))
def fmt(v):return mp.nstr(v,17)
def trial(g,prec):
    mp.dps=prec
    gamma=mp.mpf(g)
    ks=(2**11,2**13,2**15,2**17)
    raw=solve(gamma,21,ks)
    R,D=raw['R'],raw['D']
    cseq=[k*raw['rows'][k]['phase'] for k in ks]
    tab=cseq[:]
    for i in range(1,len(ks)):
        tab=[(4**i*y-x)/(4**i-1) for x,y in zip(tab,tab[1:])]
    C=tab[0]
    assert abs(C-cseq[-1])<mp.mpf('1e-6')
    xx,bb,cc=map(fixed,(R,D,C))
    counts=[]
    allhits=[]
    for h in range(7,70):
        hits=dyadic(h,xx,bb,cc)
        if h<17:assert hits==direct(h,xx,bb,cc)
        allhits+=hits
        if h+1 in (17,35,52,70):
            counts.append([h+1,sum(z<0 for k,l,z in allhits),sum(z>0 for k,l,z in allhits),
                           fmt(M*(h+1-7)*mp.log(2))])
    mod=Counter((k%2,l%2) for k,l,z in allhits)
    assert len({k for k,l,z in allhits})==len(allhits)==sum(counts[-1][1:3])
    return (dict(gamma=g,R=fmt(R),D=fmt(D),C=fmt(C),coefficients=list(map(fmt,cseq)),
                 counts=counts,mod2=[mod[(i,j)] for i in (0,1) for j in (0,1)]),
            (xx,bb,cc),allhits)
def sample(g):
    lo,c1,a=trial(g,82)
    hi,c2,b=trial(g,102)
    assert [(k,l) for k,l,z in a]==[(k,l) for k,l,z in b]
    assert lo['counts']==hi['counts'] and lo['mod2']==hi['mod2']
    change=sum(abs(x-y)*r for x,y,r in zip(c1,c2,(2**140,2**70,1)))
    assert change*10**7<s
    hi['change']=change
    hi['fixed']=list(c2)
    hi['hits']=[[k,l,z] for k,l,z in b]
    selected=[]
    for sg in (-1,1):
        v=[(k,l,z) for k,l,z in b if k<2**17 and sg*z>0]
        k,l,z=min(v,key=lambda row:abs(row[2]))
        r=solve(mp.mpf(g),21,[k])['rows'][k]
        assert l==r['ell']
        phase=k*(l-r['L'])
        signed=phase*r['scaled']
        assert abs(z/mp.mpf(s)-phase)<mp.mpf('0.01')/k and signed*sg>0
        selected.append([k,l,fmt(z/mp.mpf(s)),fmt(phase),fmt(signed)])
    hi['reference']=selected
    return hi
if __name__=='__main__':
    print(json.dumps(dict(cases=[sample(g) for g in ('1.48','1.5','1.52')]),indent=2))
