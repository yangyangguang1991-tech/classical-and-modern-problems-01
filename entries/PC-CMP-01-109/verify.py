"""Check the leading coefficient at successive interfaces by two infinite-tail solvers."""
import argparse,json
from mpmath import mp

def parameters(g):
    s=1/g**2
    return s,2/(g-1/g),(1-s)/(1+s),2*s/(1-s*s),(1+s*s)/(1-s*s)

def walls(g,X,switches):
    s,alpha,d,b,C=parameters(g)
    uc=2*d*mp.sqrt(1+s)/(1+mp.sqrt(1+s))
    history=[];H=mp.mpf(0)
    for k in range(1,switches+1):
        Z=k*X-(k-1)-H
        m=2*int(mp.ceil((Z-C-1)/2))+1
        u=m-Z+C
        if u<=uc:
            index,v,t=m,u,u/(2*d)
        else:
            index,v,t=m-2,u-2,mp.mpf(0)
        coefficient=2*(1+s)*alpha*s**(index-Z-H)*(s/(1-s)*(v+1+b)+v*t-d*t*t)
        history.append((index+k-1,t,u,H,coefficient))
        H+=d*(1-2*t)
    return history

def staggered(g,w):
    tau=g-1/g
    return (mp.j*tau+mp.sqrt(4*w*w-tau*tau+4*mp.j*w*(g+1/g)))/2

def tail(z,w,h):
    return (z+h)*(1-mp.sqrt(1-4/(z*z-w*w)))/2

def direct_secular(z,g,w,interfaces):
    last=interfaces[-1][0] if interfaces else 0
    orient=(-1)**len(interfaces);idx=len(interfaces)-1
    last_h=w*orient*(-1)**(last+1)
    r=tail(z,w,last_h)
    for n in range(last,0,-1):
        h=w*orient*(-1)**n
        if idx>=0 and interfaces[idx][0]==n:
            orient=-orient
            h=-h*(1-2*interfaces[idx][1]);idx-=1
        r=1/(z-h-r)
    return z-w-mp.j*g-r

def multiply(a,b):
    return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])

def block_secular(z,g,w,interfaces):
    identity=(1,0,0,1)
    def at(h):return (0,1,-1,z-h)
    product=identity;first=1;orient=1
    for n,t,*_ in interfaces:
        length=n-first;h=w*orient*(-1)**first
        pair=multiply(at(h),at(-h));power=length//2
        while power:
            if power%2:product=multiply(product,pair)
            power//=2
            if power:pair=multiply(pair,pair)
        if length%2:product=multiply(product,at(h))
        product=multiply(product,at(w*orient*(-1)**n*(1-2*t)))
        first=n+1;orient=-orient
    r=tail(z,w,w*orient*(-1)**first)
    a,b,c,d=product
    return z-w-mp.j*g-(a*r+b)/(c*r+d)

def root(g,w,interfaces,method):
    z=staggered(g,w)
    fun=lambda z:method(z,g,w,interfaces)
    for _ in range(12):
        v=fun(z)
        if abs(v)<mp.eps*2048:return z
        z-=v/mp.diff(fun,z)
    raise ArithmeticError('Newton residual exceeds bound')

def sample(gstr,m,ustr,levels,method,dps):
    with mp.workdps(dps):
        g=mp.mpf(gstr);s,alpha,d,b,C=parameters(g)
        X=m+C-mp.mpf(ustr);w=mp.pi/(alpha*X)
        control=walls(g,X,levels);prev=root(g,w,[],method)
        rows=[]
        for k,v in enumerate(control,1):
            current=root(g,w,control[:k],method)
            gain=mp.im(current-prev)/(w*w*s**(k*X))
            rows.append(dict(k=k,site=v[0],fraction=float(v[1]),phase=float(v[2]),phaseShift=float(v[3]),
                             prediction=float(v[4]),observed=float(gain)))
            prev=current
        return dict(gamma=float(g),m=m,firstPhase=float(ustr),w=float(w),levels=rows,precision=dps)

def main():
    p=argparse.ArgumentParser();p.add_argument('--quick',action='store_true');args=p.parse_args()
    trials=[('2',m,'1.00',4) for m in (51,101,201,401)]+[('2',m,'0.30',4) for m in (51,101,201,401)]
    trials.extend([('1.5',101,'0.22',3),('1.5',201,'0.22',3)])
    if args.quick:trials=[('2',101,'1.00',3),('2',101,'0.30',3)]
    for g,m,u,K in trials:
        digits=int(2*mp.log10(mp.mpf(g))*(m+3)*K)+55
        a=sample(g,m,u,K,block_secular,digits);b=sample(g,m,u,K,direct_secular,digits+30)
        if any(x['site']!=y['site'] or abs(x['observed']-y['observed'])>1e-10 for x,y in zip(a['levels'],b['levels'])):
            raise ArithmeticError('Independent recurrence and matrix product disagree')
        print(json.dumps(a),flush=True)

if __name__=='__main__':main()
