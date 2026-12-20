"use strict";
// Exact finite flag controls, not a proof of the abstract replication theorem.
const assert=require("node:assert/strict");
const V=[0,1,2,3], lines=[[0,1],[0,2],[0,3]];
const meet=(a,b)=>a.filter(x=>b.includes(x));
function join(a,b){return [...new Set(a.flatMap(x=>b.map(y=>x^y)))].sort((a,b)=>a-b);}
const rank=a=>({1:0,2:1,4:2})[a.length];
const flag=(line,k,t)=>t<k?V:t<k+1?line:[0];
function gap2(s){
 const A=t=>flag(lines[0],s,t),B=t=>flag(lines[1],s,t),Z=t=>flag(lines[2],0,t);
 const cuts=[...new Set([s,s+1,0,1])].sort((a,b)=>a-b);
 let val=0;
 for(let i=0;i+1<cuts.length;i++){
  const t=(cuts[i]+cuts[i+1])/2;
  const lhs=meet(join(A(t),B(t)),Z(t)),rhs=join(meet(A(t),Z(t)),meet(B(t),Z(t)));
  val+=(cuts[i+1]-cuts[i])*(rank(lhs)-rank(rhs));
 }
 return val;
}
for(let i=-16;i<=16;i++)assert.equal(gap2(i/8),Math.max(0,1-Math.abs(i/8)));
assert.equal((gap2(-1)+2*gap2(0)+gap2(1))/4,1/2);
function span(mask){return V.filter(x=>(x&~mask)===0);}
function coordinateCut(h,t){return span((h[0]>t?1:0)|(h[1]>t?2:0));}
let cnt=0;
for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let c=-2;c<=2;c++)for(let d=-2;d<=2;d++)for(let n=1;n<=4;n++){
 const x=[a,b],y=[c,d];let measure2=0;
 for(let j=-n;j<0;j++)measure2+=rank(join(coordinateCut(x,j+1/2),coordinateCut(y,j+1/2)));
 const direct=[0,1].reduce((z,k)=>z+n+Math.max(-n,x[k],y[k])-Math.max(0,x[k],y[k]),0);
 assert.equal(measure2,direct);cnt++;
}
console.log("Sharp sorting defect 1/2, and "+cnt+" exact clipped two-cut controls.");
