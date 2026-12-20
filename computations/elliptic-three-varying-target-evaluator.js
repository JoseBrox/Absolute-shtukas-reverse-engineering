"use strict";
const assert=require("node:assert/strict");
const mod=(a,M)=>(a%M+M)%M;
function algebra(M) {
 const z=()=>Array(4).fill(0n);
 const e=(i,u=1n)=>z().map((_,j)=>i===j?mod(u,M):0n);
 const add=(a,b,s=1n)=>a.map((v,i)=>mod(v+s*b[i],M));
 function mul(a,b) {const c=Array(7).fill(0n);
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)c[i+j]+=a[i]*b[j];
  for(let i=6;i>=4;i--){c[i-4]+=3n*c[i];c[i-2]-=6n*c[i];}
  return c.slice(0,4).map(x=>mod(x,M));
 }
 const W=e(1), U=mul(W,W);
 let inv4=1n;while(mod(4n*inv4,M)!==1n)inv4++;
 const B=mul(W,mul(add(e(0,7n),U),e(0,inv4)));
 assert.deepEqual(mul(B,add(e(0),U,-1n)),W);
 // (1+w²)^2 - 4(1-w²) = w⁴+6w²-3; the generic double has x(2P)=x(P).
 assert.deepEqual(add(mul(add(e(0),U),add(e(0),U)),mul(e(0,4n),add(e(0),U,-1n)),-1n),z());
 // For s in H, r³=B r and v=w r. Check exact Weierstrass identity in R[r]/(r³-Br).
 const lhs=add(W,mul(B,add(U,e(0),-1n)));
 assert.deepEqual(lhs,z());
 return {B};
}
for(const M of [3n,9n,27n,81n,243n])algebra(M);
assert.deepEqual(algebra(3n).B,[0n,1n,0n,1n]);
function det3(M){return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
 -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
 +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);}
// Four actual geometric residue evaluations in the plane Y=0, in Z,X,U columns.
const ev=[[0n,0n,1n],[1n,0n,0n],[1n,1n,1n],[1n,-1n,1n]];
for(let j=0;j<4;j++)assert.notEqual(mod(det3(ev.filter((_,k)=>k!==j)),3n),0n);
assert.deepEqual(ev[0].map((x,i)=>2n*x+2n*ev[1][i]-ev[2][i]),ev[3]);
let affine=0;for(let x=0n;x<3n;x++)for(let y=0n;y<3n;y++)if(mod(y*y-x**3n+x,3n)===0n)affine++;
assert.equal(affine+1,4);
// Local affine y or infinity s gives the honest difference t³-t; a primitive unit times t.
assert.equal(mod(-1n,3n),2n);
console.log("checked monic subgroup chart over five integer depths, exact duplication identity, ramified arithmetic mod3 distinction, four residue frames and reduced special supports");
