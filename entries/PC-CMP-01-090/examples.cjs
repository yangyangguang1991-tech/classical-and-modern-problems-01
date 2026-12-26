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
function testGapCertificate(j,M){
  // Exact rational chain: examine 2(H-E*) in the gauge with hopping -2.
  // E*=2, internal barrier=9/2, resonant end wells have orders 1 and j.
  if(j<2||M<1)throw Error('parameters');
  const v2=[5,...Array(M).fill(9),3,...Array(j-2).fill(0),2];
  let a=0n,b=1n,sign=1,neg=0;
  for(const v of v2){const c=BigInt(v-4)*b-4n*a; a=b;b=c;
    if(c){const now=c>0n?1:-1;if(now!==sign)neg++;sign=now;}}
  if(!b||neg!==j)throw Error('Sturm count');
  return {j,M,N:v2.length,below:neg,scaledDet:b.toString()};
}
function testSturm(){
  const rows=[[21,23],[40,56],[41,58]].map(([n,b])=>{
    const v=Array.from({length:n},(_,i)=>i<4||i>=n-4?0:2);
    return [n,...[b,b-1].flatMap(k=>[-1n,1n].map(s=>sturmNonreal(v,s,2n**BigInt(k))))];});
  function interval(p,a,b,c,d){
    const trim=p=>{while(p.length&&p.at(-1)===0n)p.pop();return p;};
    function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
    function norm(p){trim(p);if(!p.length)return p;const g=p.reduce(gcd,0n);return p.map(x=>x/g);}
    function sign(f,a,b){let y=0n,s=1n;for(let i=f.length-1;i>=0;i--){y=a*y+s*f[i];s*=b;}
      return y>0n?1:y<0n?-1:0;}
    let f=p,g=norm(f.slice(1).map((x,i)=>x*BigInt(i+1))),S=[f,g];
    while(g.length>1){let r=f.slice(),t=g.at(-1),u=t<0n?-1n:1n;
      while(r.length>=g.length){const lead=r.at(-1)*u,k=r.length-g.length;r=r.map(x=>x*(u*t));
        for(let i=0;i<g.length;i++)r[k+i]-=lead*g[i];r=norm(r);}
      if(!r.length)throw Error('repeated root');f=g;g=r.map(x=>-x);S.push(g);}
    function varAt(a,b){const v=S.map(f=>sign(f,a,b)).filter(Boolean);
      return v.reduce((s,x,i)=>s+(i&&x!==v[i-1]?1:0),0);}
    if(!sign(p,a,b)||!sign(p,c,d))throw Error('endpoint root');return varAt(a,b)-varAt(c,d);
  }
  const P=chainP([...Array(6).fill(0),...Array(17).fill(2),...Array(6).fill(0)]);
  const j3=[0,27,26].map(k=>{let p=P.map(x=>x*(1n<<BigInt(k)));if(k)p[0]--;
    return [k,interval(p,-4n,1n,-8n,5n),interval(p,-8n,5n,-1n,1n)];});
  return {rows,j3};
}


function testTwoWells() {
  const N=35,j=2,W=2,e=.5,E=-2+e;
  const th=Math.acos(1-e/2),t0=-Math.exp(-Math.acosh(1+(W-e)/2));
  const wells=[1,j].map(s=>{const k=Math.ceil(s*Math.PI/th);let a=0,b=th;
    for(let m=0;m<60;m++){const x=(a+b)/2;
      if(k*x+Math.atan2(Math.sin(x),Math.cos(x)+t0)<s*Math.PI)a=x;else b=x;}
    return [k,E+2*Math.cos((a+b)/2)];});
  const M=N-wells[0][0]-wells[1][0],kap=Math.acosh(1+W/2);
  function P(x){const t=-Math.exp(-Math.acosh((W-x)/2)),ell=M+1;
    const factors=wells.map(([k,v])=>{let a=0,b=1;
      for(let i=0;i<k;i++)[a,b]=[b,(x-v)*b-a];
      return [b-t*a,b-a/t];});
    return (t**ell*factors[0][1]*factors[1][1]-t**(-ell)*factors[0][0]*factors[1][0])/(t-1/t);}
  const samples=[E-N**(-4),E,E+N**(-4)].map(P);
  if(!(samples[0]>0&&samples[1]<0&&samples[2]>0))throw Error('wrong signs');
  return {wells,M,samples,coefficient:3*(Math.PI**2*kap**2/(2*Math.sinh(kap)))**(1/3)};
}


console.log('Exact gap ordering',[2,3,4,7,11].map(j=>testGapCertificate(j,8)));
console.log('Critical feedback (Sturm)',testSturm());
console.log('Tuned wells (floating point)',testTwoWells());

function transferChecks() {
  // Compare the continuant and the telescoping formula over the rationals.
  function gcd(a,b) { a=a<0n?-a:a; while(b)[a,b]=[b,a%b];return a<0n?-a:a; }
  function add([a,b],[c,d]) {
    const x=a*d+c*b,y=b*d,g=gcd(x,y);return [x/g,y/g];
  }
  let checks=0,exits=0;
  for(const n of [8,14,22,40,74])for(const end of [0n,-1n,-3n]) {
    // A positive parabola, with exterior data chosen independently on both sides.
    const u=Array.from({length:n+2},(_,i)=>BigInt(i*(n+1-i)+2));
    u[0]=end;u[n+1]=end-1n;
    for(let l=2;l<=n-1;l++){
      let p=[0n,1n],q=[1n,1n],s=[0n,1n];
      for(let h=l;h<=n-1;h++) {
        const t=add([(u[h-1]+u[h+1])*q[0],u[h]*q[1]],[-p[0],p[1]]);
        p=q;q=t;
        if(h===l)s=[1n,u[l-1]*u[l]];
        s=add(s,[1n,u[h]*u[h+1]]);
        if(q[0]*s[1]!==q[1]*u[l-1]*u[h+1]*s[0])throw Error('Wronskian');
        checks++;
      }
    }
    // Include the two boundary sites in a separate signed recurrence test.
    let p=u[0],q=u[1];
    for(let i=1;i<=n;i++){
      const numerator=(u[i-1]+u[i+1])*q-p*u[i];
      if(numerator%u[i])throw Error('division');
      p=q;q=numerator/u[i];
    }
    if(q!==u[n+1]||p!==u[n])throw Error('exit');
    exits++;
  }
  return {checks,exits};
}
console.log('Transfer identities',transferChecks());
