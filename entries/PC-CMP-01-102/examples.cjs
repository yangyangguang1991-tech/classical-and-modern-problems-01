function criticalControl(v) {
  const radius = u => {
    let a = 0, b = 1;
    for (let i = 0; i < 60; i++) {
      const t = (a+b)/2;
      if (1+t+(1+u)*Math.log(t) > 0) b=t; else a=t;
    }
    return (a+b)/2;
  };
  const l=radius(v), equal=l+v*Math.log1p(l);
  const mixed=v<=0.25?Math.exp(-1+v/2+(1-v)*Math.log1p(-v)/2):0;
  return {l,equal,mixed,optimal:Math.max(equal,mixed)};
}
function scaledTerminal(arcs,v,y,step=.01) {
  let x=0,z=0;
  for(const [a,b,time] of arcs){
    const omega=(v-a)/y,c=b/(4*y*y),n=Math.max(1,Math.ceil(time/step)),h=time/n;
    const rate=(X,Z)=>[-X-omega*Z-2*c*X*Z, -Z+omega*X+b+c*(X*X-Z*Z)];
    for(let j=0;j<n;j++){
      const p=rate(x,z),q=rate(x+h*p[0]/2,z+h*p[1]/2);
      const r=rate(x+h*q[0]/2,z+h*q[1]/2),s=rate(x+h*r[0],z+h*r[1]);
      x+=h*(p[0]+2*q[0]+2*r[0]+s[0])/6;
      z+=h*(p[1]+2*q[1]+2*r[1]+s[1])/6;
    }
  }
  x/=2*y; z/=2*y;
  return {re:.5*Math.log1p(4*x/((1-x)*(1-x)+z*z)),
    im:Math.atan2(z,1+x)+Math.atan2(z,1-x)};
}
function actualArms(v,y,equalOnly=false) {
  const q=criticalControl(v),useMixed=q.mixed>q.equal&&!equalOnly,t=q.mixed,l=q.l;
  const left=useMixed?[[0,-1,45],[-1,0,-Math.log(t)]]
    :[[0,-1,45],[-1,0,-Math.log(l)],[0,1,Math.log1p(l)]];
  const right=useMixed?scaledTerminal([[v,1-v,45],[1,0,Math.log((1-v)/t)]],v,y):null;
  const last=left[left.length-1],nominal=last[2];
  function residual(d){
    last[2]=nominal+d;
    const h=scaledTerminal(left,v,y);
    return {im:h.im+(right?right.im:h.im),value:y*y*(h.re+(right?right.re:h.re))/2};
  }
  let a=-Math.min(.3,nominal/2),b=.3;
  if(!(residual(a).im<0&&residual(b).im>0))throw Error('Missing phase bracket');
  for(let i=0;i<42;i++){const m=(a+b)/2;if(residual(m).im>0)b=m;else a=m}
  const z=residual((a+b)/2);
  return {v,y,measured:z.value,predicted:equalOnly?q.equal:q.optimal,imaginaryResidual:z.im,shift:(a+b)/2};
}
function check(condition,message) {
  if(!condition)throw Error(message);
}

function runPhysics(){
  let a=0,b=.25;
  for(let i=0;i<64;i++){
    const m=(a+b)/2,r=criticalControl(m);
    if(r.equal>=r.mixed)b=m;else a=m;
  }
  console.log('Critical detuning',(a+b)/2);
  const rows=[];
  for(const v of [0,.1,.17,.18,.5,1,3]) {
    for(const y of [12,35,90]){
      const r=actualArms(v,y);
      check(Math.abs(r.imaginaryResidual)<1e-11,'Phase matching failed');
      rows.push(r);
    }
  }
  console.table(rows);
}
function exactTerminal(arcs,v,y) {
  const add=(z,w)=>[z[0]+w[0],z[1]+w[1]];
  const scale=(z,r)=>[r*z[0],r*z[1]];
  const mul=(z,w)=>[z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]];
  const div=(z,w)=>scale(mul(z,[w[0],-w[1]]),1/(w[0]*w[0]+w[1]*w[1]));
  const unit=[1,0];
  let Q=[0,0];
  for(const [a,b,time] of arcs){
    const half=[-.5,(v-a)/(2*y)],squared=add(mul(half,half),[b*b/(4*y*y),0]);
    const mag=Math.hypot(...squared),real=Math.sqrt((mag+squared[0])/2);
    const lambda=[real,squared[1]/(2*real)];
    const size=Math.exp(-2*time*real),angle=-2*time*lambda[1];
    const tail=[size*Math.cos(angle),size*Math.sin(angle)];
    const tanh=div(add(unit,scale(tail,-1)),add(unit,tail)),k=div(tanh,lambda);
    const normal=add(unit,scale(mul(k,half),-1));
    const top=add(mul(add(unit,mul(k,half)),Q),mul(k,[0,b]));
    const bottom=add(normal,mul(mul(k,[0,-b/(4*y*y)]),Q));
    Q=div(top,bottom);
  }
  const s=scale(Q,1/(2*y)),plus=add(unit,s),minus=add(unit,scale(s,-1));
  const ratio=div(plus,minus);
  return {re:Math.log(Math.hypot(...ratio)),im:Math.atan2(ratio[1],ratio[0])};
}
function verifyTransfers() {
  let cases=0,largest=0,largestPhase=0;
  for(const v of [0,.1,.17,.18,.5,1,3])for(const y of [12,35,90])for(const equal of [true,false]){
    const first=actualArms(v,y,equal), q=criticalControl(v), mixed=!equal && q.mixed>q.equal;
    const L=mixed?[[0,-1,45],[-1,0,-Math.log(q.mixed)]]
                 :[[0,-1,45],[-1,0,-Math.log(q.l)],[0,1,Math.log1p(q.l)]];
    L[L.length-1][2]+=first.shift;
    const left=exactTerminal(L,v,y);
    const right=mixed?exactTerminal([[v,1-v,45],[1,0,Math.log((1-v)/q.mixed)]],v,y):left;
    largest=Math.max(largest,Math.abs(y*y*(left.re+right.re)/2-first.measured));
    largestPhase=Math.max(largestPhase,Math.abs(left.im+right.im));
    cases++;
  }
  check(largest<5e-9 && largestPhase<1e-10,'Independent projective transfer check failed');
  console.log('Constant-control transfer comparison',{cases,largest,largestPhase});
  return {cases,largest,largestPhase};
}

// Integer interval certificate for the two signs that isolate v_c.
function verifyCriticalBracket() {
  const scale=10n**44n,one=[scale,scale];
  const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
  const ceil=(a,b)=>-floor(-a,b);
  const point=(n,d=1n)=>[floor(n*scale,d),ceil(n*scale,d)];
  const add=(x,y)=>[x[0]+y[0],x[1]+y[1]];
  const sub=(x,y)=>[x[0]-y[1],x[1]-y[0]];
  const by=(x,d)=>[floor(x[0],d),ceil(x[1],d)];
  const mul=(x,y)=>{
    const z=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
    return [floor(z.reduce((a,b)=>a<b?a:b),scale),ceil(z.reduce((a,b)=>a>b?a:b),scale)];
  };
  const div=(x,y)=>{
    check(y[0]>0n,'Positive interval divisor required');
    return mul(x,[floor(scale*scale,y[1]),ceil(scale*scale,y[0])]);
  };
  // For |q|<=.61 the uncomputed tail of 2*atanh(q) is below one unit.
  check(2n*61n**321n*10000n*scale < 321n*(10000n-61n*61n)*100n**321n,'Logarithm tail');
  function logInterval(x){
    const q=div(sub(x,one),add(x,one)),q2=mul(q,q);
    check(q[0]*100n>=-61n*scale && q[1]*100n<=61n*scale,'Logarithm range');
    let term=q,sum=[0n,0n];
    for(let k=0n;k<160n;k++){
      sum=add(sum,by(term,2n*k+1n));
      term=mul(term,q2);
    }
    return [2n*sum[0]-1n,2n*sum[1]+1n];
  }
  function difference(n,d) {
    const v=point(n,d),w=sub(one,v),offset=add(one,v);
    const eq=x=>add(add(one,x),mul(offset,logInterval(x)));
    let lo=scale/4n,hi=scale/2n;
    check(eq([lo,lo])[1]<0n && eq([hi,hi])[0]>0n,'Radius bracket');
    for(let i=0;i<110;i++){
      const mid=(lo+hi)/2n,f=eq([mid,mid]);
      if(f[1]<0n)lo=mid;else if(f[0]>0n)hi=mid;else break;
    }
    const radius=[lo,hi],coef=add(radius,mul(v,logInterval(add(one,radius))));
    return sub(sub(add(logInterval(coef),one),by(v,2n)),by(mul(w,logInterval(w)),2n));
  }
  const denominator=10n**16n;
  const lower=difference(1706141949664654n,denominator);
  const upper=difference(1706141949664658n,denominator);
  check(lower[1]<0n && upper[0]>0n,'Critical detuning sign certificate');
  const output={scale:scale.toString(),lower:lower.map(String),upper:upper.map(String)};
  console.log('Signs of log(C_equal/s) at the two rational endpoints',output);
  return output;
}
runPhysics();verifyTransfers();verifyCriticalBracket();
