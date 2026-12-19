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

const cells=Array.from({length:9},(_,i)=>[1+Math.floor(i/3),1+i%3]);
const ideals=Array.from({length:512},(_,i)=>i).filter(mask=>cells.every(([a,b],i)=>
  !(mask>>i&1)||cells.every(([c,d],j)=>c>a||d>b||Boolean(mask>>j&1))));
const bitMax=m=>Math.floor(Math.log2(m));
function generatorBasis(A){
  let span=[0], gens=[];
  for(const x of A)if(!span.includes(x)){gens.push(x);span=plus(span,[0,x]);}
  return gens;
}
function enlarge(K,P,L) {
  if(P===0){assert.equal(key(K),"0");return [0];}
  const i=bitMax(P), B0=P^(1<<i), [a,b]=cells[i];
  const J=L(cells.reduce((z,[c,d],j)=>z|((c<=a&&d<=b)?1<<j:0),0));
  let U=[0], V=[0];
  for(const x of generatorBasis(K)){
    const u=L(B0).find(y=>J.includes(x^y));assert.ok(u!==undefined);
    U=plus(U,[0,u]);V=plus(V,[0,x^u]);
  }
  const D0=enlarge(plus(U,meet(V,L(B0))),B0,L);
  return plus(D0,V);
}
let kernels=0,pushChecks=0;
for(let seed=0;seed<64;++seed){
 const F=flags[(17*seed)%flags.length], G=flags[(13*seed+5)%flags.length];
 const Ls=new Map(ideals.map(mask=>[mask,cells.reduce((A,[a,b],i)=>
   (mask>>i&1)?plus(A,meet(F[a],G[b])):A,[0])]));
 const L=m=>Ls.get(m);
 for(const K of S){
  const D=enlarge(K,511,L);
  assert.ok(sub(K,D));assert.ok(dim(D)<=(2**cells.length-1)*dim(K));++kernels;
  for(const u of ideals)for(const v of ideals){
    assert.equal(key(meet(plus(L(u),D),plus(L(v),D))),key(plus(L(u&v),D)));++pushChecks;
  }
 }
}
assert.equal(kernels,1024);assert.equal(pushChecks,409600);
console.log({kernels,pushChecks});
