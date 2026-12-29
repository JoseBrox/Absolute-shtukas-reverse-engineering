'use strict';
// Exact finite coefficient replay. Not a replay of the asymptotic price law.
const assert=require('node:assert/strict');
const tr=A=>A[0].map((_,j)=>A.map(row=>row[j]));
const mul=(A,B)=>A.map(row=>tr(B).map(col=>row.reduce((s,x,i)=>s+x*col[i],0)));
const kr=(A,B)=>A.flatMap(a=>B.map(b=>a.flatMap(x=>b.map(y=>x*y))));
const id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const det=A=>{A=A.map(r=>r.map(BigInt));let d=1n,s=1n;for(let i=0;i<A.length-1;i++){let p=i;while(p<A.length&&!A[p][i])p++;if(p===A.length)return 0n;if(p!==i){[A[p],A[i]]=[A[i],A[p]];s=-s;}for(let j=i+1;j<A.length;j++)for(let k=i+1;k<A.length;k++)A[j][k]=(A[j][k]*A[i][i]-A[j][i]*A[i][k])/d;d=A[i][i];}return s*A.at(-1).at(-1);};
const B=kr([[1,0,1,0],[2,1,2,1]],[[1,1]]);
const P0=kr([[1,0,-1,0],[0,1,0,-1],[1,-2,0,0],[0,1,0,0]],[[1,-1],[1,0]]);
const P=[0,1,2,3,4,6,5,7].map(i=>P0[i]),R=P.slice(0,6),J=P.slice(6),C=[[1,1]];
const X=mul(C,J)[0];
assert.deepEqual(X,[1,0,-1,0,0,0,0,0]);
const Bp=B.map((r,j)=>r.concat(C[0][j]));
const Rp=R.map(r=>r.concat(0)).concat([X.map(x=>-x).concat(1)]);
const Jp=J.map(r=>r.concat(0));
assert.deepEqual(mul(Rp,tr(Bp)),Array.from({length:7},()=>[0,0]));
assert.deepEqual(mul(Jp,tr(Bp)),id(2));
assert.equal(det(Rp.concat(Jp)),det(P));
const E=R.map(r=>r.concat(0,0)).concat([X.map(x=>-x).concat(1,0),X.concat(0,1)]);
E[7]=E[7].map((x,i)=>x+E[6][i]);
for(const row of E) row[8]-=row[9];
assert.deepEqual(E,Rp.map(r=>r.concat(0)).concat([Array(9).fill(0).concat(1)]));
for(const p of [2,3,7,19]) {
 const m=x=>(x%p+p)%p;
 assert.deepEqual(mul(Rp,tr(Bp)).map(r=>r.map(m)),Array.from({length:7},()=>[0,0]));
 assert.deepEqual(mul(Jp,tr(Bp)).map(r=>r.map(m)),id(2));
}
const count=[0,0,0];for(let a=0;a<2;a++)for(let e=0;e<2;e++)for(let d=0;d<2;d++){count[0]+=a*d;count[1]+=e*d;count[2]+=(a|e)*d;}
assert.deepEqual(count,[2,2,3]);
console.log(JSON.stringify({detP:det(P).toString(),detPplus:det(Rp.concat(Jp)).toString(),CJ:X,moduli:[2,3,7,19],zeroLossCounts:count,outOf:8}));
