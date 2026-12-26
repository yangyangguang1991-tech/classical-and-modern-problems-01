"""Solve the eventual-periodic critical equations for two phase families at gamma=2."""
import argparse,json
from mpmath import mp
def multiply(a,b):
    return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])

def staggered(g,w):
    tau=g-1/g
    return (mp.j*tau+mp.sqrt(4*w*w-tau*tau+4*mp.j*w*(g+1/g)))/2

def power(matrix,n):
    ans=(1,0,0,1)
    while n:
        if n%2:ans=multiply(ans,matrix)
        n//=2
        if n:matrix=multiply(matrix,matrix)
    return ans

def prefix(z,w,m):
    minus=(0,1,-1,z+w);plus=(0,1,-1,z-w)
    return power(multiply(minus,plus),(m-1)//2)

def segments(z,w,stop,pure):
    product=(1,0,0,1);start=1;direction=1
    for end in [*pure,stop-1]:
        length=end-start+1
        h=w*direction*(-1)**start
        first=(0,1,-1,z-h);second=(0,1,-1,z+h)
        piece=power(multiply(first,second),length//2)
        if length%2:piece=multiply(piece,first)
        product=multiply(product,piece)
        start=end+1;direction=-direction
    return product

def components(z,w,m,t0,t1,two):
    if two:
        pre=segments(z,w,3*m-4,[m-2,2*m-4]);cell=segments(z,w,2*m-2,[m-2])
    else:
        pre=cell=prefix(z,w,m)
    h=w*(2*t1-1);b=multiply(cell,(0,1,-1,z-h))
    a,bb,c,d=b
    radical=mp.sqrt((d-a)**2+4*c*bb)
    # The physical fixed point has negative imaginary part.
    roots=((a-d+radical)/(2*c),(a-d-radical)/(2*c))
    tail=min(roots,key=lambda x:mp.im(x))
    if mp.im(tail)>=0:raise ArithmeticError('No decaying tail')
    lam=1/(c*tail+d)
    fp=multiply(pre,(0,1,-1,z-w*(2*t0-1)))
    A,B,C,D=fp
    return (z-w-2*mp.j-(A*tail+B)/(C*tail+D),lam,1/(C*tail+D))

def solve(m,digits,two=False):
    with mp.workdps(digits):
        s=mp.mpf(1)/4;X=m-mp.mpf(7)/10 if two else m+mp.mpf(8)/15
        P=2*m-2 if two else m
        w=mp.pi*(mp.mpf(3)/2)/(2*X)
        def at(t0,t1):
            z=staggered(mp.mpf(2),w)
            def f(z):return components(z,w,m,t0,t1,two)[0]
            for it in range(12):
                e=f(z)
                if abs(e)<1024*mp.eps:break
                z-=e/mp.diff(f,z)
            err,lam,amp=components(z,w,m,t0,t1,two)
            if abs(err)>mp.eps*4096:raise ArithmeticError('High root residual')
            q=amp**2/mp.diff(f,z)
            return z,lam,q
        def equations(t0,t1):
            z,lam,q=at(t0,t1)
            return (mp.im(q)/mp.re(q)/w,mp.im(lam)/mp.re(lam)/w)
        guess=(mp.mpf(13)/36,mp.mpf(1)/2) if two else (mp.mpf('.5'),mp.mpf(1)/18)
        t0,t1=mp.findroot(equations,guess,tol=mp.mpf('1e-38'),maxsteps=20)
        z,lam,q=at(t0,t1)
        residual=max(abs(v) for v in equations(t0,t1))
        if residual>mp.mpf('1e-32') or mp.re(q)<=0 or abs(lam)>=1:raise ArithmeticError('Failed phase test')
        return dict(m=m,w=float(w),first=float(t0),periodic=float(t1),firstPotential=float(2*t0-1),
                    periodicPotential=float(2*t1-1),thetaResidual=float(residual),lambdaOverFree=float(mp.re(lam)/s**(mp.mpf(P)/2)),
                    real=float(mp.re(z)),imag=float(mp.im(z)),inside=bool(0<t0<1 and 0<t1<1))
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--two-switch',action='store_true')
    two=cli.parse_args().two_switch
    for m in ((201,401,1001,3001) if two else (51,101,201,401,1001,3001)):
        a=solve(m,62,two);b=solve(m,91,two)
        if max(abs(a[j]-b[j]) for j in ('first','periodic','lambdaOverFree'))>2e-12:raise ArithmeticError('Precision disagreement')
        print(json.dumps(a),flush=True)
