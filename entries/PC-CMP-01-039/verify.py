import json
from itertools import combinations,product
from math import isqrt,prod,comb

def torus(p,X):
    n=len(X)
    def shift(z,step):
        a=list(z)
        for i,u in step:
            a[i]=(a[i]+u)%p
        return tuple(a)
    T=[((i,u),) for i in range(n) for u in (-1,1)]
    V=[()]+[((i,u),(j,v)) for i,j in combinations(range(n),2) for u,v in product((-1,1),repeat=2)]
    G=list(product(range(p),repeat=n))
    def f(x):
        return int(all(sum(i*j for i,j in zip(x,row))%p==0 for row in X))
    table={z:f(z) for z in G}
    def op(U,d,F):
        return {z:sum(F[shift(z,[(i,u*d) for i,u in step])] for step in U) for z in G}
    k,c=2*n,2*n-2
    for d in (1,2,4):
        assert set(op(V,d,table).values())=={1}
        H=op(T,d,table)
        assert set(H.values())=={0,1}
        assert H==op(T,3*d,table)
        H2,H4=op(T,2*d,table),op(T,4*d,table)
        T2=op(T,d,H)
        T4=op(T,d,op(T,d,T2))
        for z in G:
            rhs=c*c*table[z]+(2*c-1)*H2[z]+H4[z]
            assert T4[z]-T2[z]==2*(k*k+c+k)+rhs
            assert (rhs-c*c)%3==0
    return dict(period=p,dimension=n,points=len(G),centers=sum(table.values()))

def run_torus():
    return [torus(5,((1,2),(0,0))),torus(13,((1,3,4),(0,0,0),(0,0,0))),
            torus(5,((1,2,0,0),(0,0,1,2),(0,0,0,0),(0,0,0,0)))]

if __name__=='__main__':
    assert __debug__
    print(json.dumps(run_torus(),indent=2))
