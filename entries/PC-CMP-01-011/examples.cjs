function testBaer(){const out=[];for(const s of [3,5,7]){
 const q=s*s,X=Array.from({length:q},(_,i)=>i),F=X.slice(0,s),nonsq=F.slice(1).find(a=>!F.some(b=>b*b%s===a));
 const add=(x,y)=>(x%s+y%s)%s+s*((Math.floor(x/s)+Math.floor(y/s))%s);
 const mult=(x,y)=>{let a=x%s,b=Math.floor(x/s),c=y%s,d=Math.floor(y/s);return (a*c+nonsq*b*d)%s+s*((a*d+b*c)%s);};
 const pts=D=>[...D.flatMap(x=>D.map(y=>[1,x,y])),...D.map(y=>[0,1,y]),[0,0,1]];
 let hist={};const lines=pts(F);for(const P of pts(X)){
 let k=0;for(const L of lines)if(P.reduce((v,x,j)=>add(v,mult(x,L[j])),0)===0)k++;
 hist[k]=(hist[k]||0)+1;}
 if(hist[s+1]!==q+s+1||hist[1]!==q*q-s||Object.keys(hist).length!==2)throw Error('Baer incidences');
 const count=m=>m*(m-1)<3*(q+1);let m=0;while(count(m+1))m++;out.push([q,hist,m]);
 }return out;}


function testWindows(rows,full=true){
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
 function invert(a,b){let n=b,x=1,y=0;while(b){const q=Math.floor(a/b);[a,b]=[b,a%b];[x,y]=[y,x-q*y];}
  return (x%n+n)%n;}
 function factors(n){let f=[];for(let i=2;i*i<=n;i++)if(n%i===0){f.push(i);while(n%i===0)n/=i;}if(n>1)f.push(n);return f;}
 const out=[];for(const [p,len,h,a] of rows){const n=p-1,F=factors(n),exp=(h,e)=>{let v=1;while(e){if(e%2)v=v*h%p;h=h*h%p;e=Math.floor(e/2);}return v;};
  if(factors(p).join()!=String(p)||F.some(l=>exp(h,n/l)===1))throw Error('not prime/primitive');
  const seen=new Uint8Array(p);let x=1,hash=0;for(let i=0;i<len;i++){let y=(i-a*x%p+p)%p;
   if(seen[y])throw Error('repeated colour');seen[y]=1;hash=(31*hash+y)%1000000007;x=x*h%p;}
  if(n*(len+1)>4294967295||len>=n)throw Error('encoding range');let checked=0;if(full){const m=len+1,log=new Int32Array(p),power=new Int32Array(n),enc=new Uint32Array(m-1);
   for(let i=0,x=1;i<n;i++,x=x*h%p){log[x]=i;power[i]=x;}
   for(let e=1;e<=Math.floor(n/2);e++)if(gcd(e,n)===1){
    const iv=invert(e,n),g=power[e];let w=1,front=-1;
    for(let d=1;d<m;d++){w=w*g%p;const z=((log[d]-log[w-1])*iv%n+n)%n;
     let start=(z-(m-1-d)+n)%n,last=start+(m-1-d);if(last>=n)front=Math.max(front,last-n);
     enc[d-1]=start*m+(m-1-d);}
    enc.sort();for(const t of enc){let lo=Math.floor(t/m);if(lo>front+1)throw Error('uncovered slope '+[p,g,front+1]);
     front=Math.max(front,lo+t%m);if(front>=n-1)break;}if(front<n-1)throw Error('end gap');checked++;
   }}
  out.push([p,len,checked,hash]);}return out;
}


function testSinger(){
 const cases=[[67,13,39,386,2975],[101,4,52,328,10032],[127,3,61,4405,9637],[193,4,78,8017,4810],[251,3,91,1045,51053],[257,1,97,2107,8370]];
 const gcd=(a,b)=>b?gcd(b,a%b):a;const out=[];
 for(const [q,b,expected,u,t] of cases){const v=q*q+q+1,D=[];
  if(gcd(u,v)!==1||expected>q+1||t<0||t>=v)throw Error('parameters');
  for(let a=2;a*a<=q;a++)if(q%a===0)throw Error('ground field');
  for(let x=0;x<q;x++)if((x*x*x-x-b)%q===0)throw Error('reducible');
  let a=1,y=0,z=0;for(let j=0;j<v;j++){if(!z)D.push(j);[a,y,z]=[b*z%q,(a+z)%q,y];
   if((y===0&&z===0)!==(j===v-1))throw Error('orbit');}
  if(D.length!==q+1)throw Error('line');const color=new Int16Array(v);color.fill(-1);
  for(let l=0;l<D.length;l++)for(const e of D)if(e!==D[l]){let j=(e-D[l]+v)%v;
   if(color[j]!==-1)throw Error('difference');color[j]=l;}
  let S=new Set();for(let j=0,pos=t;j<expected;j++,pos=(pos+u)%v)if(pos){
    if(S.has(color[pos]))throw Error('witness');S.add(color[pos]);}
  const done=new Uint8Array(v),last=new Int32Array(q+1);let mx=0,count=0;
  for(let g=1;g<v;g++)if(!done[g]&&gcd(g,v)===1){
   let e=g;for(let j=0;j<3;j++,e=e*q%v)done[e]=done[v-e]=1;
   count++;last.fill(-1);let left=0,pos=0;for(let i=0;i<v+q;i++){if(pos){let k=color[pos];
    if(last[k]>=left)left=last[k]+1;last[k]=i;}if(i-left>q)left=i-q;
    if(i-left+1>mx)mx=i-left+1;pos+=g;if(pos>=v)pos-=v;}}
  if(mx!==expected)throw Error('maximum '+[q,mx]);out.push([q,mx,count]);
 }return out;
}


const cases7=[[257,68,217,220],[1009,128,701,834],[4093,299,71,2257],[12289,553,1606,4694],[16381,697,15398,7216],[32749,970,2527,5952],[65537,1457,39842,7937],[100003,1751,67708,81261],[131071,2116,55390,123600]];
console.log('Baer',testBaer());
console.log('Ruzsa',testWindows(cases7,true));
console.log('Singer',testSinger());

// Additional direct checks
if(131071*131070+2116+1!==17179478087)throw Error('interval bound');
