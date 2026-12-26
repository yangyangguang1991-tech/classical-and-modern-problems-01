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


function testGraph(){
  function make(n){return Array.from({length:n},()=>Array(n).fill(0));}
  function edge(A,i,j){A[i][j]=A[j][i]=1;}
  function omit(A,i){return A.filter((_,j)=>i!==j).map(r=>r.filter((_,j)=>i!==j));}
  function model(mode){const A=make(26);edge(A,0,1);
    for(let b=0;b<4;b++){let start=2+6*b;
      for(let i=0;i<6;i++){const h=b<2?(i+1)%6:3*(i/3|0)+(i+1)%3;
        edge(A,start+i,start+h);edge(A,mode===0?(b<2?0:1):(b%2),start+i);}}
    return A;}
  const A=model(0),B=model(1),eq=(p,q)=>p.length===q.length&&p.every((v,j)=>v===q[j]);
  const f=exactPolynomial(A),g=exactPolynomial(B);
  if(!eq(f,g))throw Error('original spectra');
  for(let i=0;i<26;i++)if(!eq(exactPolynomial(omit(A,i)),exactPolynomial(omit(B,i))))throw Error('card');
  const mod8=[];for(const n of [3,5,7,9]){let seed=12345,checked=0;
    const cases=n<=5?2**(n*(n-1)/2):200;
    for(let mask=0;mask<cases;mask++){let a=make(n),k=0;
      for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
        seed=(Math.imul(seed,1664525)+1013904223)>>>0;
        if(n<=5?(mask>>k++)&1:seed>>>31)edge(a,i,j);}
      const D=-exactPolynomial(a)[0],cards=a.map((_,i)=>exactPolynomial(omit(a,i))[0]),S=[];
      for(let i=0;i<n;i++)if(cards[i]&1n)S.push(i);
      let e=0n;for(const i of S)for(const j of S)if(i<j&&a[i][j])e++;
      if(!S.length&&D%8n)throw Error('nullity');
      for(const i of S)if((D-2n*e*cards[i])%8n)throw Error('lift mod 8');
      checked++;}mod8.push([n,checked]);}
  return {allCards:26,constant:String(f[0]),mod8};
}


console.log('Graph certificates',testGraph());
