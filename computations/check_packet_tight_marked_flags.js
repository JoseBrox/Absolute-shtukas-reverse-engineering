"use strict";
const assert = require("node:assert/strict");
const canon=S=>[...new Set(S)].sort((a,b)=>a-b);
const key=S=>canon(S).join(",");
const plus=(A,B)=>canon(A.flatMap(a=>B.map(b=>a^b)));
const meet=(A,B)=>A.filter(a=>B.includes(a));
const sub=(A,B)=>A.every(x=>B.includes(x));
const dim=A=>Math.log2(A.length);
const space=Array.from({length:8},(_,i)=>i);
const all=new Map([["0",[0]]]);
for(const [_,A] of all)for(const x of space){
  const B=plus(A,[0,x]);if(!all.has(key(B)))all.set(key(B),B);
}
const S=[...all.values()];
const flags=S.flatMap(a=>S.filter(b=>sub(a,b)).map(b=>[[0],a,b,space]));
let pairs=0, triples=0, losses=0;
for(const F of flags)for(const G of flags){
  let total=0;
  for(let i=1;i<=3;++i)for(let j=1;j<=3;++j){
    const I=meet(F[i],G[j]), exact=plus(meet(F[i-1],G[j]),meet(F[i],G[j-1]));
    const one=meet(I,plus(F[i-1],meet(F[i],G[j-1])));
    const two=meet(I,plus(G[j-1],meet(F[i-1],G[j])));
    assert.equal(key(exact),key(one));assert.equal(key(exact),key(two));
    total+=dim(I)-dim(exact);
  }
  assert.equal(total,3);++pairs;
}
for(const A of S)for(const C of S)for(const D of S){
  const discrepancy=dim(meet(plus(A,D),plus(C,D)))-dim(plus(meet(A,C),D));
  assert.equal(discrepancy,dim(meet(D,plus(A,C)))-dim(plus(meet(D,A),meet(D,C))));
  if(discrepancy>0)++losses;++triples;
}
assert.ok(losses>0);
console.log({flagPairs:pairs,overlapTriples:triples,strictOverlapLosses:losses});
