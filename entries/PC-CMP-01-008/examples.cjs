function testWindows(){
  function gcd(a,b){return b?gcd(b,a%b):a;}
  const primes=[7,11,13,17,19,23,29,31,37,41,43];let pairs=0,eqMax=0;
  for(const p of primes){let n=p-1,exps=Array.from({length:n},(_,i)=>i).filter(i=>gcd(i,n)===1);
    const pw=(x,e)=>{let v=1;while(e){if(e&1)v=v*x%p;x=x*x%p;e>>=1;}return v;};
    const X=exps.map(e=>Array.from({length:n},(_,x)=>pw(x+1,e)));
    // a=1 suffices, rescale b by a on both sides.
    for(let i=0;i<X.length;i++)for(let j=0;j<X.length;j++)for(let b=1;b<p;b++){
      let bins=Array(p).fill(0);for(let x=0;x<n;x++)bins[(X[i][x]-b*X[j][x]+p*p)%p]++;
      const matches=bins.reduce((s,y)=>s+y*y,0);
      if(i===j&&b===1)continue;
      const cap=i===j?n:n+(n-1)*gcd(Math.abs(exps[i]-exps[j]),n);
      if(matches>cap)throw Error('coincidence bound');
      if(matches>eqMax)eqMax=matches;pairs++;}}
  // Exact histograms, not a Monte Carlo test for the limit.
  const p=5,pts=[];
  for(let x=1;x<p;x++)for(let y=0;y<p;y++)pts.push([x,y]);
  function combos(n,m,fun,a=[],lo=0){if(!m){fun(a);return;}
    for(let i=lo;i<=n-m;i++)combos(n,m-1,fun,[...a,i],i+1);}
  let rz={};combos(pts.length,4,I=>{let z=0;
    for(const d of [1,3])for(let a=1;a<p;a++)
      if(new Set(I.map(i=>(pts[i][1]-a*pts[i][0]**d+p**5)%p)).size===4)z++;
    rz[z]=(rz[z]||0)+1;});
  const P=[];for(let i=0;i<3;i++)for(let j=0;j<3;j++)P.push([1,i,j]);
  for(let j=0;j<3;j++)P.push([0,1,j]);P.push([0,0,1]);
  function line(a,b,c){let [x,y,z]=a,[h,i,j]=b,[l,m,n]=c;
    return (x*(i*n-j*m)+y*(j*l-h*n)+z*(h*m-i*l))%3===0;}
  let sg={},sg2={};combos(13,4,I=>{let z=0,z2=0;
    for(let k=0;k<13;k++)if(!I.includes(k)){let p=0;
      for(let i=0;i<I.length;i++)for(let j=0;j<i;j++)p+=Number(line(P[I[i]],P[I[j]],P[k]));
      z+=Number(!p);z2+=Number(p<2);}
    sg[z]=(sg[z]||0)+1;sg2[z2]=(sg2[z2]||0)+1;});
  return {primes:primes.length,orderedNormalizedPairs:pairs,ruzsa_p5_m4:rz,singer_q3_m4:sg,multiplicity2:sg2};
}


console.log('Finite incidence counts',testWindows());
