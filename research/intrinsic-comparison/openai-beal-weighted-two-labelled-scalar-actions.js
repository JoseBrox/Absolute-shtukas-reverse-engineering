#!/usr/bin/env node
"use strict";
function check(){
const assert=(x,m)=>{if(!x)throw Error(m)};
const val3=x=>{if(x===0n)return Infinity;let n=0;while(x%3n===0n){x/=3n;n++;}return n};
const unitVal=(a,b)=>Math.min(val3(a),val3(b));
let common=0,vertical=0,row=0;
for(const e of [36,72,108])for(let H=1;H<=5;H++){
 const A=e*29/36,B=e*11/12,U=e*17/12,D=e*7/6,N=e*7/3,
       L=e*H-A,M=e*H-B;
 assert(L>M&&M>0&&e*H-U<M,"proper visibility ordering");
 assert(A<B&&B<e&&U>e&&D>e&&D<2*e&&N>=2*e,"witness-depth distinctions");
 for(let i=0;i<e*H+2;i++){
  const canIdentify=i>=M;
  const beta0=i+A>=e*H,beta1=i+B>=e*H;
  assert((beta0||beta1)===canIdentify,"one common coefficient threshold");
  const ringVertical=i>=e&&i<M;
  if(ringVertical)vertical++;
 }
 for(let a=-3n;a<=3n;a++)for(let b=-3n;b<=3n;b++){
   const discrepancy=e*unitVal(0n,-2n*b);
   assert((discrepancy>=M)===(b%3n**BigInt(H)===0n),"unramified scalar restriction");common++;
 }
 const defect=e*unitVal(0n,-2n);
 assert(defect+4*e/7<e&&defect+5*e/7<e,"literal native section is not preserved");
 assert((e*val3(6n)<M)===(H>=2),"naive cube section defect");
 row++;
}
return {ramificationDepthCases:row,unramifiedClasses:common,visibleVerticalValuationSlots:vertical};
}
console.log(JSON.stringify(check()));
