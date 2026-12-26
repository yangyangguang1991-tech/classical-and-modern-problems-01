"""Lattice coefficient and periodic-tail comparisons."""
import json
from mpmath import mp

def coefficient(gamma, X):
    s = 1 / gamma**2
    tau = gamma - 1 / gamma
    alpha = 2 / tau
    d = (1 - s) / (1 + s)
    b = 2*s / (1 - s*s)
    C = (1 + s*s) / (1 - s*s)
    m = 2*int(mp.ceil((X - C - 1)/2)) + 1
    u = m - X + C
    uc = 2*d*mp.sqrt(1+s)/(1+mp.sqrt(1+s))
    if u <= uc:
        j, v, t = m, u, u/(2*d)
    else:
        j, v, t = m - 2, u - 2, mp.mpf(0)
    f = s/(1-s)*(v+1+b) + v*t - d*t*t
    return 2*(1+s)*alpha*s**(j-X)*f, j, t, u, uc

def staggered(g, w):
    tau=g-1/g
    return (mp.j*tau + mp.sqrt(4*w*w-tau*tau+4*mp.j*w*(g+1/g)))/2

def reversed_tail(z, w, j):
    # The tail at j starts with h; the next site has value -h.
    h = -w if j%2==0 else w
    rad = mp.sqrt(1 - 4/(z*z-w*w))
    return (z+h)*(1-rad)/2

def matching(z,g,w,j,t):
    v=reversed_tail(z,w,j+1)
    for n in range(j,0,-1):
        h=w if n%2==0 else -w
        if n==j:
            h *= 1-2*t
        v=1/(z-h-v)
    return z-mp.j*g-w-v

def energy(g,w,j,t):
    z0=staggered(g,w)
    # The secular displacement may be much smaller than double precision.
    z=z0
    for _ in range(5):
        h=matching(z,g,w,j,t)
        if abs(h)<mp.eps*64:
            break
        z-=h/mp.diff(lambda energy: matching(energy,g,w,j,t),z)
    if abs(matching(z,g,w,j,t)) > mp.eps*2048:
        raise ValueError("Large secular residual")
    return z

def sample(gstr, m, ustr, digits):
    with mp.workdps(digits):
        g=mp.mpf(gstr);s=1/g**2;u=mp.mpf(ustr)
        X=m+(1+s*s)/(1-s*s)-u
        w=mp.pi*(g-1/g)/(2*X)
        value,j,t,_,uc=coefficient(g,X)
        z0=staggered(g,w)
        z=energy(g,w,j,t)
        observed=mp.im(z-z0)/(w*w*s**X)
        altj,altt = (m-2, mp.mpf(0)) if j==m else (m,max(mp.mpf(0), min(mp.mpf(1),u*(1+s)/(2*(1-s)))))
        other=mp.im(energy(g,w,altj,altt)-z0)/(w*w*s**X)
        return dict(gamma=float(g),m=m,u=float(u),w=float(w),interface=j,partial=float(t),
                    coefficient=float(value),observed=float(observed),competitor=float(other),
                    threshold=float(uc))

def brute_variational_check():
    # Enumerate all {0,1/4,1/2,3/4,1} controls on six sites. Keep a reversed tail.
    from itertools import product
    for gamma in [mp.mpf('1.5'),mp.mpf(2)]:
        s=gamma**-2;alpha=2/(gamma-1/gamma);d=(1-s)/(1+s);b=2*s/(1-s*s);C=(1+s*s)/(1-s*s)
        for offset in ['0.30','0.61','1.07']:
            X=7+C-mp.mpf(offset);top,_,_,_,_=coefficient(gamma,X)
            def evaluate(xs):
                past=mp.mpf(0);result=mp.mpf(0)
                for j,t in enumerate(xs,4):
                    result+=s**(j-X)*((j-X+j%2+b)*t+d*((-1)**j*t*t+2*past*t))
                    past+=(-1)**j*t
                m=10
                # Every site from this even m onward is reversed.
                result+=s**(m-X)/(1-s)*(m-X+2*b+d+2*d*past)
                return 2*(1+s)*alpha*result
            # Float enumeration checks the bound; the all-order proof uses no such grid.
            sf=float(s);xf=float(X);df=float(d);bf=float(b);factor=float(2*(1+s)*alpha)
            weights=[sf**(j-xf) for j in range(4,10)]
            maximum=-1e99
            for xs in product((0,.25,.5,.75,1),repeat=6):
                past=score=0.
                for i,t in enumerate(xs):
                    j=i+4
                    score+=weights[i]*((j-xf+j%2+bf)*t+df*((-1)**j*t*t+2*past*t))
                    past+=(-1)**j*t
                score+=sf**(10-xf)/(1-sf)*(10-xf+2*bf+df+2*df*past)
                maximum=max(maximum,factor*score)
            if maximum>float(top)+1e-10 or maximum<float(top)-0.3:
                raise ValueError(("Layer grid mismatch",float(gamma),offset,maximum,float(top)))
            exact,j,t,_,_=coefficient(gamma,X)
            control=[mp.mpf(0) if n<j else t if n==j else mp.mpf(1) for n in range(4,10)]
            if abs(evaluate(control)-exact)>mp.mpf('1e-30'):
                raise ValueError("Summed quadratic does not give the closed form")

if __name__ == '__main__':
    mp.dps=60
    brute_variational_check()
    for g,mseq,phase in [('2',[51,101,201,401],'0.30'),('2',[51,101,201,401],'1.00'),
                         ('1.5',[101,301],'0.22')]:
        for m in mseq:
            digits=int(m*2*mp.log10(mp.mpf(g)))+55
            a=sample(g,m,phase,digits);b=sample(g,m,phase,digits+35)
            if abs(a['observed']-b['observed'])>1e-12 or not(a['observed']>0):
                raise ValueError("Precision test failed")
            print(json.dumps(a,ensure_ascii=False))
