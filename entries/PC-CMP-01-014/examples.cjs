const exampleCards=[[-1,-6,21,8,-46,-2,34,0,-10,0,1],[-1,-4,18,6,-42,-2,33,0,-10,0,1],[-5,6,28,-18,-55,12,40,-2,-11,0,1],[-1,0,20,-8,-49,10,39,-2,-11,0,1],[-5,2,30,-10,-56,10,40,-2,-11,0,1],[-1,4,14,-14,-38,10,32,-2,-10,0,1],[-1,6,21,-20,-55,12,40,-2,-11,0,1],[-1,4,20,-18,-54,12,40,-2,-11,0,1],[-1,6,15,-18,-40,12,33,-2,-10,0,1],[0,-8,27,8,-60,-2,41,0,-11,0,1],[-4,6,29,-20,-60,12,41,-2,-11,0,1]];
function integerSieve(cards) {
  const n=cards.length,F0=[0];
  for(let j=1;j<=n;j++)F0.push(cards.reduce((s,row)=>s+row[j-1],0)/j);
  const degrees=cards.map(row=>-F0[n-2]+row[n-3]);
  const bound=Math.floor(Math.sqrt(degrees.reduce((a,b)=>a*b,1)));
  const mod=(a,p)=>(a%p+p)%p;
  const at=(f,t,p)=>f.reduceRight((v,c)=>mod(v*t+c,p),0);
  const odd=cards.map(g=>Math.abs(g[0])%2),outside=odd.map((b,i)=>b?-1:i).filter(i=>i>=0);
  if(outside.length!==2)throw Error("this certificate assumes two outside vertices");
  const [u,v]=outside,insideEdges=-F0[n-2]-degrees[u]-degrees[v]+(degrees[u]%2);
  const mod4=mod(-2*insideEdges,4);
  let candidates=Array.from({length:2*bound+1},(_,i)=>i-bound).filter(c=>mod(c,4)===mod4);
  const history=[candidates.length], forbidden=[];
  for(const p of [3,5,7,11,13,23]){
    const squares=new Set(Array.from({length:p-1},(_,i)=>(i+1)**2%p)), bad=new Set();
    for(let t=0;t<p;t++){
      const vals=cards.map(g=>at(g,t,p)).filter(x=>x!==0);
      if(vals.some(x=>squares.has(x))&&vals.some(x=>!squares.has(x)))bad.add(mod(-at(F0,t,p),p));
    }forbidden.push([...bad].sort((a,b)=>a-b));
    candidates=candidates.filter(c=>!bad.has(mod(c,p)));history.push(candidates.length);
  }
  return {bound,degrees,mod4,history,forbidden,candidates,F0};
}


console.log('Integer deck certificate',integerSieve(exampleCards));
