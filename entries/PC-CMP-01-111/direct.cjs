'use strict';
// Direct fixed-point arithmetic for complex numbers, rounded toward zero at each operation.
// This numerical check has independent code, without mpmath, and no transfer matrices.
function solve(m) {
    const digits=Math.ceil(m*1.21)+70,S=10n**BigInt(digits),one=[S,0n],zero=[0n,0n];
    const add=([x,y],[r,i])=>[x+r,y+i], sub=([x,y],[r,i])=>[x-r,y-i];
    const mul=([x,y],[r,i])=>[(x*r-y*i)/S,(x*i+y*r)/S];
    const div=([x,y],[r,i])=>{let d=r*r+i*i;return [(x*r+y*i)*S/d,(y*r-x*i)*S/d]};
    const twice=([x,y])=>[2n*x,2n*y], half=([x,y])=>[x/2n,y/2n];
    function decimal(x){return [BigInt(x.toFixed(18).replace('.',''))*(S/(10n**18n)),0n]}
    function sqrt(x,z){
        for(let k=0;k<13;k++)z=half(add(z,div(x,z)));
        if(sub(mul(z,z),x).some(u=>u>32n||u< -32n))throw Error('Square root residual');
        return z;
    }
    const scale=4n**BigInt(m),s=.25,alpha=4/3,C=17/15,uc=1.2*Math.sqrt(1.25)/(1+Math.sqrt(1.25));
    const slope= x => Math.PI/(alpha*(m+C-x));
    const driftLimit=Math.PI*alpha*(1/.72-1/6);
    function roots(u,t,all=false){
        let wf=slope(u),w=decimal(wf),neg=sub(zero,w),p=mul(w,decimal(2*t-1));
        let z0=half(add([0n,3n*S/2n],sqrt([4n*w[0]*w[0]/S-9n*S/4n,10n*w[0]],[0n,3n*S/2n])));
        function field(z,F){
            let k=sub(mul(z,z),mul(w,w)),r=sqrt(sub(one,div([4n*S,0n],k)),twice(one));
            let tail=half(mul(sub(z,w),sub(one,r)));
            let prime=half(sub(sub(one,r),mul(sub(z,w),div(twice(twice(z)),mul(r,mul(k,k))))));
            for(let j=m;j>=1;j--){
                let v=j===m?(F?w:p):(j===m-1&&F?neg:(j%2?neg:w));
                tail=div(one,sub(sub(z,v),tail));
                prime=mul(mul(tail,tail),sub(prime,one));
            }
            return [sub(sub(z,w),tail),sub(one,prime)];
        }
        function root(mode){
            let z=z0;
            for(let i=0;i<7;i++){
                let [y,g]=field(z,mode!==0);
                if(mode===2){
                    let [v,b]=field(z,false);
                    g=add(mul(v,g),mul(y,b));y=add(mul(y,v),[4n*S,0n]);
                }else y=sub(y,[0n,2n*S]);
                if(y.every(u=>u<4096n&&u> -4096n))return z;
                z=sub(z,div(y,g));
            }
            throw Error('Newton residual');
        }
        const F=root(1),P=root(0);
        const lift=(x,k=1)=>Number(x*scale**BigInt(k)*(10n**30n)/S)*1e-30;
        const gain=lift(P[1]-F[1])/(wf*wf);
        if(!all)return gain;
        const both=root(2),W=2*1.25*wf*4*(1+.25*(1-t));
        return {gain,differenceOverLeading:lift(F[0]-P[0])/W,lossOverLeading:lift(F[1]+P[1]-2n*both[1],2)*2.5/(m*W*W)};
    }
    let u=uc+slope(uc)*driftLimit,t=uc/1.2,du;
    const h=0.00008;
    function dt(u,t){return (roots(u,t+h)-roots(u,t-h))/(2*h)}
    for(let i=0;i<6;i++){
        const r=roots(u,t),v=dt(u,t);
        du=(roots(u+h,t)-roots(u-h,t))/(2*h);
        if(Math.max(Math.abs(r),Math.abs(v))<1e-10)break;
        const du1=(dt(u+h,t)-dt(u-h,t))/(2*h),dt1=(dt(u,t+h)-dt(u,t-h))/(2*h);
        const det=du*dt1-v*du1;
        u-=(r*dt1-v*v)/det;t-=(v*du-r*du1)/det;
    }
    const check=roots(u,t,true);
    if(Math.abs(check.gain)>1e-9||Math.abs(dt(u,t))>1e-9||check.lossOverLeading<=0||check.differenceOverLeading<=0)throw Error('Comparison residual');
    return {m,digits,w:slope(u),switch:u,fraction:t,drift:(u-uc)/slope(u),normalizedJump:-du*Math.PI/alpha*Math.pow(s,u-C),...check};
}
const report=[51,101,201,401,801].map(solve);
console.log(JSON.stringify(report));
