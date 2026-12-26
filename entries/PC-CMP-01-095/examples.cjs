function crossoverValues() {
 const pi=Math.PI;
 function support(u,phi){
   if(phi>pi/2)phi-=pi;if(phi< -pi/2)phi+=pi;
   let jump=2*u*Math.exp(-(phi+pi/2)/u)/(-Math.expm1(-pi/u));
   return (Math.cos(phi)+u*Math.sin(phi)+jump)/(1+u*u);
 }
 function sample(k,u,nangles) {
   let upper=Infinity,holes=[];
   for(let j=0;j<nangles;j++){
     const phi=(2*j/nangles-1)*pi,c=Math.cos(phi),s=Math.sin(phi);
     const A=(u*c+s)/2,B=-k*s,H=support(u,phi);
     if(Math.abs(A)<1e-14){if(B>0)upper=Math.min(upper,H/B);continue}
     const disc=B*B+4*A*H;
     if(A>0){const r=B>=0?2*H/(B+Math.sqrt(disc)):(Math.sqrt(disc)-B)/(2*A);upper=Math.min(upper,r)}
     else if(B>0&&disc>0)holes.push([2*H/(B+Math.sqrt(disc)),(-B-Math.sqrt(disc))/(2*A)]);
   }
   holes.sort((a,b)=>b[1]-a[1]);for(let [a,b] of holes)if(upper>a&&upper<b)upper=a;
   return upper;
 }
 const out=[];
 for(let k of [-2,-1,-.5,0,.5,1,2]){
   let y0=k+Math.sqrt((Math.hypot(k*k,2)+k*k)/2),min=-7,max=Math.log(2/(y0*y0));
   let best=0,arg=0;
   for(let n of [160,640,2560]){
     let samples=161,step=(max-min)/(samples-1);
     best=0;
     for(let i=0;i<samples;i++){let r=min+i*step,v=sample(k,Math.exp(r),n);if(v>best){best=v;arg=r}}
     min=arg-2*step;max=arg+2*step;
   }
   out.push({k,u:Math.exp(arg),C:Math.max(best,y0),alternating:y0});
 }
 return out;
}
console.log("window",crossoverValues());


function transitionBenchmarks(){
 const I=[0,1], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],mul=(a,b)=>[a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]],scale=(a,s)=>[s*a[0],s*a[1]],norm=a=>Math.hypot(...a),inv=a=>scale([a[0],-a[1]],1/(a[0]*a[0]+a[1]*a[1]));
 function free(z){let d=sub(mul(z,z),[4,0]),s=Math.sqrt((norm(d)-d[0])/2);let root=[d[1]/(2*s),s];return scale(sub(z,root),.5)}
 function surface(z,potential,g){
   let tail=free(z), dt=inv(sub([1,0],inv(mul(tail,tail))));
   for(let n=potential.length-1;n>=0;n--){tail=inv(sub(sub(z,[potential[n],0]),tail));dt=mul(mul(tail,tail),sub(dt,[1,0]))}
   return [add(tail,[0,1/g]),dt]
 }
 function root(z,potential,g){for(let j=0;j<18;j++){let [f,d]=surface(z,potential,g),dz=mul(f,inv(d));z=sub(z,dz);if(norm(dz)<2e-14)break}return {z,res:norm(surface(z,potential,g)[0])}}
 // A finite two-valued prefix has an exactly free tail. The counted complex root belongs to an infinite arm.
 let overlap=[];for(let delta of [.08,.04,.02,.01]){
  let w=delta**4,scaleY=w/delta,a=Math.sqrt(w),N=Math.ceil(16/scaleY);
  if(N>2600000)continue;
  let V=Float64Array.from({length:N},(_,j)=>w*(j%2?-1:1)*(Math.sin(a*(j+1))>=0?1:-1)),z0=[2*Math.sin(a/2),2*scaleY/Math.PI],r=root(z0,V,1-delta);
  overlap.push([delta,w,N,r.z[1]/scaleY,r.res]);
 }
 let exact=[];for(let k of [-2,-1,0,1,2]){let Y0=k+Math.sqrt((Math.hypot(k*k,2)+k*k)/2);
   // Explicit alternating solution z=(i tau + principal complex square root)/2.
   for(let eta of [.02,.005]){let w=eta*eta,g=1+k*eta,t=g-1/g,A=-t*t+4*w*w,B=4*w*(g+1/g),Y=(t+Math.sqrt((Math.hypot(A,B)-A)/2))/2;exact.push([k,eta,Y/eta,Y0]);}}
 return {overlap,exact};
}
console.log('transition',transitionBenchmarks());
