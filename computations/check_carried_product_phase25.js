"use strict";
const assert=require("node:assert/strict");
// Terms have key z-degree * 7 + U-degree. The examples below never
// need z-degree >= 8; z denotes ζ_15 and U^7 is reduced to 6.
function norm(entries){
  const m=new Map();for(const [k,v] of entries)m.set(k,(m.get(k)??0n)+v);
  return new Map([...m].filter(([,v])=>v!==0n).sort((a,b)=>a[0]-b[0]));
}
const mon=(z,u,c=1n)=>norm([[7*z+u%7,c*6n**BigInt(Math.floor(u/7))]]);
const add=(a,b)=>norm([...a,...b]), neg=a=>norm([...a].map(([k,v])=>[k,-v]));
function mul(a,b){let terms=[];for(const [i,x] of a)for(const [j,y] of b){
  const z=Math.floor(i/7)+Math.floor(j/7);assert.ok(z<8);terms.push(...mon(z,i%7+j%7,x*y));
}return norm(terms);}
const sig=a=>JSON.stringify([...a].map(([k,v])=>[k,v.toString()]));
function phase(a){let ans=Infinity;for(let [k,c] of a){
  let h=0;while(c%2n===0n){c/=2n;h++;}ans=Math.min(ans,k%7+7*h);
}return ans;}
const u8=mon(0,8),u15=mon(0,15),w=mon(0,2);
for(const [m1,m2] of [[0,1],[1,0]])for(const [a1,a2] of [[0,1],[1,0]]){
  const qT=neg(add(mul(u8,u8),mul(add(neg(u8),m1?u15:new Map()),add(neg(u8),m2?u15:new Map()))));
  const qB=mon(0,16,-2n);
  assert.equal(phase(qT),30);assert.equal(phase(qB),23);assert.equal(phase(add(qT,neg(qB))),23);
  const x=mon(a1,8), y=mon(a2,8);
  const kB=mul(w,add(mul(x,y),mul(neg(x),neg(y))));
  assert.equal(sig(kB),sig(mon(1,18,2n)));
  assert.equal(phase(kB),25);
  assert.equal(phase(mul(w,x)),10);assert.equal(phase(mul(w,y)),10);
}
console.log("Verified the four monic phase-23/phase-25 anchor combinations.");
