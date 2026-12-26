"""Finite examples and arithmetic checks. Run with assertions enabled."""
from itertools import product
from math import gcd
import json


def balanced():
    out=[]
    # i suppressed. U has s-1 bits and W has s+1 bits.
    for s in range(2,9):
        ct=[0,0,0]
        full=(1<<(2*s))-1
        U=(1<<(s-1))-1
        W=full^U
        for b in range(2,s+1):
            H=((1<<b)-1)<<(s-1)
            for mask in range(full+1):
                B=mask&U
                D=mask&W
                # Middle face versus 0 and d_i.
                def conflict(u,v):
                    return u<=s and v<=s
                assert conflict(B.bit_count()+1,D.bit_count()) or conflict(
                    (B|(H&~D)).bit_count(),1+(D&~H).bit_count())
                ct[0]+=1
                if H|D!=W or conflict((B|(H&~D)).bit_count(),(D&~H).bit_count()):
                    continue
                ct[1]+=1
                K=W&~D
                assert K and 1<=D.bit_count()<=B.bit_count()<=s-1
                k=K&-K
                Up=U|k
                Wp=W^k
                E=Wp
                while True:
                    assert conflict(((Up&~B)|(D&~E)).bit_count(),1+(E&~D).bit_count())
                    ct[2]+=1
                    if E==0:break
                    E=(E-1)&Wp
        out.append(dict(s=s,middle=ct[0],possible_second=ct[1],final_conflicts=ct[2]))
    return out


def direct_torus(moduli):
    n=len(moduli)
    s=n//2
    pts=list(product(*(range(k) for k in moduli)))
    ix={v:i for i,v in enumerate(pts)}
    def add(i,j):
        return ix[tuple((a+b)%m for a,b,m in zip(pts[i],pts[j],moduli))]
    ball=[ix[a] for a in product((0,1),repeat=n) if sum(a)<=s]
    return len(pts),add,ball


def skew(s,k,twist):
    # For the first 2s coordinates retain parity p and carry
    # (sum(x_j)-wt(p))/2. Either keep carry mod k and a separate
    # last-coordinate parity, or add k*x_last to carry modulo 2k.
    m=2*s
    mask=(1<<m)-1
    def add(i,j):
        a,b=i>>m,j>>m
        c=(i&j&mask).bit_count()
        if twist:t=(a+b+c)%(2*k)
        else:t=(a%k+b%k+c)%k+k*((a//k)^(b//k))
        return (t<<m)|((i^j)&mask)
    ball=[p+(k<<m)*t for p in range(1<<m) for t in (0,1) if p.bit_count()+t<=s]
    return (2*k)<<m,add,ball


def cover(group):
    N,add,B=group
    assert len(B)==len(set(B)) and N%len(B)==0
    size=N//len(B)
    full=(1<<N)-1
    first=sum(1<<x for x in B)
    options=[[] for _ in range(N)]
    tiles={}
    for i in range(1,N):
        if (first>>i)&1:continue
        pt=[]
        for j in B:
            q=add(i,j)
            if (first>>q)&1:break
            pt.append(q)
        else:
            tile=sum(1<<z for z in pt)
            assert tile.bit_count()==len(B)
            tiles[i]=tile
            for q in pt:
                options[q].append(i)
    solutions=[]
    def visit(rest,selected):
        if not rest:
            assert len(selected)==size
            solutions.append(tuple(sorted(selected)))
            return
        r=(rest&-rest).bit_length()-1
        for i in options[r]:
            v=tiles[i]
            if v&rest==v:visit(rest^v,selected+[i])
    visit(full^first,[0])
    assert len(solutions)==len(set(solutions))
    # Translate each selected center to 0, then choose a canonical representative.
    inv={0:0}
    for sol in solutions:
        for x in sol:
            if x not in inv:inv[x]=next(i for i in range(N) if add(i,x)==0)
    orbits={min(tuple(sorted(add(inv[z],x) for x in sol)) for z in sol) for sol in solutions}
    return dict(points=N,through_origin=len(solutions),total=len(solutions)*len(B),orbits=len(orbits))


def necklace(g):
    return sum((1+int((g//gcd(g,t))%2==0))*2**gcd(g,t) for t in range(g))//(2*g)


def twisted(g):
    total=sum(2**(gcd(2*g,k)//2) for k in range(2*g)
              if (2*g//gcd(2*g,k))%2)
    assert total%(2*g)==0
    return total//(2*g)


def words(k,twist=False):
    keys=set()
    for t in product((0,1),repeat=k):
        u=t+tuple(x^1 for x in t) if twist else t
        keys.add(min(tuple(x^b for x in u[i:]+u[:i]) for i in range(len(u)) for b in (0,1)))
    return len(keys)


def tori():
    records=[]
    for mod in [(2,2,2),(2,4,4),(2,4,8),(3,4,4),(4,4,4),(4,4,6),(4,6,6),
                (6,6,6),(2,2,2,2,2),(2,2,2,4,4),(2,2,4,4,4),(2,)*7,(2,)*9]:
        n=len(mod)
        row=cover(direct_torus(mod))
        if all(t%2==0 for t in mod):
            gs=[gcd(*(m//2 for j,m in enumerate(mod) if j!=i)) for i in range(n)]
            assert row['total']==2**(n-1)+2**(n-2)*sum(2**g-2 for g in gs)
            assert row['orbits']==1+sum(necklace(g)-1 for g in gs)
        else:assert row['total']==0
        records.append(dict(moduli=mod,**row))
    return records


def nonrectangular():
    records=[]
    for s in range(1,6):
        for k in range(1,6):
            for twist in (False,True):
                row=cover(skew(s,k,twist))
                # With a twist only the final axis is eligible and
                # constants are forbidden. Without one, other axes
                # have step 1, and the constant family is counted once.
                assert row['total']==(1<<(2*s-1+k))
                assert row['orbits']==words(k,twist)==(twisted(k) if twist else necklace(k))
                records.append(dict(s=s,k=k,twist=twist,**row))
    return records


if __name__=='__main__':
    assert __debug__
    ns=[necklace(g) for g in range(1,13)]
    assert ns==[words(g) for g in range(1,13)]
    twists=[twisted(g) for g in range(1,13)]
    assert twists==[words(g,True) for g in range(1,13)]
    print(json.dumps(dict(twists=twists,faces=balanced(),rectangles=tori(),skew=nonrectangular(),necklaces=ns),indent=2))
