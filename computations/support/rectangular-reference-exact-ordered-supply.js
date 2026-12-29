'use strict';
// Finite coefficient and unchanged-increasing-matching checks.
const assert=require('node:assert/strict');
const tr=A=>A[0].map((_,j)=>A.map(row=>row[j]));
const mul=(A,B)=>A.map(row=>tr(B).map(col=>row.reduce((s,x,i)=>s+x*col[i],0)));
const kr=(A,B)=>A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const det=A=>{A=A.map(r=>r.map(BigInt));let d=1n,s=1n;for(let i=0;i<A.length-1;i++){let p=i;while(p<A.length&&!A[p][i])p++;if(p===A.length)return 0n;if(p!==i){[A[p],A[i]]=[A[i],A[p]];s=-s;}for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++)A[j][k]=(A[j][k]*A[i][i]-A[j][i]*A[i][k])/d;d=A[i][i];}return s*A.at(-1).at(-1);};
const B=kr([[1,0,1,0],[2,1,2,1]],[[1,1]]);
const P0=kr([[1,0,-1,0],[0,1,0,-1],[1,-2,0,0],[0,1,0,0]],[[1,-1],[1,0]]);
const P=[0,1,2,3,4,6,5,7].map(i=>P0[i]),R=P.slice(0,6),J=P.slice(6),C=[[1,1]];
const U=[[1,1]], T=[[1,2]],S=[[2],[-1]],K=[[-1,1]];
assert.deepEqual(mul(U.concat(T),S.map((row,i)=>row.concat(K[0][i]))),id(2));
const cj=mul(C,J)[0];
const Bp=B.map((row,i)=>row.concat(mul(tr(C),tr(S))[i])).concat([Array(8).fill(0).concat(K[0])]);
const Rp=R.map(row=>row.concat(0,0)).concat([cj.map(x=>-x).concat(U[0])]);
const Jp=J.map(row=>row.concat(0,0)).concat([Array(8).fill(0).concat(T[0])]);
assert.deepEqual(mul(Rp,tr(Bp)),Array.from({length:7},()=>[0,0,0]));
assert.deepEqual(mul(Jp,tr(Bp)),id(3));
assert.equal(det(Rp.concat(Jp)),det(P));
const subsets=n=>Array.from({length:2**n},(_,u)=>Array.from({length:n},(_,i)=>i).filter(i=>(u>>i)&1));
let sorting=0;
for(let n=1;n<=8;n++)for(const H of subsets(n)){
 const complement=Array.from({length:n},(_,i)=>i).filter(i=>!H.includes(i));
 for(const mapped of subsets(complement.length)){
  const L=mapped.map(i=>complement[i]);
  assert.deepEqual(L.map(i=>complement.indexOf(i)),mapped);
  assert.deepEqual(L,L.slice().sort((a,b)=>a-b));
  assert.equal(L.some(i=>H.includes(i)),false);
  sorting++;
 }
}
let favourable=0;
for(let a of [-1,1])for(let e of [-1,1])for(let d of [-1,1]){
 const loss=Math.max(0,-d)+Math.min(Math.max(0,-a),Math.max(0,-e))+Math.max(0,a);
 favourable+=+(loss===0);
}
assert.equal(favourable,1);
console.log(JSON.stringify({detAugment:det(Rp.concat(Jp)).toString(),newColumns:Bp.map(r=>r.slice(-2)),sorting,zeroLossSignAtoms:favourable,outOf:8}));
