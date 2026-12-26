// Node.js, no external dependencies. All fields have at most 101 elements.
function field(q) {
  const add=Array.from({length:q},()=>new Uint8Array(q));
  const mul=Array.from({length:q},()=>new Uint8Array(q));
  const inv=new Uint8Array(q);
  function digits(x){return [x%3,Math.floor(x/3)%3,Math.floor(x/9)%3,Math.floor(x/27)%3];}
  for(let x=0;x<q;x++)for(let y=0;y<q;y++){
    if(q!==81){add[x][y]=(x+y)%q;mul[x][y]=x*y%q;continue;}
    // F_81 = F_3[h]/(h^4+h+2), base-three coefficient encoding.
    const a=digits(x),b=digits(y),c=Array(7).fill(0);
    for(let i=0;i<4;i++){
      add[x][y]+=(a[i]+b[i])%3*(3**i);
      for(let j=0;j<4;j++)c[i+j]+=a[i]*b[j];
    }
    for(let k=6;k>=4;k--){c[k-3]+=2*c[k];c[k-4]+=c[k];}
    mul[x][y]=c.slice(0,4).reduce((s,t,i)=>s+t%3*(3**i),0);
  }
  for(let x=1;x<q;x++){inv[x]=mul[x].indexOf(1);if(inv[x]>=q)throw Error('inverse missing');}
  return {add,mul,inv};
}
function compute(q){
  const {add,mul,inv}=field(q),n=q*q+q+1;
  const color=new Uint8Array(n);
  let A,B,found=false;
  for(A=1;A<q&&!found;A++){
    for(B=1;B<q;B++){
      let reducible=false;
      for(let t=0;t<q;t++) if(mul[mul[t][t]][t]===add[mul[A][t]][B]){reducible=true;break;}
      if(reducible)continue;
      let x=1,y=0,z=0,period=0;
      do{
        color[period]=period===0?q+1:y===0?q:mul[z][inv[y]];
        let s=mul[B][z],t=add[x][mul[A][z]];x=s;z=y;y=t;period++;
      }while((y!==0||z!==0)&&period<n);
      if(period===n&&y===0&&z===0){found=true;break;}
    }
  }
  if(!found)throw Error('Singer generator missing');
  A--;
  function gcd(x,y){while(y){[x,y]=[y,x%y];}return x;}
  const seen=new Int32Array(q+2);
  let steps=0,lower=0,upper=0,step=0,start=0,upStep=0,upStart=0;
  for(let d=1;2*d<n;d++){
    if(gcd(d,n)!==1)continue;
    steps++;seen.fill(-1);
    let left=0,lastOrigin=-1,i=0;
    for(let t=0;t<n+q+1;t++){
      let c=color[i];left=Math.max(left,seen[c]+1);seen[c]=t;
      if(i===0)lastOrigin=t;
      const allowed=Math.min(t-left+1,q+1);
      if(allowed>upper){upper=allowed;upStep=d;upStart=(t-allowed+1)*d%n;}
      const good=Math.max(left,lastOrigin+1);
      if(t-good+1>lower){lower=t-good+1;step=d;start=good*d%n;}
      i+=d;if(i>=n)i-=n;
    }
  }
  const noOrigin=lower;
  if(lower!==upper){lower=upper;step=upStep;start=upStart;}
  const witness=Array.from({length:lower},(_,i)=>color[(start+i*step)%n]);
  let originColor=null;
  if(witness.includes(q+1)){originColor=Array.from({length:q+1},(_,i)=>i).find(i=>!witness.includes(i));witness[witness.indexOf(q+1)]=originColor;}
  if(new Set(witness).size!==lower)throw Error('witness');
  return {q,n,A,B,steps,maximum:lower,noOrigin,step,start,originColor,SRlower:n+lower+1};
}


function singer101() {
  const q=101, v=q*q+q+1, mod=x=>(x%q+q)%q;
  const inv=Array.from({length:q},(_,i)=>i===0?0:Array.from({length:q},(_,j)=>j).find(j=>i*j%q===1));
  function norm(a) {const t=inv[a.find(x=>x!==0)]; return a.map(x=>mod(x*t));}
  function cross(a,b) {return norm([mod(a[1]*b[2]-a[2]*b[1]),mod(a[2]*b[0]-a[0]*b[2]),mod(a[0]*b[1]-a[1]*b[0])]);}
  for (let A=1;A<q;A++) for (let B=1;B<q;B++) {
    if (Array.from({length:q},(_,x)=>x).some(x=>mod(x*x*x-A*x-B)===0)) continue;
    let P=[1,0,0], orbit=[];
    do {
      orbit.push(P);
      P=norm([mod(B*P[2]),mod(P[0]+A*P[2]),P[1]]);
    } while(P[1]!==0 || P[2]!==0);
    if (orbit.length!==v) continue;
    const colors=orbit.map((p,i)=>i===0?'origin':cross(orbit[0],p).join(','));
    let seen=new Map(), start=1, max=0, maxStart=0, count19=0;
    for(let i=1;i<v;i++){
      let old=seen.get(colors[i]); if(old!==undefined) start=Math.max(start,old+1);
      seen.set(colors[i],i);let len=i-start+1;
      if(len>=19) count19++;
      if(len>max){max=len;maxStart=start;}
    }
    let lines=new Set();
    for(let i=0;i<19;i++) for(let j=0;j<i;j++) lines.add(cross(orbit[j],orbit[i]).join(','));
    return {q,v,A,B,distinctPoints:new Set(orbit.map(p=>p.join(','))).size,secants19:lines.size,count19,max,maxStart,first19Colors:colors.slice(maxStart,maxStart+19)};
  }
}


function verifyNo53() {
  const q=101,n=10303,front=new Int16Array(n),inv=Array(q).fill(0);
  for(let i=1;i<q;i++){let j=1;while(i*j%q!==1) j++; inv[i]=j;}
  let a=1,b=0,c=0;
  const points=new Set();
  for(let t=0;t<n;t++){
    let scale=inv[a||b||c];
    points.add([a*scale%q,b*scale%q,c*scale%q].join(','));
    front[t]=t===0?102:c===0?101:b*inv[c]%q;
    [a,b,c]=[4*c%q,(a+c)%q,b];
  }
  if(points.size!==n||b!==0||c!==0)throw Error('projective cycle');
  const row=new Int16Array(n+52),stamp=new Int32Array(103);
  let tested=0,hits=0;
  for(let d=1;d<=(n-1)/2;d++){
    let u=d,w=n;while(w){[u,w]=[w,u%w];}if(u!==1)continue;
    for(let j=0;j<n+52;j++)row[j]=front[j*d%n];
    for(let j=0;j<n;j++){
      ++tested;
      let k=0;
      while(k<53 && stamp[row[j+k]]!==tested){stamp[row[j+k]]=tested;k++;}
      if(k===53) hits++;
    }
  }
  const witness=Array.from({length:52},(_,i)=>front[(10032+328*i)%n]);
  return {period:points.size,tested,hits,witnessSize:new Set(witness).size,containsOrigin:witness.includes(102)};
}


function directedCounts101(){
  const v=10303,p=101,inv=new Uint8Array(p),colors=new Uint8Array(v);
  for(let i=1;i<p;i++)for(let k=1;k<p;k++)if(i*k%p===1)inv[i]=k;
  let x=1,y=0,z=0;
  for(let t=0;t<v;t++){
    colors[t]=t===0?102:y===0?101:z*inv[y]%p;
    [x,y,z]=[4*z%p,(x+z)%p,y];
  }
  const counts={};
  for(const len of [52,53]){
    let hits=0,withOrigin=0;
    for(let d=1;d<v;d++){
      let a=d,b=v;while(b){[a,b]=[b,a%b];}if(a!==1)continue;
      const freq=new Uint16Array(103);
      let collisions=0,left=0,right=0;
      for(let j=0;j<len;j++){if(freq[colors[right]]++===1)collisions++;right=(right+d)%v;}
      for(let t=0;t<v;t++){
        if(collisions===0){hits++;if(freq[102])withOrigin++;}
        if(freq[colors[left]]--===2)collisions--;
        if(freq[colors[right]]++===1)collisions++;
        left=(left+d)%v;right=(right+d)%v;
      }
    }counts[len]={hits,withOrigin};
  }return counts;
}


function verifyIntegerPartition() {
  const p=101,n=10303, inv=Array(p).fill(0);
  for(let i=1;i<p;i++)for(let j=1;j<p;j++)if(i*j%p===1)inv[i]=j;
  let colors=[],x=1,y=0,z=0;
  for(let i=0;i<n;i++){
    colors.push(i===0?0:y===0?101:z*inv[y]%p);
    [x,y,z]=[4*z%p,(x+z)%p,y];
  }
  const classes=Array.from({length:102},()=>[]);
  for(let i=0;i<n+52;i++)classes[colors[(10032+328*i)%n]].push(i+1);
  let pairs=0,sizeCounts={};
  for(const row of classes){
    sizeCounts[row.length]=(sizeCounts[row.length]||0)+1;
    let seen=new Set();
    for(let j=0;j<row.length;j++)for(let k=0;k<=j;k++){
      let sum=row[j]+row[k];if(seen.has(sum))throw Error('Sidon collision');seen.add(sum);pairs++;
    }
  }
  return {pairs,sizeCounts};
}


function verifyRuzsa([p,expected,h0,a0]){
  let best=0,witness=-1;
  for(let h=1;h<p;h++){
    let powers=[],z=1;
    do{powers.push(z);z=z*h%p;}while(z!==1);
    if(powers.length!==p-1)continue;
    for(let a=1;a<p;a++){
      let seen=new Uint8Array(p),k=0;
      for(;k<p;k++){
        const c=(k*a+p-powers[k%(p-1)])%p;
        if(seen[c])break;
        seen[c]=1;
      }
      best=Math.max(best,k);if(h===h0&&a===a0)witness=k;
    }
  }
  if(best!==expected||witness!==expected)throw Error('Ruzsa check failed: '+p);
  return best;
}


const cases=[[17,8,3,15],[19,9,2,9],[67,27,2,45],[71,32,7,27],[73,31,31,31],[79,28,39,71],[83,33,2,9],[89,33,3,66],[97,32,17,33],[101,35,40,97],[103,31,48,54],[107,36,59,99],[109,37,98,32],[113,35,54,93],[127,36,7,107],[131,38,40,113],[137,44,85,1],[139,39,111,14],[149,41,13,59],[151,39,35,85],[157,47,85,150],[163,43,19,155],[167,44,46,118],[173,45,147,59],[179,49,2,110],[181,47,58,164],[191,49,123,119],[193,56,66,109],[197,51,30,111],[199,56,153,61],[211,48,155,140],[223,55,122,122],[227,52,55,31],[229,56,96,38],[233,61,99,198],[239,58,219,145],[241,50,71,111],[251,71,54,164],[257,68,39,173]];
console.log("Singer (q,v,polynomial,maximum,step,start)",[5,7,11,13,19,53,59,61,67,71,73,79,81,83,89,97,101].map(compute));
console.log("Fixed step at 101",singer101());
console.log("No length 53 window",verifyNo53());
console.log("Directed counts",directedCounts101());
console.log("Sidon integer sums",verifyIntegerPartition());
console.log("Ruzsa cases",cases.map(row=>[...row,verifyRuzsa(row)]));

// Additional direct checks
function checkLineWitness(q,B,m,d,s){
 const v=q*q+q+1,D=[],col=new Int32Array(v).fill(-1);
 let x=1,y=0,z=0;
 for(let i=0;i<v;i++){
  if(!z)D.push(i);
  [x,y,z]=[B*z%q,(x+z)%q,y];
  if((y===0&&z===0)!==(i===v-1))throw Error('bad orbit');
 }
 for(const i of D)for(const j of D)if(i!==j){
  let r=(i-j+v)%v;
  if(col[r]!==-1)throw Error('line differences');
  col[r]=j;
 }
 let a=d,b=v;
 while(b)[a,b]=[b,a%b];
 if(a!==1||D.length!==q+1||m>q+1)throw Error('step or line');
 const seen=new Set();
 for(let i=0;i<m;i++){let j=(s+i*d)%v;if(j)seen.add(col[j]);else seen.add(-1);}
 if(seen.size!==m)throw Error('witness');
 return [q,m,d,s];
}
console.log(checkLineWitness(13,4,12,47,178),checkLineWitness(79,4,43,227,3143));
