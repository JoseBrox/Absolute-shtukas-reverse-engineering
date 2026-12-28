"use strict";
const {f,q,add,mul,show}=require("./cp397-common-holds-for-complementary-observers");
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const mod=(a,p)=>(a%p+p)%p;
const M=[[2,1,0,0],[0,2,1,0],[0,0,2,1],[1,0,0,1]];
const X=[[1,0,0,0],[1,-2,4,-8],[1,-2,4,-1]];
const y=X.map(x=>M.map(r=>r.reduce((s,v,i)=>s+x[i]*v,0)));
eq(y,[[2,0,0,1],[0,0,0,-7],[0,0,7,0]]);
eq(y.map(r=>4*r[0]-2*r[1]+r[2]-r[3]),[7,7,7]);
const d=X[1].map((v,i)=>v-X[2][i]);
eq(d,[0,0,0,-7]);
const a=2*d[1]+d[2],g=6*d[0]+d[1]+4*d[3],w=[4,4,4,3];
const P=[f(0),q(a,85),q(-2*a,85),q(-a,51)];
const norm=P.reduce((s,v,i)=>{
 const r=add(f(d[i]),mul(f(-1),v));
 return add(s,mul(f(w[i]),add(mul(v,v),mul(q(1,5),mul(r,r)))));
},q(289*g*g,46759));
eq(show(norm),show(add(q(147,5),q(226576,46759))));
const read=[1,8,-6].map(u=>mod(59617725*u,49));
eq(read,[13,6,20]);
const residue=mod(read[0],7),t=mod(residue**7,49),second=read.map(n=>mod((n-t)/7,7));
eq(read.map(n=>mod(n,7)),[6,6,6]);eq(t,48);eq(second,[2,1,3]);
eq(mod((2-mod(2**7,49))/7,7),3);
const fq7mul=(x,y)=>[mod(x[0]*y[0]-x[1]*y[1],7),mod(x[0]*y[1]+x[1]*y[0],7)];
const tq=[0,1];eq(Array.from({length:7}).reduce(x=>fq7mul(x,tq),[1,0]),[0,6]);
console.log(JSON.stringify({normalizedRealDistanceCoefficient:show(norm),commonReads:[1,7],transportedModulo49:read,secondWittDigits:second}));

function digits(value,p,h){
 let n=BigInt(value), P=BigInt(p), out=[];
 for(let k=h;k>=1;k--){
  const a=(n%P+P)%P, m=P**BigInt(k);
  const t=a**(P**BigInt(k-1))%m;
  out.push(Number(a)); n=(n-t)/P;
 }
 return out;
}
eq([2,9,58].map(x=>digits(x,7,3)),[[2,3,3],[2,4,5],[2,4,6]]);
