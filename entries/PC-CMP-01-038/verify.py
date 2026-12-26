import json
from itertools import combinations,product
from math import isqrt,prod,comb

def groups(moduli):
    G=list(product(*(range(m) for m in moduli)))
    N=prod(moduli)
    n=(1+isqrt(2*N-1))//2
    assert 1+2*n*(n-1)==N
    def add(x,y): return tuple((a+b)%m for a,b,m in zip(x,y,moduli))
    def mul(j,x): return tuple((j*a)%m for a,m in zip(x,moduli))
    reps=[x for x in G if x<mul(-1,x)]
    pairs={(x,y):{add(mul(i,x),mul(j,y)) for i,j in product((1,-1),repeat=2)} for x,y in combinations(reps,2)}
    good=[]
    for L in combinations(reps,n):
        if len(set.union(*(pairs[P] for P in combinations(L,2)))) != N-1:
            continue
        A=set(L)|{mul(-1,x) for x in L}
        assert {mul(3,x) for x in A}==A
        B={mul(2,x) for x in A}
        for x in G[1:]:
            assert ((x in B)+(4*n-5)*(x in A)-(2*n-2)**2)%3==0
        good.append(L)
    return dict(moduli=moduli,n=n,checked=comb(len(reps),n),covers=len(good),witness=good[:1])

def packing():
    checked=0
    small=0
    for N in range(5,40,2):
        if N%3==0: continue
        for n in range(2,5):
            k=2*n
            h=N-1-k*(k-2)//2
            if h<0: continue
            for L in combinations(range(1,1+N//2),n):
                sums={(i*x+j*y)%N for x,y in combinations(L,2) for i,j in product((-1,1),repeat=2)}
                if len(sums)!=N-h-1: continue
                A=set(L)|{N-x for x in L}
                H=set(range(1,N))-sums
                lift=lambda A,j:{j*x%N for x in A}
                B=lift(A,2)
                P,Q=lift(A,3)-A,A-lift(A,3)
                assert len(P)==len(Q)==len(B&H)
                c=k-2
                K=N-2*(c+k+h)
                def conv(X,Y):
                    R=[0]*N
                    for x in X:
                        for y in Y: R[(x+y)%N]+=1
                    return R
                AP,AQ,HH,BH=conv(A,P),conv(A,Q),conv(H,H),conv(B,H)
                B2,H2=lift(B,2),lift(H,2)
                for g in range(N):
                    t=K+c*c*(g==0)+(2*c-1)*((g in B)+(g in H))+(g in B2)+(g in H2)+HH[g]-BH[g]
                    assert (AP[g]-AQ[g]-t)%3==0
                checked+=1
                small+=int(h==0)
    for h in range(2,2001,2):
        k=10*h+4
        assert (3*h+2)*k+h*h+2*h+1 < 1+k*(k-2)//2+h
        assert h*k>10*h*h+3*h
        if h>=4:
            assert (h-1)*k>h*h+h+1+9*h*(h-1)
        else:
            assert k%3!=1 and (h-1)*(k+2)>h*h+h+1+9*h*(h-1)
    return dict(identities=checked,perfect=small)

if __name__=='__main__':
    assert __debug__
    rows=[groups(d) for d in [(5,),(13,),(25,),(5,5),(41,)]]
    assert [z['covers'] for z in rows]==[1,2,0,15,0]
    print(json.dumps(dict(exact=rows,packing=packing()),indent=2))
