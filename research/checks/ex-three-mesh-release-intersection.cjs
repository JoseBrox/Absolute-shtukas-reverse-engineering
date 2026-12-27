#!/usr/bin/env node
// Exact endpoint and scalar shear control; no measured native torsion.
"use strict";
const A=(ok,s)=>{if(!ok)throw Error(s)};
let groups=0,nativeOuter=0,coefficients=0,currentStripe=0,oldWide=0,fineSuccessor=0,terminalCaps=0,anchor=0,shearControls=0;
for(let k=0;k<=8;k++){
 const n0=27n*9n**BigInt(k),J=9, W=n0*9n**BigInt(J)*64n*(1n<<16n), r=16n*W, eta=r/8192n, room=eta/8n, S=3n*W/4n;
 const a=(s,t)=>-3n*r/2n+s-t,b=(s,t)=>3n*r/2n+s+t,e=(s,t)=>r-s/16n-t,f=(s,t)=>-r+s/16n+t;
 const sOf=t=>S+7n*t/4n, two=(v,t)=>[e(sOf(v),t),-f(sOf(v),t),a(sOf(v)-v,t),-b(sOf(v),t)];
 for(let j=1;j<J;j++){
  const n=n0*9n**BigInt(j),w=W/n, sc=sOf(9n*w),s=sOf(w),sf=sOf(w/9n),ss=s-w;
  A(sc%(9n*w)===0n&&s%w===0n&&sf%(w/9n)===0n&&sf<ss&&ss<s&&sc<W,"all true original indices and predecessor");
  nativeOuter++;
  for(const th of [-room,-room/2n,0n,room/2n,room]){
   const u=a(ss,th),v=a(s,th),uc=a(sc-9n*w,th);
   A(v-u===w&&uc-u===6n*w&&v<uc&&uc<a(W,th),"true small and added alpha stripes");currentStripe++;
   A(b(sf,th)>uc&&b(s,th)>uc&&b(ss,th)>v,"both genuine whole zero intervals and exact original shear legal");oldWide++;
   const D=two(w,th),C=two(9n*w,th),F=two(w/9n,th),old=[F[0],F[1],D[2],F[3]],child=[e(ss,th),-f(ss,th),u,-b(ss,th)];
   A(old.every((t,i)=>t===(D[i]>F[i]?D[i]:F[i]))&&child.every((t,i)=>t<=old[i]),"actual child in fine-directed raw hull");fineSuccessor++;
   A(C[2]===uc&&C[2]>v&&C[0]<D[0]&&C[1]<D[1]&&C[3]<D[3],"coarse direction supplies exactly the large alpha strip");coefficients++;
   A(72n*(f(s,th)-f(sf,th))===7n*w&&72n*(e(sf,th)-e(s,th))===7n*w&&9n*(b(s,th)-b(sf,th))===14n*w,"two terminal and one earlier release widths");terminalCaps++;
   A(a(W,th)<b(5n*W/9n,th)&&b(5n*W/9n,th)<b(W,th),"same complete right anchor");anchor++;
   groups++;
  }
 }
}
// The common shear on the literal vertical, with an earlier direct-split projector.
// This only verifies the scalar form on its indicated free / read coordinates.
for(const y of [-7n,-3n,0n,2n,11n]){
 const x=[y,0n], pi=([a,b])=>[a,0n], neg=x=>x.map(z=>-z);
 const g=neg(x),w=pi(x),pie=pi(g);
 const oldY2=w.map((q,i)=>q+pie[i]),oldY3=w.map((q,i)=>q-g[i]+pie[i]);
 A(w[0]===y&&w[1]===0n&&oldY2.every(z=>z===0n)&&oldY3.every((z,i)=>z===x[i]),"true vertical lands on (0,y,-y), inverse exact");
 shearControls++;
}
console.log(JSON.stringify({groups,nativeOuter,coefficients,currentStripe,oldWide,fineSuccessor,terminalCaps,anchor,shearControls,scope:"Original EX endpoint widths and algebraic scalar shear only, no measured native valuation."},null,2));
