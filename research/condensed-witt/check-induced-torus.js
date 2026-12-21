"use strict";
let cases=0;
for(const p of [2,3,5,7,8,9])for(let N0=1;N0<=7;N0++)for(let a=1;a<=5;a++)for(let b=1;b<=5;b++){
 const M=N0*a,M1=M*b,r=(i,n)=>(i%n+n)%n;
 for(let j=-11;j<=11;j++){
  if(r(r(j,M1),M)!==r(j,M))throw Error("restriction");
  if(r(r(b*j,M1),M)!==r(b*r(j,M),M))throw Error("power commutation");
 }
 const n=7*M1;const f=Array.from({length:19},(_,i)=>(i*i+n)%p),g=Array(n).fill(0);
 for(let i=0;i<f.length;i++)g[r(i-9,n)]=(g[r(i-9,n)]+f[i])%p;
 if(n>=f.length&&f.some((x,i)=>x!==g[r(i-9,n)]))throw Error("support");
 cases++;
}
console.log(cases+" finite action and support checks");
