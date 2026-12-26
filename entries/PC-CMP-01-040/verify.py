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

def distinct_codes():
    results=[]
    for n,p in [(2,5),(3,13),(4,5)]:
        W=list(product(range(p),repeat=n))
        ball=[(0,)*n]
        for i,j in combinations(range(n),2):
            for a,b in product([-1,1],repeat=2):
                v=[0]*n
                v[i],v[j]=a,b
                ball.append(tuple(v))
        # All matrices in reduced row echelon form defining a linear quotient.
        # Choose the pivot columns then enumerate every possible free entry.
        rank=1 if n<=3 else 2
        kernels=set()
        cosets=set()
        tried=0
        for pivots in combinations(range(n),rank):
            free=[(i,j) for i,h in enumerate(pivots) for j in range(h+1,n) if j not in pivots]
            for values in product(range(p),repeat=len(free)):
                X=[[0]*n for _ in pivots]
                for i,j in enumerate(pivots): X[i][j]=1
                for (i,j),v in zip(free,values): X[i][j]=v
                def q(z):
                    return tuple(sum(a*b for a,b in zip(row,z))%p for row in X)
                tried+=1
                if len({q(z) for z in ball})!=len(ball): continue
                fibres={}
                for z in W: fibres.setdefault(q(z),set()).add(z)
                kernels.add(frozenset(fibres[(0,)*rank]))
                cosets.update(frozenset(A) for A in fibres.values())
        results.append(dict(n=n,rref=tried,kernels=len(kernels),centers=len(cosets)))
    assert [row['kernels'] for row in results]==[2,8,12]
    assert [row['centers'] for row in results]==[10,104,300]
    return results

def spectra():
    out=[]
    for n,p in [(2,5),(3,13)]:
        vecs=[x for x in product(range(p),repeat=n) if
              len({(x[i]*a+x[j]*b)%p for i,j in combinations(range(n),2)
                   for a,b in product((-1,1),repeat=2)}-{0})==p-1]
        assert all(sum(i*i for i in x)%p==0 for x in vecs)
        assert all(any((x[i]*y[j]-x[j]*y[i])%p for i,j in combinations(range(n),2))
                   == bool(sum(i*j for i,j in zip(x,y))%p) for x in vecs for y in vecs)
        out.append(dict(n=n,count=len(vecs),kernels=len(vecs)//(p-1)))
    from collections import Counter
    chars=Counter()
    # Exact representation S=(a+b sqrt(5))/2.
    def tr(x,d):
        h=[(4,0),(-1,1),(-1,-1)]
        vals=[tuple((-1)**(d*j)*i for i in h[min(j*d%5,(-j*d)%5)]) for j in x]
        return tuple(map(sum,zip(*vals)))
    for x in product(range(10),repeat=4):
        a,b=tr(x,1)
        c,d=tr(x,2)
        if (a*a+5*b*b,2*a*b)!=(24+2*c,2*d) or (c,d)!=tr(x,4): continue
        if (c*c+5*d*d,2*c*d)!=(24+2*c,2*d): continue
        assert sum(j%2 for j in x) in (0,4) and sum(j*j for j in x)%5==0
        chars[str((a,b,c,d))]+=1
    W=list(product(range(5),repeat=4))
    Z=[x for x in W if sum(j*j for j in x)%5==0]
    for y in W:
        counts=Counter(sum(i*j for i,j in zip(x,y))%5 for x in Z)
        assert len({counts[k] for k in range(1,5)})==1
        assert counts[0]-counts[1]==125*(not any(y))+25*(y in Z)-5
    assert sum(chars.values())==288 and len(Z)==145
    return dict(prime=out,characters=dict(chars),cone=len(Z),transforms=len(W))

def run_torus():
    return [torus(5,((1,2),(0,0))),torus(13,((1,3,4),(0,0,0),(0,0,0))),
            torus(5,((1,2,0,0),(0,0,1,2),(0,0,0,0),(0,0,0,0)))]

if __name__=='__main__':
    assert __debug__
    print(json.dumps(dict(tori=run_torus(),spectra=spectra(),codes=distinct_codes()),indent=2))
