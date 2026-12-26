function testSpectral() {
  // Integer characteristic polynomials, coefficients in ascending order.
  function path(v){let a=[],b=[1n];for(const h of v){const c=[0n,...b];
    for(let i=0;i<b.length;i++)c[i]-=BigInt(h)*b[i]+(a[i]||0n);
    a=b;b=c;}return b;}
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
  function count(k,m,w,a,b,den){const v=[...Array(k).fill(0),...Array(m).fill(w),...Array(k).fill(0)];
    const f=path(v).map(z=>z*BigInt(den)**2n),h=path(v.slice(1,-1));
    for(let j=0;j<h.length;j++)f[j]-=BigInt(a*b)*h[j];f[0]-=BigInt((a+b)*den);
    return nonreal(f);}
  const samples=[];
  for(const [w,ms] of [[6,[2,3,4,5]],[1,[4,5]]])for(const m of ms)samples.push([w,40+m,count(20,m,w,1,-1,1)]);
  const negSmall=[];for(const m of [5,6])for(const [a,b,d] of [[1,-1,10],[2,-1,10],[2,-1,1]])
    negSmall.push([m+8,a,b,d,count(4,m,2,a,b,d)]);
  // At E=1 all y and derivatives below are dyadic; numbers here are exact.
  const initial=[0,0,1,0,0,0,1,0,0,0,0,-.5,0,0,-1,0,0,0,0,1];
  function jets(y){let A=[0,0,0],B=[1,0,0];for(const x of y){
    const C=[x*B[0]-A[0],B[0]+x*B[1]-A[1],2*B[1]+x*B[2]-A[2]];
    A=B;B=C;}return B;}
  const layers=[1,0].map(c=>{const y=[...initial,...Array(6).fill(c)];
    let f=jets(y),h=jets(y.slice(1,-1));return f.map((v,i)=>v-4*h[i]);});
  if(JSON.stringify(layers)!=='[[4,0,-1160],[-4,0,1192]]')throw Error('closed gaps');
  return {samples,negSmall,layers};
}


function testMirrorIdentity(){
  // Real integer checks, including energies in and out of the free band.
  function detPath(v,E){let a=0n,b=1n;for(const x of v)[a,b]=[b,(E-BigInt(x))*b-a];return b;}
  function trans(v,E){let a=1n,b=0n,c=0n,d=1n;
    for(const x of v){let h=E-BigInt(x);[a,b,c,d]=[h*a-c,h*b-d,a,b];}return [a,b,c,d];}
  let count=0;
  for(const half of [[0,2],[2,1,0],[1,3,0,2]])for(const center of [[],[1]]){
    const mirror=[...half,...center,...half.slice().reverse()];
    for(let k=2;k<9;k++)for(let e=-3;e<=3;e++)for(let gamma2 of [1n,2n,5n]){
      const E=BigInt(e),zeros=Array(k).fill(0),v=[...zeros,...mirror,...zeros];
      const lhs=detPath(v,E)+gamma2*detPath(v.slice(1,-1),E);
      const [a,b,c,d]=trans(mirror,E);if(b!==-c||a*d-b*c!==1n)throw Error("mirror symmetry");
      const y=detPath(zeros,E),z=detPath(zeros.slice(1),E),s=detPath(zeros.slice(2),E);
      if(y*s-z*z!==-1n)throw Error('free Wronskian');
      const quad=(u,w)=>a*u*u+2n*b*u*w-d*w*w;
      if(quad(y,z)+gamma2*quad(z,s)!==lhs)throw Error('trace formula');count++;}}
  return count;
}


console.log('Bidirectional chains',testSpectral());
console.log('Mirror identities',testMirrorIdentity());
