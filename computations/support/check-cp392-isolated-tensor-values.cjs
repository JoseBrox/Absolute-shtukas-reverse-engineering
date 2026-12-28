#!/usr/bin/env node
"use strict";
const assert=require("node:assert/strict");const output=[];
for(const p of [2,3])for(let h=1;h<=3;h++){
 const q=p**h;
 const key=(s,x)=>[s,...x].join(",");
 const S=[new Set(),new Set(),new Set()];
 for(let a=0;a<q;a++)for(let b=0;b<q;b++)for(let c=0;c<q;c++)for(let d=0;d<q;d++){
  const x=[a,b,c,d];[a,c,0].forEach((v,j)=>S[j].add(key(v,x)));
 }
 const meet=(...f)=>Array.from(f[0]).filter(v=>f.slice(1).every(g=>g.has(v)));
 const M=[meet(S[0],S[1]),meet(S[0],S[2]),meet(S[1],S[2])],all=meet(...S);
 const h0=key(0,[1,0,0,0]);
 assert.deepEqual(S.map(x=>x.size),[q**4,q**4,q**4]);
 assert.deepEqual(M.map(x=>x.length),[q**3,q**3,q**3]);
 assert.equal(all.length,q**2);
 assert.equal(M[1].includes(h0),false);assert.equal(M[2].includes(h0),true);
 assert(all.every(v=>{const [s,a,b,c,d]=v.split(",").map(Number);return s===0&&a===0&&c===0}));
 output.push({p,h,q,images:S[0].size,pair:M[0].length,triple:all.length,H0:[false,true]});
}
const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>+(i===j)));
const G=top=>I.map((r,i)=>r.map((v,j)=>v+top[i]*top[j]));
const gram=[G([1,0,0,0]),G([0,0,1,0]),G([0,0,0,0])];
assert.deepEqual(gram.map(a=>a.map((r,i)=>r[i])),[[2,1,1,1],[1,1,2,1],[1,1,1,1]]);
console.log(JSON.stringify({output,gram},null,2));
