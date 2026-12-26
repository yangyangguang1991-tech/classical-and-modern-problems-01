function weakRoot(gamma,w,center=false){
  const depth=center?24:22;
  const dk=center?0:Math.sqrt(w), E=-2*Math.sin(dk), target=1/gamma;
  let leading=4*gamma/(Math.PI*(1-gamma*gamma));
  if(center){
    let lo=0,hi=10;
    for(let j=0;j<70;j++){
      const y=(lo+hi)/2;
      if(y*Math.PI/2+Math.asinh(y)<Math.log((1+gamma)/(1-gamma)))lo=y;else hi=y;
    }
    leading=(lo+hi)/2;
  }
  const layer=center?2*Math.round(Math.PI/(4*w)):0;
  const n=center?layer+2*Math.ceil(depth/(2*w*leading)):Math.ceil(depth/(w*leading));
  const v=new Int8Array(n);
  for(let j=0;j<n;j++){
    if(center)v[j]=(j<layer||j%2)?1:-1;
    else v[j]=((j%2)?1:-1)*Math.sign(Math.sin(2*(j+1)*dk));
  }
  let x=0,y=leading;
  for(let it=0;it<18;it++){
    const zr=E+w*x,zi=w*y, ar=zr*zr-zi*zi-4,ai=2*zr*zi;
    const qi=Math.sqrt((Math.hypot(ar,ai)-ar)/2),qr=ai/(2*qi);
    let mr=(zr-qr)/2,mi=(zi-qi)/2;
    const qs=qr*qr+qi*qi;
    let dr=w*(1-(zr*qr+zi*qi)/qs)/2,di=-w*(zi*qr-zr*qi)/(2*qs);
    for(let j=n-1;j>=0;j--){
      const a=zr-w*v[j]-mr,b=zi-mi,d=a*a+b*b;
      mr=a/d;mi=-b/d;
      const rr=mr*mr-mi*mi,ii=2*mr*mi,old=dr-w;
      dr=rr*old-ii*di;di=ii*old+rr*di;
    }
    const f=mr,h=mi+target,residual=Math.hypot(f,h);
    if(residual<2e-10)return {gamma,w,n,x,y,leading,residual};
    const d=dr*dr+di*di;
    x-=(f*dr+h*di)/d;y-=(h*dr-f*di)/d;
    if(!(y>0))throw Error('iteration left upper half-plane');
  }
  throw Error('root did not converge');
}
for(const centre of [false,true])for(const w of [0.001,0.00025,0.0000625]){
  const result=weakRoot(0.6,w,centre);
  if(!(result.residual<2e-10))throw Error('large residual');
  console.log(centre?'Centre':'Nonresonant',result);
}
