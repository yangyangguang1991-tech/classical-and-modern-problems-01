function ruzsaSample(limit){
 const sp=new Int32Array(limit+1);
 for(let i=2;i<=limit;i++)if(!sp[i])for(let j=i;j<=limit;j+=i)if(!sp[j])sp[j]=i;
 function power(a,n,p){let z=1;while(n){if(n%2)z=z*a%p;a=a*a%p;n=Math.floor(n/2)}return z}
 const counts=[0,0,0];let last=null;
 for(let p=5;p<=limit;p++)if(sp[p]===p){
  let n=p-1,f=n,ord=n;while(f>1){let s=sp[f];while(f%s===0)f/=s;while(ord%s===0&&power(p-2,ord/s,p)===1)ord/=s}
  let d=n/ord,b=Math.floor((1+Math.sqrt(1+8*n))/2);while(b*(b-1)/2>=n)b--;let m=b;
  while((m+1)*m/2-2*Math.max(0,m+1-3*d)<n)m++;
  if(m-b<0||m-b>2)throw Error('rounding');counts[m-b]++;last={p,d,b,m}
 }return {limit,counts,last}
}


console.log(ruzsaSample(1000000))
