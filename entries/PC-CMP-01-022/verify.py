"""A rational certificate for the three triangular densities and the extraction constants."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
v=[(1,0),(0,1),(-1,1),(1,1),(2,1),(1,2)]
def cut(poly,line,n,sign):
    def t(p):return (line[0]*p[0]+line[1]*p[1]-n)*sign
    out=[]
    for i,x in enumerate(poly):
        y=poly[i-1]
        if t(x)*t(y)<0: out.append(tuple(a+(b-a)*t(x)/(t(x)-t(y)) for a,b in zip(x,y)))
        if t(x)>=0:out.append(x)
    return out
def cells():
    polys=[[(F(0),F(0)),(F(0),F(6)),(F(3),F(3))]]
    for line in v:
        for n in range(1,12):
            nxt=[]
            for p in polys:
                vals=[line[0]*x+line[1]*y for x,y in p]
                if min(vals)<n<max(vals):
                    nxt.extend(cut(p,line,n,s) for s in (-1,1))
                else: nxt.append(p)
            polys=nxt
    for p in polys:
        for j in range(2,len(p)):
            yield (p[0],p[j-1],p[j])
def D(x):
    u=x%1
    return u*(1-u)/2
def cost(A,B):
    C=A+B
    return A*(2*D(A)+D(C+B))+B*(2*D(B)+D(C+A))-C*(D(B-A)+2*D(C))-A*A
def P(p):
    a,b=p
    return a*b*(a+b)/2-cost(a,b)
def mix(x,y,t):
    return tuple(a+(b-a)*t for a,b in zip(x,y))
def bern(tri):
    # Cubic homogeneous polarization
    for i,j,k in combinations_with_replacement(range(3),3):
        x,y,z=tri[i],tri[j],tri[k]
        val=27*P(tuple((a+b+d)/3 for a,b,d in zip(x,y,z)))-8*sum(P(mix(m,n,F(1,2))) for m,n in ((x,y),(y,z),(z,x)))+P(x)+P(y)+P(z)
        yield val/6
def area(t):
    (x,y),(u,v),(w,h)=t
    return ((u-x)*(h-y)-(w-x)*(v-y))/2

def Fint(x):
    return x*x-x-2*x**3/9

if __name__=="__main__":
    assert __debug__
    triangles=list(cells())
    assert all(area(t)<0 for t in triangles)
    assert sum(-area(t) for t in triangles)==9
    vals=[c for t in triangles for c in bern(t)]
    assert len(vals)==1080 and min(vals)>=0
    a,b=F(317,500),F(343,500)
    assert 2*a-1-2*a*a/3>0
    h=1-b/2+(Fint(b)-Fint(a))/(4*b)
    sq=h*h*b/2
    assert sq>F(4,27)
    assert F('0.385106796074593')**2<sq<F('0.385106796074594')**2
    print(json.dumps(dict(triangles=len(triangles),area=9,
        coefficients=len(vals),minimum=str(min(vals)),zeros=vals.count(0),
        maximum=str(max(vals)),c1_squared=str(sq),
        c1_enclosure=['0.385106796074593','0.385106796074594']),indent=2))
    a,b=F(633975,1000000),F(685567,1000000)
    assert 0<a<b<1
    assert 2*a-1-2*a*a/3>0
    h=1-b/2+(Fint(b)-Fint(a))/(4*b)
    new_sq=h*h*b/2
    assert h>0 and new_sq>sq
    assert F('0.38510683529987')**2<new_sq<F('0.38510683529988')**2
    assert F('6.742757580388')<1/new_sq<F('6.742757580389')
    print(json.dumps(dict(improved_square=str(new_sq),
        reciprocal_square=str(1/new_sq)),indent=2))
