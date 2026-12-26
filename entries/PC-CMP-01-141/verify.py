"""Testing row endpoints against all indices."""
from fractions import Fraction as F
import json


def lines():
    # Exact test of the line reduction with a separate brute-force score for all lines.
    count=equal=passed=early=0
    for w in (29,53,107,229,503):
        L=97*w
        for x in (1,11,32,61,81,96):
            for t in range(x,12*97,11):
                for b in (1,21,49,93):
                    hnum=b
                    # h=b/L. p_j = 1 - ((x+j*t) mod L)/L.
                    def good(j):
                        return (L+97-(x+j*t)%L)*((j+1)*L-hnum)>=L*L
                    slow=all(good(j) for j in range(w+1))
                    idx={0,w}
                    for m in range(1,(x+w*t)//L+1):
                        k=(m*L-x-1)//t
                        if (m*L-x)%t==0:
                            equal+=1
                        idx.update((k,k+1))
                    fast=all(good(j) for j in idx)
                    assert slow==fast
                    count+=1
                    passed+=slow
                    early+=not slow and good(0)
    assert min(passed,early,equal)>0
    return dict(tests=count,passed=passed,roundoff_boundaries=equal,later_failures=early)

if __name__=='__main__':
    assert __debug__
    print(json.dumps(lines(),indent=2))
