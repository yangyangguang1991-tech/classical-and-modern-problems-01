// Coefficients in ascending degree. Adjacency entries are 0 or 1.
function exactPolynomial(A) {
  if(!A.length) return [1n];
  const B=A.slice(1).map(row=>row.slice(1)), b=A[0].slice(1).map(BigInt);
  const tail=exactPolynomial(B), n=B.length, moments=[];
  let v=b.slice();
  for(let k=0;k<n;k++){
    moments.push(v.reduce((s,x,i)=>s+x*b[i],0n));
    v=B.map(row=>row.reduce((s,bit,i)=>bit?s+v[i]:s,0n));
  }
  const result=[0n,...tail];
  // Schur complement at the first vertex. Expand b^T(xI-B)^(-1)b at infinity.
  for(let j=1;j<=n;j++)for(let k=0;k<j;k++)result[j-k-1]-=tail[j]*moments[k];
  return result;
}


function testLocal(){
  const bin=a=>a.reduce((s,v,i)=>s|((Number(v)&1)<<i),0),deg=x=>x?31-Math.clz32(x):-1;
  function rem(x,b){while(x&&deg(x)>=deg(b))x^=b<<(deg(x)-deg(b));return x;}
  function mul(x,y){let v=0;while(y){if(y&1)v^=x;x<<=1;y>>>=1;}return v;}
  let seed=977;const coin=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31;};
  let hits={},graphs=0;
  for(const [n,m] of [[3,8],[4,64],[5,1024],[6,1000],[7,1000],[8,1000],[9,1000],[10,1000],[11,400]])for(let mask=0;mask<m;mask++){
    graphs++;const A=Array.from({length:n},()=>Array(n).fill(0));let bit=0;
    for(let i=0;i<n;i++)for(let j=0;j<i;j++,bit++)A[i][j]=A[j][i]=n>=6?coin():(mask>>bit)&1;
    const F=exactPolynomial(A),par=n%2,h=F.filter((z,i)=>i%2===par).map(z=>Number(z&1n)),H=bin(h),sq=Array(F.length).fill(0n);
    for(let i=0;i<h.length;i++)for(let j=0;j<h.length;j++)sq[par+i+j]+=BigInt(h[i]*h[j]);
    const U=bin(F.map((v,i)=>(v-sq[i])/2n)),rows=A.map(bin),cols=[],piv=[],pol=[];let x=(1<<n)-1,mu=0;
    for(let k=0;k<=n;k++){let y=x,mk=1<<k;while(y&&piv[deg(y)]){let d=deg(y);y^=piv[d];mk^=pol[d];}
      if(!y){mu=mk;break;}let d=deg(y);piv[d]=y;pol[d]=mk;cols.push(x);
      x=rows.reduce((z,r,i)=>{let u=r&x,b=0;while(u){u&=u-1;b^=1;}return z|(b<<i);},0);}
    for(const beta of [3,7,11,13,19,25,31,37,41,47,55,59,61]){
      if(rem(mu,beta)||rem(H,beta)||!rem(H,mul(beta,beta)))continue;
      const fe=(a,b)=>rem(mul(a,b),beta),lam=rem(2,beta),w=Array(n).fill(0);let coef=1;
      for(let i=cols.length-1;i>=0;i--){for(let j=0;j<n;j++)if((cols[i]>>j)&1)w[j]^=coef;
        coef=fe(coef,lam)^((mu>>i)&1);}
      if(coef||!w.some(Boolean))throw Error('Krylov vector');
      let qA=0,qJ=0;for(let i=0;i<n;i++)for(let j=0;j<i;j++){let z=fe(w[i],w[j]);qJ^=z;if(A[i][j])qA^=z;}
      let yes=qA===fe(lam,qJ);if(yes!==(!rem(U,beta)))throw Error('local determinant');
      let d=deg(beta);hits[d]??=[0,0];hits[d][0]++;if(yes)hits[d][1]++;}
  }return {graphs,hits};
}


function testLift(){
 let seed=41312,rows=[];const deg=a=>31-Math.clz32(a),rnd=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed>>>31;};
 function dm(a,b){let q=0;while(a&&deg(a)>=deg(b)){let s=deg(a)-deg(b);q^=1<<s;a^=b<<s;}return [q,a];}
 for(let n=7;n<=13;n++){let count=0,zeros=0;for(let z=0;z<150;z++){
  let A=Array.from({length:n},()=>Array(n).fill(0));for(let i=0;i<n;i++)for(let j=0;j<i;j++)A[i][j]=A[j][i]=rnd();
  let c=exactPolynomial(A).reverse(),h=0;for(let q=0;q<=n;q+=2)if(c[q]&1n)h|=1<<((n-(n%2)-q)/2);
  for(let p of [7,11,13,19,25,31]){let [h1,rem]=dm(h,p);if(rem||!dm(h1,p)[1])continue;
   const d=deg(p),N=1<<d,mul=(a,b)=>{let v=0;for(;b;b>>=1,a<<=1)if(b&1)v^=a;return dm(v,p)[1];};
   const inv=a=>{let v=1;for(let t=0;t<N-2;t++)v=mul(v,a);return v;},lift=v=>Array.from({length:d},(_,i)=>(v>>i)&1);
   const prod=(a,b)=>{let t=Array(2*d-1).fill(0);for(let i=0;i<d;i++)for(let j=0;j<d;j++)t[i+j]+=a[i]*b[j];
    for(let i=2*d-2;i>=d;i--)for(let j=0;j<d;j++)if((p>>j)&1)t[i-d+j]-=t[i];return t.slice(0,d).map(x=>x&3);};
   let B=A.map((r,i)=>r.map((v,j)=>i==j?2:v)),pc=[],r=0;
   for(let j=0;j<n;j++){let i=r;while(i<n&&!B[i][j])i++;if(i==n)continue;[B[i],B[r]]=[B[r],B[i]];
    let t=inv(B[r][j]);B[r]=B[r].map(v=>mul(v,t));for(let l=0;l<n;l++)if(l!=r&&B[l][j]){
     let a=B[l][j];B[l]=B[l].map((v,k)=>v^mul(a,B[r][k]));}pc.push(j);r++;}
   if(r!=n-1)continue;let f=Array.from({length:n},(_,i)=>i).find(i=>!pc.includes(i)),w=Array(n).fill(0);
   w[f]=1;for(let i=0;i<r;i++)w[pc[i]]=B[i][f];let ss=lift(0),qa=0;
   for(let i=0;i<n;i++){let u=prod(lift(w[i]),lift(w[i]));ss=ss.map((v,j)=>(v+u[j])&3);
    for(let j=0;j<i;j++)if(A[i][j])qa^=mul(w[i],w[j]);}
   if(ss.some(v=>v&1))throw Error('isotropy');let rhs=mul(2,ss.reduce((s,v,j)=>s|((v>>1)<<j),0)),val=lift(0);
   for(let v of c){val=prod(val,lift(2));val[0]=(val[0]+Number(v&3n))&3;}let hit=val.every(v=>v===0);
   if(hit!=(rhs===qa))throw Error('characteristic four');count++;zeros+=hit;
  }}rows.push([n,count,zeros]);}return rows;
}


function testOdd(){
 const bin=a=>a.reduce((s,v,i)=>s|((Number(v)&1)<<i),0),deg=x=>x?31-Math.clz32(x):-1;
 function rem(x,b){while(x&&deg(x)>=deg(b))x^=b<<(deg(x)-deg(b));return x;}
 function mul(x,y){let v=0;while(y){if(y&1)v^=x;x<<=1;y>>>=1;}return v;}
 function gcd(x,y){while(y)[x,y]=[y,rem(x,y)];return x;}
 function rk(ns){let b=[];for(let y of ns){while(y&&b[deg(y)])y^=b[deg(y)];if(y)b[deg(y)]=y;}return b.filter(Boolean).length;}
 function red(f,offset){const h=f.filter((_,i)=>i%2===offset).map(z=>Number(z&1n)),s=Array(f.length).fill(0n);
  for(let i=0;i<h.length;i++)for(let j=0;j<h.length;j++)s[offset+i+j]+=BigInt(h[i]*h[j]);
  return [bin(h),bin(f.map((z,i)=>(z-s[i])/2n))];}
 let seed=977,rows=[];const coin=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31;};
 for(const [n,max] of [[3,8],[5,1024],[7,1000],[9,1000],[11,400]]){let out=[0,0,0];
  for(let mask=0;mask<max;mask++){const A=Array.from({length:n},()=>Array(n).fill(0));let k=0;
   for(let i=0;i<n;i++)for(let j=0;j<i;j++,k++)A[i][j]=A[j][i]=n>=7?coin():(mask>>k)&1;
   const [h,u]=red(exactPolynomial(A),1),cards=A.map((_,i)=>exactPolynomial(A.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==i))));
   const edges=-cards.reduce((s,p)=>s+p[n-3],0n)/BigInt(n-2),qs=[];let S=0;
   for(const p of cards){const [q,l]=red(p,0);qs.push(q);if((edges+p[n-3])&1n)S^=l;}
   const err=rem(S^(u<<1),h<<1);if(qs.some(q=>rem(mul(mul(q,q),err),h<<1)))throw Error('odd identity');
   const full=rk(qs)===(n+1)/2;if(full&&err)throw Error('rank');const derivative=(h&0xaaaaaaaa)>>>1;
   out[0]+=+full;out[1]+=+(full&&!(h&1));out[2]+=+(full&&gcd(h,derivative)>1);
  }rows.push([n,max,...out]);}return rows;
}


console.log('local',testLocal());
console.log('lift',testLift());
console.log('odd',testOdd());
