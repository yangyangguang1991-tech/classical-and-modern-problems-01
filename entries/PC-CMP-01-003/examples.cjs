function singerCount(m,p){
 const f=r=>Math.max(0,r*(r-1)/2-1);let old=0,total=0,extra=0;
 const powers=[];for(let d=1;d<=2*m;d*=p)powers.push(d);
 for(let t=-m;t<m;t++){let r=0;for(const d of powers)if(t+d>=0&&t+d<m)r++;
  if(t>=-1&&t<=m-2)old+=f(r);
  if(p===3&&t>=0)r++;total+=f(r)}
 if(p>=5)for(let d=1;3*d<m;d*=p)extra+=2*(m-3*d);
 return {old,total,extra,upper:m*(m-1)/2-total-extra}
}
function singerBound(p,h){let q=p**h,B=(h===1&&p%2)?3*(q+1)/2:q+Math.sqrt(q)+1;
 function search(f){let lo=1,hi=Math.min(q+1,Math.ceil(2*Math.sqrt(B)+8*Math.log(B)**2+20));while(lo<hi){let m=Math.ceil((lo+hi)/2);if(f(m)<B)lo=m;else hi=m-1}return lo}
 const old=search(m=>m*(m-1)/2-singerCount(m,p).old),joint=search(m=>singerCount(m,p).upper);
 return {p,h,q,B,oldLength:old,joint,...singerCount(joint,p)}
}
function directPlane(p){const v=p*p+p+1;
 for(let b=1;b<p;b++)for(let c=1;c<p;c++){
  if(Array.from({length:p},(_,x)=>(x*x*x+b*x+c)%p).some(x=>x===0))continue;
  let x=1,y=0,z=0,D=[],period=v;
  for(let i=0;i<v;i++){if((3*x-2*b*z)%p===0)D.push(i);
   [x,y,z]=[(p*p-c*z)%p,(x+p*p-b*z)%p,y];if(!y&&!z&&i+1<v){period=i+1;break}}
  if(period!==v||D.length!==p+1)continue;
  let tests=0,worst=Infinity;
  for(let m=2;m<=p+1;m++){let n=0;for(let t=0;t<v;t++){let r=0;for(const d of D)if((t+d)%v<m)r++;if(r>=2)n++}
   const diff=singerCount(m,p).upper-n;worst=Math.min(worst,diff);if(diff<0)throw Error('secant bound');tests++}
  return {p,b,c,tests,worst}
 }throw Error('no generator')
}


function strongerSinger(p,h){
  const q=p**h;
  if(h<4||q<=64||(p<7&&h%3===0))throw Error('blocking set hypotheses');
  let r=4;while(h%r!==0)r++;
  const published=q+1+q/(q**(1/r)+2);
  const classified=q*(p===3?4/3:p===2&&h%2===0?5/4:3/2);
  function lengths(threshold,cap){
    return [false,true].map(joint=>{
      let best=0;
      for(let m=2;m<=Math.floor(cap);m++){
        const s=singerCount(m,p);
        const lines=joint?s.upper:m*(m-1)/2-s.old;
        if(lines<threshold)best=m;
      }
      return best;
    });
  }
  return [lengths(published,2*Math.sqrt(q)),lengths(classified,1.9039*Math.sqrt(q))];
}


for(const [p,h] of [[2,12],[2,16],[3,6],[3,10],[3,12],[5,6],[5,8],[7,6]])console.log(p,h,singerBound(p,h),p>=7||h%3!==0?strongerSinger(p,h):null);

// Additional direct checks
const planes=[2,3,5,7,11,13,17,19,23,29,31].map(directPlane);
console.log(planes,planes.reduce((n,row)=>n+row.tests,0));
