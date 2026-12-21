"use strict";
const d=(n,i)=>Math.min(i,n-i),res=(k,n)=>(k%n+n)%n;
const W=(c)=>c.reduce((x,a,k)=>x+BigInt(d(c.length,k)**2)*a*a,0n);
let sample=0;
for(let L=-17;L<=12;L++)for(let width=0;width<=14;width++){
 const f=Array.from({length:width+1},(_,i)=>BigInt((i*i+L*7)%29));
 const w=f.reduce((a,x,i)=>a+BigInt((i+L)**2)*x*x,0n);
 const A=f.reduce((a,x,i)=>a+BigInt(Math.abs(i+L))*(x<0n?-x:x),0n);
 for(let N=1;N<=40;N++){
  const c=Array(N).fill(0n);
  for(let i=0;i<f.length;i++)c[res(i+L,N)]+=f[i];
  const e=W(c);
  if(e>A*A)throw Error("uniform bound");
  if(N>2*Math.max(Math.abs(L),Math.abs(L+width))&&e!==w)throw Error("large-order energy");
  sample++;
 }
}
for(let r=0;r<=11;r++){const s=2**r,N=3*s,c=Array(N).fill(0n);
 c[s%3===1?s:2*s]=1n;if(9n*W(c)!==BigInt(N)**2n)throw Error("profinite growth");
}
console.log(sample+" integral energy checks and 12 exact profinite contrasts");
