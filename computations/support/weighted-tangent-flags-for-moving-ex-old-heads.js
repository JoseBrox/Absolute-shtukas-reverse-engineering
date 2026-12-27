"use strict";
const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const maxL=12, base=2n**20n*9n**BigInt(maxL), r=1024n*base, omega=27n*base, eta=base/8n, a0=-3n*r/2n,b0=-a0;
const a=(s,t)=>a0+s-t,b=(s,t)=>b0+s+t,e=(s,t)=>r-s/16n-t,f=(s,t)=>-r+s/16n+t;
let edges=0, nominalStages=0,tangentNodeComparisons=0,boundaryNodeComparisons=0,winnerIntervalChecks=0,weightChecks=0,uniformNumericalLegality=0;
for(let j=0;j<=maxL;j++){
 const n=27n*9n**BigInt(j), d=omega/n, k=3n**BigInt(j);
 for(const tag of [22n,24n]){
  const i=tag*9n**BigInt(j)+k,s=i*d,star=tag*base;
  A(i>0n&&i<n&&i!==4n*n/9n&&i!==5n*n/9n,"true regular coincident old head");
  A(s-star===base/k&&(s-star)*(s-star)===base*d&&i-tag*n/27n===k,"square law and unbounded mesh-cell offset");
  for(const theta of [-eta/8n,-eta/16n,0n,eta/16n,eta/8n]){
   const v=a(s,theta),u=a(s-d,theta); 
   A(u===v-d&&a(0n,theta)<u&&u<v&&v<a(omega,theta)&&a(omega,theta)<b(0n,theta)&&b(0n,theta)<b(s-d,theta)&&b(s-d,theta)<b(s,theta)&&b(s,theta)<b(omega,theta),"original arrival, right-release and original A(omega) host");
   A(e(0n,theta)>e(s-d,theta)&&e(s-d,theta)>e(s,theta)&&e(s,theta)>f(s,theta)&&f(s,theta)>f(s-d,theta)&&f(s-d,theta)>f(0n,theta),"both genuine terminal release collars");
   A(theta===a0+s-v&&a(s,theta)===v,"current coincident old-head residual");edges++;
  }
  for(const v of [a0+star-eta/8n,a0+star+base+eta/8n])for(const x of [star,s,star+base]){
   const th=a0+x-v;
   A((th<0n?-th:th)<=base+eta/8n&&a(x,th)===v&&v<b(x,th)&&e(x,th)>f(x,th)&&a(omega,th)<b(0n,th),"legal whole fixed-v numerical reference");uniformNumericalLegality++;
  }
 }
}
for(let L=0;L<=maxL;L++){
 const R=Array.from({length:L+1},(_,j)=>3n**BigInt(L-j)), Q=R[0],Z=R[L];
 A(Z===1n,"last normalized radius");
 for(let j=0;j<=L;j++){
  const t=R[j]*R[j];
  for(let k=0;k<=L;k++){
   const rk=R[k],diff=rk*rk+t-2n*R[j]*rk;
   A(diff>=0n&&(diff===0n)===(j===k),"exact native node equality for genuine tangent winner");tangentNodeComparisons++;
  }
  A(t>=R[j]&&(t===R[j])===(j===L),"boundary no enrichment on actual nodes");boundaryNodeComparisons++;
 }
 A(R.every(r=>r>0n),"boundary exact at t=0");boundaryNodeComparisons++;
 const score=(r,z)=>r*z-r*r; // z=2q; tangent 2*r*q-r^2
 const bScore=z=>z; // twice boundary score will be used with twice tangent scores
 const wins=(j,z)=>{let x=2n*score(R[j],z);return x>=bScore(z)&&R.every(r=>x>=2n*score(r,z));};
 for(let j=1;j<=L;j++){
  const lo=j===L?2n:R[j]+R[j+1],hi=R[j]+R[j-1];
  A(lo<=hi&& (j===L?hi-lo===2n:3n*(hi-lo)===8n*R[j]),"exact interior or terminal winner strip width");
  A(wins(j,lo)&&wins(j,hi)&&wins(j,(lo+hi)/2n)&&!wins(j,lo-1n)&&!wins(j,hi+1n),"exact support interval/fence");
  winnerIntervalChecks++;
 }
 const num=2n*Q+R.slice(1).reduce((a,b)=>a+b,0n);
 const priced=R.slice(1).reduce((s,w,j)=>s+BigInt(j+1)*w,0n);
 A(2n*num<=5n*Q&&4n*priced<=3n*Q,"uniform price and exact cross-entropy series");
 const detNum=6n*num*num+2n*num*Q;
 A(2n*detNum<=85n*Q*Q,"actual 3×5 weighted Gram determinant");weightChecks++;
 nominalStages++;
}
console.log(JSON.stringify({nominalStages,edges,uniformNumericalLegality,tangentNodeComparisons,boundaryNodeComparisons,winnerIntervalChecks,weightChecks,pricedGramCeiling:"85/2"},null,2));
