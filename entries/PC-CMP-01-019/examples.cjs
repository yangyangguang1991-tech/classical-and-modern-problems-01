function forestWitness(){
 function tree(a,b){const A=[[]];function edge(i){let k=A.length;A.push([i]);A[i].push(k);return k}
  for(const t of [a,b]){if(t==='U'){edge(0);let v=edge(0);edge(v);edge(v)}else{for(let j=0;j<2;j++)edge(edge(edge(0)))}}return A;}
 function join(A,B){return A.concat(B.map(row=>row.map(x=>x+A.length)))}
 // Enumerate matchings by whether an active vertex is unmatched or paired.
 function poly(G,del=-1){const n=G.length,mask=((1<<n)-1)^(del<0?0:1<<del),memo=new Map([[0,[1n]]]);
  function rec(m){if(memo.has(m))return memo.get(m);let b=m&-m,i=31-Math.clz32(b),t=m^b,f=rec(t).slice();
   for(let j of G[i])if(t&(1<<j)){let h=rec(t^(1<<j));for(let k=0;k<h.length;k++)f[k+1]=(f[k+1]||0n)-h[k]}memo.set(m,f);return f}
  return rec(mask).join(',');}
 const P=tree('U','V'),A=join(P,P),B=join(tree('U','U'),tree('V','V')),deck=G=>G.map((_,i)=>poly(G,i)).sort();let a=deck(A),b=deck(B);
 if(poly(A)!==poly(B)||a.some((v,i)=>v!==b[i]))throw Error('witness');
 return {orders:[P.length,tree('U','U').length,tree('V','V').length],cards:a.length,types:new Set(a).size,evenCoefficients:poly(A)};}
console.log('witness',forestWitness());


function testForest(K){
 const roots=[[],['()']];for(let n=2;n<=K;n++){const pool=roots.flat().sort(),out=[];
  function gen(i,m,a){if(!m){out.push('('+a.join('')+')');return;}
   for(let j=i;j<pool.length;j++){let z=pool[j].length/2;if(z<=m)gen(j,m-z,[...a,pool[j]]);}}
  gen(0,n-1,[]);roots[n]=out;}
 const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a,R=(a,b=1n)=>{if(!b)throw Error('pole');let g=gcd(a,b)*(b<0n?-1n:1n);return[a/g,b/g];};
 const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]),div=(a,b)=>R(a[0]*b[1],a[1]*b[0]),add=(a,b)=>R(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),sub=(a,b)=>R(a[0]*b[1]-a[1]*b[0],a[1]*b[1]);
 const Z=R(0n),I=R(1n),x=R(17n),key=a=>a.join('/');
 function adj(s){let A=[],st=[];for(let c of s){if(c==='('){let i=A.length;A.push([]);if(st.length){let p=st.at(-1);A[p].push(i);A[i].push(p);}st.push(i);}else st.pop();}return A;}
 function form(A,i,p){return '('+A[i].filter(j=>j!==p).map(j=>form(A,j,i)).sort().join('')+')';}
 function canon(A){return A.map((_,i)=>form(A,i,-1)).sort()[0];}
 function rc(A,i,p){let s=Z;for(let j of A[i])if(j!==p)s=add(s,rc(A,j,i));return div(I,sub(x,s));}
 const G=new Map,T=new Map;for(const f of roots.flat()){const A=adj(f),s=canon(A);if(G.has(s))continue;G.set(s,A);
  for(let i=0;i<A.length;i++){const r=rc(A,i,-1),t=key(r),d=A[i].length;if(!T.has(t))T.set(t,{r,ds:new Set});T.get(t).ds.add(d);}}
 let L=new Map([...T.keys()].map(t=>[t,new Map])),F=new Map,stats=[];const count=m=>[...m.values()].reduce((s,v)=>s+v.size,0);let stable=false;
 for(let h=0;h<K;h++){let N=new Map([...L].map(([t,m])=>[t,new Map(m)]));
  for(const [t,{r,ds}] of T){let ch=[...L.get(t).values()];for(let d of ds)for(let e of [0,1]){if(d<e)continue;
   function walk(lo,k,sum,fs){if(k){for(let j=lo;j<ch.length;j++)walk(j,k-1,add(sum,ch[j].u),[...fs,ch[j].f]);return;}
    let u=div(I,sub(x,sum)),f='('+fs.slice().sort().join('')+')';
    if(!e){if(key(u)===t){let A=adj(f);F.set(canon(A),A);}return;}
    let dest=key(div(sub(r,u),mul(u,u)));if(T.has(dest))N.get(dest).set(f,{u,f});}
   walk(0,d-e,Z,[]);}}
  stats.push([h,count(N),F.size]);if(count(N)===count(L)){stable=true;break;}L=N;
 }if(!stable)throw Error('closure');
 const p=1009,ix=new Map;const cols=[...F.values()].map(A=>A.map((_,i)=>{const k=key(rc(A,i,-1));if(!ix.has(k))ix.set(k,ix.size);return ix.get(k);}));
 const mat=cols.map(a=>{let v=new Uint16Array(ix.size);a.forEach(k=>v[k]++);return v;});let r=0;
 for(let j=0;j<ix.size;j++){let t=r;while(t<mat.length&&!mat[t][j])t++;if(t===mat.length)continue;
  [mat[r],mat[t]]=[mat[t],mat[r]];let v=mat[r][j],s=1;while(s*v%p!==1)s++;
  for(let i=r+1;i<mat.length;i++)if(mat[i][j]){let z=mat[i][j]*s%p;for(let k=j;k<ix.size;k++)mat[i][k]=(mat[i][k]+p*p-z*mat[r][k])%p;}r++;}
 return {K,input:G.size,types:T.size,end:stats.at(-1),rank:r,extra:[...F.keys()].filter(s=>!G.has(s)).map(s=>s.length/2).sort((x,y)=>x-y)};
}
console.log('forest',[10,11].map(testForest));
