function numericalRadius(v) {
  let prev=[],p=[1];
  for(const a of v){const q=[0,...p];for(let i=0;i<p.length;i++)q[i]-=a*p[i]+(prev[i]||0);prev=p;p=q;}
  const at=(f,x)=>f.reduceRight((s,a)=>s*x+a,0),der=f=>f.slice(1).map((a,i)=>a*(i+1));
  const lo=Math.min(...v)-3,hi=Math.max(...v)+3;
  function roots(f){
    if(f.length===2)return [-f[0]/f[1]];
    const cuts=[lo,...roots(der(f)),hi];let ans=[];
    for(let j=0;j+1<cuts.length;j++){
      let a=cuts[j],b=cuts[j+1],sign=at(f,a);
      for(let it=0;it<48;it++){const m=(a+b)/2;if(at(f,m)*sign>0)a=m;else b=m;}
      ans.push((a+b)/2);
    }return ans;
  }
  return Math.min(...roots(der(p)).map(t=>Math.abs(at(p,t))));
}
function alternatingChecks(){
  const rows=[];
  for(const n of [3,5,7,9,11]){
    const values=[];
    for(let mask=0;mask<2**n;mask++){
      const v=Array.from({length:n},(_,i)=>((mask>>i)&1)*0.05);
      values.push(numericalRadius(v));
    }
    const best=Math.min(...values),args=values.flatMap((v,i)=>Math.abs(v-best)<1e-9?[i]:[]);
    let alt=0;for(let i=0;i<n;i+=2)alt|=1<<i;
    if(args.length!==2||!args.includes(alt)||!args.includes((2**n-1)^alt))throw Error("wrong minimizers");
    rows.push([n,best,args]);
  }
  const errors=[0,.05,1,3,5,20].map(w=>{
    const b=2/(w+Math.sqrt(w*w+6));return Math.abs(numericalRadius([0,w,0])-b-b**3/2);});
  return {rows,maxThreeSiteError:Math.max(...errors)};
}


console.log('Finite chains',alternatingChecks());
