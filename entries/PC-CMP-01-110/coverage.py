"""Rational lower bounds on the proportion of strict finite phase itineraries."""
from fractions import Fraction as F

def arcs(K,e):
    endpoints=[]
    for j in range(1,K+1):
        for k in range(j+2):
            lo=max(F(0),(2*k-e)/j)
            hi=min(F(2),(2*k+F(63,100)-e)/j)
            if lo<hi:
                endpoints.append((lo,hi))
    merged=[]
    for a,b in sorted(endpoints):
        if not merged or merged[-1][1]<a:
            merged.append((a,b))
        else:
            merged[-1]=(merged[-1][0],max(merged[-1][1],b))
    return merged

def measure(K):
    A=arcs(K,F(0))
    B=arcs(K,F(8,15))
    total=F(0)
    i=j=0
    while i<len(A) and j<len(B):
        total+=max(F(0),min(A[i][1],B[j][1])-max(A[i][0],B[j][0]))
        if A[i][1]<B[j][1]:
            i+=1
        else:
            j+=1
    return total/2

if __name__=='__main__':
    for K in (4,8,16,32,128,256,512):
        v=measure(K)
        print(K,v,float(v))
