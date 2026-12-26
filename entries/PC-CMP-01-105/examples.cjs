function highPrecisionExample(gammaNum,gammaDen,widthNum,widthDen,digits=112) {
  const unit=10n**BigInt(digits), one=[unit,0n], two=[2n*unit,0n];
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[0],a[1]-b[1]];
  const mul=(a,b)=>[(a[0]*b[0]-a[1]*b[1])/unit,(a[1]*b[0]+a[0]*b[1])/unit];
  const div=(a,b)=>{const ns=b[0]*b[0]+b[1]*b[1];return [(a[0]*b[0]+a[1]*b[1])*unit/ns,(a[1]*b[0]-a[0]*b[1])*unit/ns]};
  const rational=(n,d)=>[BigInt(n)*unit/BigInt(d),0n], I=[0n,unit], four=[4n*unit,0n];
  function integerSqrt(n){
    if(n<0n)throw Error('Negative real square root');
    if(n<2n)return n;
    let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;){const b=(a+n/a)>>1n;if(b>=a)return a;a=b}
  }
  function squareRoot(z){
    const size=integerSqrt(z[0]*z[0]+z[1]*z[1]);
    const a=integerSqrt((size+z[0])*unit/2n), b=integerSqrt((size-z[0])*unit/2n);
    return [a,z[1]<0n?-b:b];
  }
  const g=rational(gammaNum,gammaDen), w=rational(widthNum,widthDen), ig=mul(I,g);
  const tau=sub(g,div(one,g)), sum=add(g,div(one,g));
  const discriminant=add(sub(mul(four,mul(w,w)),mul(tau,tau)),mul(mul(four,I),mul(w,sum)));
  const z0=div(add(mul(I,tau),squareRoot(discriminant)),two);
  const rho=div(sub(sub(z0,w),ig),ig);
  const real=z=>Number(z)/Number(unit);
  const angle=Math.atan2(-real(rho[1]),-real(rho[0])), width=real(w[0]);
  function defectAt(n) {
    function apply(z) {
      const odds=add(z,w),evens=sub(z,w),product=mul(odds,evens);
      const radical=squareRoot(sub(one,div(four,product)));
      const tailEven=div(mul(odds,sub(one,radical)),two), tailOdd=div(mul(evens,sub(one,radical)),two);
      let m=(n+1)%2===0?tailEven:tailOdd;
      for(let j=n;j>=1;j--){
        let pot=j%2 ? [-w[0],0n] : w;if(j===n)pot=[-pot[0],0n];
        m=div(one,sub(sub(z,pot),m));
      }return add(add(ig,w),m);
    }
    let z=z0;
    for(let i=0;i<6*digits;i++){
      const next=apply(z),res=sub(next,z);
      if((res[0]<0n?-res[0]:res[0])+(res[1]<0n?-res[1]:res[1])<=300n){
        return {n,delta:real(next[1]-z0[1]),absoluteResidual:Math.max(Math.abs(real(res[0])),Math.abs(real(res[1])))};
      }
      z=next;
    }
    throw Error('Eigenvalue did not converge');
  }
  const tauD=real(tau[0]),scale=Math.PI*tauD/(2*width);
  const start=Math.max(2,Math.floor(Math.PI/angle)-6);
  let best=null;
  for(let n=start;n<=start+22;n++){
    const trial=defectAt(n);
    if(!best||trial.delta>best.delta)best=trial;
  }
  const gDouble=real(g[0]);
  return {gamma:gDouble,w:width,center:scale,firstPhase:Math.PI/angle,n:best.n,
    yAlternate:real(z0[1]),gain:best.delta,scaled:best.delta*Math.exp(Math.PI*tauD*Math.log(gDouble)/width)/(width*width),residual:best.absoluteResidual};
}

function certifiedFlip(denominator,site) {
  const unit=10n**100n, q=BigInt(denominator), depth=450;
  if(25n**BigInt(depth)*unit>=49n**BigInt(depth))throw Error('Tail cutoff insufficient');
  function enclose(flip){
    let x=unit/q,y=3n*unit/2n;
    for(let iter=0;iter<500;iter++){
      let re=0n,im=0n;
      for(let j=depth;j>=1;j--){
        const sign=((j%2===0)!==(j===flip))?1n:-1n;
        const a=(x-re)*q-sign*unit, b=(y-im)*q,den=a*a+b*b,scale=unit*unit*q;
        re=scale*a/den;im=-scale*b/den;
      }
      const xx=unit/q+re,yy=2n*unit+im;
      const diff=(x>xx?x-xx:xx-x)+(y>yy?y-yy:yy-y);
      if(diff<=50n){
        if(5n*(y-200n)<=7n*unit)throw Error('Disc too close to real axis');
        // Residual <= (50 + 1 + 1 + 2/(1-25/49))/unit < 57/unit.
        // 57/(1-25/49) < 200 proves the closed disc contains a true fixed point.
        return {re:x,im:y,bound:200n};
      }
      x=xx;y=yy;
    }
    throw Error('Rational iteration failed');
  }
  const a=enclose(-1),b=enclose(site),d=b.im-a.im;
  const lo=d-a.bound-b.bound,hi=d+a.bound+b.bound;
  if(lo<=0n)throw Error('No certified positive gain');
  return {gamma:2,width:'1/'+denominator,site,unit:unit.toString(),lower:lo.toString(),upper:hi.toString()};
}

  const cases=[[3,2,1,10],[3,2,1,20],[3,2,1,30],[2,1,1,10],[2,1,1,15],[2,1,1,25],[2,1,1,35]];
  for(const c of cases){
    const a=highPrecisionExample(...c,112),b=highPrecisionExample(...c,150);
    if(a.n!==b.n||!(a.gain>0)||Math.abs(a.gain-b.gain)>1e-12*b.gain)throw Error('Precision comparison failed');
    console.log(JSON.stringify(a));
    if(c[0]===2){
      const bound=certifiedFlip(c[3],a.n);
      const approx=Number(bound.lower)/Number(bound.unit);
      if(Math.abs(approx-a.gain)>1e-12*a.gain)throw Error('Rigorous and numerical checks disagree');
      console.log(JSON.stringify(bound));
    }
  }
