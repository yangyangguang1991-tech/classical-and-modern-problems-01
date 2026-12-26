function criticalConstant(){
 const pi=Math.PI;
 function radial(u,l){let A=-l,B=1+u*l,R=Math.hypot(A,B),f=Math.atan2(B,A);if(f>pi/2)f-=pi;if(f< -pi/2)f+=pi;
  return R*(Math.cos(f)+u*Math.sin(f)+2*u*Math.exp(-(f+pi/2)/u)/(-Math.expm1(-pi/u)))/(1+u*u)}
 function extremum(f,a,b,sgn){for(let j=0;j<85;j++){let x=(2*a+b)/3,y=(a+2*b)/3;if(sgn*f(x)<sgn*f(y))b=y;else a=x;}let t=(a+b)/2;return [t,f(t)]}
 function val(u){return Math.sqrt(2*extremum(l=>radial(u,l),-9,9,1)[1])}
 let grid=Array.from({length:1201},(_,i)=>[0.5+i*.001,val(0.5+i*.001)]).sort((a,b)=>b[1]-a[1]);let [u,C]=extremum(val,grid[0][0]-.002,grid[0][0]+.002,-1);
 return {u,C,explicitLower:Math.sqrt(1/Math.tanh(pi/2))};}
console.log('critical',criticalConstant());


function criticalGrid(){
 const pi=Math.PI,eps=2e-9;
 function H(u,f){while(f>pi/2)f-=pi;while(f< -pi/2)f+=pi;return (Math.cos(f)+u*Math.sin(f)+2*u*Math.exp(-(f+pi/2)/u)/(-Math.expm1(-pi/u)))/(1+u*u)}
 let up=0,inv=0,du=.0001;
 for(let j=0;j<6000;j++){let u=.5+(2*j+1)*du,lo=-9,hi=9;
  function F(l){let x=-l,y=1+u*l,f=Math.atan2(y,x);return Math.hypot(x,y)*H(u,f)}
  for(let k=0;k<50;k++){let a=(2*lo+hi)/3,b=(lo+2*hi)/3;if(F(a)<F(b))hi=b;else lo=a;}
  let l=(lo+hi)/2, f=Math.atan2(1+u*l,-l),D=u*Math.cos(f)+Math.sin(f);
  up=Math.max(up,2*(H(u,f)+du+eps)/(D-du-eps));}
 let u=1.01546,d=pi/100000;for(let j=0;j<100000;j++){let f=-pi+(2*j+1)*d,D=u*Math.cos(f)+Math.sin(f);
  inv=Math.max(inv,(D+1.45*d+eps)/(H(u,f)-d-eps));}
 return {lower:Math.sqrt(2/inv),upper:Math.sqrt(Math.max(up,1,2/Math.hypot(1,1.7)))};}
console.log('grid',criticalGrid());


function testPeriodic(){
 const C=(x,y=0)=>[x,y],add=(a,b)=>C(a[0]+b[0],a[1]+b[1]),sub=(a,b)=>C(a[0]-b[0],a[1]-b[1]),mul=(a,b)=>C(a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]),scale=(a,k)=>C(k*a[0],k*a[1]),abs=a=>Math.hypot(...a),div=(a,b)=>scale(mul(a,C(b[0],-b[1])),1/abs(b)**2);
 function solve(f,z){for(let i=0;i<15;i++){let h=C(1e-7),D=scale(sub(f(add(z,h)),f(sub(z,h))),5e6),dz=div(f(z),D);z=sub(z,dz);if(abs(dz)<3e-15)break}return z}
 function periodic(V,g,start){let D=C(0,g),at=z=>{let a=C(1),b=D;for(let v of V)[a,b]=[sub(mul(sub(z,C(v)),a),b),a];return [sub(b,mul(D,a)),a]},f=z=>at(z)[0],z=solve(f,start),[res,rho]=at(z);return {z,absRho:abs(rho),res:abs(res)}}
 let eta=Math.sqrt(1/Math.tanh(Math.PI/2)),out=[];
 for(let m of [50,100,200,400]){let e=Math.PI/(m*eta),w=e*e,V=Array.from({length:2*m},(_,j)=>w*(j%2?-1:1)*(j<m?1:-1));let o=periodic(V,1,C(eta*e,eta*e));out.push([m,o.z[1]/e,o.absRho,o.res])}
 for(let w of [.025,.01,.001]){let g=.6,r=Math.hypot(1,w)-w,V=[1-r,1-1/r,1-r],o=periodic(V,g,C(1,.5*w));out.push([w,o.z[1]/w,o.absRho,o.res])}return out;}
console.log('periodic',testPeriodic());
