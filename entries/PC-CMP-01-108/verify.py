"""Second transition and integer disc enclosures."""
from mpmath import mp
import json

def staggered(g, w):
    tau=g-1/g
    return (mp.j*tau + mp.sqrt(4*w*w-tau*tau+4*mp.j*w*(g+1/g)))/2

def deeper_energy(g, w, wall, site=None):
    # Identical arms, an unmodified odd wall site, and one optional flipped even site.
    last = wall if site is None else site
    def secular(z):
        q = z*z-w*w
        rad = mp.sqrt(1-4/q)
        h = -w if (last+1)%2 == 0 else w
        v = (z+h)*(1-rad)/2
        derivative = (1-rad-(z+h)*4*z/(rad*q*q))/2
        for n in range(last,0,-1):
            h = w if n%2 == 0 else -w
            if n>wall:
                h = -h
            if n==site:
                h = -h
            v = 1/(z-h-v)
            derivative = -v*v*(1-derivative)
        return z-w-mp.j*g-v, 1-derivative
    z = staggered(g,w)
    for _ in range(6):
        value, derivative = secular(z)
        if abs(value)<mp.eps*32:
            return z
        z -= value/derivative
    if abs(secular(z)[0])>mp.eps*512:
        raise ValueError('Secular residual for second wall')
    return z

def deeper_sample(m,digits):
    with mp.workdps(digits):
        g=mp.mpf(2);s=g**-2
        X=m+(1+s*s)/(1-s*s)-1
        w=mp.pi*(g-1/g)/(2*X)
        wall=m-2
        base=deeper_energy(g,w,wall)
        pivot=2*int(mp.ceil(X))
        scan=[]
        for n in range(pivot-4,pivot+11,2):
            gain=mp.im(deeper_energy(g,w,wall,n)-base)/(w*w*s**(2*X))
            scan.append((n,gain))
        site,gain=max(scan,key=lambda item:item[1])
        if gain<=0:
            raise ValueError('No positive deep flip')
        return dict(gamma=2,m=m,u=1,wall=wall,site=site,normalizedGain=float(gain),
                    digits=digits,normalizedScan=[[n,float(v)] for n,v in scan])

if __name__ == '__main__':
    for m in [51,101,201]:
        digits=int(2*(m+2)*mp.log10(4))+55
        first=deeper_sample(m,digits);second=deeper_sample(m,digits+32)
        if max(abs(a[1]-b[1]) for a,b in zip(first['normalizedScan'],second['normalizedScan']))>1e-11:
            raise ValueError('Second scale precision test failed')
        print(json.dumps(first),flush=True)
