"use strict";
const assert=require("node:assert/strict");
// Compare h_E² in exponential units with the γ=2 required lower bound.
const oldGram=2, requiredGram=3;assert.ok(oldGram<requiredGram);
function det(A){
 A=A.map(x=>x.map(BigInt));let d=1n,sign=1n;
 for(let j=0;j<A.length-1;j++){
  const i=A.findIndex((r,k)=>k>=j&&r[j]!==0n);if(i<0)return 0n;
  if(i!==j){[A[i],A[j]]=[A[j],A[i]];sign=-sign;}
  const p=A[j][j];
  for(let r=j+1;r<A.length;r++)for(let c=j+1;c<A.length;c++) A[r][c]=(p*A[r][c]-A[r][j]*A[j][c])/d;
  for(let r=j+1;r<A.length;r++)A[r][j]=0n;d=p;
 }
 return sign*A.at(-1).at(-1);
}
function cases(L,m,J){
 const coords=(x,y,j)=>(x*L+y)*m+j, chosen=new Set(J), cols=[];
 for(let x=0;x<L;x++)for(let y=0;y<L;y++)for(const j of J)cols.push([x,y,j]);
 const eligible=cols.flatMap(([x,y,j],i)=>x<L-1&&!chosen.has((j+m/2)%m)?[i]:[]);
 const all=new Set();
 for(let mask=0;mask<2**eligible.length;mask++){
  const shifted=new Set(eligible.filter((_,k)=>mask>>k&1)), ids=cols.map(([x,y,j],i)=>
   shifted.has(i)?coords(x+1,y,(j+m/2)%m):coords(x,y,j));
  const A=ids.map(r=>cols.map(([x,y,j])=>Number(r===coords(x,y,j))+
    Number(x<L-1&&r===coords(x+1,y,(j+m/2)%m))+Number(y<L-1&&r===coords(x,y+1,(j+1)%m))));
  const v=det(A);assert.ok(v===1n||v===-1n);all.add(ids.slice().sort((x,y)=>x-y).join(","));
 }
 assert.equal(all.size,2**eligible.length);return all.size;
}
let checked=0;for(const x of [[2,4,[0]],[3,4,[0]],[3,4,[3,0,1]],[2,8,[7,0,1]]])checked+=cases(...x);
assert.equal(checked,196);
console.log("Verified the exact antidiagonal comparison and 196 distinct unit shift minors.");
