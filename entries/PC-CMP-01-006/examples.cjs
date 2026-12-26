function triangleChecks(){
  const p=101,n=100,h=2,K=3,L=8,H=12;
  const pow=[],log=Array(p).fill(-1),inv=Array(p).fill(0);
  let x=1;for(let t=0;t<n;t++){if(log[x]!==-1)throw Error("period");log[x]=t;pow[t]=x;x=h*x%p;}
  for(let i=1;i<p;i++)for(let j=1;j<p;j++)if(i*j%p===1)inv[i]=j;
  const mod=(a,b)=>(a%b+b)%b;let min=Infinity,max=0,checks=0;
  for(let a=1;a<p;a++){
    let weights=0,collisions=0;
    for(let k=K+1;k<=2*K;k++)for(let l=1;l<=L;l++){
      const d=k*l,s=log[a*d*inv[mod(pow[d]-1,p)]%p];
      weights+=Math.max(0,H-Math.abs(s-(H-1)));
      for(let i=0;i<=2*H-2;i++){
        if(mod(a*i-pow[i],p)===mod(a*(i+d)-pow[i+d],p))collisions+=H-Math.abs(i-(H-1));
      }
    }
    if(collisions!==weights)throw Error("discrete log or triangular weight");
    min=Math.min(min,weights);max=Math.max(max,weights);checks++;
  }
  return {p,h,K,L,H,checks,minScaledWeight:min,maxScaledWeight:max};
}


console.log('Collision weights',triangleChecks());
