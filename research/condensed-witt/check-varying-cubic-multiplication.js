"use strict";
let checks=0,fails=0;
for(const M of [4,8,9,16,25,27,32]){
 const r=x=>(x%M+M)%M,gcd=(a,b)=>b?gcd(b,a%b):a;
 function mul(A,B,u){const C=[0,0,0];for(let i=0;i<3;i++)for(let j=0;j<3;j++)C[(i+j)%3]=r(C[(i+j)%3]+A[i]*B[j]*(i+j>=3?u:1));return C;}
 const samples=[[1,0,0],[0,1,0],[0,0,1],[1,2,-3],[-1,4,0],[0,7,5]];
 for(let q=1;q<M;q++)if(gcd(q,M)===1){
  const Q=2*q**3%M, map=A=>A.map((a,i)=>r(a*q**i));
  for(const A of samples)for(const B of samples){
   if(map(mul(A,B,Q)).join()!==mul(map(A),map(B),2).join())throw Error("transport multiplication");
   checks++;
  }
  const eq=map(mul([0,1,0],[0,0,1],2)).join()===mul(map([0,1,0]),map([0,0,1]),2).join();
  if(eq!==(Q===2%M))throw Error("fixed endpoint");
  if(!eq)fails++;
 }
}
if(!fails)throw Error("no fixed endpoint failure");
console.log(checks+" product checks; "+fails+" fixed endpoint failures");
