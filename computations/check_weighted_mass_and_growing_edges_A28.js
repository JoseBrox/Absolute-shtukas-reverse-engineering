"use strict";
// A28 finite checks for the leading powering-edge minor and the CB53-corrected
// compressed cyclotomic order. The minor checks are algebraic, not computations
// of the full prismatic or Galois representation.
const {fastMoment,truncatedOrder}=require("./check_cyclotomic_truncation_A27.js");
function assert(x,msg){if(!x)throw Error(msg)}
function mod(x,m){return (x%m+m)%m}
function det(A){
 if(A.length===1)return A[0][0];
 return A[0].reduce((s,x,j)=>s+(j%2?-1n:1n)*x*det(A.slice(1).map(row=>row.filter((_,i)=>i!==j))),0n)
}
function vpInt(k,p){let s=0;while(k%p===0){k/=p;s++}return s}
function rawTruncated(p,k,d){
 const shift=k%(p-1)===0?1+vpInt(k,p):0;
 if(d<=shift)return d;
 const r=d-shift;
 return shift+truncatedOrder(fastMoment(p,k+1,r),p,r);
}
function run(){
 let minorChecks=0,colemanChecks=0;
 const primes=[11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97];
 for(let k=6;k<=32;k+=2)for(const p of primes)if(p>k+2)for(let a=1;a<=3;a++){
  const P=BigInt(p),m=P**BigInt(a),q=P**BigInt(3*a+1);
  // x_j=2^{-j} up to a common unit. Multiply rows by a common unit
  // and use 2^(k-j) rather than inverses. D' sign does not affect order.
  const rows=[0,1,2,k-2,k-1];
  const A=rows.map(j=>{const x=2n**BigInt(k-j),z=m**BigInt(k-j);return [1n,x,z,z*x,x*x]});
  const v=mod(det(A),q);
  assert(v%m**3n===0n&&v!==0n,"wrong minor order");
  minorChecks++;
 }
 for(let k=2;k<=128;k+=2)for(let d=1;d<=6;d++){
  assert(rawTruncated(3,k,d)===Math.min(d,1+vpInt(k,3)),"CB53 ternary");
  colemanChecks++;
 }
 const anchors=[11,13,37,59,101].map(p=>[p,rawTruncated(p,4,4)]);
 assert(JSON.stringify(anchors)===JSON.stringify([[11,0],[13,0],[37,1],[59,0],[101,0]]),"anchors");
 colemanChecks+=anchors.length;
 return {minorChecks,colemanChecks,anchors};
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run,rawTruncated};
