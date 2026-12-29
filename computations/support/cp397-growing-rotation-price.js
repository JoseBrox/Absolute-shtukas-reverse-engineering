"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const delta=[2n,4n,7n].map(m=>32n*7n**m);
const row=Array.from({length:8},(_,i)=>delta.reduce((x,v,j)=>x*((i>>j)&1?1n+v:1n),1n));
const M=row.reduce((x,y)=>x>y?x:y);
eq(row.reduce((x,y)=>x*y,1n).toString(),(M**4n).toString());
const w=[5,3,1,1];
const S2=w.reduce((x,y)=>x+y*y,0),S4=w.reduce((x,y)=>x+y**4,0);
const fourth=w=>Array.from({length:2**w.length},(_,s)=>w.reduce((a,x,i)=>a+((s>>i)&1?x:-x),0)**4).reduce((a,b)=>a+b)/2**w.length;
eq(fourth(w),3*S2*S2-2*S4);
const w2=w.map(x=>3*x).concat(w.map(x=>4*x));
eq(fourth(w2)-625*fourth(w),4*9*16*S4);
function vdcNumer(n, bits){
 let r=0;for(let i=0;i<bits;i++){r=2*r+(n&1);n>>=1;}return r;
}
let counts=[];
for(const bits of [12,16,20]){
 const N=2**bits;let parentRank=0,mismatches=0;
 for(let i=0;i<N;i++){
  const v=vdcNumer(i,bits);
  if(25*v>=9*N)continue;
  const inherited=50*v<9*N,restarted=(parentRank&1)===0;
  if(inherited!==restarted)mismatches++;
  parentRank++;
 }
 counts.push(mismatches);
}
eq(counts,[744,11806,188736]);
console.log(JSON.stringify({shearMaxRow:String(M),restartedMismatches:counts,signFourthMoment:fourth(w)}));
