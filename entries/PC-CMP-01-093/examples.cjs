function testPeak(){
  const U=s=>[0,0,0,s],L=s=>[0,0,-s,0],word=[...L(-.5),...U(.5),...U(.5),...L(.5),...L(.5),...U(-.5)];
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[0],-a[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],sq=a=>a[0]**2+a[1]**2;
  function column(m,y){let a=[1,0],b=[0,0];for(let k=0;k<m;k++)for(const x of word){[a,b]=[add(mul([x,y],a),neg(b)),a];}return [a,b];}
  const rows=[];for(const N of [1024,4096,16384,65536,262144,1048576,16777216,268435456,4294967296]){
    const m=Math.floor(Math.log2(N/Math.log(N))/2),l=N-2*m*word.length;
    function poly(y){const [a,b]=column(m,y),kap=Math.asinh(y/2),r=Math.exp(kap),s=-1/r;
      const u=sq(add(mul([0,-r],a),b))/(1+r*r),v=sq(add(mul([0,-s],a),b))/(1+s*s);
      return Math.exp(l*kap)*u+Math.exp(-l*kap)*v;}
    let lo=0,hi=2*Math.log(N)/N;for(let j=0;j<70;j++){let y=(lo+hi)/2;if(poly(y)<1)lo=y;else hi=y;}
    if(Math.abs(poly((lo+hi)/2)-1)>1e-7)throw Error('root residual');
    let y=(lo+hi)/2,gl=0,gh=hi*2;for(let j=0;j<80;j++){let s=(gl+gh)/2;
      if(Math.log(2*Math.sinh(s))+(N-1)*s<0)gl=s;else gh=s;}
    const bound=2*N*Math.sinh(gh);if(N*y>bound+1e-8)throw Error('gauge');
    rows.push([N,m,N*y,bound,N*y-2*(Math.log(N)-Math.log(Math.log(N)))].map(x=>+x.toFixed(5)));
  }return rows;
}


function testComplex(){
 const U=s=>[0,0,0,s],L=s=>[0,0,-s,0],cell=[...L(-.5),...U(.5),...U(.5),...L(.5),...L(.5),...U(-.5)];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],
  mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],mag=a=>Math.hypot(...a),
  div=(a,b)=>{const d=b[0]**2+b[1]**2;return [(a[0]*b[0]+a[1]*b[1])/d,(a[1]*b[0]-a[0]*b[1])/d];};
 const out=[];for(const N of [10000,10001,10002,10003]){const m=2,n=N-2*m*cell.length;
  const sites=[...cell,...cell,...Array(n).fill(0),...cell,...cell];
  function jet(z){let p=[1,0],v=[0,0],d=[0,0],w=[0,0];for(const s of sites){let x=[z[0]+s,z[1]];
   [w,d]=[d,sub(add(p,mul(x,d)),w)];[v,p]=[p,sub(mul(x,p),v)];}return [sub(p,[1,0]),d];}
  const vals=[];for(let j=Math.round(n/4)-1;j<=Math.round(n/4)+1;j++){
   const t=2*Math.PI*j/n,im=Math.acosh(4**m)/n;let z=[2*Math.cos(t)*Math.cosh(im),2*Math.sin(t)*Math.sinh(im)];
   for(let i=0;i<30;i++){let [v,d]=jet(z);if(mag(v)<1e-10)break;z=sub(z,div(v,d));}
   const err=mag(jet(z)[0]);if(err>1e-8||z[1]<=0)throw Error('complex root');
   if(vals.some(v=>Math.abs(v[0]-z[0])<1e-6))throw Error('duplicate');
   vals.push([z[0],N*z[1],err]);}out.push([N,vals.map(a=>+a[1].toFixed(5)),+Math.max(...vals.map(a=>a[2])).toExponential(2)]);}
 return out;
}


function testBarrier(){
 function F(n,y){let a=0n,b=1n;for(let k=0;k<n;k++)[a,b]=[b,y*b-a];return b;}
 function path(v){let a=0n,b=1n;for(const x of v)[a,b]=[b,x*b-a];return b;}
 let checks=0;for(const E of [-3n,-1n,0n,2n,4n])for(const W of [1n,3n])
 for(const k of [2,3,5])for(const m of [2,3,4,5])for(const [a,b] of [[1n,-1n],[2n,-3n],[0n,2n],[2n,1n]]){
  const p=a*b,q=a+b,G=F(m,E-W),R=F(m-1,E-W),f=F(k,E),g=F(k-1,E),h=F(k-2,E);
  const v=[...Array(k).fill(E),...Array(m).fill(E-W),...Array(k).fill(E)];
  const chi=path(v)-p*path(v.slice(1,-1))-q;
  if(chi*G!==(G*f-R*g)**2n-p*(G*g-R*h)**2n-(g*g-p*h*h)-q*G)throw Error('barrier');
  checks++;}return checks;
}


console.log('peak',testPeak());
console.log('roots',testComplex());
console.log('barrier',testBarrier());

function thresholdGrid(){
  return [64,256,1024].map(n=>{
    let count=0;
    for(let j=0;j<n;j++)
      if(2*n*Math.sinh(Math.log(2)/n)*Math.abs(Math.sin(2*Math.PI*j/n))>=1)count++;
    return [n,count];
  });
}
function wellCheck(){
  // Evaluate chi/G by the stable recurrence for G_(m-1)/G_m and 1/G_m.
  const C=(x,y=0)=>[x,y],add=(a,b)=>C(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>C(a[0]-b[0],a[1]-b[1]);
  const mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]);
  const sc=(a,s)=>C(a[0]*s,a[1]*s),abs=a=>Math.hypot(...a),sq=a=>mul(a,a);
  const div=(a,b)=>sc(mul(a,C(b[0],-b[1])),1/abs(b)**2);
  function chi(k,z){
    let r=C(0),ep=C(1),a=C(0),b=C(1);
    for(let i=0;i<3*k;i++){r=div(C(1),sub(sub(z,C(1)),r));ep=mul(ep,r);}
    for(let i=0;i<k-1;i++) [a,b]=[b,sub(mul(z,b),a)];
    const f=sub(mul(z,b),a),g=b,h=a;
    const p=(x,y)=>add(sq(x),sc(sq(y),.25));
    return add(sub(p(sub(f,mul(r,g)),sub(g,mul(r,h))),mul(sq(ep),p(g,h))),sc(ep,1.5));
  }
  function speed(theta){const s=Math.sin(theta);return s/2*Math.log((1.25+s)/(1.25-s));}
  return [50,100,200].map(k=>{
    const roots=[];
    for(let j=-20;j<=20;j++){
      const theta=Math.PI*(.82+j/(10*k)),h=C(1e-7);
      let z=C(2*Math.cos(theta),speed(theta)/k);
      for(let it=0;it<30;it++){
        let v=chi(k,z);
        if(abs(v)<1e-12)break;
        const d=sc(sub(chi(k,add(z,h)),chi(k,sub(z,h))),5e6);
        z=sub(z,div(v,d));
      }
      if(!(abs(chi(k,z))<1e-9&&z[1]>0&&z[0]>-2&&z[0]<-1))continue;
      let th=Math.acos(z[0]/2);
      roots.push([k,th/Math.PI,k*z[1],speed(th),abs(chi(k,z))]);
    }
    if(!roots.length)throw Error('missing root');
    return roots.sort((a,b)=>Math.abs(a[1]-.82)-Math.abs(b[1]-.82))[0];
  });
}
console.log('Twisted grid',thresholdGrid());
console.log('Opposite signs',wellCheck());
