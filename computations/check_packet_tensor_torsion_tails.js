"use strict";
const assert = require("node:assert/strict");
const sum = list=>list.reduce((a,b)=>a+b,0);
const stage = (a,b,rx,ry,L)=>{
  const d=a.flatMap(i=>b.map(j=>Math.min(i,j)));
  const torsion=sum(d);
  const tail=sum(d.map(x=>Math.max(0,x-L)));
  assert.ok(L*tail<=sum(a)*sum(b));
  const tensor=[...d,...Array.from({length:rx},()=>b).flat(),
    ...Array.from({length:ry},()=>a).flat()];
  assert.equal(sum(tensor),rx*sum(b)+ry*sum(a)+torsion);
  const max=Math.max(0,...tensor);
  for(let h=1;h<=max;++h){
    const x=a.filter(k=>k>=h).length, y=b.filter(k=>k>=h).length;
    assert.equal(d.filter(k=>k>=h).length,x*y);
    assert.equal(tensor.filter(k=>k>=h).length,rx*y+ry*x+x*y);
  }
  return torsion;
};
let cases=0;
for(let a=1;a<=8;++a)for(let b=1;b<=8;++b)
for(let c=1;c<=8;++c)for(let L=1;L<=8;++L){
  stage([a,b],[c,a+c],2,3,L); ++cases;
}
for(const n of [2,3,7,10,40,120]){
  assert.equal(stage([n],[n],n,n,n),n);
  assert.equal(stage([n],Array(n).fill(n),0,0,n),n*n);
  assert.equal(stage([n*n],[n*n],0,0,n),n*n);
}
assert.equal(cases,4096);
console.log("Verified 4,096 fixed-prime tail controls and the escaping-height fixtures.");
