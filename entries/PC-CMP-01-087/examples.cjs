function chainP(v) {
  let prev=[],p=[1n];
  for(const site of v){
    const next=[0n,...p];
    for(let i=0;i<p.length;i++)next[i]-=BigInt(site)*p[i]+(prev[i]||0n);
    prev=p;p=next;
  }return p;
}
function sturmNonreal(v,num,den){
  function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b];}return a;}
  function normalize(p){
    while(p.length&&p.at(-1)===0n)p.pop();if(!p.length)return p;
    let g=p.reduce(gcd,0n);return p.map(x=>x/g);
  }
  let f=chainP(v).map(x=>x*den);f[0]-=num;
  let g=normalize(f.slice(1).map((x,k)=>x*BigInt(k+1)));
  const signs=[];
  function record(p){const s=p.at(-1)>0n?1:-1;signs.push([p.length%2?s:-s,s]);}
  record(f);record(g);
  while(g.length>1){
    let r=f.slice(),t=g.at(-1),s=t>0n?1n:-1n;
    while(r.length>=g.length){
      const lead=r.at(-1)*s,k=r.length-g.length;
      r=r.map(x=>x*(s*t));for(let j=0;j<g.length;j++)r[j+k]-=lead*g[j];
      r=normalize(r);
    }
    if(!r.length)throw Error("multiple root: count separately");
    f=g;g=r.map(x=>-x);record(g);
  }
  let real=0;for(let i=1;i<signs.length;i++){
    real+=Number(signs[i-1][0]!==signs[i][0])-Number(signs[i-1][1]!==signs[i][1]);
  }return v.length-real;
}
function feedbackChecks(){
  let verified=0;
  for(let n=3;n<=9;n++){
    let prev=0n,u=1n;for(let i=0;i<n-2;i++){[prev,u]=[u,4n*u-prev];}
    for(let mask=0;mask<2**n;mask++){
      const v=Array.from({length:n},(_,j)=>2*((mask>>j)&1));
      for(const sign of [-1n,1n]){if(sturmNonreal(v,sign,2n*u))throw Error("uniform radius");verified++;}
    }
  }
  const examples=[11,15,19,21,22,25,26,31,32,40,41].map(n=>{
    let v=Array(n).fill(2);v[0]=v[1]=v[n-2]=v[n-1]=0;
    let count=sturmNonreal(v,n%2?1n:-1n,2n**BigInt(Math.floor(4*n/5)));
    if(count!==2)throw Error("two wells");return [n,count];
  });return {verified,examples};
}
function periodThreeCounts() {
  const M=10,n=200000,counts=[[0,0,0],[0,0,0]];
  for(let i=0;i<n;i++){
    const theta=(i+.5)*Math.PI/n,ct=Math.cos(theta),st=Math.sin(theta);
    const f=E=>(E-M)*(E*E-1)-2*E-2*ct;
    for(const [j,lo,hi] of [[0,-2,0],[1,0,2],[2,8,12]]){
      let a=lo,b=hi,s=f(a);
      for(let k=0;k<45;k++){
        const mid=(a+b)/2;
        if(f(mid)*s>0)a=mid;else b=mid;
      }
      const E=(a+b)/2;
      for(const [r,v2] of [[0,M],[1,0]])if(Math.abs(ct+E-v2)<Math.sqrt(3)*st)counts[r][j]++;
    }
  }return counts;
}
console.log('Bounded potentials',feedbackChecks());
console.log('Period three',periodThreeCounts());
