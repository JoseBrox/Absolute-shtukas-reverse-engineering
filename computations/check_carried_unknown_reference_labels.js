"use strict";
const assert=require("node:assert/strict");
function ff(x,y){let z=0;while(y){if(y&1)z^=x;y>>=1;x<<=1;if(x&16)x^=19;}return z;}
const mul=(x,y)=>ff(x&15,y&15)|(ff(x>>4,y>>4)<<4);
const fibers=Array.from({length:256},()=>[]);
for(let x=0;x<256;x++)for(let y=0;y<256;y++)fibers[mul(x,y)].push([x,y]);
let pairs=0, boxes=0;
for(let k=0;k<256;k++){
 const [lo,hi]=[k&15,k>>4], s=Number(lo!==0)+Number(hi!==0), cols=new Map();
 for(const [x,y] of fibers[k]){
  const label=(lo?(x&15):Number((x&15)!==0))+16*(hi?(x>>4):Number((x>>4)!==0));
  if(!cols.has(label))cols.set(label,[new Set(),new Set(),0]);
  const c=cols.get(label);c[0].add(x);c[1].add(y);++c[2];
 }
 assert.equal(fibers[k].length,15**s*31**(2-s));assert.equal(cols.size,15**s*2**(2-s));boxes+=cols.size;
 for(const [X,Y,n] of cols.values()){assert.equal(X.size*Y.size,n);for(const x of X)for(const y of Y)assert.equal(mul(x,y),k);}
 const local=t=>t?Array.from({length:15},(_,j)=>[j+1,Array.from({length:16},(_,z)=>z).find(y=>ff(j+1,y)===t)]):[[0,1],[1,0]];
 const witness=local(lo).flatMap(([x,y])=>local(hi).map(([z,w])=>[x+16*z,y+16*w]));
 for(let i=0;i<witness.length;i++)for(let j=i+1;j<witness.length;j++){
  const [a,b]=witness[i],[c,d]=witness[j];
  assert.ok(mul(a,d)!==k||mul(c,b)!==k);++pairs;
 }
}
assert.equal(pairs,5683056);assert.equal(boxes,51529);
console.log({targets:256,boxes,pairs});
