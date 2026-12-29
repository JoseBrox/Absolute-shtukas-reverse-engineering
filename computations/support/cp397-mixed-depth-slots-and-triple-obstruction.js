'use strict';
const assert=require('node:assert/strict');
const mod=(a,p)=>(a%p+p)%p;
const tests=[];
for(const p of [7,11,19,23]){
 let hits=0;
 const tables=Array.from({length:7},()=>new Set());
 const two=(x,y)=>x*p+y;
 const pack=(...x)=>x.reduce((s,j)=>s*p+j,0);
 for(let a0=0;a0<p;a0++)for(let a1=0;a1<p;a1++)for(let b0=0;b0<p;b0++)for(let b1=0;b1<p;b1++){
  const c0=mod(a1+b1,p),c1=mod(a0+b0+b1,p);
  assert.equal(mod(c1-a0-b0,p),b1);
  assert.equal(mod(c0-b1,p),a1);
  assert.equal(mod(c0-a1,p),b1);
  assert.equal(mod(c1-a0-b1,p),b0);
  assert.equal(mod(c0-b1,p),a1);
  assert.equal(mod(c1-b0-b1,p),a0);
  assert.equal(mod(-a1-b1,p),mod(-c0,p));
  assert.equal(mod(-a0-b0-b1,p),mod(-c1,p));
  tables[0].add(pack(a0,a1,b0,c0));
  tables[1].add(pack(b0,b1,a0,c0));
  tables[2].add(pack(c0,c1,a0,b0));
  tables[3].add(two(a0,a1)*p*p+two(c0,c1));
  tables[4].add(two(b0,b1)*p*p+two(c0,c1));
  tables[5].add(pack(a0,b0,a1,b1));
  tables[6].add(pack(c0,c1,a0,a1));
  hits++;
 }
 assert(tables.every(t=>t.size===p**4));
 tests.push([p,hits,tables.length]);
}
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,p=7n;
assert.equal((2n*M*M)%(p**8n),0n);
assert.notEqual((2n*M*M)%(p**12n),0n);
const v=[1/2+1/2*1/4,1/2,3/2*3/4];
assert.equal(v.reduce((a,b)=>a+b),9/4);
console.log(JSON.stringify({tests,depthBudget:4,mixedDepth:[2,1,1],fourDepth:[1,1,1,1],score:9/4,latinNormCoeff:5}));
