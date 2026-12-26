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
    
    function roots(u,t){
        let wf=slope(u),w=decimal(wf),neg=sub(zero,w),p=mul(w,decimal(2*t-1));
        let z0=half(add([0n,3n*S/2n],sqrt([4n*w[0]*w[0]/S-9n*S/4n,10n*w[0]],[0n,3n*S/2n])));
        function field(z,F,two){
            let k=sub(mul(z,z),mul(w,w)),r=sqrt(sub(one,div([4n*S,0n],k)),twice(one));
            let tail=half(mul(sub(z,w),sub(one,r)));
            let prime=half(sub(sub(one,r),mul(sub(z,w),div(twice(twice(z)),mul(r,mul(k,k))))));
            for(let j=two?2*m:m;j>=1;j--){
                let v=j===m?(F?w:p):(j===m-1&&F?neg:(j%2?neg:w));
                if(j>m) v=j===2*m?(F?w:mul(w,decimal(2*((uc-8/15)/1.2)-1))):(j===2*m-1&&F?neg:(j%2?w:neg));
                tail=div(one,sub(sub(z,v),tail));
                prime=mul(mul(tail,tail),sub(prime,one));
            }
            return [sub(sub(z,w),tail),sub(one,prime)];
        }
        function root(mode,two=false){
            let z=z0;
            for(let i=0;i<7;i++){
                let [y,g]=field(z,mode!==0,two);
                y=sub(y,[0n,2n*S]);
                if(y.every(u=>u<4096n&&u> -4096n))return z;
                z=sub(z,div(y,g));
            }
            throw Error('Newton residual');
        }
        const F=root(1),P=root(0),F2=root(1,true),P2=root(0,true);
        const lift=x=>Number(x*scale*scale*(10n**30n)/S)*1e-30/(wf*wf)/Math.pow(s,2*(C-u));
        const KF=lift(F2[1]-F[1]),KP=lift(P2[1]-P[1]);
        const J=2*(1+s)*alpha*Math.pow(s,uc-C)*((1+s)/s-uc/1.2);
        return {m,u,t,KF,KP,ratio:(KP-KF)/J};
    }
    return roots(uc,uc/1.2);
}
console.log(JSON.stringify([51,101,201,401,801,1601].map(solve)));
