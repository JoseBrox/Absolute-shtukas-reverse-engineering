"use strict";
const assert=require("node:assert/strict");
const canon=S=>[...new Set(S)].sort((a,b)=>a-b),key=S=>canon(S).join(",");
const plus=(A,B)=>canon(A.flatMap(a=>B.map(b=>a^b)));
const subset=(A,B)=>A.every(x=>B.includes(x));
function subs(d){
 const m=new Map([["0",[0]]]);
 for(const H of m.values())for(let x=0;x<2**d;x++){
  const K=plus(H,[0,x]);if(!m.has(key(K)))m.set(key(K),K);
 }
 return [...m.values()];
}
const A=subs(3), seeds=subs(6);let tests=0;
for(const f of [x=>((x<<1)|(x>>2))&7,x=>x^((x&2)>>1)]){
 for(const K of seeds){
  const S=plus(canon(K.map(x=>x&7)),canon(K.map(x=>x>>3)));
  let T=S;
  while(true){const U=plus(T,T.map(f));if(U.length===T.length)break;T=U;}
  assert.equal(key(T),key(T.map(f)));
  for(const D of A){
   const stable=key(D)===key(D.map(f));
   assert.equal(stable&&subset(S,D),stable&&subset(T,D));++tests;
  }
 }
}
assert.equal(tests,90400);
const Z4=[0,1,2,3], old=Z4.filter(x=>x===3*x%4), projected=Z4.filter(x=>x%2===3*x%2);
assert.equal(new Set(old.map(x=>x%2)).size,1);assert.equal(new Set(projected.map(x=>x%2)).size,2);
console.log("Verified 90,400 split candidate comparisons and the extra graph-overlap failure.");
