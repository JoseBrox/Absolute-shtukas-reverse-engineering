"use strict";
const assert=require("node:assert/strict");
// B=(Z/p^m) ⊕ U ⊕ V ⊕ W ⊕ <t>, encoded in mixed radix.
function run(p,m,d,k){
 const mods=[p**m,...Array(3*d+1).fill(p)], weights=[];let size=1;
 for(const q of mods){weights.push(size);size*=q;}
 const plus=(x,y)=>mods.reduce((a,q,i)=>a+((Math.floor(x/weights[i])+Math.floor(y/weights[i]))%q)*weights[i],0);
 const canon=X=>[...new Set(X)].sort((a,b)=>a-b);
 const key=X=>canon(X).join(",");
 const sum=(X,Y)=>{
   if(X.length>=Y.length){const a=new Set(X);if(Y.every(y=>a.has(y)))return X;}
   if(Y.length>=X.length){const b=new Set(Y);if(X.every(x=>b.has(x)))return Y;}
   return canon(X.flatMap(x=>Y.map(y=>plus(x,y))));
 };
 const meet=(X,Y)=>X.filter(x=>Y.includes(x));
 const subgroup=gens=>gens.reduce((X,g)=>{const cs=[0];for(let x=g;x!==0;x=plus(x,g))cs.push(x);return sum(X,cs);},[0]);
 const B=Array.from({length:size},(_,i)=>i), s=p**(m-1),t=weights.at(-1);
 const A=[
   subgroup(weights.slice(1,1+d).concat([s])),
   subgroup(weights.slice(1+d,1+2*d).concat([t])),
   subgroup(weights.slice(1+2*d,1+3*d).concat([plus(s,t)]))
 ];
 const lat=new Map();const put=X=>lat.set(key(X),X);
 [[0],B,...A].forEach(put);let old;
 do {old=lat.size;const xs=[...lat.values()];for(const X of xs)for(const Y of xs){put(sum(X,Y));put(meet(X,Y));}}while(old!==lat.size);
 assert.equal(lat.size,16);
 const cutoff=B.filter(x=>(x%(p**m))%p**k===0&&x<p**m);
 assert.equal(meet(sum(A[1],cutoff),sum(A[2],cutoff)).length,p*cutoff.length);
 assert.equal(meet(A[1],A[2]).length,1);
 const q=x=>(x-x%(p**m))%(t);
 const image=X=>canon(X.map(q));
 let checked=0;const xs=[...lat.values()];
 assert.equal(new Set(xs.map(X=>key(image(X)))).size,8);
 for(let i=0;i<xs.length;++i)for(let j=i;j<xs.length;++j){
   const X=xs[i],Y=xs[j];
   assert.equal(key(image(meet(X,Y))),key(meet(image(X),image(Y))));
   assert.equal(key(image(sum(X,Y))),key(sum(image(X),image(Y))));checked+=2;
 }
 return checked;
}
const checks=[[2,2,1,1],[3,2,1,1],[2,4,2,2]].map(a=>run(...a));
assert.deepEqual(checks,[272,272,272]);
console.log("Verified 816 literal meet/join checks across three nondistributive stage fixtures.");
