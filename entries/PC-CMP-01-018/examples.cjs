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


function testModules(){
 const sizes=[2,2,3,4],part=sizes.flatMap((k,i)=>Array(k).fill(i));
 const A=part.map((v,i)=>part.map((w,j)=>+(i!==j&&(Math.abs(w-v)===1||(w===v&&w%2===1)))));
 const poly=exactPolynomial(A),f=[48n,42n,-19n,-4n,1n],mult=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);
  a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]+=x*y));return c;};
 let expect=[0n,0n,0n,1n];for(let j=0;j<4;j++)expect=mult(expect,[1n,1n]);expect=mult(expect,f);
 if(poly.some((x,i)=>x!==expect[i]))throw Error('quotient');
 const mod=x=>(x%7+7)%7,tr=a=>{while(a.length&&a.at(-1)===0)a.pop();return a;};
 function rem(a,b){a=a.slice();while(a.length>=b.length){let s=a.length-b.length,h=a.at(-1),l=b.at(-1);
  a=a.map(x=>mod(x*l));for(let j=0;j<b.length;j++)a[s+j]=mod(a[s+j]-h*b[j]);tr(a);}return a;}
 let a=f.map(x=>mod(Number(x))),b=Array(50).fill(0);b[49]=1;b[1]=6;b=rem(b,a);
 while(b.length)[a,b]=[b,rem(a,b)];if(a.length!==1)throw Error('reducible');
 const cards=part.map((_,i)=>exactPolynomial(A.filter((_,k)=>k!==i).map(r=>r.filter((_,k)=>k!==i))));
 let deriv=poly.slice(1).map((z,i)=>z*BigInt(i+1));
 if(deriv.some((z,i)=>z!==cards.reduce((s,g)=>s+g[i],0n)))throw Error('derivative');
 if(!cards.every(g=>g[0]===0n&&g[1]===0n))throw Error('repeated zero');
 return {f:f.map(String),n:part.length,distinctCards:new Set(cards.map(g=>g.join(','))).size,constant:poly[0].toString(),gcdDegree:a.length-1};
}


function testTrees(){
 const base=[[1,2],[2,3],[3,4],[4,5],[5,6],[6,7],[7,8],[6,9]];
 const branches=[[[4,10],[10,11],[10,12],[4,13],[7,14],[14,15],[15,16],[7,17],[17,18],[18,19]],
  [[4,10],[10,11],[11,12],[4,13],[13,14],[14,15],[7,16],[16,17],[16,18],[7,19]]];
 const stats=branches.map(es=>{const A=Array.from({length:19},()=>Array(19).fill(0));
  for(const [i,j] of [...base,...es])A[i-1][j-1]=A[j-1][i-1]=1;
  const f=exactPolynomial(A),cards=A.map((_,i)=>exactPolynomial(A.filter((_,k)=>k!==i).map(r=>r.filter((_,j)=>j!==i))).join(',')).sort();
  let v=Array(19).fill(1);for(let j=0;j<9;j++)v=A.map(r=>r.reduce((s,x,k)=>s+x*v[k],0));
  return {f:f.join(','),cards,walk:v.reduce((x,y)=>x+y)};});
 if(stats[0].f!==stats[1].f||stats[0].cards.join('|')!==stats[1].cards.join('|')||stats[0].walk===stats[1].walk)throw Error('trees');
 return {full:stats[0].f,matched:stats[0].cards.length,walk:stats.map(s=>s.walk)};
}


console.log('modules',testModules());
console.log('trees',testTrees());
