function trialWellBounds(N,W){
  const kap=Math.acosh(1+W/2), k=Math.round((Math.PI**2*N/(2*kap*Math.sinh(kap)))**(1/3));
  const l=N-2*k+1,E0=-2*Math.cos(Math.PI/(k+1)), ke=Math.acosh((W-E0)/2);
  if(!(l>0&&ke>0))throw Error("outside the tested regime");
  for(const [a,f,g] of [[kap,((-1)**k)*(k+1),((-1)**(k-1))*k],[ke,0,(-1)**(k-1)]]){
    const t=-Math.exp(-a);
    if(-l*a+Math.log(Math.abs(f-g/t))>=Math.log(Math.abs(f-t*g)))throw Error("lobe not bracketed");
  }
  const logUpper=-l*ke+2*Math.log(k+1+Math.exp(kap)*k)-Math.log(2*Math.sinh(ke));
  return {N,k,rescaledUpper:(logUpper+kap*N)/(N**(1/3)),asymptoticUpper:3*(Math.PI**2*kap**2/(2*Math.sinh(kap)))**(1/3)};
}


console.log('Trial-well upper bounds',[1000,10000,100000,1000000].map(n=>trialWellBounds(n,2)));
