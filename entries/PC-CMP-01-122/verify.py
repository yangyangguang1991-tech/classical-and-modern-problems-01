"""Exact checks for line weights and local statistics of rounded phases.
The reference phases are computed locally with mpmath 1.3.0.
"""
from fractions import Fraction as Q
from math import gcd, log
from pathlib import Path
from itertools import product
from collections import Counter
import json

def units(q,m):
    return [a for a in range(q) if gcd(q,gcd(a,m))==1]

def line_weights(q):
    n=sum(gcd(q,gcd(a,b))==1 for a,b in product(range(q),repeat=2))
    counts=[]
    for m in range(-3*q,3*q+1):
        u=units(q,m)
        r=q
        d=gcd(m,q)
        for j in range(2,q+1):
            if d%j:continue
            r=r//j*(j-1)
            while d%j==0:d//=j
        assert r==len(u)
        counts.append(r)
        if not m:continue
        # On each 1/q-cell count how many intervals [a/q,(a+|m|)/q]
        # (with orientation determined by sign m) cover it cyclically.
        start=min(0,m)
        cover=Counter((a+i)%q for a in u for i in range(start,start+abs(m)))
        assert [q*cover[i] for i in range(q)]==[abs(m)*len(u)]*q
    examples=[]
    for L in (Q(1,2),Q(1),Q(3,2),Q(2),Q(7,3)):
        w=sum(r*max(0,L-Q(abs(m),q)) for m,r in zip(range(-3*q,3*q+1),counts))
        slope=w/(L*n)
        assert slope>0
        if q==1 and L==2:assert slope==2
        if L<=Q(1,q):assert slope==Q(len(units(q,0)),n)
        examples.append([L.numerator,L.denominator,slope.numerator,slope.denominator])
    return dict(q=q,J2=n,weights=counts,slopes=examples)

def zero_line(q,den):
    # Use the line weight formula with h=1/den; rigorous rational enclosures via monotone
    # integral comparison for lambda^-2 and lambda^-3. Truncate at 64/h.
    rows=[]
    for a in units(q,0):
        # Directed rounding of every summand in integer arithmetic.
        scale=10**25
        t0=den*q
        stop=64*den*q
        j0=den+(a==0)
        stopj=64*den
        low=0
        for j in range(j0,stopj):
            t=q*j+a
            assert t0<t<stop
            low+=scale*den*q*q*(t-den*q)//(t*t*(t+q))
        # tail from lambda>=64*den+a/q, normalised by den^2
        u=Q(stop+a,q)
        # summand = den/lam^2 * (1-(den+1)/(lam+1)).
        lo=Q(low,scale)+den/u*(1-(den+1)/(u+1))
        hi=Q(low+stopj-j0,scale)+den*(1/u+1/u**2)
        assert lo<=hi and hi-lo<Q(1,2000)
        assert abs(lo-Q(1,2))<Q(3,den)+Q(1,1500)
        assert abs(hi-Q(1,2))<Q(3,den)+Q(1,1500)
        rows.append([a,lo.numerator,lo.denominator,hi.numerator,hi.denominator])
    return dict(q=q,den=den,rows=rows)

def windows(case):
    # Multiplicative windows (t,2t], log-length log(2), 2^7<=t<=2^69.
    # Integrate each interval in the window distribution by log(right/left).
    num=10**64
    result=[]
    for length in (1,2,8):
        K=[k for k,l,z in case['hits'] if 2*abs(z)<length*num]
        assert K==sorted(set(K))
        gaps=list(zip(K,K[1:]))
        # Exact rational short-gap cuts k_next/k <= 1+1/d.
        short=[sum(d*(y-x)<=x for x,y in gaps) for d in (100,20,10)]
        a,b=2**8,2**70
        diff=Counter({a:0,b:0})
        for k in K:
            if a<=k<b:diff[k]+=1
            if a<=2*k<b:diff[2*k]-=1
        events=sorted(diff)
        cur=sum(k<a<=2*k for k in K)
        weights=Counter()
        for l,r in zip(events,events[1:]):
            cur+=diff[l]
            assert cur==sum(l<2*k and k<=l for k in K)
            mid=Q(l+r,2)
            assert cur==sum(mid<2*k and k<=mid for k in K)
            weights[cur]+=log(r/l)
        total=62*log(2)
        assert abs(sum(weights.values())-total)<1e-11
        assert abs(sum(n*w for n,w in weights.items())-
                   sum(log(min(2*k,b)/max(k,a)) for k in K if min(2*k,b)>max(k,a)))<1e-10
        def fmt(x):return format(x,'.14g')
        result.append(dict(length=length,hits=len(K),short=short,
                            mean=fmt(sum(n*w for n,w in weights.items())/total),
                            probs=[[j,fmt(w/total)] for j,w in sorted(weights.items()) if w>0]))
    return dict(gamma=case['gamma'],windows=result)

if __name__=='__main__':
    assert __debug__
    from runpy import run_path
    sample=run_path(str(Path(__file__).with_name('blocks.py')))['sample']
    d=[windows(sample(g)) for g in ('1.48','1.5','1.52')]
    z=[zero_line(q,n) for q in (1,2,5) for n in (32,256,2048)]
    print(json.dumps(dict(cases=d,lines=[line_weights(q) for q in range(1,33)],zero=z),indent=2))
