"""Finite examples and arithmetic checks. Run with assertions enabled."""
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


if __name__=='__main__':
    print(json.dumps(balanced(),indent=2))
