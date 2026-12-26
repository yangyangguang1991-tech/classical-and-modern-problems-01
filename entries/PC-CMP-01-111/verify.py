"""Direct tests of a switch between the two same-arm single-wall branches and their mixture."""
from mpmath import mp
import json

def multiply(x,y):
    a,b,c,d=x;e,f,g,h=y
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def power(m,n):
    out=(1,0,0,1)
    while n:
        if n%2:out=multiply(out,m)
        n//=2
        if n:m=multiply(m,m)
    return out

def direct(z,w,m,t,branch):
    # Return z-w minus the right response. F switches at m-1, P is partial at m.
    tail=(z-w)*(1-mp.sqrt(1-4/(z*z-w*w)))/2
    for k in range(m,0,-1):
        if k==m:
            potential=w if branch=='F' else w*(2*t-1)
        elif k==m-1 and branch=='F':potential=-w
        else:potential=w*(-1)**k
        tail=1/(z-potential-tail)
    return z-w-tail

def response(z,w,m,t,branch):
    minus=(0,1,-1,z+w);plus=(0,1,-1,z-w)
    # On both branches the suffix m+1, m+2, ... begins at -w.
    tail=(z-w)*(1-mp.sqrt(1-4/(z*z-w*w)))/2
    prefix=power(multiply(minus,plus),(m-3)//2)
    cells=multiply(minus,minus if branch=='F' else plus)
    at_m=plus if branch=='F' else (0,1,-1,z-w*(2*t-1))
    a,b,c,d=multiply(prefix,multiply(cells,at_m))
    return z-w-(a*tail+b)/(c*tail+d)

def root(w,m,t,branch,mode=response):
    tau=mp.mpf(3)/2
    z=(1j*tau+mp.sqrt(4*w*w-tau*tau+10j*w))/2
    def secular(z):
        if branch=='mixed':
            return mode(z,w,m,t,'F')*mode(z,w,m,t,'P')+4
        return mode(z,w,m,t,branch)-2j
    for _ in range(8):
        v=secular(z)
        if abs(v)<=mp.eps*8192:return z
        z-=v/mp.diff(secular,z)
    raise ArithmeticError('Boundary equation residual')

def run(m):
    digits=int(2*m*mp.log10(4))+92
    with mp.workdps(digits):
        s=mp.mpf(1)/4;d=mp.mpf(3)/5;alpha=mp.mpf(4)/3;C=mp.mpf(17)/15
        uc=2*d*mp.sqrt(1+s)/(1+mp.sqrt(1+s));tc=uc/(2*d)
        delta=mp.pi*alpha*(1/(2*d**2)-mp.mpf(1)/6)
        def w_at(u):return mp.pi/(alpha*(m+C-u))
        # Work at the exact moving w. A secant solve avoids differencing exponentially tiny gains at low precision.
        def gain(u,t):
            w=w_at(u)
            return mp.im(root(w,m,t,'P')-root(w,m,0,'F'))/(w*w*s**m)
        def slope(f,x):
            h=mp.mpf('1e-17')
            return (f(x+h)-f(x-h))/(2*h)
        def equations(u,t):return gain(u,t),slope(lambda a:gain(u,a),t)
        u=uc+w_at(uc)*delta;t=tc
        for it in range(10):
            r0,r1=equations(u,t)
            if max(abs(r0),abs(r1))<mp.mpf('1e-23'):break
            u0=slope(lambda x:gain(x,t),u)
            u1=slope(lambda x:slope(lambda y:gain(x,y),t),u)
            t1=slope(lambda x:slope(lambda y:gain(u,y),x),t)
            det=u0*t1-r1*u1
            u,t=u-(t1*r0-r1*r1)/det,t-(u0*r1-u1*r0)/det
        if max(abs(v) for v in equations(u,t))>mp.mpf('1e-21') or not 0<t<1:
            raise ArithmeticError('Switch residual')
        w=w_at(u);X=m+C-u;D=s**X
        F=root(w,m,t,'F');P=root(w,m,t,'P');mixed=root(w,m,t,'mixed')
        for z,b in [(F,'F'),(P,'P'),(mixed,'mixed')]:
            if abs(z-root(w,m,t,b,direct))>mp.mpf('1e-43')*w*D*D:raise ArithmeticError('Product vs recurrence')
        W=2*(1+s)*w*s**(m-1)*(1+s*(1-t))
        gap=(mp.im(F+P)/2-mp.im(mixed))/(m*W*W/5)
        slope_jump=-slope(lambda x:gain(x,t),u)*mp.pi/alpha*s**(u-C)
        if gap<=0 or slope_jump<=0:raise ArithmeticError('Unexpected signs')
        return dict(m=m,digits=digits,w=float(w),switch=float(u),fraction=float(t),drift=float((u-uc)/w),
                    differenceOverLeading=float(mp.re(F-P)/W),lossOverLeading=float(gap),
                    normalizedJump=float(slope_jump),driftLimit=float(delta))
if __name__=='__main__':
    for m in (51,101,201,401,801):
        print(json.dumps(run(m)),flush=True)
