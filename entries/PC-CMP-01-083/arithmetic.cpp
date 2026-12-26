// Arithmetic verifier for the signed triple-error ball, C++17.
// All factors in the elementary tests are checked implicitly by division.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using Z=std::uint64_t;
using namespace std;
static Z size_of_ball(Z n){
    return (4*n*n*n + 8*n+3 - 6*n*n)/3;
}
static bool elementary(Z n, const vector<int>& primes) {
    Z m=size_of_ball(n);
    if (m%3) return true;
    while(m%3==0) m/=3;
    const Z a=12*(n*n+1), k=3*(2*n+1);
    for(Z p:primes) {
        if(p>2*n+1 || m==1) break;
        if(m%p) continue;
        Z x=1,y=1,i=0;
        for(i=1;i<=(p-1)/2;++i){
            x=x*4%p;
            y=y*9%p;
            if((a+p-(k%p)*x%p+2*y)%p==0)break;
        }
        if(i>(p-1)/2) return true;
        do {m/=p;} while(m%p==0);
    }
    if (m==1) return false;
    // Hold the reduced powers modulo the original cofactor.
    const Z modulus=m;
    Z x=k%modulus,y=2%modulus;
    for(Z i=1;i<=n;++i) {
        x=x*4%modulus;
        y=y*9%modulus;
        Z value=a+modulus-x+y;
        Z g=gcd(value,m);
        while(g>1) {
            m/=g;
            if(m==1)return false;
            g=gcd(value,m);
        }
    }
    return m>1;
}
int main() {
    const int bound=250000;
    vector<int> primes;
    vector<bool> covered(2*bound+2);
    for(int i=2;i<=2*bound+1;++i) if(!covered[i]){
        if(i>3)primes.push_back(i);
        for(int j=i+i;j<=2*bound+1;j+=i)covered[j]=true;
    }
    vector<unsigned char> done(bound+1);
#ifdef _OPENMP
#pragma omp parallel for num_threads(5) schedule(dynamic,32)
#endif
    for(int n=4;n<=bound;++n) done[n]=elementary(n,primes);
    for(int n=4;n<=bound;++n) if(!done[n]) cout<<n<<'\n';
    return !cout.good();
}
