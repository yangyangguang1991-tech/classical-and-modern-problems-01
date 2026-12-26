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
function cardCandidate(cards){
  const n=cards.length,m=(n-1)/2;
  const lower=Array(n+1).fill(0n);
  for(let j=1;j<=n;j++) lower[j]=cards.reduce((s,c)=>s+c[j-1],0n)/BigInt(j);
  const root=(c,offset)=>Array.from({length:m+1},(_,k)=>c[2*k+offset]&1n);
  const square=v=>{
    const f=Array(2*v.length-1).fill(0n);
    for(let i=0;i<v.length;i++)for(let j=0;j<v.length;j++)f[i+j]+=v[i]*v[j];
    return f;
  };
  const half=(v,w)=>v.map((a,i)=>{const t=a-w[i];if(t&1n)throw Error("odd coefficient");return (t/2n)&1n;});
  const bits=v=>v.reduceRight((s,c)=>2n*s+(c&1n),0n);
  const H=root(lower,1), Q=cards.map(p=>root(p,0));
  const span=new Set([0n]);
  for(const q of Q)for(const s of [...span])span.add(s^bits(q));
  const mEdges=-lower[n-2];
  let ell=0n;
  cards.forEach((g,i)=>{if((mEdges+g[n-3])&1n)ell^=bits(half(g,square(Q[i])));});
  const degree=x=>x.toString(2).length-1;
  function rem(x,y){while(x && degree(x)>=degree(y))x^=y<<BigInt(degree(x)-degree(y));return x;}
  const Hmask=bits(H),U0=bits(half(lower,[0n,...square(H)]));
  const valid=[];
  for(const bit of [0n,1n]){
    const diff=ell^((U0^bit)<<1n);
    function product(a,b){let v=0n;while(b){if(b&1n)v^=a;a<<=1n;b>>=1n;}return v;}
    if(Q.every(q=>!rem(product(product(bits(q),bits(q)),diff),Hmask<<1n)))valid.push(Number(2n*bit));
  }
  const rank=Math.log2(span.size),full=rank===m+1;
  if(full&&(valid.length!==1||!valid.includes(Number(2n*rem(U0^(ell>>1n),Hmask)))||(ell&1n)))throw Error("candidate");
  return {rank,full,valid};
}
function graphExperiment(){
  let seed=20261203,results=[];
  for(const n of [3,5,7,9,11,13]){
    const total=n<=5?2**(n*(n-1)/2):320;
    let maximal=0,single=0;
    for(let s=0;s<total;s++){
      const A=Array.from({length:n},()=>Array(n).fill(0));
      let k=0;
      for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
        seed=(Math.imul(seed,1664525)+1013904223)>>>0;
        A[i][j]=A[j][i]=n<=5?(s>>k++)&1:seed>>>31;
      }
      const cards=A.map((_,i)=>exactPolynomial(A.filter((_,j)=>i!==j).map(r=>r.filter((_,j)=>i!==j))));
      const out=cardCandidate(cards.reverse()), truths=Number(exactPolynomial(A)[0]&3n);
      if(!out.valid.includes(truths))throw Error("true constant excluded");
      if(out.full)maximal++;if(out.valid.length===1)single++;
    }
    results.push([n,total,maximal,single]);
  }return results;
}


function testGraphCertificate() {
  const n=11, A=Array.from({length:n},()=>Array(n).fill(0));
  function edge(i,j){A[i][j]=A[j][i]=1;}
  for(let i=0;i<n;i++) edge(i,(i+1)%n);
  edge(0,2); edge(0,3);
  const perm=[7,1,3,10,4,0,5,2,6,9,8];
  const cards=perm.map(i=>exactPolynomial(A.filter((_,a)=>a!==i).map(r=>r.filter((_,a)=>a!==i))));
  function decode(g) {
    const n=g.length,m=(n-1)/2, f=Array(n+1).fill(0n);
    for(let j=1;j<=n;j++)f[j]=g.reduce((a,p)=>a+p[j-1],0n)/BigInt(j);
    const valid=cardCandidate(g).valid;
    if(valid.length!==1)throw Error('mod 4 certificate inconclusive');
    f[0]=BigInt(valid[0]);
    const bin=p=>p.reduceRight((a,x)=>2n*a+(x&1n),0n);
    function root(p,offset){return Array.from({length:m+1},(_,i)=>p[2*i+offset]&1n);}
    function half(p,Q,off){
      const R=Array(p.length).fill(0n);
      for(let i=0;i<Q.length;i++)for(let j=0;j<Q.length;j++)R[i+j+off]+=Q[i]*Q[j];
      return bin(p.map((x,i)=>{if((x-R[i])&1n)throw Error('odd difference');return (x-R[i])/2n;}));
    }
    const deg=a=>a.toString(2).length-1;
    function rem(a,b){while(a&&deg(a)>=deg(b))a^=b<<BigInt(deg(a)-deg(b));return a;}
    function mul(a,b){let t=0n;while(b){if(b&1n)t^=a;a<<=1n;b>>=1n;}return t;}
    const H=root(f,1),h=bin(H),Q=g.map(p=>root(p,0)),q=Q.map(bin);
    const U=half(f,H,1), L=g.map((p,i)=>half(p,Q[i],0));
    const inverse=new Map();
    for(let z=1n<<BigInt(m-1);z<(1n<<BigInt(m));z++){
      const key=rem(mul(U,mul(z,z)),h);
      if(inverse.has(key))throw Error('nonunique monic preimage');
      inverse.set(key,z);
    }
    const B=Array.from({length:n},()=>Array(n).fill(0));
    for(let i=0;i<n;i++)for(let j=0;j<i;j++){
      const raw=mul(L[i],mul(q[j],q[j]))^mul(L[j],mul(q[i],q[i]));
      if(raw&1n)throw Error('no x factor');
      const z=inverse.get(rem(raw>>1n,h));
      if(z===undefined)throw Error('no monic preimage');
      const padj=mul(q[i],q[j])^(mul(h,z)<<1n);
      B[i][j]=B[j][i]=Number((padj>>BigInt(n-2))&1n);
    }
    return {B,h:h.toString(2),u:rem(U,h).toString(2),valid};
  }
  const out=decode(cards);
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(out.B[i][j]!==A[perm[i]][perm[j]])throw Error('wrong edge');
  return {knownMod4:out.valid,h:out.h,u:out.u,pairs:n*(n-1)/2,distinctCards:new Set(cards.map(g=>g.join(','))).size,
    constant:exactPolynomial(out.B)[0].toString()};
}


function testKernelExample() {
  // Checks the second example and the two GF(2) ambiguity vectors.
  const n=11,A=Array.from({length:n},()=>Array(n).fill(0));
  function edge(i,j){A[i][j]=A[j][i]=1;}
  for(let i=0;i<n;i++)edge(i,(i+1)%n);edge(0,2);edge(3,8);
  const row=A.map(a=>a.reduce((s,t,i)=>s+(t<<i),0));
  function parity(x){let b=0;while(x){b^=1;x&=x-1;}return b;}
  const act=x=>row.reduce((s,a,i)=>s+(parity(x&a)<<i),0);
  let E=Array.from({length:n},(_,i)=>act(act(1<<i))),u=(1<<n)-1;
  for(let i=0;i<=n;i++){E.push(u);u=act(u);}
  const perp=[];for(let y=1;y<1<<n;y++)if(E.every(v=>!parity(y&v)))perp.push(y);
  const s=perp[0],t=perp[1];
  const alt=A.map((r,i)=>r.map((a,j)=>a^(((s>>i)&(t>>j)&1)^((t>>i)&(s>>j)&1))));
  const degrees=B=>B.map(r=>r.reduce((x,y)=>x+y,0));
  if(perp.join()!=='718,1530,1844'||degrees(A).join()===degrees(alt).join())throw Error("kernel witness");
  return {perp,degrees:degrees(A),otherDegrees:degrees(alt)};
}
function testModule(A) {
  // Modular decoder interface receives only F mod 4 and the polynomial cards.
  const n=A.length,m=n>>1,odd=n%2,exact=exactPolynomial(A);
  const cards=A.map((a,i)=>exactPolynomial(A.filter((_,j)=>i!==j).map(r=>r.filter((_,j)=>i!==j)))).reverse();
  function decode(F,gs){
    const bit=p=>p.reduceRight((a,x)=>2n*a+(x&1n),0n),deg=a=>a.toString(2).length-1;
    function rem(a,h){while(a&&deg(a)>=deg(h))a^=h<<BigInt(deg(a)-deg(h));return a;}
    function mul(a,b){let x=0n;while(b){if(b&1n)x^=a;a<<=1n;b>>=1n;}return x;}
    const root=(p,off)=>p.slice(off).filter((x,j)=>!(j%2)).map(x=>x&1n);
    function half(p,R,off){const d=p.slice();
      for(let i=0;i<R.length;i++)for(let j=0;j<R.length;j++)d[off+i+j]-=R[i]*R[j];
      if(d.some(x=>x&1n))throw Error('lift');return bit(d.map(x=>x/2n));}
    const H=root(F,odd),h=bit(H),U=half(F,H,odd);
    const Q=gs.map(p=>root(p,1-odd)),q=Q.map(bit),L=gs.map((p,i)=>half(p,Q[i],1-odd));
    const inv=new Map();
    for(let z=1n<<BigInt(m-1);z<1n<<BigInt(m);z++){
      const y=rem(mul(U,mul(z,z)),h);if(inv.has(y))return null;inv.set(y,z);}
    const B=Array.from({length:n},()=>Array(n).fill(0));
    for(let i=0;i<n;i++)for(let j=0;j<i;j++){
      const v=mul(L[i],mul(q[j],q[j]))^mul(L[j],mul(q[i],q[i]));
      if(odd&&(v&1n))throw Error('x divisibility');
      const z=inv.get(rem(odd?v>>1n:v<<1n,h));
      if(z===undefined)throw Error('inconsistent input');
      const adj=(mul(q[i],q[j])<<BigInt(1-odd))^(mul(h,z)<<BigInt(odd));
      B[i][j]=B[j][i]=Number((adj>>BigInt(n-2))&1n);}
    return B;
  }
  const B=decode(exact.map(x=>x&3n),cards);
  if(B)for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(B[i][j]!==A[n-1-i][n-1-j])throw Error('edge mismatch');
  return !!B;
}
function testEnumeration(){
  let seed=1025,out=[];
  for(let n=3;n<=13;n++){
    const total=n<=5?2**(n*(n-1)/2):200;let pass=0;
    for(let a=0;a<total;a++){const A=Array.from({length:n},()=>Array(n).fill(0));let k=0;
      for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){seed=(Math.imul(seed,1664525)+1013904223)>>>0;
        A[i][j]=A[j][i]=n<=5?(a>>k++)&1:seed>>>31;}
      pass+=Number(testModule(A));}out.push([n,total,pass]);}return out;
}
console.log('Only-card reconstruction',testGraphCertificate());
console.log('Residual kernel',testKernelExample());
console.log('Modular decoding tests',testEnumeration());
