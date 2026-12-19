"use strict";
const assert = require("node:assert/strict");
// Columns of a non-coordinate primitive flag, given by a unit triangular basis.
function flag(m,a,b,sign) {
  const basis=Array.from({length:4},(_,j)=>
    Array.from({length:4},(_,i)=>Number(i===j)+(i===j+1?sign:0)));
  const x=basis.slice(0,a).map(v=>v.concat([0,0,0,0]));
  const y=basis.slice(0,b).map(v=>v.concat(v.map(t=>m*t)));
  return x.concat(y);
}
const tensor=(A,B)=>A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));
const transpose=A=>A[0].map((_,j)=>A.map(r=>r[j]));
function imageLength(cols,h){
  let A=transpose(cols), length=0;
  while(h>0&&A.length&&A[0].length){
    const q=2**h, mod=v=>((v%q)+q)%q;
    A=A.map(r=>r.map(mod));
    let i=A.findIndex(row=>row.some(v=>v%2===1));
    if(i<0){A=A.map(r=>r.map(v=>v/2));--h;continue;}
    const j=A[i].findIndex(v=>v%2===1);
    [A[0],A[i]]=[A[i],A[0]];
    for(const row of A)[row[0],row[j]]=[row[j],row[0]];
    let inv=1;while(mod(A[0][0]*inv)!==1)inv+=2;
    const c=A[0];
    A=A.slice(1).map(row=>row.slice(1).map((v,k)=>mod(v-row[0]*inv*c[k+1])));
    length+=h;
  }
  return length;
}
const a=flag(2,1,3,1), b=flag(4,2,3,-1), P=tensor(a,b);
assert.equal(P.length,20);
assert.equal(P[0].length,64);
for(let h=1;h<=4;h++){
  assert.equal(4*h-imageLength(a,h),1);
  assert.equal(5*h-imageLength(b,h),2*Math.min(h,2));
}
const lengths=[1,2,3,4].map(h=>20*h-imageLength(P,h));
assert.deepEqual(lengths,[11,19,21,21]);
console.log("Verified native mixed-column product lengths 11, 19, 21, 21 at packet size 16.");
