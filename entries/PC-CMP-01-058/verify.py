"""Finite examples and arithmetic checks. Run with assertions enabled."""
from fractions import Fraction as Q
from math import isqrt, factorial
import json

# 2 atan(v sqrt(23)/u) = pi - (2u/v) /sqrt(23) * f(u^2/(23 v^2)).
# f(y)=1-y/3+y^2/5-... ; for even count the partial sum is lower.
generators = ((2,3,1),(3,4,2),(59,396,170))
def bracket(y,count):
    assert 0<y<1 and count%2==0
    f=Q(0)
    for j in reversed(range(count)):
        f=Q(1,2*j+1)-y*f
    return f,f+y**count/(2*count+1)

def rounded(h):
    scale=10**h
    guard=10**(h+12)
    a=isqrt(23*guard**2)
    assert a*a<23*guard**2<(a+1)**2
    l,r=bracket(Q(1,25),h+16+h%2)
    t,u=bracket(Q(1,239**2),h+16+h%2)
    pi_lo=16*l/5-4*u/239
    pi_hi=16*r/5-4*t/239
    bounds=[]
    for p,U,V in generators:
        assert U*U+23*V*V==4*p**3 and (U-V)%2==0
        assert (U%p or V%p)
        y=Q(U*U,23*V*V)
        assert y<Q(2,5)
        l,r=bracket(y,4*h+48)
        bounds.append((pi_lo-Q(2*U*guard,V*a)*r,pi_hi-Q(2*U*guard,V*(a+1))*l))
    bounds.append((pi_lo,pi_hi))
    z=[]
    for lo,hi in bounds:
        n=round(scale*lo)
        assert 2*n-1 < 2*scale*lo < 2*scale*hi < 2*n+1
        z.append(n)
    return z

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def determinant(m):
    if not m:return 1
    return sum((-1)**j*t*determinant([r[:j]+r[j+1:] for r in m[1:]]) for j,t in enumerate(m[0]))

def certify(h,upper,z,change):
    assert abs(determinant(change))==1
    rows=[row[:3]+[dot(row,z)] for row in change]
    minors=[1]
    for j in range(1,5):
        m=rows[:j]
        minors.append(determinant([[dot(a,b) for a in m] for b in m]))
    assert minors[-1]==z[-1]**2
    lower_sq=min(Q(r,l) for l,r in zip(minors,minors[1:]))
    assert lower_sq>(3*upper)**2
    return dict(h=h,upper=upper,rounded=z,change=change,minors=minors,lower=isqrt(int(lower_sq)))

certificates=[
(120,10**26,634,[
 [941941534268482974411066378054,-548711596431808122901822545442,-620776008591680850674398107228,246041726090656781486579427093],
 [163375693281165863196028904963,-155136628318838085808315313964,600131823302431131464710847477,-416504099836796852016405280490],
 [863602664130085034142543125052,909624548348751352075221402537,266461706925417456849779096212,-1426866288117414827463072674763],
 [541960312637190137376164744165,-1226795783755160784519538985231,456118890416547169824585844526,244301186194577321289147511017]]),
(14,634,84,[[-1622,545,3002,-1501],[2010,2262,2761,-4954],[2619,787,-3592,282],[-1671,4325,503,-2519]]),
(10,84,63,[[-130,353,-113,-100],[293,-87,-314,100],[42,-166,-157,209],[275,184,267,-505]])]

def reduction():
    initial=10**26
    assert 18*factorial(5)*4**5*64**6*3*20**4 < 10**23
    assert 2*initial < 2**100 and 10**23*100 < initial//4
    rows=[]
    upper=initial
    for h,b,n,c in certificates:
        assert upper==b and (20*10**h)**2 < 2**n*b**2
        row=certify(h,b,rounded(h),c)
        row['new_exponent']=n
        rows.append(row)
        upper=n
    assert upper==63
    return rows

def enumeration():
    limit=2**63
    all_roots=[]
    leaves=0
    # Enumerate products in reverse order.
    for d in range(12):
        for c in range(2):
            for b in range(40):
                t=(59**d)*(23**c)*(3**b)
                if t>=limit:break
                for a in range(64-t.bit_length()):
                    D=t<<a
                    assert 0<D<limit
                    leaves+=1
                    if D<18:continue
                    x=isqrt(4*D-23)
                    if x*x+23!=4*D:continue
                    assert x%2
                    k=(x+3)//2
                    assert k>=5 and k*k-3*k+8==D
                    passes=(d==0 or (k>=146 and k%59==28))
                    all_roots.append(dict(k=k,n=k-1,D=D,exponents=[a,b,c,d],passes=passes))
    assert 59**12>=limit and 3**40>=limit
    all_roots.sort(key=lambda z:z['k'])
    K=[z['k'] for z in all_roots if z['passes']]
    assert K==[5,7,8,11,13,14,16,24,43,59,95,146,151,3627,22507]
    return dict(leaves=leaves,all_roots=all_roots,K=K,remaining_after_separation=[k-1 for k in K if k not in (5,8,13,24)])


def multiplicity(search):
    # Use integral cyclotomic remainders instead of complex evaluations.
    checks=[]
    for p,sgn,lin,cst in [(23,1,-3,8),(59,-1,3,17)]:
        rr={j*j%p for j in range(1,p)}
        for unit in (1,p-1):
            f=[0]*p
            f[0]=sgn
            for j in rr:f[j*unit%p]=-sgn
            g=[sum(f[i]*f[(j-i)%p] for i in range(p))+lin*f[j]+cst*(j==0) for j in range(p)]
            assert len(set(g))==1
            checks.append([p,unit,sum(f),g[0]])
    def valuation(x,p):
        assert x>0
        i=0
        while x%p==0:
            x//=p
            i+=1
        return i
    table=[]
    for z in search['all_roots']:
        k,D=z['k'],z['D']
        if z['passes'] and D%59==0:
            N=k*D//6
            H=k*k+3*k+17
            table.append([k,N,H,valuation(N,59),valuation(H,59),H%(59**2)])
    removed=[k-1 for k,n,h,t,u,r in table if t>u]
    assert removed==[145,3626]
    remaining=[x for x in search['remaining_after_separation'] if x not in removed]
    assert remaining==[6,10,13,15,42,58,94,150,22506]
    assert [k for k in range(59**2) if (k*k-3*k+8)%59**2==0 and (k*k+3*k+17)%59**2==0]==[]
    return dict(cyclotomic=checks,table=table,removed=removed,remaining=remaining)

if __name__=='__main__':
    data=enumeration()
    print(json.dumps(dict(bounds=reduction(),search=data,counts=multiplicity(data)),indent=2))
