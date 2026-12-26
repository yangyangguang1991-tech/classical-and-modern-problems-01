function lowDetuningLimit(u){
 const k=Math.PI/2;if(u===0)return {u,m:1+k,mechanism:'locked'};
 if(u===1){let a=1,b=4;for(let i=0;i<65;i++){let t=(a+b)/2;if(t**3/3-2*t>2*Math.atan(1/t))b=t;else a=t}const t=(a+b)/2;return {u,m:(t+2*Math.atan(1/t))/2,mechanism:'cycle'}}
 const T=Math.sqrt((1+u)/(1-u)),lambda=Math.sqrt(1-u*u),H0=Math.atanh(1/T),M=(1+u*Math.acosh(1/u)/lambda)/(1-u);
 function solve(fn){let a=H0,b=Math.max(2,H0+2);while(fn(b)<0)b*=2;for(let j=0;j<68;j++){const m=(a+b)/2;if(fn(m)>0)b=m;else a=m}return (a+b)/2}
 const h=solve(t=>u*t-Math.tanh(t)-(1-u)/T*Math.atan(1/(T*Math.tanh(t)))),v=T*Math.tanh(h),
 hc=solve(t=>2*u*t/(1+u)-Math.tanh(t)-(1-u)*M/T),w=T*Math.tanh(hc);
 const cycle=(v+2*Math.atan(1/v))/(1+u),locked=(w+2*Math.atan(1/w))/(1+u);
 return {u,M,cycle,locked,m:Math.min(locked,cycle),mechanism:cycle<=M?'cycle':'locked',h,hc}
}

let a = 0.21, b = 0.32;
for (let i = 0; i < 52; i++) {
  const u = (a+b)/2, r = lowDetuningLimit(u);
  if (r.cycle > r.M) a = u; else b = u;
}
console.log('Transition', (a+b)/2);
console.table([0,.1,.25,.3,.5,.9,1].map(u => {
  const r = lowDetuningLimit(u);
  return { u, M: r.m, slope: 2/r.m, mechanism: r.mechanism };
}));
