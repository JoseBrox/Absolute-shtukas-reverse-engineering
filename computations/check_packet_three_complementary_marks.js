"use strict";
const assert=require("node:assert/strict");
function run(p,m,n,k){
 const mods=[p**m,...Array(2*n).fill(p)], weights=[];let size=1;
 for(const q of mods){weights.push(size); size*=q;}
 const plus=(x,y)=>mods.reduce((a,q,i)=>a+((Math.floor(x/weights[i])+Math.floor(y/weights[i]))%q)*weights[i],0);
 const canon=X=>[...new Set(X)].sort((a,b)=>a-b);
 const key=X=>canon(X).join(",");
 const sum=(X,Y)=>{if(X.length>=Y.length){const a=new Set(X);if(Y.every(y=>a.has(y)))return X;}
   if(Y.length>=X.length){const a=new Set(Y);if(X.every(y=>a.has(y)))return Y;}return canon(X.flatMap(x=>Y.map(y=>plus(x,y))));};
 const meet=(X,Y)=>{const a=new Set(Y);return X.filter(x=>a.has(x));};
 const subgroup=gens=>gens.reduce((X,g)=>{const c=[0];for(let x=g;x!==0;x=plus(x,g))c.push(x);return sum(X,c);},[0]);
 const E=p**m,s=p**(m-1), left=weights.slice(1,n+1),right=weights.slice(n+1), V=subgroup(left),W=subgroup(right);
 const Z=subgroup(left.map((x,j)=>plus(x,right[j])).concat([s+left[0]]));
 const cutoff=Array.from({length:E/p**k},(_,i)=>i*p**k);
 assert.equal(meet(V,Z).length,1);assert.equal(meet(W,Z).length,1);
 assert.equal(meet(sum(V,cutoff),sum(Z,cutoff)).length,p*cutoff.length);
 assert.equal(meet(sum(W,cutoff),sum(Z,cutoff)).length,p*cutoff.length);
 const q=x=>x-(x%E)-(Math.floor(x/left[0])%p)*left[0]-(Math.floor(x/right[0])%p)*right[0];
 const image=X=>canon(X.map(q)), A=image(V),B=image(W),C=image(Z);
 const D=sum(A,B);assert.equal(D.length,p**(2*n-2));
 for(const [X,Y] of [[A,B],[A,C],[B,C]]){assert.equal(meet(X,Y).length,1);assert.equal(key(sum(X,Y)),key(D));}
}
for(const x of [[2,4,2,2],[3,4,2,2],[2,9,3,3]])run(...x);
console.log("Verified scalar overlap failure and matched graph repair in three marked finite controls.");
