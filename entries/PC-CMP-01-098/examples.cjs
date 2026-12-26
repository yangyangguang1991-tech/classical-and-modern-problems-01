function highBand(u,gamma,n=8192){
 const k=Math.PI/2,g=Math.log((1+gamma)/(1-gamma)),y0=Math.sinh(g)/k;
 if(u<2*Math.cosh(g))throw Error('choose a detuning in the rotating regime');
 function cycle(y){
  const step=Math.PI/n;
  function slope(t,q){const m=Math.sinh(q)*Math.sin(t),v=Math.cosh(q)*Math.cos(t);
   return Math.min(y/(u+1),(y-m)/(u+v),(y+m)/(u-v))}
  let Q=g;for(let i=0;i<n;i++){const t=i*step,h=step,k1=slope(t,Q),k2=slope(t+h/2,Q+h*k1/2),k3=slope(t+h/2,Q+h*k2/2),k4=slope(t+h,Q+h*k3);Q+=h*(k1+2*k2+2*k3+k4)/6}return Q-g
 }
 let l=y0*.55,r=y0*1.15;if(cycle(l)*cycle(r)>=0)throw Error('cycle bracket');
 for(let j=0;j<44;j++){const y=(l+r)/2;if(cycle(y)>0)r=y;else l=y}
 const y=(l+r)/2,coefficient=y0/2*(1-8/Math.PI**2+(3-Math.PI**2/6)*y0*y0);
 return {gamma,u,y,y0,scaled:(y0-y)*u*u,coefficient}
}
function rotatingPattern(u,gamma,n=32768){
 const y=highBand(u,gamma,8192).y,g=Math.log((1+gamma)/(1-gamma)),step=2*Math.PI/n;let q=g,seg=[];
 function state(phi,q){
  const s=Math.sinh(q)*Math.sin(phi),c=Math.cosh(q)*Math.cos(phi),v=[y/(u+1),(y-s)/(u+c),(y+s)/(u-c)];
  let which=v[1]<v[0]?1:0;if(v[2]<v[which])which=2;
  return {value:v[which],id:which,speed:[u+1,u+c,u-c][which]}
 }
 for(let j=0;j<n;j++){
  const t=j*step,v1=state(t,q),v2=state(t+step/2,q+step*v1.value/2),v3=state(t+step/2,q+step*v2.value/2),v4=state(t+step,q+step*v3.value);
  const dt=step*(1/v1.speed+2/v2.speed+2/v3.speed+1/v4.speed)/6;
  if(!seg.length||seg.at(-1)[0]!==v3.id)seg.push([v3.id,0]);seg.at(-1)[1]+=dt;
  q+=step*(v1.value+2*v2.value+2*v3.value+v4.value)/6
 }
 const layers=seg.reverse(),period=layers.reduce((s,x)=>s+x[1],0);
 return {y,period,layers,cycleError:q-g}
}
function rotatingLattice(u,gamma,w){
 const R=rotatingPattern(u,gamma),n=2*Math.ceil(22/(w*R.y)),pot=new Int8Array(n),bounds=[];
 let sum=0;for(let [v,d] of R.layers){sum+=d;bounds.push([v,sum])}
 for(let j=0;j<n;j+=2){const t=(w*(j+1))%R.period;let i=0;while(t>=bounds[i][1]&&i+1<bounds.length)i++;
  const id=bounds[i][0],a=id===0?-1:0,b=id===1?1:id===2?-1:0;pot[j]=a-b;pot[j+1]=a+b}
 let x=u,y=R.y;
 for(let it=0;it<15;it++){
  const zr=w*x,zi=w*y,ar=zr*zr-zi*zi-4,ai=2*zr*zi,qi=Math.sqrt((Math.hypot(ar,ai)-ar)/2),qr=ai/(2*qi),d0=qr*qr+qi*qi;
  let mr=(zr-qr)/2,mi=(zi-qi)/2,dr=w*(1-(zr*qr+zi*qi)/d0)/2,di=-w*(zi*qr-zr*qi)/(2*d0);
  for(let j=n-1;j>=0;j--){const a=zr-w*pot[j]-mr,b=zi-mi,d=a*a+b*b;mr=a/d;mi=-b/d;
   const re=mr*mr-mi*mi,im=2*mr*mi,old=dr-w;dr=re*old-im*di;di=im*old+re*di}
  const h=mi+1/gamma,residual=Math.hypot(mr,h);if(residual<2e-11)return {u,gamma,w,n,x,y,continuum:R.y,residual};
  const d=dr*dr+di*di;x-=(mr*dr+h*di)/d;y-=(h*dr-mr*di)/d;if(!(y>0))throw Error('lattice root')
 }throw Error('unresolved periodic root')
}

const high=[],lattice=[];for(let g of [.2,.5,.8]){
  for(let u of [20,80,160,320])high.push(highBand(u,g,u>=160?65536:16384));
  for(let w of [.001,.0002,.00004])lattice.push(rotatingLattice(20,g,w))
 }

console.log(JSON.stringify({high,lattice},null,2));
