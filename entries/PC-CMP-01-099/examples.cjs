const boundaryTables = [[60,85,[1575000,1598414,1619593,1638513,1655155,1669508,1681566,1691329,1698801,1703995,1706930,1707629,1706123,1702451,1696655,1688786,1678901,1667062,1653341,1637813,1620563,1601680,1581263,1559416,1536251,1511888,1486455,1460089,1432937,1405153,1376906,1348375,1319755,1291257,1263114,1235580,1208942,1183524,1159699,1137906,1118672,1102645,1090654,1083799,1083612,1092378,1113826,1139447,1165068,1190688,1216309,1241930,1267551,1293171,1318792,1344413,1370034,1395655,1421275,1446896,1472517,1498138,1523758,1549379]],[85,100,[1575000,1596663,1616325,1633969,1649579,1663148,1674672,1684153,1691599,1697023,1700443,1701883,1701372,1698948,1694649,1688524,1680625,1671011,1659745,1646898,1632546,1616771,1599661,1581311,1561820,1541295,1519851,1497607,1474691,1451239,1427395,1403311,1379150,1355086,1331306,1308009,1285415,1263760,1243305,1224340,1207190,1192223,1179865,1170608,1165042,1163875,1167983,1178469,1196765,1220404,1244044,1267684,1291324,1314963,1338603,1362243,1385882,1409522,1433162,1456801,1480441,1504081,1527721,1551360]]];
function certifiedNumbers(){
 const Q=10n*(1n<<70n),one=[Q,Q];
 const down=(a,b)=>a<0n?-((-a+b-1n)/b):a/b,up=(a,b)=>-down(-a,b);
 const lo=(a,b)=>a<b?a:b,hi=(a,b)=>a>b?a:b;
 const frac=(n,d=1n)=>[down(n*Q,d),up(n*Q,d)],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
 function mul(a,b){const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];return [down(lo(lo(p,q),lo(r,s)),Q),up(hi(hi(p,q),hi(r,s)),Q)]}
 function div(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');return [down(Q*a[0],a[0]<0n?b[0]:b[1]),up(Q*a[1],a[1]<0n?b[1]:b[0])]}
 const scale=(a,n)=>n>=0n?[a[0]*n,a[1]*n]:[a[1]*n,a[0]*n],den=(a,n)=>[down(a[0],n),up(a[1],n)];
 function atanSmall(x){
  const y=mul(x,x);let power=x,s=[0n,0n];
  for(let i=0;i<30;i++){const t=den(power,BigInt(2*i+1));s=i%2?sub(s,t):add(s,t);power=mul(power,y)}
  return [hi(0n,s[0]),s[1]+up(power[1],61n)]
 }
 const quarter=sub(scale(atanSmall(frac(1n,5n)),4n),atanSmall(frac(1n,239n))),pi=scale(quarter,4n),half=scale(quarter,2n);
 function atanAt(x){if(x<0n)throw Error('negative argument');if(2n*x<=Q)return atanSmall([x,x]);
  if(x<=Q)return sub(quarter,atanSmall(frac(Q-x,Q+x)));
  const [l,h]=frac(Q,x);return sub(half,[atanAt(l)[0],atanAt(h)[1]])
 }
 function root(n){if(n===0n)return 0n;let s=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const t=(s+n/s)/2n;if(t>=s)return s;s=t}}
 function wave(j,N){
  if(2*j>N){const [s,c]=wave(N-j,N);return [s,scale(c,-1n)]}
  const x=den(scale(pi,BigInt(j)),BigInt(N)),x2=mul(x,x);
  function series(sine){let term=sine?x:one,z=[0n,0n];
   for(let n=0;n<16;n++){z=n%2?sub(z,term):add(z,term);const m=2*n+(sine?2:1);term=den(mul(term,x2),BigInt(m*(m+1)))}
   return [z[0],z[1]+term[1]]
  }return [series(true),series(false)]
 }
 return {Q,one,lo,hi,down,up,frac,add,sub,mul,div,scale,den,atanAt,root,wave,pi,half}
}
function certifySlow(tables){
 const A=certifiedNumbers(),{Q,frac,div,mul,add,scale,wave,half,hi}=A,N=64,angles=Array.from({length:N+1},(_,i)=>wave(i,N)),out=[];
 for(const [p,q,row] of tables){if(row.length!==N||row.some(z=>z<=0))throw Error('bad phase certificate');const W=row.map(z=>frac(BigInt(z),1000000n));if(W[0][0]<=half[1])throw Error('weak real-axis barrier');
  let largest=0n;
  for(let j=0;j<N;j++){const k=(j+1)%N,s=div(scale(A.sub(W[k],W[j]),BigInt(N)),A.pi),u=frac(BigInt(row[k]>=row[j]?q:p),100n),up=mul(u,s);
   let v=hi(-s[0],s[1]);for(const h of [j,j+1]){const w=W[h%N],z=add(mul(w,angles[h][0]),mul(s,angles[h][1]));v=hi(v,hi(-z[0],z[1]))}
   largest=hi(largest,up[1]+v)
  }
  if(largest>=Q)throw Error('phase barrier violates a control inequality');out.push([p,q,Number(largest)/Number(Q)])
 }return out
}
function certifyRotation(){
 const a=certifiedNumbers(),{Q,half,down,up,hi,atanAt,root,frac}=a,atanX=new Map(),sqrtB=new Map(),calc=new Map();
 const lowerMul=(x,y)=>down(x*y,Q),upperMul=(x,y)=>up(x*y,Q);
 function integral(z,b){
  const key=(z<<80n)+b;if(calc.has(key))return calc.get(key);
  let s=sqrtB.get(b);if(s===undefined){s=root(b*Q);sqrtB.set(b,s)}
  if(s===0n)throw Error('zero cell width');
  const angle=z===0n?half[0]:atanAt(down(s*Q,z))[0],K=down(angle*Q,s+1n);
  const first=down((Q+b)*K,2n*b),second=up((Q-b)*z*Q,2n*b*(lowerMul(z,z)+b)),value=hi(0n,first-second);
  calc.set(key,value);return value
 }
 function lower(X,Z,A,B){
  if(20n*Z<=Q&&400n*B<=Q)return frac(5n,3n)[0];
  let tx=atanX.get(X);if(tx===undefined){tx=atanAt(X)[0];atanX.set(X,tx)}
  const x2=lowerMul(X,X);return lowerMul(x2+A,integral(Z,B))+lowerMul(Q+x2,tx)
 }
 let nodes=0,leaves=0,depth=0,worst=null;
 function test(x,z,a,b,d){nodes++;const margin=lower(x,z,a,b)-half[1];if(margin>up(Q,1000000000n)){leaves++;depth=Math.max(d,depth);if(worst===null||margin<worst)worst=margin;return}
  if(d>50)throw Error('unproved rectangle');
  if(z-x>b-a){const m=(x+z)/2n;test(x,m,a,b,d+1);test(m,z,a,b,d+1)}
  else{const m=(a+b)/2n;test(x,z,a,m,d+1);test(x,z,m,b,d+1)}
 }
 test(0n,Q,0n,9n*Q/10n,0);
 return {nodes,leaves,depth,minimumCertifiedMargin:Number(worst)/Number(Q)}
}

function requireFact(value, message) {
  if (!value) throw new Error(message);
}

function rotatingCheck(u, gamma, steps=8192) {
  const a=(u-1)/(u+1), k=Math.PI/2;
  function value(x) {
    const root=Math.sqrt(a);
    const integral=(1+a)*Math.atan2(root,x)/(2*a*root)-
      (1-a)*x/(2*a*(x*x+a));
    return (x*x+a)*integral+(1+x*x)*Math.atan(x);
  }
  let left=0,right=1;
  for(let j=0;j<55;j++) {
    const x=(left+right)/2;
    if(value(x)>(1-a)*(1/x+2*Math.atan(x))/2) right=x; else left=x;
  }
  const mass=value((left+right)/2);
  function round(w,y) {
    const h=Math.PI/steps;
    function derivative(t,z) {
      const radial = y===0?z:Math.sinh(y*z)/y;
      const angular = Math.cosh(y*z)*Math.cos(t);
      const sw=radial*Math.sin(t);
      return Math.min(1/(u+1),(1-sw)/(u+angular),(1+sw)/(u-angular));
    }
    for(let j=0;j<steps;j++) {
      const t=j*h,a1=derivative(t,w),b=derivative(t+h/2,w+h*a1/2);
      const c=derivative(t+h/2,w+h*b/2),d=derivative(t+h,w+h*c);
      w+=h*(a1+2*b+2*c+d)/6;
    }
    return w;
  }
  const defect=round(mass,0)-mass;
  const g=Math.log1p(gamma)-Math.log1p(-gamma);
  let lo=gamma/2,hi=1.8*gamma;
  const movement=y=>round(g/y,y)-g/y;
  requireFact(movement(lo)<0 && movement(hi)>0,'numerical real-axis bracket');
  for(let j=0;j<44;j++) {
    const y=(lo+hi)/2;
    if(movement(y)>0) hi=y; else lo=y;
  }
  const height=(lo+hi)/2;
  requireFact(Math.abs(defect)<1e-7 && mass>k,'rotating check');
  return {u,gamma,mass,cycleDefect:defect,realAxisRatio:height/gamma,limitingRatio:2/mass};
}
console.log(JSON.stringify({barriers:certifySlow(boundaryTables),rotation:certifyRotation()}));
for(const u of [1.2,2,4,10])for(const g of [.02,.005])console.log(rotatingCheck(u,g));
