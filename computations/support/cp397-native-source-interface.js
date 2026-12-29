"use strict";
const assert=(ok,label)=>{if(!ok)throw Error(label);};
const mod=(a,b)=>((a%b)+b)%b;
let wrapCases=0,noiseCases=0,varianceCases=0;
// Small arithmetic-only fixtures. This is not a Lean/source metric replay.
for(const p of [3,5,7,11])for(const H of [1,2])for(let m=0;m<=2*H;m++){
 const P=p**(2*H),B=p**(2*H-m),half=(B-1)/2;
 let count=0;
 for(let j=-half;j<=half;j++){
   // Number of old ordinary K in [0,P) which cross one edge with this j.
   const lo=Math.max(0,-j),hi=Math.min(P,P-j);
   count+=P-(hi-lo);
 }
 assert(BigInt(4*count)===BigInt(B)*BigInt(B)-1n,"exact two equal wrap tails combined");
 wrapCases++;
}
for(const p of [3,5,7,11])for(let n=0;n<=2;n++)for(let m=0;m<=n+2;m++){
 const Q=p**n,s=m<=n?n+m:n,M=p**s,shift=p**m,count=new Uint32Array(M);
 for(let x=-(Q-1)/2;x<=(Q-1)/2;x++)
  for(let k=0;k<Q;k++)count[mod(x+shift*k,M)]++;
 assert(count.every(c=>c===Q*Q/M),"uniform omitted joint noise");
 noiseCases++;
}
for(const p of [3,5,7,11])for(const H of [1,2])for(const m of [0,H,2*H,3*H]){
 const Q=BigInt(p)**BigInt(H),d=BigInt(p)**BigInt(m),q2=Q*Q,
  u=19898n,j=-960n,v=5123047750n;
 const V=u+2n*d*j+(d*d+1n)*v;
 const directNumer=q2*(q2-1n)*v,directDen=(q2*q2-1n)*V;
 assert(directNumer*(1n+q2)*V===directDen*q2*v&&directNumer<directDen,"exact loss ratio");
 assert(directNumer*d*d<4n*directDen,"uniform decay bound");
 varianceCases++;
}
console.log(JSON.stringify({wrapCases,noiseCases,varianceCases}));
