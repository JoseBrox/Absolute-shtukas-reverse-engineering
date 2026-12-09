"use strict";
// A31 exact algebra checks for the actual A114/FL comparison and mixed-order formulas.
// These check algebraic consequences/inequalities, not the period-ring comparison.
const {intrinsic}=require("./check_unsmoothed_moment_A31.js");
function vp(x,p){if(x===0n)return Infinity;let n=0;while(x%p===0n){x/=p;n++}return n}
function order(v,p){return Math.min(...v.map(x=>vp(x,p)))}
function wedge(u,v,p){let t=Infinity;for(let i=0;i<u.length;i++)for(let j=i+1;j<u.length;j++)t=Math.min(t,vp(u[i]*v[j]-u[j]*v[i],p));return t}
function A114(r,a,c,j){let E=j+1;for(let i=j+1;i<=r;i++){let x=i-j,delta=c*x;for(let m=1;m<=x;m++)delta=Math.min(delta,c*(x-m)+a*m-j-m);E=Math.max(E,i+1-delta)}return E}
function main(){let boundChecks=0,triangularChecks=0,referenceChecks=0;let seed=1234567n;function draw(p){seed=(48271n*seed)%2147483647n;return seed%p}
 for(let r=1;r<=16;r++)for(let a=r+1;a<=r+4;a++)for(let i=1;i<=r;i++)for(let j=0;j<i;j++)for(let m=1;m<=i-j;m++){
  if(j+1+a*m-(j+m)<i+1)throw Error("FM numerator");boundChecks++}
 for(const p of [7n,11n,13n,37n])for(let gamma=0n;gamma<p;gamma++)for(let d=5;d<=8;d++){
  // normalized rows in the actual rank-three triangular lattice form
  const P=p**BigInt(d),h=[P/p,P/p**2n,(P*3n-gamma*P)/p**3n],z=[P*P/p,2n*P*P/p**2n,(5n*P*P-2n*gamma*P*P)/p**3n];
  if(vp(h[1]*z[2]-h[2]*z[1],p)!==3*d-5)throw Error("minor");
  if(order(h,p)<d-3||wedge(h,z,p)-order(h,p)>2*d-2)throw Error("bound");triangularChecks++}
 if([0,1,2].map(j=>A114(2,2,1,j)).join()!=="1,3,3")throw Error("triangular inclusion");
 for(const p of [3n,5n,11n])for(let a=1;a<=4;a++)for(let c=0;c<a;c++)for(let b=0;b<=5;b++)for(let n=0;n<40;n++){
  let pa=p**BigInt(a),pc=p**BigInt(c),pb=p**BigInt(b),u=[draw(p)*p+draw(p),draw(p)*p+draw(p),draw(p)*p+draw(p)];
  let z=[pb,0n,0n],w=[draw(p),draw(p),draw(p)],f=u.map((x,i)=>pc*x+z[i]+pa*w[i]);
  let t=Math.min(a,order(f,p)),j=order(u.slice(1),p);
  let u4=[pa,...f],z4=[0n,...z],w3=wedge(u4,z4,p);
  if(w3!==b+Math.min(a,c+j)||order(u4,p)!==t)throw Error("reference formula");referenceChecks++}
 let examples=[];
 for(const p of [11,13,37]){const k=4,a=5,d=BigInt(p)**5n,c=0,s=d-5n;const nu=intrinsic(p,k,4);if(nu>=4)throw Error("anchor");let b=nu+1;
  examples.push({p,k,t:"p^(p^5)*(1+p)",a,c,d:d.toString(),s:s.toString(),b,e:a,w2:s.toString(),w3:(s+BigInt(b)).toString(),bmix:b});
 }
 return {boundChecks,triangularChecks,referenceChecks,examples};
}
if(require.main===module)console.log(JSON.stringify(main(),null,2));
module.exports={main};