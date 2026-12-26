function centralHeights(gamma) {
  const target=(1-gamma*gamma)/(1+gamma*gamma);
  function radius(y,equal) {
    const A=Math.asinh(y);
    let left=0,right=Math.PI/2;
    for(let i=0;i<62;i++){
      const s=(left+right)/2;
      const test=equal ? Math.sinh(A+y*s)*Math.cos(s)-y*Math.cosh(A+y*s)*Math.sin(s)+y
                       : Math.cos(s)-y*Math.tanh(A+y*s)*Math.sin(s);
      if(test>0)left=s;else right=s;
    }
    const s=(left+right)/2;
    if(!equal)return Math.sin(s)/Math.cosh(A+y*s);
    const C=(Math.sinh(A+y*s)+y*Math.cos(s))/Math.sin(s);
    return 1/Math.hypot(1,C);
  }
  function solve(equal) {
    let low=0,high=1;while(radius(high,equal)>target)high*=2;
    for(let i=0;i<64;i++){const y=(low+high)/2;if(radius(y,equal)>target)low=y;else high=y}
    return (low+high)/2;
  }
  const independent=solve(false),equal=solve(true);
  return {gamma,independent,equal,window:(independent-equal)/(independent+equal)};
}

function finiteDetuningCertificate() {
  const unit=10n**32n;
  const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b),ceil=(a,b)=>-floor(-a,b);
  const q=(n,d=1n)=>[floor(unit*n,d),ceil(unit*n,d)];
  const one=q(1n),plus=(x,y)=>[x[0]+y[0],x[1]+y[1]],minus=(x,y)=>[x[0]-y[1],x[1]-y[0]];
  function times(x,y){
    const v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
    return [floor(v.reduce((a,b)=>a<b?a:b),unit),ceil(v.reduce((a,b)=>a>b?a:b),unit)];
  }
  const by=(x,d)=>[floor(x[0],d),ceil(x[1],d)];
  function squareRootInt(x){
    let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));
    for(;;){const b=(a+x/a)>>1n;if(b>=a)return a;a=b}
  }
  const sqrt=x=>[squareRootInt(x[0]*unit),squareRootInt(x[1]*unit)+1n];
  // The four Taylor series have remainders at most exp(2)*2^50/50! < 1/unit.
  let factorial=1n;for(let k=1n;k<=50n;k++)factorial*=k;
  if(!(8n*2n**50n*unit<factorial))throw Error('Taylor bound failed');
  function trig(x,odd,hyper) {
    if(x[0]<0n||x[1]>2n*unit)throw Error('Taylor input outside bounds');
    let term=odd?x:one,sum=term;
    const squared=times(x,x);
    for(let j=1n;j<=25n;j++){
      const k=2n*j+(odd?1n:0n);term=by(times(term,squared),k*(k-1n));
      sum=hyper || j%2n===0n ? plus(sum,term) : minus(sum,term);
    }
    return [sum[0]-1n,sum[1]+1n];
  }
  function interval(y,s,same) {
    const sine=trig(s,true,false),cosine=trig(s,false,false),t=times(y,s);
    const sh=trig(t,true,true),ch=trig(t,false,true),v=sqrt(plus(one,times(y,y)));
    const sinh=plus(times(y,ch),times(v,sh)),cosh=plus(times(v,ch),times(y,sh));
    if(same){
      const sign=plus(minus(times(sinh,cosine),times(y,times(cosh,sine))),y);
      // At gamma=1/2 the equal-arm C threshold is 4/3.
      return {sign, test:minus(times(q(3n),plus(sinh,times(y,cosine))),times(q(4n),sine))};
    }
    return {sign:minus(times(cosine,cosh),times(y,times(sinh,sine))),
            test:minus(times(q(5n),sine),times(q(3n),cosh))};
  }
  const data=[[465n,1226983n,false,1],[466n,1226018n,false,-1],
              [439n,1372810n,true,-1],[440n,1372082n,true,1]];
  const out=[];
  for(const [thousand,micro,same,orientation] of data) {
    const y=q(thousand,1000n),a=q(micro,1000000n),b=q(micro+1n,1000000n);
    const left=interval(y,a,same),right=interval(y,b,same);
    const f=interval(y,[a[0],b[1]],same).test;
    if(left.sign[0]<=0n||right.sign[1]>=0n||(orientation===1?f[0]<=0n:f[1]>=0n))throw Error('Center bracket failed');
    out.push({same,y:Number(thousand)/1000,lower:Number(f[0])/Number(unit),upper:Number(f[1])/Number(unit)});
  }
  return out;
}
  console.log(JSON.stringify({strictCenterBrackets:finiteDetuningCertificate()}));
  console.log(JSON.stringify({centralHeights:[.2,.5,.8,.95].map(centralHeights)}));
