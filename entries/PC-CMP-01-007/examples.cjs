function testRuzsa(){
  const p=101,n=p-1,h=2,K=3,L=8,H=12,logs=Array(p).fill(-1),pow=[];
  let z=1;for(let i=0;i<n;i++){pow.push(z);logs[z]=i;z=z*h%p;}
  const hist=Array(n).fill(0),weight=Array.from({length:n},(_,i)=>Math.max(0,H-Math.abs(i-(H-1))));
  for(let k=K+1;k<=2*K;k++)for(let l=1;l<=L;l++){
    const d=k*l;hist[(logs[d]-logs[(pow[d]-1+p)%p]+n)%n]++;
  }
  const scores=Array.from({length:n},(_,a)=>hist.reduce((s,x,i)=>s+x*weight[(i+a)%n],0));
  const S=scores.reduce((x,y)=>x+y,0);
  const varianceNumerator=scores.reduce((s,x)=>s+(n*x-S)**2,0);
  let lhs=0; // Fourier identity for unnormalized integer scores.
  function amp(v,r){let re=0,im=0;for(let i=0;i<n;i++){const u=2*Math.PI*i*r/n;
    re+=v[i]*Math.cos(u);im+=v[i]*Math.sin(u);}return re*re+im*im;}
  for(let r=1;r<n;r++)lhs+=n*amp(hist,r)*amp(weight,r);
  if(Math.abs(lhs-varianceNumerator)>0.01)throw Error('Parseval');
  return {S,varianceNumerator,scoreRange:[Math.min(...scores),Math.max(...scores)]};
}


console.log('Slope variance',testRuzsa());
