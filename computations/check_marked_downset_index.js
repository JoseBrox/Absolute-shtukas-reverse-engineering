"use strict";
const assert=require("node:assert/strict");
const E=Array.from({length:4},(_,j)=>Array.from({length:4},(_,i)=>Number(i===j)+Number(i===j+1)));
const F=Array.from({length:4},(_,j)=>Array.from({length:4},(_,i)=>Number(i===j)-Number(i===j+1)));
const tensor=(x,y)=>x.flatMap(a=>y.map(b=>a*b));
const M=[],N=[];
for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const v=tensor(E[i],F[j]);
  if((i<1&&j<3)||(i<3&&j<2))M.push(v);
  if(i<1&&j<2)N.push(v);
}
const scale=(v,c)=>v.map(x=>c*x);
const A=M.map(v=>scale(v,4).concat(Array(16).fill(0))).concat(N.map(v=>scale(v,2).concat(scale(v,4))));
const B=M.map(v=>scale(v,2)).concat(N);
function imageLength(cols,h){
  let A=cols[0].map((_,j)=>cols.map(r=>r[j])), length=0;
  while(h>0&&A.length&&A[0].length){
    const q=2**h, mod=v=>((v%q)+q)%q; A=A.map(r=>r.map(mod));
    const i=A.findIndex(row=>row.some(v=>v%2===1));
    if(i<0){A=A.map(r=>r.map(v=>v/2));--h;continue;}
    const j=A[i].findIndex(v=>v%2===1);
    [A[0],A[i]]=[A[i],A[0]];
    for(const row of A)[row[0],row[j]]=[row[j],row[0]];
    let inv=1;while(mod(A[0][0]*inv)!==1)inv+=2;
    const c=A[0];A=A.slice(1).map(row=>row.slice(1).map((v,k)=>mod(v-row[0]*inv*c[k+1])));
    length+=h;
  }
  return length;
}
const depths=[1,2,3,4];
const actual=depths.map(h=>9*h-imageLength(A,h));
const graded=depths.map(h=>9*Math.min(h,2));
const kernel=depths.map(h=>7*h-imageLength(B,h));
assert.deepEqual(actual,[9,16,18,18]);assert.deepEqual(graded,[9,18,18,18]);
assert.deepEqual(kernel,[5,5,5,5]);
console.log({actual,graded,kernel,naiveKernelCharge:7});
