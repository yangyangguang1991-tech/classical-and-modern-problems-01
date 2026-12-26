"""Test the two exact tail identities and the sign of the switching gain on trial arms.
No optimality assumption or interval certifications. Requires mpmath.
"""
import json
import math
from mpmath import mp


def tail(z, w, h):
    # The unseen alternation starts at -w. Index zero stores a dummy entry.
    a = z*z-w*w
    b = mp.sqrt(1-4/a)
    m = (z-w)*(1-b)/2
    dm = (1-b)/2 - (z-w)*2*z/(a*a*b)
    values = [None]*len(h)
    for j in range(len(h)-1, 0, -1):
        m = 1/(z-h[j]-m)
        dm = -m*m*(1-dm)
        values[j] = m, dm
    return z-w-m, 1-dm, values


def solve(w, h, k=None, seed=None):
    z = seed if seed is not None else mp.mpc(5*w/3, '1.5')
    for _ in range(30):
        a, da, _ = tail(z, w, h)
        if k is None:
            step = (a-2j)/da
        else:
            b, db, _ = tail(z, w, k)
            step = (a*b+4)/(da*b+a*db)
        z -= step
        if abs(step) < mp.eps*32:
            return z
    raise ArithmeticError('Newton iteration')


def check(m, k, offset):
    n = k*m
    mp.dps = math.ceil(2*n*math.log10(4)) + 85
    s, g = mp.mpf(1)/4, mp.mpf('2.5')
    x = m + mp.mpf('0.6') + mp.mpf(offset)/m
    w = mp.pi*3/(4*x)
    # k-1 common F transitions, then a last F at n-2 vs P at n.
    right = [w] + [-w if (i % m) % 2 else w for i in range(1,n+1)]
    for j in range(m,n,m):
        right[j] = -w
    right[n] = mp.mpf(0)
    left = right.copy()
    left[n-1:n+1] = [-w,w]
    z = solve(w,left,right)
    zl = solve(w,left,seed=z)
    zr = solve(w,right,seed=z)
    fl, dl, a = tail(z,w,left)
    fr, dr, b = tail(z,w,right)
    res = max(abs(fl*fr+4),abs(tail(zl,w,left)[0]-2j),abs(tail(zr,w,right)[0]-2j))
    prod = mp.mpc(1)
    coeff = [0]*(n+1)
    deriv = [0]*(n+1)
    for i in range(1,n+1):
        prod *= a[i][0]*b[i][0]
        coeff[i] = prod*(left[i]-right[i])
        deriv[i] = a[i][1]/a[i][0]+b[i][1]/b[i][0]
    W = Wp = mp.mpc(0)
    for j in range(n,0,-1):
        W += coeff[j]
        Wp += deriv[j]*W
    rel = max(abs((fr-fl)/W-1),abs((dr-dl)/Wp-1))
    assert rel < mp.mpf('1e-60') and res < mp.eps*200
    gain = mp.im((zl+zr)/2-z)
    p = (dl/fl+dr/fr)/2
    B = (dl/fl-dr/fr)/(2*p)
    T = mp.log(fl/(2j))/p
    leading = mp.im(B*T/(1-B*B))
    scale = (1+s)**2/(2*g)*n*abs(W)**2
    assert gain>0 and leading>0 and mp.im(Wp/W)>0
    return dict(m=m,k=k,offset=offset,N=n,dps=mp.dps,**{key:mp.nstr(value,18)
        for key,value in dict(w=w,relative_error=rel,root_residual=res,
        phase_ratio=abs(mp.im(W)/W)/w,derivative_ratio=mp.im(Wp/W)*g/(2*n),
        gain=gain,gain_ratio=gain/scale,linear_ratio=gain/leading).items()})


if __name__ == '__main__':
    print(json.dumps([check(m,k,d) for m in (31,61,101) for k in (1,2,4)
                      for d in (-1,1)],indent=2))
