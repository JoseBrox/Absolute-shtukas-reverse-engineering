#!/usr/bin/env node
"use strict";
const fs0=require("node:fs"), path0=require("node:path"), hash0=require("node:crypto").createHash;
if(process.argv.length!==3)throw Error("usage: node verify.js <repository-root>");
const rel0="computations/native-456-uwi-gate/verify.js";
const pin0="a37f8c294b3911d3dfbe135bf98561765d91c36b";
const bytes0=fs0.readFileSync(path0.join(process.argv[2],rel0));
if(hash0("sha1").update("blob "+bytes0.length+"\0").update(bytes0).digest("hex")!==pin0)throw Error("wrong old native meet checker");
const code0=bytes0.toString("utf8"), end0=code0.lastIndexOf("console.log(JSON.stringify");
if(end0<0)throw Error("wrong old checker output");
const extra0=String.raw`
assert.deepEqual(z.mate,[4,5,6,7,0,1,2,3,10,11,8,9,13,12,15,14]);
const ell=[1,4,5,8,9,12,13], cuts=[...labs.I,8];
const v8=nodes.flatMap((j,i)=>{
 const a=types[j.a],B=big(a.M[2]);
 return z.type(j.a,[2,...cuts],true).map(v=>pad(coords(B,a.n)(v.map(BigInt)),j.x));
});
assert.equal(v8.length,60);
const C8=v8.map(Y), span=herm([...C,...C8],T.length);
assert.equal(span.r,66);
assert(span.B.every((v,i)=>v[span.P[i]]===1n));
// Check independently the actual six-dimensional quotient by the
// seventh carry. Only the literal slot 13 cut changed (30 -> 24).
assert.deepEqual(nodes.map(j=>z.type(j.a,[2,...cuts],true).length),[2,2,2,2,4,4,4,4,2,2,4,4,0,24,0,0]);
assert.deepEqual(allSlots.X.I,[2,2,2,2,4,4,4,4,2,2,4,4,0,30,0,0]);
const dual8=annih(C8,T.length);
assert.equal(dual8.length,6);
const tail=herm(C.map(v=>dual8.map(e=>dot(e,v))),6);
assert.equal(tail.r,6);
assert(tail.B.every((v,i)=>v[tail.P[i]]===1n));
// Use the integral annihilator of the frozen image as literal quotient coordinates.
// Its 26 rows form a primitive lattice; the C8 images are tested integrally,
// with all row operations retained to reconstruct the physical targets.
const d=26, dual=annih(C,T.length);
assert.equal(dual.length,d);
const toD=v=>dual.map(e=>dot(e,v)), cD=C8.map(toD), lift=herm(cD,d,true);
assert.equal(lift.r,d);
assert(lift.B.every((v,i)=>v[lift.P[i]]===1n));
const ll=coords(lift.B,d), es=Array.from({length:d},(_,i)=>zz(d).map((_,j)=>BigInt(i===j)));
const targets=es.map(e=>row(row(ll(e),lift.up,v8.length),v8,n));
assert.deepEqual(targets.map(v=>toD(Y(v))),es);
const oldPlus=herm([...C,...targets.map(Y)],T.length);
assert.equal(oldPlus.r,66);
assert(oldPlus.B.every((v,i)=>v[oldPlus.P[i]]===1n));
const oldHeld=row(w,T,n); coords(v8,n)(oldHeld);
const heldCoefficients=coords([...C,...targets.map(Y)],T.length)(w);
assert(heldCoefficients.slice(40).some(Boolean));
// Use the pinned max-9 benchmark's integral inverse on the held W rows.
// It agrees with the actual signed unit on precisely these old named rows.
const baseSources=nodes.map(j=>coords(big(types[j.a].M[3]),types[j.a].n));
const oldWPreimage=y=>{
 const a=zz(n);
 for(const H of Q.parts){
  const u=nodes.flatMap(j=>row(y.slice(j.x,j.x+j.h),H.L[j.a].oldOut,H.L[j.a].oldOut[0]?.length??0));
  assert.equal(u.length,90);
  const c=row(u,H.inv,90);
  for(const [k,j] of nodes.entries()){
   const M=H.L[j.a].oldIn;
   if(M.length)row(c.slice(H.R[k],H.R[k]+M.length),M,j.r).forEach((v,l)=>a[j.p+l]+=v);
  }
 }
 const q=row(a,Q.Z,n), residual=y.map((v,k)=>v-q[k]);
 for(const [k,j] of nodes.entries()){
  const b=types[j.a], r0=row(residual.slice(j.x,j.x+j.h),big(b.M[2]),b.n);
  baseSources[k](r0).forEach((v,l)=>a[j.p+l]+=v);
 }
 for(const e of rhs.P.W)assert.equal(dot(a,e),0n);
 return a;
};
const ps=targets.map(oldWPreimage);
assert.deepEqual(mm(ps,Q.Z,n),targets);
const toSlot=(v,a,k,h)=>nodes.map(j=>row(v.slice(j[k],j[k]+j[h]),big(types[j.a].M[a]),types[j.a].n));
const W0=targets.map(w=>toSlot(w,2,"x","h"));
const P0=ps.map(p=>toSlot(p,3,"p","r"));
const flat=(v)=>v.flat(), pair=(v,w)=>v.reduce((sum,u,i)=>sum+dot(u,w[z.mate[i]]),0n);
const G=types.map(t=>t.Q.map(big)), sext=[4,5,6,7,10,11];
const rel=[[0,-1,1,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-1,3,-2,-1,0,0],[0,-2,-1,0,1,2]].map(u=>u.map(BigInt));
const u=zz(44).map((_,j)=>BigInt([0,1,3,5,6,8,9,11,13,14].includes(j))), f=zz(44).map((_,j)=>BigInt(j===22||j===23));
const add=(v,c,w)=>{if(c)for(let k=0;k<v.length;k++)v[k]+=c*w[k];};
const fixed=(V,h)=>{
 const W=V.map((v,i)=>row(v,G[nodes[i].a][h],v.length));
 if(h===2)for(const [a,i] of sext.entries())for(const [b,j] of sext.entries())if(rel[a][b]){
  add(W[j],-rel[a][b]*dot(V[i],f),u);
  add(W[z.mate[i]],rel[a][b]*dot(V[z.mate[j]],u),f);
 }
 return W;
};
const maskGroups=[[8,10],[11,10],[14,6]];
const panelName=i+"incoming-intersection-replay/scalar-panel.json";
const panel=JSON.parse(pinned(panelName,"ffc114fefcd0686bc587ba11c050fe40a253e6da"));
const panelOmissions=panel.picked.map(([,j])=>panel.occ[j].excluded.join());
assert.equal(panelOmissions.length,34);
const supplement=JSON.parse(pinned(i+"relative-U-degree-two-replay/intersection-certificate.json","a8c7a36d6a5bf65710d546579b18e57bb4f27d6c"));
assert.equal(supplement.extension.length,2);
const eplus=z.E.filter(x=>x.kind==="scalar").map(x=>x.mask);
const stock=maskGroups.map(([k,a])=>{
 const dense=z.L.filter(x=>![2,k].includes(x)), sparse=[2,k];
 assert(!eplus.some(m=>JSON.stringify(m)===JSON.stringify(dense)||JSON.stringify(m)===JSON.stringify(sparse)));
 assert(!panelOmissions.includes(sparse.join()));
 assert([1,3,4,...labs.I].every(l=>dense.includes(l)));
 assert(!dense.includes(2)&&sparse.includes(2)&&sparse.includes(k));
 assert(!labs.I.some(l=>sparse.includes(l)));
 const reserve=k===8?4*supplement.extension.length:0;
 const total=4*a+reserve, margin=1396800n-28541n*BigInt(total);
 assert(margin>0n);
 return {denseOmits:[2,k],pairsPerQuarter:a,fourQuarterDebitPerSign:4*a,reserve,total,stockMarginNumerator:String(margin)};
});
assert.equal(stock.reduce((a,x)=>a+x.pairsPerQuarter,0),d);
let directChecks=0,pairChecks=0;
for(const w of W0){
 assert.deepEqual(fixed(w,0),w);assert.deepEqual(fixed(w,2),w);
 assert.equal(w[0][30],0n);
 for(const [i,t] of nodes.entries())for(const l of ell){
   const a=types[t.a];
   for(const e of big(a.A[l])){assert.equal(dot(w[i],e),0n);directChecks++;}
   for(const m of big(a.M[l])){assert.equal(dot(w[z.mate[i]],m),0n);pairChecks++;}
 }
 for(const p of P0)assert.equal(pair(w,p),0n);
}
const digest=(V)=>crypto.createHash("sha256").update(V.map(x=>flat(x).join(",")).join("\n")).digest("hex");
console.log(JSON.stringify({literalOldMeet:66,oldTransportedMeet:40,originalIPlus8:60,tailGcdPivots:tail.B.map((v,i)=>String(v[tail.P[i]])),completionUnitPivots:oldPlus.r,stock,
 oldCarryAnnihilatorChecks:directChecks,oldCarrySignedPairChecks:pairChecks,companionFixedRows:2*d,oldReceiverCoordinatesPreserved:d,pairedKernelZeroChecks:d*d,
 oldHeldComplementNonzeroCoordinates:sparse(heldCoefficients.slice(40)).length,
 targetRawSHA256:digest(W0),preimageRawSHA256:digest(P0),
 full:{sourceRank:482,targetRank:482,rawUnitFactors:456,rawZeroFactors:26}, U:{sourceRank:116,targetRank:128,imageRank:116},W:{sourceRank:188,targetRank:168,imageRank:162,kernelRank:26}, I:{sourceRank:66,targetRank:66,imageRank:66,unitFactors:66}},null,2));
`;
new Function("require","process",code0.slice(code0.indexOf("\n")+1,end0)+extra0)(require,process);
