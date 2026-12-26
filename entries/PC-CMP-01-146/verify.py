"""Rotation estimates on a rational grid."""
import json
from fractions import Fraction
def main():
    total=passed=longest=0
    for den in [31,64,97,125,211,256,509]:
        for e in sorted(set([0,1,den//11,(den-1)//4])):
            for s in sorted(set([0,1 if e else 0,e//2,e])):
                for a in range(den):
                    short=a<s
                    for j in range(1,65):
                        total+=1
                        if ((j*a-s)%den)*(j+1)<den-e:break
                        passed+=1
                        if j>1:
                            short |= ((j-1)*j*a>=(j-1)**2*den-e and j*a<(j-1)*den+s)
                        assert short or a*j*(j+1)>=j*j*den-e
                        longest=max(longest,j)
    bounds=[]
    for k in range(3,24):
        t=2**k
        v=Fraction(1,t)
        # log(2Y) <= j+1 on the dyadic grid Y=2^j
        scale=v*(v+v**8+sum((Fraction(1,2**j)+v*(j+1))*(v*2**j+v**8*4**j) for j in range(2,k+1)))
        assert scale < 6*(k+1)*v*v
        bounds.append([k,scale.numerator,scale.denominator])
    print(json.dumps(dict(tests=total,surviving_prefixes=passed,depth=longest,sums=bounds)))
if __name__=='__main__': main()
