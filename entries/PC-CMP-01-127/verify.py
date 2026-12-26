"""Rational line tests and quadrature examples for wide intervals."""
from fractions import Fraction as F
import json
import math
from random import Random


def lines():
    rng=Random(20261216)
    positive=negative=skips=0
    # The direct test uses integers with common denominator T for w, X, beta, p and q.
    # With |X|<=8 and R*w<=1 the only possible line indices are within [-11,11].
    T=1000
    for a,b in [(-20,20),(-19,40),(-40,19)]:
        for Q in [300,1000,3000]:
            for _ in range(130):
                w=rng.randint(4,1000//max(b,-a))
                beta=rng.randint(1,T-1)
                X=rng.randint(-8*T+1,8*T-1) if rng.randrange(4)==0 else rng.randint(-T,T)
                p=rng.randint(1,T)
                q=rng.randint(1,T)
                pp=lambda n:(p+n*(p-q)-1)%T+1
                dist=8*(T+w)
                if min(beta,T-beta)*Q<=dist:
                    skips+=1
                    continue
                if min(abs(X-beta),abs(X-beta+T))*Q<=max(b,-a)*w:
                    skips+=1
                    continue
                lo=F(b*w*T,T*T+w*p)
                hi=1+F(a*w*T,T*T+w*q)
                if min(abs(F(beta,T)-lo),abs(F(beta,T)-hi))<=F(dist,Q*T):
                    skips+=1
                    continue
                predicted=(beta-T<X<beta and lo<F(beta,T)<hi)
                # Exact test on each possible line. A quadratic
                # of constant sign here has minimum absolute value at an end.
                hit=False
                for n in range(-11,12):
                    d=beta+n*T
                    y=T*T+w*pp(n)
                    ystep=w*T
                    steps=(Q*T*T-1-y)//ystep
                    if steps<0:
                        continue
                    den=w*Q*T**4
                    value=lambda Y:Y*(d*Q*T*T-X*Y)
                    if d*X<=0 or abs(d)>=abs(X):
                        # Constant sign and monotone or concave absolute value.
                        checks=[y,y+steps*ystep]
                    else:
                        # If a sign change is possible, include both samples next to zero.
                        k=(d*Q*T*T-X*y)//(X*ystep)
                        checks=[y,y+steps*ystep]+[y+j*ystep for j in (k,k+1) if 0<=j<=steps]
                    if any(a*den<value(Y)<b*den for Y in checks):
                        hit=True
                        break
                assert predicted==(not hit),(a,b,Q,w,X,beta,p,q)
                positive+=predicted
                negative+=not predicted
    assert min(positive,negative)>50
    return dict(tests=positive+negative,empty=positive,hit=negative,boundary_skipped=skips)


def gauss(n):
    out=[]
    for j in range(1,n+1):
        x=math.cos(math.pi*(j-.25)/(n+.5))
        for _ in range(15):
            r,s=1.,x
            for k in range(2,n+1):
                r,s=s,((2*k-1)*x*s-(k-1)*r)/k
            d=n*(x*s-r)/(x*x-1)
            dx=s/d
            x-=dx
            if abs(dx)<3e-16:
                break
        out.append(((1+x)/2,1/((1-x*x)*d*d)))
    assert abs(sum(y for x,y in out)-1)<1e-13
    return out


def constant(a,b,n):
    tab=gauss(n)
    L=b-a
    total=[]
    for p,dp in tab:
        for q,dq in tab:
            # Positive part ends at the unique positive root.
            c=L-p-q
            d=b*q-a*p-p*q
            right=2/(c+math.sqrt(c*c+4*d))
            assert 1/L<=right<=1/(L-1)
            def value(w):
                return 1-b*w/(1+w*p)+a*w/(1+w*q)
            assert abs(value(right))<2e-15
            total.append(dp*dq*right*math.fsum(dw*value(right*x) for x,dw in tab))
    y=math.fsum(total)*6/math.pi**2
    assert 3/(L*math.pi**2)<y<3/((L-1)*math.pi**2)
    return y


def constants():
    vals={}
    for a,b in [(-20,20),(-19,40),(-40,19),(-25,34),(-100,100)]:
        x,y=[constant(a,b,n) for n in [12,24]]
        assert abs(x-y)<1.e-13
        vals[str((a,b))]=dict(K=round(y,11),gap=round(y/(b-a),13))
    assert vals['(-19, 40)']==vals['(-40, 19)']
    return vals


if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(lines=lines(),constants=constants()),indent=2))
