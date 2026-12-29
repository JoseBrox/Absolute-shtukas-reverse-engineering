'use strict';
const assert=require('node:assert/strict');
const D=A=>{if(A.length===1)return A[0][0];return A[0].reduce((d,v,j)=>d+(-1)**j*v*D(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0)};
const tr=A=>A[0].map((_,j)=>A.map(r=>r[j]));
const minors=(C,sz)=>{const a=tr(C);let res=[];let f=(i,L)=>{if(L.length===sz){res.push(D(L.map(j=>a[j])));return}for(let j=i;j<a.length;j++)f(j+1,L.concat(j))};f(0,[]);return res};
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const P=[7,11,19];
function frame(z,w){
 const b=[1,...z], wrong=[1,...z.map(x=>-x)];
 const U=w.map((v,j)=>[1,...z.map((x,i)=>x+P[j]*v[i])]);
 const leftIdeal=minors(U,3).reduce(gcd,0);
 const norm=u=>u.reduce((a,x)=>a+x*x,0);
 const bU=minors([b,...U],4), bwU=minors([wrong,...U],4);
 const all=z.length===4?minors([b,...U,wrong],5):[];
 const at=P.map((p,j)=>{
   const C=[U[j],[0,...w[j]],...U.filter((_,i)=>i!==j),wrong];
   if(C.length===C[0].length)return Math.abs(D(tr(C)))%p!==0;
   return C.some((_,k)=>minors(C.filter((_,i)=>i!==k),4).some(d=>d%p!==0));
 });
 return {norms:[b,...U,wrong].map(norm), bU, bwU, all, at, leftIdeal, wrongIdeal:bwU.reduce(gcd,0)};
}
const safe=frame([1,1,10],[[0,1,-1],[-1,0,-1],[0,0,-1]]);
const hostile=frame([1,1,10],[[0,-1,-2],[-1,0,-1],[0,0,-1]]);
const joint=frame([1,1,10,0],[[0,-1,-1,1],[-1,0,-1,0],[0,0,-1,0]]);
assert.deepEqual(safe.norms,[103,75,103,84,103]);
assert.deepEqual(joint.norms,[103,96,103,84,103]);
assert.equal(Math.abs(safe.bwU[0]),75);
assert.equal(Math.abs(hostile.bwU[0]),299);
assert.equal(Math.abs(joint.all[0]),2*7*11*19);
assert.equal(joint.wrongIdeal,1);
for(const x of [safe,hostile,joint]){
 assert.deepEqual(x.at,[true,true,true]);
 assert.equal(x.leftIdeal,1);
 assert.equal(x.bU.reduce(gcd,0),7*11*19);
 assert.equal(Math.max(...x.norms),103);
}
for(const p of P)assert.equal(hostile.bwU[0]%p!==0,true);
assert.equal(hostile.bwU[0]%23===0,true);
assert.equal(safe.bwU[0]%23!==0,true);
console.log(JSON.stringify({safe,hostile,joint}));
