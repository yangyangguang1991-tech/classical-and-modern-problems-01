'use strict';
// Rebuild a cyclic Bose-Chowla set using the field where F_11^2 has i^2 = -1.
function modularSet(){
    const p=11, M=p*p-1;
    for(let u=1;u<p;u++)for(let v=1;v<p;v++){
        let a=1,b=0,order=0;const B=[];
        for(let k=0;k<M;k++){
            if(b===v)B.push(k);
            [a,b]=[(u*a-v*b+p*p)%p,(v*a+u*b)%p];
            if(a===1&&b===0){order=k+1;break}
        }
        if(order!==M)continue;
        const sums=new Set();
        for(let i=0;i<B.length;i++)for(let j=0;j<=i;j++)sums.add((B[i]+B[j])%M);
        if(B.length!==p||sums.size!==p*(p+1)/2)throw Error('Finite field');
        return {M,B,primitive:[u,v]};
    }
    throw Error('No generator');
}
function check(){
    const {M,B,primitive}=modularSet();
    const P=487,n=103;
    for(let i=2;i*i<=P;i++)if(P%i===0)throw Error('Expected prime');
    const who=new Int16Array(P);who.fill(-1);
    const sizes=[];
    for(let j=0;j<B.length;j++){
        let length=0;
        for(let b=0;b<P;b++)if(0<=2*(M*b-B[j]*P)&&2*(M*b-B[j]*P)<P){who[b]=j;length++}
        sizes.push(length);
    }
    const population=Array(B.length+1).fill(0),mark=new Int32Array(B.length);
    const single=new Int32Array(n);
    let running=0;
    for(let a=0;a<P;a++)for(let b=0;b<P;b++){
        let total=0,t=b;mark.fill(-1);
        for(let x=0;x<n;x++){
            const j=who[t];t+=a;if(t>=P)t-=P;
            if(j<0)continue;
            single[x]++;
            if(mark[j]<0){
                total++;mark[j]=x;
            }
        }
        population[total]++;running+=total;
    }
    let pair=0;
    // Count all pair events from their two independent image coordinates.
    for(const length of sizes)pair+=length*length;
    const linear=P*sizes.reduce((a,b)=>a+b,0);
    if(!single.every(x=>x===linear))throw Error('Marginal count');
    const lower=n*linear-n*(n-1)/2*pair;
    if(running<lower)throw Error('Failed lower bound');
    return {P,n,M,B,primitive,sizes,population,exactMeanNumerator:running,lowerNumerator:lower,denominator:P*P};
}
console.log(JSON.stringify(check()));
