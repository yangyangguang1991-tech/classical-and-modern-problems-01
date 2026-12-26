function checkExchange() {
  function parse(code) {
    const graph=[],stack=[];
    for(const c of code) {
      if(c===')'){stack.pop();continue}
      const v=graph.length;graph.push([]);
      if(stack.length){let p=stack.at(-1);graph[p].push(v);graph[v].push(p)}
      stack.push(v);
    }
    return graph;
  }
  function join(G,H,glue) {
    const shift=G.length-Number(glue),index=i=>glue&&i===0?0:i+shift;
    const out=Array.from({length:shift+H.length},(_,i)=>i<G.length?G[i].slice():[]);
    H.forEach((row,i)=>row.forEach(j=>out[index(i)].push(index(j))));return out;
  }
  function walks(G,start,limit) {
    let row=G.map((_,i)=>BigInt(start===null||i===start)),out=[];
    for(let k=0;k<=limit;k++){out.push([start===null?0n:row[start],row.reduce((a,b)=>a+b)].join(','));row=G.map(n=>n.reduce((s,j)=>s+row[j],0n))}
    return out;
  }
  function polynomial(G,deleted,complement) {
    const vertices=G.map((_,i)=>i).filter(i=>i!==deleted),n=vertices.length;
    const index=new Map(vertices.map((v,i)=>[v,i]));
    const adj=vertices.map(i=>G[i].filter(j=>index.has(j)).map(j=>index.get(j)));
    const traces=Array(n+1).fill(0n);
    for(let start=0;start<n;start++) {
      let row=vertices.map((_,i)=>BigInt(i===start));
      for(let k=1;k<=n;k++){
        let total=complement?row.reduce((s,a)=>s+a):0n;
        row=adj.map((nb,i)=>{let v=nb.reduce((s,j)=>s+row[j],0n);return complement?total-row[i]-v:v});
        traces[k]+=row[start];
      }
    }
    const coefficients=[1n];
    for(let k=1;k<=n;k++){
      let s=0n;for(let j=1;j<=k;j++)s+=coefficients[k-j]*traces[j];
      if(s%BigInt(k))throw Error("Newton identity");coefficients.push(-s/BigInt(k));
    }
    return coefficients.join(',');
  }
  function compare(G,H,dense) {
    const deck=T=>T.map((_,i)=>polynomial(T,i,dense)).sort(),a=deck(G),b=deck(H);
    return {whole:polynomial(G,-1,dense)===polynomial(H,-1,dense),cards:a.length,types:new Set(a).size,match:a.every((v,i)=>v===b[i])};
  }
  function automorphisms(G) {
    function rooted(i,p) {
      let children=G[i].filter(j=>j!==p).map(j=>rooted(j,i)).sort((a,b)=>a.key.localeCompare(b.key));
      let a=1,previous='',repeats=0;for(let child of children){repeats=child.key===previous?repeats+1:1;previous=child.key;a*=repeats*child.a}
      return {key:'('+children.map(c=>c.key).join('')+')',a};
    }
    let r=rooted(0,-1);return r.a*G.filter((_,i)=>rooted(i,-1).key===r.key).length;
  }
  function exchange(A,B) {let P=join(A,B,true);return [P,join(P,P,false),join(join(A,A,true),join(B,B,true),false)]}
  const A=parse('(((()()))(()((()))))'),B=parse('(((())(()))((((())))))');
  const [P,G,H]=exchange(A,B),[old,first,second]=exchange(parse('(()(()()))'),parse('(((()))((())))'));
  let w=walks(first,null,10),v=walks(second,null,10),k=w.findIndex((x,i)=>x!==v[i]);
  return {rootMatch:walks(A,0,22).join(';')===walks(B,0,22).join(';'),aut:automorphisms(P),ordinary:compare(G,H,false),dense:compare(G,H,true),oldWalk:[k,w[k],v[k]],oldDense:compare(first,second,true)};
}
console.log("exchange",checkExchange());


function certifyComplement(K,prime=33554393,energy=71) {
  for(let i=2;i*i<=prime;i++)if(prime%i===0)throw Error('modulus');
  const red=n=>(n%prime+prime)%prime;
  const inv=new Uint32Array(prime);
  inv[1]=1;
  for(let i=2;i<prime;i++) inv[i]=prime-Math.floor(prime/i)*inv[prime%i]%prime;
  const count=[0,1],begin=[0,0];
  for(let n=2;n<=K;n++){
    let total=0;
    for(let j=1;j<n;j++)for(let d=1;d<=j;d++)if(j%d===0)total+=d*count[d]*count[n-j];
    count[n]=total/(n-1);
  }
  for(let n=1;n<=K;n++)begin[n+1]=begin[n]+count[n];
  const N=begin[K+1], size=new Uint8Array(N), last=new Uint32Array(N), prefix=new Uint32Array(N);
  const u=new Uint32Array(N), h=new Uint32Array(N),offset=[];
  let cap=1;while(cap<N*1.45)cap*=2;
  const slots=new Uint32Array(cap),mask=cap-1,duplicates=new Map;
  let types=0,checks=0,skipPoles=0;
  function slot(a,b){
    let v=(Math.imul(a^(b>>>9),0x9e3779b1)^Math.imul(b^(a>>>9),0x85ebca6b))>>>0;
    let j=(v^(v>>>16))&mask;
    while(slots[j]){let i=slots[j]-1;if(u[i]===a&&h[i]===b)break;j=(j+1)&mask}
    return j;
  }
  function put(i){
    let j=slot(u[i],h[i]);
    if(!slots[j]){slots[j]=i+1;types++;return}
    let t=slots[j]-1;if(!duplicates.has(t))duplicates.set(t,[]);duplicates.get(t).push(i);
  }
  size[0]=1;u[0]=h[0]=inv[energy];put(0);
  for(let n=2;n<=K;n++){
    offset[n]=new Uint32Array(begin[n]);let i=begin[n];
    for(let b=0;b<begin[n];b++){
      let m=n-size[b];offset[n][b]=i;
      for(let p=begin[m];p<begin[m+1]&&(!p||last[p]<=b);p++){
        let den=red(inv[u[p]]-u[b]);if(!den)throw Error('singular input at order '+n);
        size[i]=n;prefix[i]=p;last[i]=b;u[i]=inv[den];
        h[i]=u[i]*red(h[p]*inv[u[p]]%prime+h[b])%prime;put(i);i++;
      }
    }
    if(i!==begin[n+1])throw Error('tree count');
  }
  const extra=[],extraIndex=new Map;
  function children(i){
    if(i>=N)return extra[i-N].children;
    let list=[];for(;i;i=prefix[i])list.push(last[i]);return list;
  }
  const U=i=>i<N?u[i]:extra[i-N].u,H=i=>i<N?h[i]:extra[i-N].h,S=i=>i<N?size[i]:extra[i-N].size;
  function shape(list,a,b,n){
    let ordered=list.slice().sort((i,j)=>i-j);
    if(n<=K){let p=0,m=1;for(let j of ordered){let old=m;m+=size[j];p=offset[m][j]+p-begin[old]}return p}
    let key=ordered.join(','),id=extraIndex.get(key);
    if(id===undefined){id=N+extra.length;extraIndex.set(key,id);extra.push({children:ordered,u:a,h:b,size:n})}
    return id;
  }
  function master(a,b){return slots[slot(a,b)]-1}
  const added=new Map,whole=new Set,queue=[],queued=new Set;
  function hasBranch(t,id){for(let r=t;r;r=prefix[r])if(last[r]===id)return true;
    let list=duplicates.get(t);if(list)for(let i of list)for(let r=i;r;r=prefix[r])if(last[r]===id)return true;
    return added.has(t)&&added.get(t).has(id);
  }
  function visit(t){
    let branches=[],degrees=[],group=[t,...(duplicates.get(t)||[])];
    for(let i of group){let list=children(i);if(!degrees.includes(list.length))degrees.push(list.length);
      for(let j of list)if(!branches.includes(j))branches.push(j)}
    if(added.has(t))for(let j of added.get(t))branches.push(j);
    let selected=[];
    function combine(start,k,su,sh,n,parent){
      if(k){
        for(let j=start;j<branches.length;j++){
          let b=branches[j];selected.push(b);combine(j,k-1,su+U(b),sh+H(b),n+S(b),parent);selected.pop()
        }
        return;
      }
      checks++;let den=red(energy-su);if(!den){skipPoles++;return}
      let a=inv[den],b=a*red(1+sh)%prime;
      if(!parent){if(a===u[t]&&b===h[t]&&n>K)whole.add(shape(selected,a,b,n));return}
      let pu=red(u[t]-a)*den%prime*den%prime,ph=red(h[t]-b)*den%prime,p=master(pu,ph);
      if(p<0)return;
      let id=shape(selected,a,b,n);
      if(hasBranch(p,id))return;
      if(!added.has(p))added.set(p,new Set);added.get(p).add(id);
      if(!queued.has(p)){queued.add(p);queue.push(p)}
    }
    for(let d of degrees){combine(0,d,0,0,1,false);if(d)combine(0,d-1,0,0,1,true)}
  }
  for(let i=0;i<N;i++)if(master(u[i],h[i])===i)visit(i);
  for(let j=0;j<queue.length;j++){
    let t=queue[j];queued.delete(t);visit(t);
    if(queue.length>200000)throw Error('fixed point pending');
  }
  function rootings(id){
    let adj=[];
    function make(i,p){let v=adj.length;adj.push([]);if(p>=0){adj[p].push(v);adj[v].push(p)}for(let j of children(i))make(j,v)}
    make(id,-1);let cache=new Map;
    function rec(v,p){
      let k=v*(adj.length+1)+p+1;
      if(cache.has(k))return cache.get(k);
      let list=[],su=0,sh=0,n=1;
      for(let a of adj[v])if(a!==p){let s=rec(a,v);list.push(s);su+=U(s);sh+=H(s);n+=S(s)}
      let den=red(energy-su);if(!den)throw Error('singular reroot');
      let a=inv[den],b=a*red(1+sh)%prime,i=shape(list,a,b,n);cache.set(k,i);return i;
    }
    return adj.map((_,v)=>rec(v,-1));
  }
  const value=i=>U(i)*prime+H(i),extraOwners=new Map,extraTrees=new Map;
  for(let id of whole){
    let roots=rootings(id),representative=Math.min(...roots);
    if(extraTrees.has(representative))continue;extraTrees.set(representative,roots);
    for(let i of roots){let k=value(i);if(!extraOwners.has(k))extraOwners.set(k,new Set);extraOwners.get(k).add(i)}
  }
  function ambiguous(i){
    let m=master(U(i),H(i)),external=extraOwners.get(value(i));
    return (m>=0?1+(duplicates.get(m)?.length||0):0)+(external?.size||0)>1;
  }
  const visited=new Set,cols=[],sizes=[],representatives=[];
  function check(id){
    if(visited.has(id))return;
    let roots=rootings(id),all=true;
    for(let r of roots){if(ambiguous(r))visited.add(r);else all=false}
    if(!all)return;
    let col=new Map;
    for(let i of roots){let k=value(i);col.set(k,1+(col.get(k)||0))}
    cols.push(col);sizes.push(roots.length);representatives.push(id);
  }
  for(let [m,list] of duplicates){check(m);for(let i of list)check(i)}
  for(let [k,list] of extraOwners){
    let a=Math.floor(k/prime),m=master(a,k-a*prime);
    if(m>=0)check(m);
    for(let i of list)check(i);
  }
  // Rows incident to a single remaining tree force its coefficient to vanish.
  let rows=new Map;
  for(let i=0;i<cols.length;i++)for(let k of cols[i].keys()){
    if(!rows.has(k))rows.set(k,new Set);rows.get(k).add(i)
  }
  let single=[...rows.values()].filter(s=>s.size===1),active=new Set(cols.keys());
  for(let j=0;j<single.length;j++){
    if(single[j].size!==1)continue;let i=single[j].values().next().value;active.delete(i);
    for(let k of cols[i].keys()){let s=rows.get(k);s.delete(i);if(s.size===1)single.push(s)}
  }
  let pivots=new Map,rank=0;
  for(let i of active){
    let v=new Map(cols[i]);
    while(v.size){let k=Math.min(...v.keys()),f=v.get(k);
      if(!pivots.has(k)){for(let [j,b] of v)v.set(j,b*inv[f]%prime);pivots.set(k,v);rank++;break}
      for(let [j,b] of pivots.get(k)){let a=red((v.get(j)||0)-f*b);if(a)v.set(j,a);else v.delete(j)}
    }
  }
  return {K,N,types,checks,skipPoles,extraStates:queue.length,
    extraOrders:[...extraTrees.values()].map(a=>a.length).sort((a,b)=>a-b),
    remainingOrders:[...active].map(i=>sizes[i]).sort((a,b)=>a-b),nullity:active.size-rank};
}

console.log('closure19',certifyComplement(19,16777213,53));
if(process.argv.includes('--alternate'))console.log('alternate19',certifyComplement(19,33554393,71));
console.log('closure20',certifyComplement(20,33554393,71));
