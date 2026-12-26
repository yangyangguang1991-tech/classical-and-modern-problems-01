"""Integer interval proof of an infinite periodic-tail stationary local maximum at rational w."""
import json
from fractions import Fraction as F

S=10**85
SIZE=6
class I:
    """Closed interval with endpoints divided by a single positive integer S."""
    __slots__=('l','h')
    def __init__(self,l,h):
        self.l=l;self.h=h
    @classmethod
    def point(cls,v):
        t=F(v)*S
        return cls(t.numerator//t.denominator,-((-t.numerator)//t.denominator))
    def __add__(self,o):return I(self.l+o.l,self.h+o.h)
    def __sub__(self,o):return I(self.l-o.h,self.h-o.l)
    def __neg__(self):return I(-self.h,-self.l)
    def __mul__(self,o):
        p=(self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h)
        return I(min(p)//S,-((-max(p))//S))
    def inv(self):
        if self.l<=0<=self.h:raise ArithmeticError('Interval division by zero')
        return I(S*S//self.h,-((-S*S)//self.l))
    def __truediv__(self,o):return self*o.inv()
    def magnitude(self):return max(abs(self.l),abs(self.h))

zero=I(0,0);one=I(S,S)
class Jet:
    """First partial derivatives in all six real variables."""
    __slots__=('v','d')
    def __init__(self,v,d=None):self.v=v;self.d=d or [zero]*SIZE
    def __add__(self,o):return Jet(self.v+o.v,[u+v for u,v in zip(self.d,o.d)])
    def __sub__(self,o):return Jet(self.v-o.v,[u-v for u,v in zip(self.d,o.d)])
    def __neg__(self):return Jet(-self.v,[-u for u in self.d])
    def __mul__(self,o):return Jet(self.v*o.v,[u*o.v+self.v*v for u,v in zip(self.d,o.d)])
    def inv(self):
        r=self.v.inv();coef=-(r*r);return Jet(r,[coef*u for u in self.d])

class C:
    __slots__=('r','i')
    def __init__(self,r,i=None):self.r=r;self.i=i or Jet(zero)
    def __add__(self,o):return C(self.r+o.r,self.i+o.i)
    def __sub__(self,o):return C(self.r-o.r,self.i-o.i)
    def __neg__(self):return C(-self.r,-self.i)
    def __mul__(self,o):return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
    def __truediv__(self,o):
        inv=(o.r*o.r+o.i*o.i).inv()
        return C((self.r*o.r+self.i*o.i)*inv,(self.i*o.r-self.r*o.i)*inv)
def const(v):return C(Jet(I.point(v)))
Z,U,H=const(0),const(1),const(F(1,2))
def plus(A,B):return tuple(x+y for x,y in zip(A,B))
def mult(A,B):
    a,b,c,d=A;e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def prod(X,Y):
    a,da=X;b,db=Y
    return mult(a,b),plus(mult(da,b),mult(a,db))
identity=((U,Z,Z,U),(Z,Z,Z,Z))
def at(z,h):
    # Divide the ordinary one-site matrix by 2, exactly. Its Möbius map is unchanged.
    return ((Z,H,-H,(z-h)*H),(Z,Z,Z,H))
def power(A,n):
    B=identity
    while n:
        if n&1:B=prod(B,A)
        n//=2
        if n:A=prod(A,A)
    return B
def word(z,w,stop,pure,t):
    B=identity;start=1;direction=1
    for end in [*pure,stop-1]:
        length=end-start+1
        h=w if direction*(-1)**start==1 else -w
        first=at(z,h);piece=power(prod(first,at(z,-h)),length//2)
        if length&1:piece=prod(piece,first)
        B=prod(B,piece);start=end+1;direction=-direction
    return prod(B,at(z,w*(t+t-U)))

def evaluate(box,m,w):
    vars=[Jet(v,[one if j==k else zero for k in range(SIZE)]) for j,v in enumerate(box)]
    x,y,u,v,t0,t1=vars
    z=C(x,y);tail=C(u,v);t0=C(t0);t1=C(t1);w=const(w)
    (A,B,C0,D),(Az,Bz,Cz,Dz)=word(z,w,3*m-4,[m-2,2*m-4],t0)
    (a,b,c,d),(az,bz,cz,dz)=word(z,w,2*m-2,[m-2],t1)
    L=c*tail+d;den=C0*tail+D;num=A*tail+B
    secular=z-w-C(Jet(zero),Jet(I.point(2)))-num/den
    fixed=L*tail-a*tail-b
    vt=(az*tail+bz-tail*(cz*tail+dz))/(c*tail+L-a)
    denz=Cz*tail+C0*vt+Dz;numz=Az*tail+A*vt+Bz
    K=den*den-(numz*den-num*denz)
    return [secular.r,secular.i,fixed.r,fixed.i,K.i,L.i],K.r.v,L.r.v

def average(Ix):return F(Ix.l+Ix.h,2*S)
def inverse(A):
    n=len(A)
    t=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=max(range(j,n),key=lambda i:abs(t[i][j]))
        if not t[i][j]:raise ArithmeticError('Singular numerical preconditioner')
        t[i],t[j]=t[j],t[i];v=t[j][j];t[j]=[x/v for x in t[j]]
        for i in range(n):
            if i!=j:
                v=t[i][j];t[i]=[x-v*y for x,y in zip(t[i],t[j])]
    return [r[n:] for r in t]
def isolve(A,b):
    """Interval Gaussian elimination enclosing the unique solution of a real linear system."""
    M=[list(a)+[v] for a,v in zip(A,b)];n=len(M)
    for j in range(n):
        i=max(range(j,n),key=lambda i:abs(M[i][j].l+M[i][j].h))
        M[j],M[i]=M[i],M[j];diag=M[j][j]
        if diag.l<=0<=diag.h:raise ArithmeticError('Singular implicit Jacobian enclosure')
        M[j]=[v/diag for v in M[j]]
        for i in range(n):
            if i==j:continue
            coef=M[i][j];M[i]=[x-coef*y for x,y in zip(M[i],M[j])]
    return [r[-1] for r in M]

def main():
    data={"w":"588607/100000000","m":401,"radius":"1e-26","variables":["Re z","Im z","Re tail","Im tail","first fraction","repeated fraction"],"centre":["0.0098095797090325569247947335133653324001278960597941421301938753016","1.5000410535657518015511236341721530509764695278057530529871732295","0.0039235097090325569247947335133653324001278960597941421301938753016","-0.49995894643424819844887636582784694902353047219424694701282677047","0.28553476614191654141496596863881826077992027438410043499704728619","0.44967195700869193057575244216329581003806052328730602232596161498"]}
    m=data['m'];w=F(data['w']);radius=F(data['radius'])
    centers=[F(v) for v in data['centre']]
    small=[I.point(v) for v in centers];rr=I.point(radius)
    box=[I(v.l-rr.h,v.h+rr.h) for v in small]
    centre,_,_=evaluate(small,m,w);wide,K,L=evaluate(box,m,w)
    inv=inverse([[average(x) for x in row.d] for row in centre])
    R=[[I.point(v) for v in row] for row in inv]
    row_sums=[];image=[]
    for i in range(SIZE):
        offset=sum((R[i][k]*centre[k].v for k in range(SIZE)),zero)
        norm=0
        for j in range(SIZE):
            term=sum((R[i][k]*wide[k].d[j] for k in range(SIZE)),zero)
            norm+=((one if i==j else zero)-term).magnitude()
        row_sums.append(F(norm,S));image.append(F(offset.magnitude(),S)/radius+F(norm,S))
    if max(row_sums)>=F(9,10**15) or max(image)>=F(9,10**15):raise ArithmeticError('Contraction box failed')
    if not (box[1].l>0 and box[3].h<0 and min(box[4].l,box[5].l)>0 and max(box[4].h,box[5].h)<S
            and K.l>0 and L.h<-S):raise ArithmeticError('Wrong eigenvalue or phase branch')
    # The first four equations keep the boundary root and the Weyl fixed point implicit.
    A=[r.d[:4] for r in wide[:4]];schur=[[],[]]
    for j in (4,5):
        dv=isolve(A,[-r.d[j] for r in wide[:4]])
        for k in range(2):
            row=wide[4+k].d;schur[k].append(row[j]+sum((v*b for v,b in zip(row[:4],dv)),zero))
    det=schur[0][0]*schur[1][1]-schur[0][1]*schur[1][0]
    if schur[0][0].l*125<=S or (L*det).l*10**6<=39*S:raise ArithmeticError('Hessian sign certificate failed')
    def dec(x):return float(F(x,S))
    print(json.dumps(dict(m=m,prefixPin=3*m-4,period=2*m-2,amplitude=str(w),radius=str(radius),
         first=data['centre'][4],repeated=data['centre'][5],
         jacobianMaxRowSumUpper=float(max(row_sums)),relativeImageRadiusUpper=float(max(image)),
         K=[dec(K.l),dec(K.h)],L=[dec(L.l),dec(L.h)],
         firstPhaseDerivativeLower=dec(schur[0][0].l),signedDeterminantLower=dec((L*det).l),
         strictLocalMaximum=True)))
if __name__=='__main__':main()
