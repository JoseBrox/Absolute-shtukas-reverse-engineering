"use strict";
const {f,q,add,mul,neg,gcd,tr,mm,show,inverse,Gi,Frows,B5,provisional,Wsrc}=require("./cp397-common-holds-for-complementary-observers");
const names=[];
for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let k=0;k<4;k++)for(let l=0;l<4;l++)
 if(new Set([i,j,k,l]).size===4) names.push([i,j,k,l].join(""));
const X=Array.from({length:4},(_,i)=>Array.from({length:28},(_,j)=>f(+(j<24&&Number(names[j][0])===i))));
const x=[0,8,1,-2].map(n=>q(n,17)), y=[1,-2,4,-8].map(f);
const full=[x,y].map(r=>[...r]);
const gram=Array.from({length:28},(_,i)=>Array.from({length:28},(_,j)=>i===j?q(Gi[i][i][1],Gi[i][i][0]):f(0)));
function least(B){
 const M=X.concat(B), R=mm(Gi,tr(M)), D=mm(R,inverse(mm(M,R)));
 return mm(D,tr(full.map(r=>r.concat(B.map(()=>f(0))))));
}
const base=least([]), E=least(B5), T=least(provisional.concat([Wsrc]));
const delta=D=>D.map((r,i)=>r.map((v,j)=>add(v,neg(base[i][j]))));
const fmt=M=>M.map(r=>r.map(show));
const ge=fmt(mm(tr(delta(E)),mm(gram,delta(E)))),
 gt=fmt(mm(tr(delta(T)),mm(gram,delta(T))));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
if(!eq(ge,[["2/75","0/1"],["0/1","3283794/233795"]])||
   !eq(gt,[["11537/430950","-3/338"],["-3/338","16823/1690"]]))throw Error("actual raw Gram");
for(const v of [base,E,T].flat(2))if(gcd(mul(v,f(2))[1],14n)!==1n)throw Error("doubled cap denominator");
const w=new Map(Object.entries({"0132":-1785,"0321":1786,"1320":-2,"2031":4,"3021":36465,"3210":-36473}));
const raw=names.map(n=>f(w.get(n)??0)).concat([28,-28,0,0].map(f)).map(v=>[v]);
const out=fmt(mm(Frows,raw)), hE=mm(B5,raw), hT=mm(provisional.concat([Wsrc]),raw);
if(!eq(out,[["0/1"],["0/1"],["0/1"],["-7/1"]])||hE.concat(hT).some(r=>r[0][0]!==0n))throw Error("named actual common witness");
console.log(JSON.stringify({expanded:ge,sourceTags:gt,namedWitness:out.flat(),doubledCapLifts:true}));
