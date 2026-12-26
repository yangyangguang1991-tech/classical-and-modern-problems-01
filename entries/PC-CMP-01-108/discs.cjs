'use strict';
// Certify a second distant improvement with scaled integer arithmetic.
const unit=10n**190n, denominator=43n, wall=99, flip=202, depth=750;
if(25n**BigInt(depth)*unit >= 49n**BigInt(depth))throw Error('Tail too short');
function enclose(defect){
  let x=unit/denominator,y=3n*unit/2n;
  for(let iteration=0;iteration<800;iteration++){
    let re=0n,im=0n;
    for(let n=depth;n>=1;n--){
      let sign=n%2===0?1n:-1n;
      if(n>wall)sign=-sign;
      if(n===defect)sign=-sign;
      const a=(x-re)*denominator-sign*unit;
      const b=(y-im)*denominator;
      const norm=a*a+b*b,scale=unit*unit*denominator;
      re=scale*a/norm;im=-scale*b/norm;
    }
    const nextX=unit/denominator+re,nextY=2n*unit+im;
    const error=(x>nextX?x-nextX:nextX-x)+(y>nextY?y-nextY:nextY-y);
    if(error<=50n){
      if(5n*(y-200n)<=7n*unit)throw Error('Failed high-strip check');
      return {x,y,radius:200n,error,iterations:iteration+1};
    }
    x=nextX;y=nextY;
  }
  throw Error('No converged centre');
}
const base=enclose(-1),altered=enclose(flip),gain=altered.y-base.y;
const lower=gain-base.radius-altered.radius,upper=gain+base.radius+altered.radius;
if(lower<=0n)throw Error('Positive gain not certified');
console.log(JSON.stringify({gamma:2,width:'1/43',wall,flip,depth,unit,base,altered,lower,upper},
  (_,v)=>typeof v==='bigint'?v.toString():v));
