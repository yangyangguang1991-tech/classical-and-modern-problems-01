function graphChecks() {
  function det(a){
    const n=a.length,m=a.map(r=>r.map(BigInt));
    let prev=1n, sign=1n;
    for(let k=0;k<n-1;k++){
      if(m[k][k]===0n){
        let j=k+1;while(j<n&&m[j][k]===0n)j++;
        if(j===n)return 0n;[m[k],m[j]]=[m[j],m[k]];sign=-sign;
      }
      const pivot=m[k][k];
      for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++)m[i][j]=(pivot*m[i][j]-m[i][k]*m[k][j])/prev;
      prev=pivot;
    }
    return sign*m[n-1][n-1];
  }
  let seed=927394842, out=[];
  for(const n of [5,7,9,11]){
    let two=0,small=0,j0=0,j2=0,both=0;
    const samples=n===5?1024:500;
    for(let mask=0;mask<samples;mask++){
      let a=Array.from({length:n},()=>Array(n).fill(0)),k=0;
      for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
        let edge;if(n===5)edge=(mask>>k++)&1;else{seed=(Math.imul(1664525,seed)+1013904223)>>>0;edge=+(seed<2147483648);}
        a[i][j]=a[j][i]=edge;
      }
      const minors=b=>b.map((_,i)=>det(b.filter((_,j)=>j!==i).map(row=>row.filter((_,j)=>j!==i))));
      const b=minors(a),s=b.map(t=>Number(t&1n));
      let e=0;for(let i=0;i<n;i++)for(let j=0;j<i;j++)e+=a[i][j]*s[i]*s[j];
      const residue=Number(det(a)&3n);if(residue!==(2*e)%4)throw Error('determinant');
      if(residue===2)two++;if(n-s.reduce((x,y)=>x+y,0)<=2)small++;
      const mixed=cs=>new Set(cs.filter(t=>(t&1n)===1n).map(t=>Number(t&7n))).size>1;
      if(n===5){const j=mixed(b),M=a.map((r,i)=>r.map((v,k)=>k===i?2:-v)),h=mixed(minors(M));
        if(j&&residue!==2||h&&(det(M)&3n)!==2n)throw Error('Jacobi');
        j0+=j;j2+=h;both+=j&&h?1:0;}
    }out.push({n,samples,two,small,j0,j2,both});
  }
  return out;
}


console.log("Graph tests",graphChecks());
