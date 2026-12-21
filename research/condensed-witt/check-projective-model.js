"use strict";
function chars(n,m){return Array.from({length:n},(_,i)=>m*i);}
function relation(q,n){
 let c=[1n];
 for(const w of chars(n,1)){
  const d=Array(c.length+1).fill(0n);
  for(let i=0;i<c.length;i++){d[i+1]+=c[i];d[i]-=q**BigInt(w)*c[i];}
  c=d;
 }
 return c;
}
let checks=0;
for(let m=1;m<=12;m++)for(let n=1;n<=12;n++){
 const w=chars(m,1).flatMap(i=>chars(n,m).map(j=>i+j)).sort((a,b)=>a-b);
 if(w.join()!==chars(m*n,1).join())throw Error("Segre weights");checks++;
}
for(const q of [-3n,-1n,1n,2n,3n])for(let n=1;n<=12;n++){
 const r=relation(q,n);
 if(-r[n-1]!==chars(n,1).reduce((s,w)=>s+q**BigInt(w),0n))throw Error("trace");
 for(const t of [-1n,0n,1n,2n]){
  const reciprocal=r.reduce((s,c,i)=>s+c*t**BigInt(n-i),0n);
  const norm=chars(n,1).reduce((s,w)=>s*(1n-t*q**BigInt(w)),1n);
  if(reciprocal!==norm)throw Error("reciprocal norm");
  checks++;
 }
}
console.log(checks+" exact character, trace, and norm tests");
