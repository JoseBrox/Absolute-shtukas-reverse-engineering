"use strict";
const assert = require("node:assert/strict");
// B has generators x,y with p^a x=0 and p^c y=p^j x.
// Its Smith exponents are min(a,c,j) and a+c-min(a,c,j).
const cut=(e,h)=>Math.min(e,h), tail=(e,h)=>Math.max(e-h,0);
let cases=0, strict=0;
for(let a=1;a<=8;++a)for(let c=1;c<=8;++c)for(let j=0;j<=a;++j){
  const u=Math.min(a,c,j), v=a+c-u;
  for(let h=0;h<=8;++h)for(let k=0;k<=8;++k){
    assert.ok(cut(u,h)+cut(v,h)<=cut(a,h)+cut(c,h));
    const lhs=tail(u,h+k)+tail(v,h+k), rhs=tail(a,h)+tail(c,k);
    assert.ok(lhs<=rhs);
    assert.ok(cut(u,h+k)+cut(v,h+k)>=cut(a,h)+cut(c,k));
    ++cases;if(lhs<rhs)++strict;
  }
}
assert.equal(cases,28512);
assert.equal(strict,20736);
console.log("Verified 28,512 cyclic-by-cyclic depth controls, including 20,736 strict tail inequalities.");
