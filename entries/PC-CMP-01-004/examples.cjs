function cubicTest(){
 const p=5,q=125,mod=x=>(x%p+p)%p,dig=x=>[x%p,Math.floor(x/p)%p,Math.floor(x/25)],enc=(a,b,c)=>mod(a)+5*mod(b)+25*mod(c);
 function add(x,y){let a=dig(x),b=dig(y);return enc(a[0]+b[0],a[1]+b[1],a[2]+b[2]);}
 function mul(x,y){let a=dig(x),b=dig(y),c=Array(5).fill(0);for(let i=0;i<3;i++)for(let j=0;j<3;j++)c[i+j]+=a[i]*b[j];for(let i=4;i>=3;i--){c[i-3]-=c[i];c[i-2]-=c[i];}return enc(...c);}
 function pow(x,k){let r=1;for(;k;k>>=1,x=mul(x,x))if(k&1)r=mul(r,x);return r;}
 let tr=Array.from({length:q},(_,x)=>add(add(x,pow(x,5)),pow(x,25))),I=new Map();for(let x=1;x<q;x++){let h=mul(tr[x],pow(x,q-2));I.set(h,(I.get(h)||0)+1);}
 let Oinf=[...I.values()].filter(v=>v===4).length,dist={},maxOrd=0;function note(size,ord){dist[size]=(dist[size]||0)+1;if(size<=19)maxOrd=Math.max(maxOrd,ord);}
 note(I.size,Oinf);for(let x=0;x<q;x++)note(1,1);
 for(let h=0;h<q;h++)for(let b=0;b<q;b++){let n=0;for(let x=0;x<q;x++)if(add(mul(h,x),b)===tr[x])n++;note(n+Number(I.has(h)),n+Number(I.get(h)===4));}
 return {B:q+I.size,O:q+Oinf,dist,maxOrd};
} console.log('cubic',cubicTest());


function cubicDirect(){
 const q=125,mod=x=>(x%5+5)%5,dig=x=>[x%5,Math.floor(x/5)%5,Math.floor(x/25)],enc=(a,b,c)=>mod(a)+5*mod(b)+25*mod(c);
 const M=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>{let [a,b,c]=dig(i),[d,e,f]=dig(j);return enc(a*d-b*f-c*e,a*e+b*d-b*f-c*e-c*f,a*f+b*e+c*d-c*f)}));
 const A=Array.from({length:q},(_,i)=>Array.from({length:q},(_,j)=>{let [a,b,c]=dig(i),[d,e,f]=dig(j);return enc(a+d,b+e,c+f)}));
 let P=new Map;for(let x=0;x<q;x++)for(let t=0;t<5;t++){if(!x&&!t)continue;let [a,b,c]=dig(x),v=[x,mod(3*a+3*c),t],i=M[v.find(x=>x)].indexOf(1),y=v.map(x=>M[x][i]),k=y.join(',');if(!P.has(k))P.set(k,{y,n:0});P.get(k).n++;}
 const pts=[...P.values()],fib={},dist={};let maxOrd=0;pts.forEach(p=>fib[p.n]=(fib[p.n]||0)+1);
 function line(a,b,c){let sz=0,ord=0;for(let {y:[x,v,t],n} of pts)if(!A[A[M[a][x]][M[b][v]]][M[c][t]]){sz++;ord+=n===4;}dist[sz]=(dist[sz]||0)+1;if(sz<=19)maxOrd=Math.max(maxOrd,ord)}
 for(let x=0;x<q;x++){for(let y=0;y<q;y++)line(1,x,y);line(0,1,x)}line(0,0,1);return {points:pts.length,fib,dist,maxOrd};}
console.log('direct',cubicDirect());
