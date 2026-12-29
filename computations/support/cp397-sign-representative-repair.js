"use strict";
const assert=require("node:assert/strict");
const {f,mm,Frows,B5,provisional,Wsrc}=require("./cp397-common-holds-for-complementary-observers.js");
const tags=[];
for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++)
 if(new Set([i,j,k,l]).size===4)tags.push(`${i}${j}${k}${l}`);
const free=["0123/2/0","0123/2/1","0132/2/0","0132/2/1"], names=tags.concat(free);
const U={"0231":1,"1320":-2,"2103":4,"3102":51,"3120":-59,[free[0]]:28,[free[1]]:-28};
const V={"1320":1,"2031":-2,"3021":-29172,"3210":29176,"0132":1428,"0321":-1428,[free[0]]:-17,[free[1]]:17};
const x={"3021":-8,"3102":-8,"3120":-7,"3201":35,"3210":-12,"0213/2/0":79,"0213/2/1":8,"3012/1/1":1};
const sharp={...V};
for(const [k,v] of Object.entries(x))sharp[k]=(sharp[k]||0)+64*v;
for(const k of Object.keys(x).filter(k=>k.length!==4)){
 const [tag,j,t]=k.split("/");
 assert.ok(tags.includes(tag) && (Number(j)-Number(tag[0])+4)%4===2 && ["0","1"].includes(t));
 assert.ok(!names.includes(k) && !U[k] && !V[k]);
}
const rows=[...Frows,...provisional,Wsrc,B5[4]];
const read=y=>mm(rows,names.map(k=>[f(y[k]||0)])).map(r=>Number(r[0][0]/r[0][1]));
assert.deepEqual(read(U),[0,0,0,-7,0,0,0,0,0,0]);
assert.deepEqual(read(V),[1,0,0,4,0,0,0,0,0,0]);
assert.deepEqual(read(x),Array(10).fill(0));
assert.deepEqual(read(sharp),read(V));
const metric=(x,y)=>[...new Set(Object.keys(x).concat(Object.keys(y)))].reduce((r,k)=>r+BigInt(k.length===4?[4,4,4,3][Number(k[0])]:1)*BigInt(x[k]??0)*BigInt(y[k]??0),0n);
assert.deepEqual([metric(U,U),metric(V,V),metric(U,V),metric(U,x),metric(V,x),metric(x,x),metric(U,sharp),metric(sharp,sharp)],[19898n,5123047750n,-960n,15n,-350208n,10944n,0n,5123047750n]);
const primes=[2n,7n,11n,19n,23n], M=4n*primes.slice(1).reduce((a,p)=>a*p**4n,1n);
const valuation=(v,p)=>{let k=0;assert.notEqual(v,0n);for(;v%p===0n;k++)v/=p;return k;};
const depths=primes.map(p=>Math.min(...Object.values(x).map(k=>valuation(64n*M*BigInt(k),p))));
assert.deepEqual(depths,[8,4,4,4,4]);
assert.deepEqual(primes.map(p=>valuation(960n*M,p)),depths);
console.log(JSON.stringify({depths,kernelReadChecks:10,gramChecks:8,freeAxisChecks:3}));
