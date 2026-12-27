"use strict";
const A=(ok,stage)=>{if(!ok)throw Error(stage);};
let edges=0, endpointSummands=0, diagonalVanishingRoles=0, distinctOrdinarySlotRoles=0, commonAnchorChecks=0, strictOpenIntervals=0;
const meshSizes=[];
for(let n=9n;n<=59049n;n*=3n){
 meshSizes.push(Number(n));
 const r=16777216n*n, omega=r/16n, d=omega/n, eta=r/8192n, a0=-3n*r/2n, b0=-a0;
 A(omega<r/8n&&eta<r/(128n*16n),"held scales");
 const a=(s,t)=>a0+s-t,b=(s,t)=>b0+s+t,e=(s,t)=>r-s/16n-t,f=(s,t)=>-r+s/16n+t;
 for(const theta of [-eta/8n,-eta/16n,0n,eta/16n,eta/8n]){
  A(a(0n,theta)<a(omega,theta)&&a(omega,theta)<b(0n,theta)&&b(0n,theta)<b(omega,theta),"original fixed whole B_R host");commonAnchorChecks++;
  for(let i=1n;i<=n;i++){
   const prev=(i-1n)*d,s=i*d;
   A(a(prev,theta)<a(s,theta)&&a(s,theta)<=a(omega,theta)&&a(omega,theta)<b(0n,theta)&&b(0n,theta)<=b(prev,theta)&&b(prev,theta)<b(s,theta),"contiguous genuine old/successor zero bands");strictOpenIntervals++;
   A(e(0n,theta)>=e(prev,theta)&&e(prev,theta)>e(s,theta)&&e(s,theta)>f(s,theta)&&f(s,theta)>f(prev,theta)&&f(prev,theta)>=f(0n,theta),"terminal range and age");
   // The actual successor P_i∩R_{i−1} lies in every diagonal V_j in the indicated native arm.
   for(const j of new Set([0n,i-1n,i,n])){
    if(j<i) A(e(j*d,theta)>=e(prev,theta)&&f(j*d,theta)<=f(prev,theta)&&b(j*d,theta)<=b(prev,theta),"V_j uses R_j");
    else A(a(j*d,theta)>=a(s,theta),"V_j uses P_j");
    diagonalVanishingRoles++;
   }
   // The same element can survive only in its own U_i denominator; boundary checks suffice by nesting.
   for(const j of new Set([1n,i-1n,i+1n,n])){
    if(j<1n||j>n||j===i)continue;
    if(j<i) A(e(j*d,theta)>=e(prev,theta)&&f(j*d,theta)<=f(prev,theta)&&b(j*d,theta)<=b(prev,theta),"earlier U_j uses R_j");
    else A(a((j-1n)*d,theta)>=a(s,theta),"later U_j uses P_{j−1}");
    distinctOrdinarySlotRoles++;
   }
   if(i===1n||i===n)endpointSummands++;
   edges++;
  }
 }
}
console.log(JSON.stringify({meshSizes,edges,endpointSummands,diagonalVanishingRoles,distinctOrdinarySlotRoles,commonAnchorChecks,strictOpenIntervals},null,2));
