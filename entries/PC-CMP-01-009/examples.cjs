function testGeometry(){
 function check(D){const v=D.length*(D.length-1)+1,I=Array.from({length:v},(_,i)=>i),m=x=>(x%v+v)%v;
  if(I.some(t=>D.filter(x=>D.includes(m(x-t))).length!==(t?1:D.length)))throw Error('difference set');
  const gcd=(a,b)=>b?gcd(b,a%b):a;
  const col=(B,P)=>{const C=I.map(()=>new Uint8Array(v));for(const h of B){const l=B.map(y=>m(P-h+y));
   for(const x of l)for(const y of l)if(x!==y)C[x][y]=1;}return C;};
  const C=col(D,0);let cases=0,sum=0,min=Infinity,max=0;
  for(const d of I.filter(i=>gcd(i,v)===1)){const E=D.map(x=>m(d*x)),z=I.map(g=>D.filter(x=>E.includes(m(x-g))).length);
   for(const t of I){const B=col(E,t);let cnt=0;for(const x of I)for(const y of I)cnt+=C[x][y]*B[x][y];
    if(cnt!==I.reduce((n,g)=>n+z[m(g-t)]*z[g]*(z[g]-1),0))throw Error('convolution');
    cases++;sum+=cnt;min=Math.min(min,cnt);max=Math.max(max,cnt);}}return {cases,min,max,sum};}
 function height(N){const F=(a,b)=>Math.max(a+b,b-2*a,a-2*b),m=x=>(x%N+N)%N;
  const g=(a,b)=>{a=m(a);b=m(b);return Math.min(F(a,b),F(a-N,b),F(a,b-N),F(a-N,b-N));};
  let max=-1,at;for(let a=0;a<N;a++)for(let b=0;b<N;b++){const t=Math.min(g(a,b),3*g(2*a-b,a+b));
   if(t>max){max=t;at=[a,b];}}return {N,max,at};}
 return [check([0,1,3,9]),check([0,1,3,8,12,18]),height(3000)];
}


console.log('geometry',testGeometry());
