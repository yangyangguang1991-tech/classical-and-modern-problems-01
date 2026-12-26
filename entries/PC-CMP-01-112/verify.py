"""Independent fixed-energy checks at gamma=2, using a scaled tail difference."""
import json
from mpmath import mp


def run(m, family, precision):
    with mp.workdps(precision):
        s = mp.mpf(1)/4
        alpha = mp.mpf(4)/3
        d = mp.mpf(3)/5
        b = mp.mpf(8)/15
        g = mp.mpf(5)/2
        uc = 2*d*mp.sqrt(1+s)/(1+mp.sqrt(1+s))
        drift = mp.pi*alpha*(1/(2*d**2)-mp.mpf(1)/6)
        a = {'long':mp.mpf(0), 'zero':2-b, 'critical':uc, 'second':uc/2+1}[family]
        global_start = family == 'zero'
        X = m+d-a
        w = mp.pi/(alpha*X)
        z = (mp.j*mp.mpf('1.5')+mp.sqrt(4*w*w-mp.mpf('2.25')+10*mp.j*w))/2
        r = -mp.j/2
        odd = z-w-2*mp.j
        ratio = odd/r
        delta = mp.arg(ratio)
        Xi = mp.pi/delta
        S = (1+odd*odd)/(1-(r*odd)**2)
        phase = -mp.arg(S) if global_start else mp.mpf(0)
        # Place an isolated wall between 1 and 2, sum to the left until the remaining
        # phase changes are below the working precision needed for these diagnostics.
        defect = delta
        tail = odd
        for j in range(1, -2*precision, -1):
            tail = 1/(z-w*(-1)**j-tail)
            defect += 2*mp.arg(tail/(odd if j%2 else r))
        dw = defect/delta
        closed = 1+2*mp.arg((1+s*ratio)/(1+s*ratio**2))/delta
        assert abs(dw-closed)<mp.mpf('1e-42')
        step = Xi-X-dw+d
        if family == 'long':
            k = int(mp.ceil((2-uc)/step))
        elif family == 'second':
            k = 2
        else:
            k = 1
        def location(i):
            offset = i*(1-Xi+dw)+phase/delta
            index = i-2*int(mp.floor(offset/2))
            return index, offset%2
        def pair(jmax):
            N, v = location(jmax)
            if family == 'zero':
                v -= 2
                N -= 2
            # Every earlier wall is F. Each segment starts with -w and ends with -w.
            ends = [location(i)[0]-2 for i in range(1,jmax)] + [N-2]
            if not all((e-h)%2 == 1 and e>h for h,e in zip([0]+ends[:-1],ends)):
                raise ArithmeticError('block parity')
            def local(lam,t,which):
                tail = (lam-w)*(1-mp.sqrt(1-4/(lam*lam-w*w)))/2
                last = w if which=='F' else w*(2*t-1)
                prior = -w if which=='F' else w
                y = 1/(lam-last-tail)
                return 1/(lam-prior-y)
            def line(lam,t,which):
                early = local(lam,t,'P')
                other = local(lam,0,which)
                diff = other-early
                left, right = early, other
                stop = N-2
                product = mp.mpc(1)
                for prev in reversed([0]+ends[:-1]):
                    for j in range(stop,prev,-1):
                        potential = w*(-1)**(j-prev)
                        left = 1/(lam-potential-left)
                        right = 1/(lam-potential-right)
                        product *= left*right
                    stop = prev
                return diff*product
            def mult(mat,vec):
                a1,b1,c1,d1 = mat
                a2,b2,c2,d2 = vec
                return (a1*a2+b1*c2,a1*b2+b1*d2,c1*a2+d1*c2,c1*b2+d1*d2)
            def product_at(lam):
                minus=(0,1,-1,lam+w)
                plus=(0,1,-1,lam-w)
                block=mult(minus,plus)
                mat=(1,0,0,1)
                for prev,end in zip([0]+ends[:-1],ends):
                    n=(end-prev)//2
                    base=block
                    while n:
                        if n%2:
                            mat=mult(mat,base)
                        base=mult(base,base)
                        n//=2
                    mat=mult(mat,minus)
                return mat
            def gap(lam,t,which='F'):
                # Möbius difference identity uses determinant 1 without cancellation.
                early=local(lam,t,'P')
                other=local(lam,0,which)
                _,_,c0,d0=product_at(lam)
                return (other-early)/((c0*early+d0)*(c0*other+d0))
            mat=product_at(z)
            pre=(1/(mat[2]*r+mat[3]))**2
            scaled=mp.exp(mp.j*phase)/(abs(pre)*s*s*2*alpha*w*w)
            def slope(t):
                return -mp.im(scaled*mp.diff(lambda x: gap(z,x,'P'),t))
            t = max(mp.mpf(0),v/(2*d))
            if family != 'zero':
                t = mp.findroot(slope,t,tol=mp.mpf('1e-35'))
                assert 0<t<1 and abs(slope(t))<mp.mpf('1e-30')
            diff=gap(z,t)
            if precision == 55:
                # The scalar recursion and the matrix method share no product evaluation.
                relative=abs(line(z,t,'F')/diff-1)
                assert relative < mp.mpf('1e-36')
            else:
                relative=None
            derivative=mp.diff(lambda lam:gap(lam,t),z)
            result=dict(k=jmax,N=N,V=float(v),fraction=float(t),slope_zero=float(slope(0)),
                        early_minus_late=float(-mp.im(scaled*diff)),
                        slope_error_over_w2=float((slope(0)-v)/w**2),
                        derivative_ratio=float(mp.im(derivative/diff)*g/(2*N)),
                        relative_error=None if relative is None else float(relative))
            return result
        out=dict(family=family,m=m,w=float(w),step_over_w=float(step/w),
                 drift_limit=float(drift), wall_correction=float((dw-d)/w**2), current=pair(k))
        if family=='long':
            out['previous']=pair(k-1)
            out['predicted_coefficient']=float(mp.pi*(2-uc)/(alpha*drift))
            out['scaled_length']=float(out['current']['N']*w*w)
        return out


if __name__=='__main__':
    results=[]
    for family in ('zero','critical','second','long'):
        for m in (101,201,401,801):
            data=run(m,family,55)
            again=run(m,family,81)
            for stage in ('current','previous'):
                if stage not in data:
                    continue
                for key,value in data[stage].items():
                    if key != 'relative_error':
                        assert abs(value-again[stage][key])<1e-12
            results.append(data)
    print(json.dumps(results,indent=2))
