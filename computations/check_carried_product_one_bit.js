"use strict";
const assert = require("node:assert/strict");
// Elements of F16×F16 are bytes; addition is xor. After absorbing
// unit leads, multiplication by a lead is projection onto its support.
const fieldMask=[0,15,240,255];
const capOK=(mask,u,v)=>((mask&1)===0||u===0)&&((mask&2)===0||v===0);
let cases=0, without=0;
for(const lu of fieldMask)for(const lv of fieldMask){
  const has=new Uint8Array(256*2*4);
  const key=(d,b,m)=>8*d+4*b+m;
  for(let u=0;u<256;++u)for(let v=0;v<256;++v){
    const d=(lu&u)^(lv&v), b=Number(u!==0);
    for(let m=0;m<4;++m)if(capOK(m,u,v))has[key(d,b,m)]=1;
  }
  for(let d=0;d<256;++d)for(let a=0;a<4;++a)for(let sub=0;sub<16;++sub){
    const rows=[a];let join=a;
    for(let m=0;m<4;++m)if(sub>>m&1){rows.push(a|m);join|=m;}
    const valid=m=>has[key(d,0,m)]||has[key(d,1,m)];
    if(rows.every(valid)&&!valid(join))++without;
    for(let b=0;b<2;++b){
      assert.equal(rows.every(m=>has[key(d,b,m)]===1),has[key(d,b,join)]===1);
      ++cases;
    }
  }
}
assert.equal(cases,524288);
assert.equal(without,690);
console.log("Verified 524,288 anchor-star profiles; 690 unmarked false positives.");
