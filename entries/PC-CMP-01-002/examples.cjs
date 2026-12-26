function windowChecks(){
  function savings(m,p){
    let loss=0;for(let k=1;k<=m;k++){let n=0;for(let s=1;s<=k;s*=p)n++;loss+=Math.max(0,n*(n-1)/2-1);}
    return loss;
  }
  const singer=[64,4096,65536].map(q=>{
    let m=2;while((m+1)*m/2-savings(m+1,2)<q+Math.sqrt(q)+1)m++;
    return [q,m,savings(m,2),m*(m-1)/2-savings(m,2)];
  });
  const ruzsa=[[67,20,2,13,2],[101,99,1,16,1]].map(([p,h,d,m,a])=>{
    let z=1;for(let j=0;j<d;j++)z=z*h%p;if(z!==p-2)throw Error("step");
    let powers=[],v=1;do{powers.push(v);v=v*h%p;}while(v!==1);
    if(powers.length!==p-1)throw Error("not a generator");
    const distinct=new Set(powers.slice(0,m).map((v,i)=>(p+a*i-v)%p)).size;
    if(distinct!==m)throw Error("repeated color");return [p,m,distinct];
  });return {singer,ruzsa};
}


console.log('Rainbow windows',windowChecks());
