function bisectSign(f,l,r){
 if(!(f(l)>=0&&f(r)<=0))throw Error('root is not bracketed');
 for(let i=0;i<60;i++){let m=(l+r)/2;if(f(m)>0)l=m;else r=m}return(l+r)/2
}
function centerProfile(y){
 const A=Math.asinh(y),h=Math.PI/2,co=t=>t===h?0:Math.cos(t);
 if(!y)return {s:h,c:h,C:0,P:1,f:()=>0};
 const s=bisectSign(t=>co(t)-y*Math.tanh(A+y*t)*Math.sin(t),0,h);
 const c=bisectSign(t=>Math.sinh(A+y*t)*co(t)-y*Math.cosh(A+y*t)*Math.sin(t)+y,0,h);
 const C=(Math.sinh(A+y*c)+y*co(c))/Math.sin(c);
 const f=t=>t<=c?A+y*t:Math.asinh(C*Math.sin(t)-y*co(t));
 return {s,c,C,f,P:Math.sin(s)/Math.cosh(A+y*s)}
}
function centerHeight(gamma){
 const target=(1-gamma**2)/(1+gamma**2),hi=2*gamma/(1-gamma**2);
 const y=bisectSign(y=>centerProfile(y).P-target,0,hi);
 const same=bisectSign(y=>hi-centerProfile(y).C,0,hi);
 const {s,c}=centerProfile(y);
 return {gamma,y,same,s,c,averaged:4*gamma/(Math.PI*(1-gamma**2))}
}
function centerLattice(gamma,w){
 const a=centerHeight(gamma),front=2*Math.round(a.s/(2*w)),n=front+2*Math.ceil(22/(w*a.y));
 function endpoint(y){
  const h=w*y;let x=0,v=(h-Math.sqrt(h*h+4))/2;
  for(let j=n-1;j>=0;j--){const p=j<front?1:(j%2?1:-1),re=-w*p-x,im=h-v,den=re*re+im*im;x=re/den;v=-im/den}
  return gamma*gamma*(x*x+v*v)-1
 }
 const y=bisectSign(endpoint,.75*a.y,1.25*a.y);
 return {w,y,residual:Math.abs(endpoint(y)),n}
}

 const lattice=[.2,.5,.8].map(g=>({...centerHeight(g),lattice:[.003,.001,.0002].map(w=>centerLattice(g,w))}));
console.log(JSON.stringify(lattice,null,2));
function boundaryLattice(y,w,fraction){
 const profile=centerProfile(y),s=profile.c+fraction*(Math.PI/2-profile.c),N=256;
 let integral=0;for(let j=0;j<=N;j++){const v=profile.c+(s-profile.c)*j/N;
  integral+=(j===0||j===N?1:j%2?4:2)/(Math.cosh(profile.f(v))*Math.sin(v))}
 const length=(s-profile.c)*integral/(3*N),outer=2*Math.round(length/(2*w)),constant=2*Math.round(profile.c/(2*w)),n=outer+constant+2*Math.ceil(18/(w*y)),eta=w*y;
 let x=0,z=(eta-Math.sqrt(4+eta*eta))/2;
 for(let j=n-1;j>=0;j--){const v=j<outer?(j%2?-1:1):j<outer+constant?1:(j%2?1:-1);const a=-w*v-x,b=eta-z,d=a*a+b*b;x=a/d;z=-b/d}
 const den=x*x+(z-1)**2,X=(x*x+z*z-1)/den,Y=2*x/den,R=Math.exp(-profile.f(s));
 return Math.hypot(X-R*Math.sin(s),Y-R*Math.cos(s))
}
const boundaryErrors = [0.002,0.0002,0.00002].map(w => {
  const errors = [0.3,1,2].flatMap(y => [0.5,1].map(f => boundaryLattice(y,w,f)));
  return {w,maximum:Math.max(...errors)};
});
console.log(JSON.stringify({boundaryErrors}));
