"use strict";
// A29 nonmatching anisotropic examples use actual CB53 bottom orders.
// Formula proofs are in CP-A29; this script checks finite arithmetic,
// not a Galois splitting or a computation of a period ring.
const {fastMoment,truncatedOrder}=require("./check_cyclotomic_truncation_A27.js");
function assert(x,s){if(!x)throw Error(s)}
function vp(n,p){let a=0;if(!n)return Infinity;while(n%p===0n){n/=p;a++}return a}
function run(){
 let anchors=[],modelChecks=0,eulerChecks=0,eulerFactorChecks=0;
 for(const p of [11,13,37]){
  const P=BigInt(p),nu=truncatedOrder(fastMoment(p,5,4),p,4),a=5,d=P**5n,s=d-5n,b=nu+1;
  assert(nu===(p===37?1:0),"bottom");
  for(let c=1;c<a;c++){
   const e=a-Math.min(c,b),mix=Math.max(c,b),w2=s+BigInt(Math.min(c,b)),w3=s+BigInt(c+b);
   assert(w3-w2===BigInt(mix),"wedge");
   anchors.push({p,c,d:String(d),s:String(s),b,e,mix,w2:String(w2),w3:String(w3)});
   // Independent two-row determinant/minor verification in reduced block:
   // eta = (p^a,p^c,unit*p^b), Z=(0,0,p^b).
   for(const u of [1n,2n,3n]){
    const eta=[P**BigInt(a),P**BigInt(c),u*P**BigInt(b)],z=[0n,0n,P**BigInt(b)];
    const wEta=Math.min(...eta.map(x=>vp(x,P)));
    const wEtaZ=Math.min(vp(eta[0]*z[2],P),vp(eta[1]*z[2],P));
    assert(wEta===Math.min(c,b)&&wEtaZ-wEta===mix,"reduced block");
    modelChecks++;
   }
  }
 }
 for(const p of [11,17,37])for(const k of [6,8])for(const d of [p,p*p,3*p*p])for(const a of [1,2]){
  if(p<=k+2)continue;
  const P=BigInt(p),d0=BigInt(d),d1=d0*P**BigInt(a),C=2*k+1,s0=d-C,s1=Number(d1)-C;
  const s=[Math.max(0,s0),Math.max(0,s1)],A=[vp(d0,P),vp(d1,P)];
  const D=Math.max(0,2*d-C);
  const edge=s[0]+s[1]+D,vertices=s[0]+A[0]+s[1]+A[1];
  assert(edge-vertices===D-A[0]-A[1],"Euler difference");eulerChecks++;
 }
 for(const p of [5,7,11,13,17,31,37,101,257,1009])for(const L of [20,100,1000]){
  let x=2%p,o=1;while(x!==1){x=x*2%p;o++}
  let count=0;for(let k=L;k<=2*L;k++)if(k%2===0&&k%o===0)count++;
  assert(count<=L/o+1&&2n**BigInt(o)>=BigInt(p+1),"Euler factor count");eulerFactorChecks++;
 }
 return {anchors,modelChecks,eulerChecks,eulerFactorChecks};
}
if(require.main===module)console.log(JSON.stringify(run(),null,2));
module.exports={run};
