function certifiedNumbers(){
 const Q=10n*(1n<<70n),one=[Q,Q];
 const down=(a,b)=>a<0n?-((-a+b-1n)/b):a/b,up=(a,b)=>-down(-a,b);
 const lo=(a,b)=>a<b?a:b,hi=(a,b)=>a>b?a:b;
 const frac=(n,d=1n)=>[down(n*Q,d),up(n*Q,d)],add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
 function mul(a,b){const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];return [down(lo(lo(p,q),lo(r,s)),Q),up(hi(hi(p,q),hi(r,s)),Q)]}
 function div(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');return [down(Q*a[0],a[0]<0n?b[0]:b[1]),up(Q*a[1],a[1]<0n?b[1]:b[0])]}
 const scale=(a,n)=>n>=0n?[a[0]*n,a[1]*n]:[a[1]*n,a[0]*n],den=(a,n)=>[down(a[0],n),up(a[1],n)];
 function atanSmall(x){
  const y=mul(x,x);let power=x,s=[0n,0n];
  for(let i=0;i<30;i++){const t=den(power,BigInt(2*i+1));s=i%2?sub(s,t):add(s,t);power=mul(power,y)}
  return [hi(0n,s[0]),s[1]+up(power[1],61n)]
 }
 const quarter=sub(scale(atanSmall(frac(1n,5n)),4n),atanSmall(frac(1n,239n))),pi=scale(quarter,4n),half=scale(quarter,2n);
 function atanAt(x){if(x<0n)throw Error('negative argument');if(2n*x<=Q)return atanSmall([x,x]);
  if(x<=Q)return sub(quarter,atanSmall(frac(Q-x,Q+x)));
  const [l,h]=frac(Q,x);return sub(half,[atanAt(l)[0],atanAt(h)[1]])
 }
 function root(n){if(n===0n)return 0n;let s=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const t=(s+n/s)/2n;if(t>=s)return s;s=t}}
 function wave(j,N){
  if(2*j>N){const [s,c]=wave(N-j,N);return [s,scale(c,-1n)]}
  const x=den(scale(pi,BigInt(j)),BigInt(N)),x2=mul(x,x);
  function series(sine){let term=sine?x:one,z=[0n,0n];
   for(let n=0;n<16;n++){z=n%2?sub(z,term):add(z,term);const m=2*n+(sine?2:1);term=den(mul(term,x2),BigInt(m*(m+1)))}
   return [z[0],z[1]+term[1]]
  }return [series(true),series(false)]
 }
 return {Q,one,lo,hi,down,up,frac,add,sub,mul,div,scale,den,atanAt,root,wave,pi,half}
}


function relaxRadius(d,v,N,eta,iterations=55){
 const h=Math.PI/N,K=(2/Math.PI)*(1-eta),row=new Float64Array(N).fill(K),sn=Array.from({length:N},(_,j)=>Math.sin(j*h)),cs=Array.from({length:N},(_,j)=>Math.cos(j*h));
 for(let t=0;t<iterations;t++){let delta=0;
  for(let side=0;side<2;side++)for(let i=0;i<N;i++){const j=side?N-1-i:i,L=row[j?j-1:N-1],R=row[j+1<N?j+1:0],z=row[j],C=Math.sqrt(d*d+(1-d*d)*z*z),V=v/C,D=d/C;
   function step(s,b){const rate=Math.abs(s)/h,den=rate+b*sn[j];return den>1e-12?(K+rate*(s>=0?L:R))/den:1e5}
   const value=Math.min(4,step(Math.max(0,.5-v),0),step(-Math.max(0,.5-v),0),step(V+D,0),step(V-D,0),step(V+cs[j],1),step(V-cs[j],-1));
   delta=Math.max(delta,Math.abs(value-z));row[j]=value
  }if(delta<1e-11)break
 }
 return Array.from(row)
}

function assessRadius(row,da,db,va,vb) {
 const N=row.length,h=Math.PI/N,K=2/Math.PI;
 let worst=-1,margin=Infinity,argC=-1,argM=-1;
 for(let j=0;j<N;j++) {
  const f=row[j],g=row[(j+1)%N],p=(g-f)/h,lo=Math.min(f,g),hi=Math.max(f,g);
  const C=(d,r)=>Math.sqrt(d*d+(1-d*d)*r*r);
  const cmin=Math.min(C(da,lo),C(db,lo)),cmax=Math.max(C(da,hi),C(db,hi));
  const vp=p>=0?vb*p:va*p,den=z=>z/(z>=0?cmin:cmax);
  const m0=f*Math.sin(j*h)+p*Math.cos(j*h),m1=g*Math.sin((j+1)*h)+p*Math.cos((j+1)*h);
  const mix=Math.max(Math.abs(m0),Math.abs(m1));
  const bound=Math.max(den(vp+db*Math.abs(p)),den(vp)+mix);
  if(bound>worst){worst=bound;argC=j}
  const sine=Math.min(Math.sin(j*h),Math.sin((j+1)*h));
  const m=lo*lo-1+(1-da*da>0?sine*sine/(1-da*da):(j===0||j===N-1?0:1e5));
  if(m<margin){margin=m;argM=j}
 }
 return {slack:K-worst,margin,argC,argM};
}

function coverBox(V,maxDepth=32){
 const leaves=[],bad=[],stats={nodes:0,slack:Infinity,margin:Infinity,depth:0},hash=new Map();
 function visit(a,b,c,d,level){
  stats.nodes++;const u=(a+b)/2,v=(c+d)/2,initial=2**Math.ceil(Math.log2(170*(1+v*v))),eta=.057/(1+v*v)+.04/(1+10*v*v);
  let row,mid,z,N;
  for(const ratio of [1,2,4]){N=initial*ratio;row=relaxRadius(u,v,N,eta).map(x=>Math.round(x*1e9)/1e9);mid=assessRadius(row,u,u,v,v);if(mid.slack>.36*.6366*eta&&mid.margin>1e-4)break}
  z=assessRadius(row,a,b,c,d);
  if(z.slack>2e-5&&z.margin>2e-5){leaves.push([a,b,c,d,N,eta]);stats.slack=Math.min(stats.slack,z.slack);stats.margin=Math.min(stats.margin,z.margin);stats.depth=Math.max(stats.depth,level);return}
  if(level>=maxDepth||mid.slack<=2e-5||mid.margin<=2e-5){bad.push([a,b,c,d,N,mid,z]);return}
  const da=assessRadius(row,a,b,v,v),dv=assessRadius(row,u,u,c,d);
  const ea=Math.max((mid.slack-da.slack)/mid.slack,(mid.margin-da.margin)/mid.margin),ev=Math.max((mid.slack-dv.slack)/mid.slack,(mid.margin-dv.margin)/mid.margin);
  if(ea>ev){visit(a,u,c,d,level+1);visit(u,b,c,d,level+1)}
  else{visit(a,b,c,v,level+1);visit(a,b,v,d,level+1)}
 }
 visit(0,1,0,V,0);return {leaves,bad,stats}
}


function verifyBoxes(leaves,xMax,yMax){
 const edges=[...new Set(leaves.flatMap(r=>[r[0],r[1]]))].sort((a,b)=>a-b);
 if(edges[0]!==0||edges.at(-1)!==xMax)throw Error('first parameter coverage');
 for(let j=0;j+1<edges.length;j++){const x=(edges[j]+edges[j+1])/2,rows=leaves.filter(r=>r[0]<=x&&x<r[1]).sort((a,b)=>a[2]-b[2]);let y=0;
  for(const r of rows){if(r[0]>=r[1]||r[2]!==y||r[3]<=y)throw Error('parameter cell overlap or gap');y=r[3]}if(y!==yMax)throw Error('second parameter coverage')
 }
}
function certifyLow(leaves){
 const a=certifiedNumbers(),{Q,one,frac,add,sub,mul,div,scale,root,wave,pi}=a,angleCache=new Map();
 const K=div(frac(2n),pi),Dy=x=>frac(BigInt(x*2**32),1n<<32n),upperAbs=x=>x[1]>-x[0]?x[1]:-x[0];
 function sqrtRange(x){if(x[0]<=0n)throw Error('sqrt range');return [root(x[0]*Q),root(x[1]*Q)+1n]}
 let n=0,segments=0,minSlack=Q,minPhase=Q;
 verifyBoxes(leaves,1,2);
 for(const [da,db,va,vb,N,eta] of leaves){
  const row=relaxRadius((da+db)/2,(va+vb)/2,N,eta).map(x=>Math.round(x*1e9)),D0=Dy(da),D1=Dy(db),V0=Dy(va),V1=Dy(vb),dl=mul(D0,D0),dh=mul(D1,D1),oneLess=sub(one,dl);
  if(!angleCache.has(N))angleCache.set(N,Array.from({length:N+1},(_,j)=>wave(j,N)));
  const angles=angleCache.get(N),denom=scale(pi,1000000000n);
  const weights=row.map(v=>frac(BigInt(v),1000000000n));
  const C=(s,w)=>add(s,mul(sub(one,s),mul(w,w)));
  for(let j=0;j<N;j++){
   const i=(j+1)%N,f=weights[j],g=weights[i],incr=row[i]-row[j],p=div(frac(BigInt(incr)*BigInt(N)),denom),sl=incr>=0?f:g,sh=incr>=0?g:f;
   const cl0=C(dl,sl)[0],cl1=C(dh,sl)[0],ch0=C(dl,sh)[1],ch1=C(dh,sh)[1],range=sqrtRange([cl0<cl1?cl0:cl1,ch0>ch1?ch0:ch1]);
   const vp=mul(incr>=0?V1:V0,p),abp=incr>=0?p:scale(p,-1n);
   const first=div(add(vp,mul(D1,abp)),range)[1];
   const s=angles[j],t=angles[j+1],x=upperAbs(add(mul(f,s[0]),mul(p,s[1]))),y=upperAbs(add(mul(g,t[0]),mul(p,t[1])));
   const second=div(vp,range)[1]+(x>y?x:y),slack=K[0]-(first>second?first:second);
   const sine=s[0][0]<t[0][0]?s[0][0]:t[0][0],z=sine>0n?sine:0n;
   const phase=mul(sl,sl)[0]-Q+div(mul([z,z],[z,z]),oneLess)[0];
   if(slack<=0n||phase<=0n||sl[0]<=0n)throw Error('unproved low cell '+[da,db,va,vb,j]);minSlack=slack<minSlack?slack:minSlack;minPhase=phase<minPhase?phase:minPhase;segments++
  }n++
 }return {cells:n,segments,minSlack:Number(minSlack)/Number(Q),minPhase:Number(minPhase)/Number(Q)}
}


function exactAffineKit(){
 const Q=1n<<64n,step32=1n<<32n,abs=x=>x<0n?-x:x,max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
 const floor=(a,b)=>a<0n?-((-a+b-1n)/b):a/b,ceil=(a,b)=>-floor(-a,b);
 function fixed(x){const t=x*2**64;if(!Number.isFinite(t)||!Number.isInteger(t))throw Error('non-dyadic input');return BigInt(t)}
 const atom=x=>[fixed(x),0n,0n,0n,0n],make=(c,p,q,t,r)=>[fixed(c),fixed(p),fixed(q),fixed(t),fixed(r)];
 const rad=x=>abs(x[1])+abs(x[2])+abs(x[3])+x[4],rawLo=x=>x[0]-rad(x),rawHi=x=>x[0]+rad(x);
 function coarse(x,up){const n=(up?ceil:floor)(x,step32);if(abs(n)>1n<<52n)throw Error('coarse overflow');return Number(n)/2**32}
 const lo=x=>coarse(rawLo(x),false),hi=x=>coarse(rawHi(x),true);
 const add=(x,y)=>[x[0]+y[0],x[1]+y[1],x[2]+y[2],x[3]+y[3],x[4]+y[4]],
 sub=(x,y)=>[x[0]-y[0],x[1]-y[1],x[2]-y[2],x[3]-y[3],x[4]+y[4]];
 function mul(x,y){const a=x[0],b=y[0];return [a*b/Q,(a*y[1]+b*x[1])/Q,(a*y[2]+b*x[2])/Q,(a*y[3]+b*x[3])/Q,ceil(abs(a)*y[4]+abs(b)*x[4]+rad(x)*rad(y),Q)+4n]}
 const scale=(x,n)=>{const a=fixed(n);if(a%Q===0n){const v=a/Q;return [v*x[0],v*x[1],v*x[2],v*x[3],abs(v)*x[4]]}return [a*x[0]/Q,a*x[1]/Q,a*x[2]/Q,a*x[3]/Q,ceil(abs(a)*x[4],Q)+4n]};
 const pair=(n,d)=>[floor(n,d),ceil(n,d)],pa=(x,y)=>[x[0]+y[0],x[1]+y[1]],ps=(x,y)=>[x[0]-y[1],x[1]-y[0]],neg=x=>[-x[1],-x[0]],over=(x,k)=>[floor(x[0],k),ceil(x[1],k)];
 function pm(x,y){const a=x[0]*y[0],b=x[0]*y[1],c=x[1]*y[0],d=x[1]*y[1];return [floor(min(min(a,b),min(c,d)),Q),ceil(max(max(a,b),max(c,d)),Q)]}
 function center(x){const m=(x[0]+x[1])/2n;return [m,max(m-x[0],x[1]-m)]}
 function curve(x,V,P,M){const [v,ve]=center(V),[p,pe]=center(P),r=rad(x);
  return [v,p*x[1]/Q,p*x[2]/Q,p*x[3]/Q,ve+ceil(abs(p)*x[4]+pe*r,Q)+ceil(M*r*r,2n*Q*Q)+3n]
 }
 function reciprocal(x){const b=rawLo(x),c=x[0];if(b<=Q/64n)throw Error('denominator');return curve(x,pair(Q*Q,c),pair(-(Q**3n),c*c),ceil(2n*Q**4n,b**3n))}
 const div=(x,y)=>mul(x,reciprocal(y));
 function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y}}
 function root(x){const b=rawLo(x);if(b<=Q/32n)throw Error('root');const c=isqrt(x[0]*Q),s=isqrt(b*Q);return curve(x,[c,c+1n],[floor(Q*Q,2n*(c+1n)),ceil(Q*Q,2n*c)],ceil(Q**3n,4n*b*s))}
 const cacheSin=new Map(),cacheSinc=new Map();
 function sinPair(c){let result=cacheSin.get(c);if(result)return result;if(abs(c)*10n>32n*Q)throw Error('angle');
  const x=[c,c],x2=neg(pm(x,x));let p=x,q=[Q,Q],S=x,C=q;
  for(let n=1;n<=17;n++){const j=BigInt(2*n);p=over(pm(p,x2),j*(j+1n));q=over(pm(q,x2),j*(j-1n));S=pa(S,p);C=pa(C,q)}
  result=[[S[0]-1n,S[1]+1n],[C[0]-1n,C[1]+1n]];
  if(cacheSin.size<4096)cacheSin.set(c,result);return result
 }
 function tone(x){const [s,c]=sinPair(x[0]);return [curve(x,s,c,Q),curve(x,c,neg(s),Q)]}
 function sinc(x){const c=x[0];let pair0=cacheSinc.get(c);if(!pair0){if(4n*abs(c)>5n*Q+Q/100n)throw Error('sinc angle');
   const t=[c,c],t2=pm(t,t);let p=[Q,Q],q=[0n,0n],F=p,G=q;
   for(let n=1;n<=12;n++){const j=BigInt(2*n),den=j*(j+1n);q=neg(over(pa(pm(q,t2),pm(p,[2n*c,2n*c])),den));p=neg(over(pm(p,t2),den));F=pa(F,p);G=pa(G,q)}
   pair0=[[F[0]-1n,F[1]+1n],[G[0]-1n,G[1]+1n]];if(cacheSinc.size<4096)cacheSinc.set(c,pair0)
  }return curve(x,pair0[0],pair0[1],ceil(Q,3n))
 }
 const widen=(x,r)=>[x[0],x[1],x[2],x[3],x[4]+fixed(r)];
 function maximum(xs){let a=xs[0];for(const v of xs)if(v[0]>a[0])a=v;let gap=0n;for(const v of xs)if(v!==a)gap=max(gap,rawHi(sub(v,a)));return [a[0]+gap/2n,a[1],a[2],a[3],a[4]+ceil(gap,2n)]}
 function atanInv(n){let x=pair(Q,n),p=x,x2=pm(x,x),s=[0n,0n];for(let j=0;j<30;j++){const t=over(p,BigInt(2*j+1));s=j%2?ps(s,t):pa(s,t);p=pm(p,x2)}return [s[0],s[1]+ceil(p[1],61n)]}
 const aa=atanInv(5n),bb=atanInv(239n),pi=[16n*aa[0]-4n*bb[1],16n*aa[1]-4n*bb[0]],[pc,pr]=center(pi),PI=[pc,0n,0n,0n,pr],K=div(atom(2),PI);
 return {atom,lo,hi,make,add,sub,scale,mul,div,root,tone,sinc,widen,maximum,PI,K}
}


function highExact(d0,d1,e0,e1,N=128,requirePhase=true,alternative=false) {
 const k=exactAffineKit(),{atom,lo,hi,make,add,sub,scale,mul,div,root,tone,sinc,widen,maximum,PI,K}=k;
 const d=make((d0+d1)/2,(d1-d0)/2,0,0,0),e=make((e0+e1)/2,0,(e1-e0)/2,0,0),one=atom(1),two=atom(2),d2=mul(d,d),m=sub(one,d2),L=alternative?2.25:2.5;
 const c=add(sub(scale(mul(mul(K,K),m),.5),scale(mul(m,e),alternative?15/64:7/32)),atom(alternative?9/256:1/32)),El=scale(e,L),middle=sub(PI,scale(El,2)),smin=scale(sinc(El),L),M=Math.max(1/32,hi(m));
 let Z=atom(0),least=Infinity,range=[Infinity,-Infinity],failure=null,stages=[];
 function geo(stage,x){
  let phi,S,J,ss,ae;
  if(stage===1){phi=add(mul(PI,x),mul(El,sub(one,scale(x,2))));[S,J]=tone(phi)}
  else {const ang=mul(e,x);[S,J]=tone(ang);ss=mul(x,sinc(ang));const w=mul(x,sinc(scale(ang,.5))),bend=scale(mul(e,mul(w,w)),.5);
   if(stage===0){phi=ang;ae=sub(mul(K,x),bend)}else{phi=sub(PI,ang);J=scale(J,-1);ae=sub(bend,mul(K,x))}
  }
  const H=sub(K,S),A=stage===1?sub(add(mul(K,phi),J),one):mul(e,ae),B=add(c,add(scale(mul(m,mul(A,A)),.5),add(mul(sub(mul(K,phi),one),J),sub(one,scale(mul(K,S),2))))),Bp=sub(sub(mul(m,mul(A,H)),mul(A,S)),mul(H,J));
  return {S,J,ss,ae,H,A,B,Bp}
 }
 function field(stage,g,z,check){
  const {S,J,ss,ae,H,A,B,Bp}=g,Y=add(B,mul(e,z)),X=add(A,mul(e,Y)),ex=mul(e,X),F=add(one,ex),C=root(add(one,mul(m,mul(ex,add(two,ex))))),ej=mul(e,mul(C,J)),den=add(one,ej);
  if(lo(F)<=.5||hi(mul(e,C))>=.875)throw Error('tube');
  const T=add(mul(m,Y),div(mul(mul(m,d2),mul(X,X)),add(add(C,one),mul(m,ex)))),U=add(mul(m,A),mul(e,T));
  const R=div(sub(sub(sub(sub(mul(T,H),mul(Y,S)),mul(U,mul(X,S))),mul(H,mul(U,J))),mul(Bp,mul(C,J))),den);
  if(check){
   range=[Math.min(range[0],lo(F)),Math.max(range[1],hi(F))];const coef=add(two,ex);let lower;
   if(stage!==1){const xlo=Math.max(0,lo(ss));lower=lo(add(mul(coef,add(ae,Y)),div(mul(atom(xlo),atom(xlo)),atom(M))))}
   else{
    if(lo(sub(mul(add(one,mul(e,d)),mul(F,smin)),mul(K,add(d,C))))<=0)throw Error('bulk switch');
    const x=lo(smin),b=hi(mul(coef,K));if(lo(sub(atom(2*x),mul(atom(b),atom(M))))<=0)throw Error('quadratic');
    lower=lo(add(sub(div(mul(atom(x),atom(x)),atom(M)),mul(atom(b),atom(x))),mul(coef,Y)));
    if(e0>1/32){const s=div(S,e),t=Math.max(0,lo(s)),raw=lo(add(mul(coef,add(div(A,e),Y)),div(mul(atom(t),atom(t)),atom(M))));lower=Math.max(lower,raw)}
   }
   least=Math.min(least,lower)
  }
  if(stage===0)return mul(e,R);if(stage===1)return mul(middle,R);
  const co=scale(J,-1),plus=div(mul(C,sub(mul(K,add(d,mul(C,co))),mul(mul(add(one,mul(e,d)),F),ss))),mul(den,add(one,mul(e,d)))),
   other=div(scale(mul(C,sub(mul(K,mul(C,co)),mul(F,ss))),2),sub(one,mul(ej,ej)));
  return sub(mul(e,R),maximum([atom(0),plus,other]))
 }
 try{
  for(let stage=0;stage<3;stage++){
   const len=stage===1?1:L,h=len/N;
   for(let j=0;j<N;j++){
    const center=stage===2?len-(j+.5)*h:(j+.5)*h,x=make(center,0,0,(stage===2?-1:1)*h/2,0),g=geo(stage,x);
    let bound=6,slope=field(stage,g,widen(Z,bound*h),false),a=lo(slope),b=hi(slope);
    if(Math.max(Math.abs(a),Math.abs(b))>=bound-1e-9){bound=32;slope=field(stage,g,widen(Z,bound*h),false);a=lo(slope);b=hi(slope);if(Math.max(Math.abs(a),Math.abs(b))>=bound-1e-9)throw Error('step tube')}
    const mid=(a+b)/2,spread=(b-a)/2,s=make(mid*h/2,0,0,mid*h/2,spread*h+2**-39),Zt=add(Z,s);
    const v=field(stage,g,Zt,requirePhase);v[3]=0n;Z=add(Z,scale(v,h));if(hi(Z)-lo(Z)>2.5)throw Error('width')
   }stages.push([lo(Z),hi(Z)])
  }
 } catch(x){failure=x.message}
 return {z:[lo(Z),hi(Z)],least,range,stages,failure,ok:!failure&&lo(Z)>0&&(!requirePhase||least>0)}
}


function highCover(N=128,alternative=false) {
 const leaves=[],bad=[],stats={visits:0,depth:0,returnLower:Infinity,phaseLower:Infinity,minRadius:Infinity,maxRadius:0};
 function cell(a,b,c,d,depth){
  stats.visits++;let n=N,r=highExact(a,b,c,d,n,true,alternative);
  if(!r.ok&&depth>=13){n=2*N;r=highExact(a,b,c,d,n,true,alternative)}
  if(r.ok){leaves.push([a,b,c,d,n]);stats.depth=Math.max(stats.depth,depth);stats.returnLower=Math.min(stats.returnLower,r.z[0]);stats.phaseLower=Math.min(stats.phaseLower,r.least);stats.minRadius=Math.min(stats.minRadius,r.range[0]);stats.maxRadius=Math.max(stats.maxRadius,r.range[1]);return}
  if(depth>=19){bad.push([a,b,c,d,n,r]);return}
  if(2*(d-c)>=b-a){const x=(c+d)/2;cell(a,b,c,x,depth+1);cell(a,b,x,d,depth+1)}
  else{const x=(a+b)/2;cell(a,x,c,d,depth+1);cell(x,b,c,d,depth+1)}
 }
 cell(0,1,0,.5,0);return {leaves,bad,stats}
}

function directReturn(d,e,steps=32768){
 const K=2/Math.PI,m=1-d*d,c=K*K*m/2+1/32-7*m*e/32;
 if(e===0)return 2*((1-2*K*K)*d*d/2+(3*K*K-2/3)*m/2-c);
 const start=1+e*e*c,h=Math.PI/steps;
 function rate(phi,r){
  const C=Math.sqrt(d*d+m*r*r),sn=r*Math.sin(phi),cs=e*C*Math.cos(phi);
  return e*C*Math.min(K/(1+e*d),(K-sn)/(1+cs),(K+sn)/(1-cs));
 }
 let r=start;
 for(let j=0;j<steps;j++){let x=j*h,a=rate(x,r),b=rate(x+h/2,r+h*a/2),w=rate(x+h/2,r+h*b/2),z=rate(x+h,r+h*w);r+=h*(a+2*b+2*w+z)/6}
 return (r-start)/(e*e*e)
}


function assertResult(condition, message) {
  if (!condition) throw new Error(message);
}

function verifyPhysics(mode) {
  if (mode === 'low' || mode === 'physics') {
    const cover = coverBox(2);
    assertResult(cover.bad.length === 0, 'Uncovered low-detuning cell');
    const summary = certifyLow(cover.leaves);
    console.log('Low detuning', summary);
  }
  if (mode === 'high' || mode === 'physics' || mode === 'alternate') {
    const alternate = mode === 'alternate';
    const cover = highCover(alternate ? 256 : 128, alternate);
    assertResult(cover.bad.length === 0, 'Uncovered high-detuning cell');
    verifyBoxes(cover.leaves, 1, 0.5);
    console.log('High detuning', { cells: cover.leaves.length, ...cover.stats });
  }
  if (mode === 'crosscheck') {
    let count = 0;
    for (const d of [0, 0.25, 0.5, 0.875, 1]) {
      for (const e of [0, 1/16, 0.25, 0.5]) {
        const box = highExact(d, d, e, e, 256);
        const original = directReturn(d, e);
        assertResult(box.ok && original >= box.z[0] && original <= box.z[1], 'Direct return outside enclosure');
        count++;
      }
    }
    console.log('Original ODE checks', count);
  }

}
for (const mode of ["physics","alternate","crosscheck"])verifyPhysics(mode);
