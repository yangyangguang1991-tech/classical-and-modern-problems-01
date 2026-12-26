function sturmCounts() {
  const trim=p=>{while(p.length&&p[p.length-1]===0n)p.pop();return p;};
  const abs=x=>x<0n?-x:x;
  function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b];}return a;}
  function primitive(p){trim(p);if(!p.length)return p;let d=0n;for(const x of p)d=gcd(d,x);return p.map(x=>x/d);}
  function negativeRemainder(a,b){
    let r=a.slice();const lead=b[b.length-1],scale=abs(lead),sign=lead>0n?1n:-1n;
    while(r.length>=b.length){
      const n=r.length-b.length,k=r[r.length-1]*sign;
      r=r.map(x=>x*scale);
      for(let i=0;i<b.length;i++)r[n+i]-=k*b[i];
      r=primitive(r);
    }return r.map(x=>-x);
  }
  function variations(signs){return signs.slice(1).reduce((v,s,i)=>v+Number(s!==signs[i]),0);}
  let rows=[];
  for(const N of [20,21,22,23,40,41,42,43,80,81,82,83]){
    let prior=[1n],poly=[0n,1n];
    for(let j=2;j<=N;j++){
      let f=[0n,...poly];for(let k=0;k<prior.length;k++)f[k]-=prior[k];prior=poly;poly=f;
    }
    let nonreal=[];
    for(const A of [1,2,5,12,20]){
      const m=BigInt(N+1);let f=poly.map(x=>x*m*m);f[0]-=m*m+BigInt(A);
      let seq=[f,primitive(f.slice(1).map((x,i)=>x*BigInt(i+1)))];
      while(seq[seq.length-1].length>1){
        let r=negativeRemainder(seq[seq.length-2],seq[seq.length-1]);
        if(!r.length)throw Error('unexpected repeated root');seq.push(r);
      }
      let pos=seq.map(r=>r[r.length-1]>0n?1:-1),neg=pos.map((x,i)=>seq[i].length%2?x:-x);
      nonreal.push(N-variations(neg)+variations(pos));
    }rows.push({N,nonreal});
  }return rows;
}


console.log("Sturm tests",sturmCounts());

function nextOrder() {
  const rows=[]
  for (const N of [20,21,22,23,40,41,42,43,80,81,82,83]) {
    const m=N+1, delta=[0,-0.5,1,0.5][N%4]*Math.PI
    let lo=-1.0,hi=1.0
    for(let h=0;h<60;h++) {
      const v=(lo+hi)/2
      if(Math.tan(v)<Math.tan((delta+v)/m)/m)lo=v;else hi=v
    }
    const v=(lo+hi)/2,x=delta**2
    const peak=Math.cos(v)/Math.cos((delta+v)/m)
    const quartic=x/2+5*x*x/24
    const sixth=x/2+7*x*x/12+61*x*x*x/720
    rows.push([N,(peak-1-x/(2*m*m))*m**4,quartic,sixth])
  }
  return rows
}
console.log('Floating-point peak estimates',nextOrder())
