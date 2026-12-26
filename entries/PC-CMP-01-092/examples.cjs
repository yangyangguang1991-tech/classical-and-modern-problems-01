function testChain(){
  function nonreal(f){
    function norm(p){while(p.length&&!p.at(-1))p.pop();if(!p.length)return p;
      const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
      const d=p.reduce(gcd,0n);return p.map(z=>z/d);}
    const n=f.length-1;let g=norm(f.slice(1).map((x,i)=>x*BigInt(i+1))),s=[];
    const add=p=>{const l=p.at(-1)>0n?1:-1;s.push([(p.length%2?1:-1)*l,l]);};
    add(f);add(g);while(g.length>1){const t=g.at(-1),sign=t<0n?-1n:1n;let r=f.slice();
      while(r.length>=g.length){const k=r.length-g.length,h=r.at(-1)*sign;
        r=r.map(z=>z*t*sign);for(let j=0;j<g.length;j++)r[k+j]-=h*g[j];r=norm(r);}
      if(!r.length)throw Error('Sturm input has repeated roots');
      f=g;g=r.map(z=>-z);add(g);}
    const V=j=>s.slice(1).reduce((a,p,i)=>a+(p[j]!==s[i][j]),0);
    return n-V(0)+V(1);
  }

  const U=s=>[0,0,0,s],L=s=>[0,0,-s,0];
  const word=[...L(-.5),...U(.5),...U(.5),...L(.5),...L(.5),...U(-.5)];
  let M=[1,0,0,1];for(const y of word){const [a,b,c,d]=M;M=[y*a-c,y*b-d,a,b];}
  if(JSON.stringify(M)!=='[0.5,0,0,2]')throw Error('control');
  function path(v){let a=[],b=[1n];for(const h of v){const c=[0n,...b];
    for(let i=0;i<b.length;i++)c[i]-=BigInt(h)*b[i]+16n*(a[i]||0n);a=b;b=c;}return b;}
  const out=[];for(const n of [30,31,32,33,40,41]){
    const v=[...word,...Array(n-word.length).fill(0)].map(y=>4*(.5-y)),f=path(v),g=path(v.slice(1,-1));
    for(let j=0;j<g.length;j++)f[j]-=4n*g[j];f[0]-=5n*4n**BigInt(n-1);
    out.push([n,nonreal(f)]);}return {M,out};
}


console.log('chain',testChain());
