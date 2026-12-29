"use strict";
const p=7n;
const eq=(a,b)=>{if(String(a)!==String(b))throw Error(`${a} != ${b}`);};
const val=(x)=>{if(!x)return 10000;let v=0;for(;x%p===0n;x/=p)v++;return v;};
const choose=(n,k)=>{let r=1n;for(let j=1;j<=k;j++)r=r*BigInt(n-j+1)/BigInt(j);return r;};
const fl=(a,b)=>a>=0?Math.floor(a/b):-Math.ceil(-a/b);
function minors(A,r){
 if(r===0)return 0;
 const n=A[0].length;
 const chooseCols=(j,k)=>k===0?[[]]:j>=n?[]:[...chooseCols(j+1,k-1).map(x=>[j,...x]),...chooseCols(j+1,k)];
 const det=(B)=>B.length===0?1n:B[0].reduce((z,x,j)=>z+((j&1)?-x:x)*det(B.slice(1).map(w=>w.filter((_,k)=>k!==j))),0n);
 if(r===0)return 0;
 return Math.min(...chooseCols(0,r).map(cs=>val(det(A.map(row=>cs.map(j=>row[j]))))));
}
let count=0;
for(let N=1;N<=5;N++)for(let M=0;M<=3;M++)for(const alpha of [3,6,9,14,18])for(const offset of [0,-2]){
 // α=alpha/6, shift=offset/6. Multiply the lattice by π^scale.
 const scale=24;
 const C=Array.from({length:N+1},(_,j)=>Array.from({length:N+1},(_,k)=>
   j>k?0n:choose(k,j)*p**BigInt(M*(k-j)+scale-fl(alpha*k+offset,6))));
 const detVal=C.reduce((z,row,j)=>z+val(row[j]),0);
 const u=Math.min(alpha,6*M),v=alpha-u;
 for(let a=0;a<=N+1;a++){
  const left=detVal-minors(C.slice(0,a),a);
  let predicted=0;for(let j=a;j<=N;j++)predicted+=scale-fl(j*u+(N-j)*v+offset,6);
  eq(left,predicted);count++;
 }
}
console.log(JSON.stringify({exactRoundedIntersectionChecks:count}));
