"use strict";
const {f,q,add,mul,neg,tr,mm,show,inverse}=require("./cp397-common-holds-for-complementary-observers");
const e=i=>Array.from({length:7},(_,j)=>f(+(j===i)));
const sub=(x,y)=>add(x,neg(y)), Z=()=>e(-1).map(()=>e(-1));
const dot=(x,y)=>x.reduce((s,v,i)=>add(s,mul(v,y[i])),f(0));
const hs=(A,B)=>dot(A.flat(),B.flat());
const zip=(A,B,op)=>A.map((row,i)=>row.map((z,j)=>op(z,B[i][j])));
const lines=(...rows)=>rows.map(r=>r.map(f)), P0=Z();P0[3][3]=P0[5][5]=f(1);
const J=lines([1,0,0,0,0,0,1],[0,1,0,1,0,0,0],[1,1,1,0,0,0,0],
 [0,-1,0,0,0,1,0],[0,0,0,0,1,0,0],[-1,0,0,0,0,1,0],[0,0,0,0,0,-1,0]);
const Ji=inverse(J), phys=A=>mm(mm(J,A),Ji);
const proj=rows=>mm(mm(tr(rows),inverse(mm(rows,tr(rows)))),rows);
const PB=proj([e(1),e(3),lines([1,0,-2,0,0,-1,0])[0]]);
const T=zip(PB,phys(P0),sub);
const tester=lines([0,0,0,0,0,1,1],[0,0,0,1,0,0,1]);
const check=(x,y,s)=>{if(show(x)!==show(y))throw Error(s+": "+show(x)+" != "+show(y));};
mm(tester,J).forEach((r,i)=>r.forEach((v,j)=>check(v,f(-+(i===j)),"detector on primitive frame")));
const bases=[[2,6],[2,5],[3,5],[4,5],[5,5]].map(([i,j])=>{
 const A=Z();A[i][j]=f(1);if(j===6)A[i][2]=f(-2);return phys(A);
});
const h=bases.map(x=>bases.map(y=>hs(x,y))), t=bases.map(b=>hs(b,T));
const h0=lines([19,3,0,0,0],[3,1,0,0,0],[0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,3]);
h.forEach((row,i)=>row.forEach((a,j)=>check(a,h0[i][j],"normal Gram")));
t.forEach((v,i)=>check(v,f([-2,0,1,0,-3][i]),"normal RHS"));
check(hs(T,T),f(7),"target norm");
const comp=mm(proj(tester),PB);
check(mul(f(2),hs(comp,comp)),q(14,9),"detector-only floor");
let cases=0;
for(let N=1;N<=100;N++)if(N%2&&N%7){
 const L=Math.round(-N/5), coeff=[q(L,N),q(-3*L,N),f(1),f(0),f(-1)];
 let err=T;
 bases.forEach((B,i)=>{err=zip(err,B,(u,v)=>sub(u,mul(v,coeff[i])));});
 check(mul(f(2),hs(err,err)),add(q(26,5),q(4*(N+5*L)**2,5*N*N)),"finite exact witness");
 cases++;
}
console.log(JSON.stringify({detectors:"negative first two primitive covectors",floor:"26/5",detectorsOnlyOnW:"14/9",unitDenominatorWitnesses:cases}));
