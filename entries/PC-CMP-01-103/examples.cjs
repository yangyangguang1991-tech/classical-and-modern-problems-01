function horizontalRadius(omega) {
  if(!(omega>0))throw Error('Positive frequency required');
  const mass=-Math.expm1(-Math.PI/omega),gain=2/mass;
  let a=0,b=Math.atan(1/omega);
  for(let i=0;i<90;i++){const t=(a+b)/2;
    if(gain*Math.exp(-t/omega)*(Math.cos(t)-omega*Math.sin(t))>1)a=t;else b=t}
  const theta=(a+b)/2;
  return {theta,J:gain*Math.exp(-theta/omega)*Math.sin(theta)};
}
function crossover(t) {
  if(!(t>0))throw Error('Positive scaled detuning required');
  const g=p=>Math.log(Math.hypot(1+t,p))+(p/t)*Math.atan(p/(1+t))+Math.log(-Math.expm1(-Math.PI*p/t))-Math.log(2);
  let a=0,b=1;
  for(let i=0;i<90;i++){const x=(a+b)/2;if(g(x)>0)b=x;else a=x}
  return (a+b)/2;
}
function quadrature(omega) {
  // Independent midpoint quadrature in time and direct enforcement of zero imaginary part.
  const n=262144,h=36/n,S=new Float64Array(n),C=new Float64Array(n);
  for(let j=0;j<n;j++){const t=(j+.5)*h,w=h*Math.exp(-t);S[j]=w*Math.sin(omega*t);C[j]=w*Math.cos(omega*t)}
  let a=0,b=2;
  for(let k=0;k<34;k++){const v=(a+b)/2;let vertical=0;for(let j=0;j<n;j++)vertical+=Math.sign(S[j]-v*C[j])*C[j];
    if(vertical>0)a=v;else b=v}
  const v=(a+b)/2;let obj=0;for(let j=0;j<n;j++)obj+=Math.abs(S[j]-v*C[j]);
  return obj;
}

function check(condition,message) {
  if(!condition)throw Error(message);
}
  for(const omega of [.05,.2,.5,1,3,10]){
    const {J}=horizontalRadius(omega),direct=quadrature(omega),inverse=crossover(omega*J);
    check(Math.abs(direct-J)<1.1e-8&&Math.abs(inverse-J)<2e-13,'Linear spectral check failed');
    console.log('Angular frequency, exact radius, quadrature, inverse',omega,J,direct,inverse);
  }
