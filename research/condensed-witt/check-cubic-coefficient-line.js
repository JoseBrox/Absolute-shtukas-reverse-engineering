"use strict";
function mul(a,b,p){const c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=(c[i+j]+a[i]*b[j])%p;return c;}
let ncheck=0;
for(const [p,q] of [[3,1],[7,2],[7,4]]){
 const m=x=>(x%p+p)%p;
 const r=([a,b,c])=>[a,m(q*b),m(q*q*c)];
 const H=[1,2,1,2].map(m);
 for(let b=0;b<p;b++)for(let c=0;c<p;c++)for(let a=0;a<p;a++){
  if(r(r(r([a,b,c]))).join()!==[a,b,c].join())throw Error("order");
  if(r(r([0,b,0]))[1]!==m(q*r([0,b,0])[1]))throw Error("line ratio");
  ncheck++;
 }
 const roots=[1,q,m(q*q)],P=roots.reduce((s,x)=>mul(s,[m(-x),1],p),[1]);
 const expected=p===3?[2,0,0,1]:[6,0,0,1];if(P.join()!==expected.join())throw Error("fiber polynomial");
 if(p===3){
  const Y=roots.reduce((s,x)=>mul(s,H.map((a,i)=>m(a*x**i)),p),[1]);
  if(Y.some((a,i)=>a!==(i%3?0:H[i/3])))throw Error("residue forward");
 } else if(m(1+q)!==(q===2?3:5))throw Error("orientation");
}
console.log(ncheck+" finite coefficient vectors plus both residue fiber tests");
