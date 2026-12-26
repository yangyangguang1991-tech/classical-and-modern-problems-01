"""Necessary rows and numerical endpoint comparisons."""
import json
from fractions import Fraction as F
from math import ceil, floor, log

def phase(x):
    return x-ceil(x)+1

def limits(A,B,w,p,alpha,cap):
    return ([B*w/(1+w*phase(p+n*alpha))-n for n in range(cap+1)],
            [A*w/(1+w*phase(p-(n+1)*alpha))-n for n in range(cap+1)])


def need(c,L):
    return max(0,ceil(c/(L*(L-1)))-1)


def cutoffs():
    tested=witnesses=0
    for L in [F(21,20),F(11,10),F(6,5),F(4,3),F(3,2),F(7,4),F(2),F(5)]:
        r=1/(L-1)
        cap=ceil(L*r)+2
        for j in [0,1,3,6,9,11,12]:
            B=L*j/12
            A=L-B
            for w in [r/11,r*7/8,r]:
                for i in range(1,12):
                    p=F(i,11)
                    alpha=F(i*i%13,13)
                    a,b=limits(A,B,w,p,alpha,cap)
                    assert max(a)==max(a[:1+need(B,L)])
                    assert max(b)==max(b[:1+need(A,L)])
                    tested+=1
            # For each claimed essential line find an open-set witness.
            for positive,c in [(True,B),(False,A)]:
                for k in range(1,need(c,L)+1):
                    lo,hi=F(0),r
                    target=(k+min(k+1,c*r*r/(1+r)))/2
                    for it in range(45):
                        w=(lo+hi)/2
                        if c*w*w<target*(1+w):lo=w
                        else:hi=w
                    assert k<c*w*w/(1+w)<k+1 and w<r
                    t=F(1,10**10)
                    p=1-(k-F(1,2))*t
                    if positive:
                        a,b=limits(A,B,w,p,t,cap)
                    else:
                        b,a=limits(A,B,w,p-t,-t,cap)
                    all_lines=max(0,1-max(a)-max(b))
                    skip=max(0,1-max(a[:k]+a[k+1:])-max(b))
                    assert all_lines<skip
                    witnesses+=1
    a,b=limits(0,F(11,10),F(3),F(9,10),F(11,100),11)
    assert a[0]==F(33,37)<F(19,20)<1<a[1]==F(330,103)-1 and max(b)==0
    assert F(103,100)*F(39,20)/3==F(1339,2000)
    return dict(tests=tested,essential_witnesses=witnesses,example=[str(a[0]),str(a[1])])


def endpoint():
    # Left and right Riemann sums in p bound the exact integral.
    # The integrated value in w has the absolutely convergent expansion
    # sum_{k>=0} (p/L)^k / ((k+2)L), by the change of variable in the endpoint integral.
    rows=[]
    for L in [2,3,4,10,32]:
        n=2048
        def f(i):
            x=i/(n*L)
            v=0.0
            for k in range(64,-1,-1):
                v=x*v+1/(k+2)
            return v/L
        vals=[f(i) for i in range(n+1)]
        low=sum(vals[:-1])/n
        high=sum(vals[1:])/n
        closed=1+(L-1)*log(1-1/L)
        assert low<closed<high and high-low<0.0001
        rows.append(dict(L=L,lower=round(low,10),scaled=round(closed,10),upper=round(high,10)))
    return rows

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(cutoffs=cutoffs(),endpoint=endpoint()),indent=2))
