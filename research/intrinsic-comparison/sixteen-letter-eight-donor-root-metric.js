#!/usr/bin/env node
"use strict";
// node replay.js original-eight-donor-isomorphism.js raw-E-source.js raw-clean-source.js
// Primary blobs: dfbe80c573a644af2c185ce8eb7a427c40172530,
// 5bfdcda3130ace3ce3671444882e0fb5add23fe7, 4f8479776deb26dcb086e4b751b2b1c1ad38b71a.
function census(CP,E,D){
 const cut=CP.indexOf('const fs=require("node:fs"),Esource=');
 if(cut<0)throw Error("wrong original eight-donor witness");
 const Q=Function("E","D",CP.slice(0,cut)+"\nreturn fourfoldPhysical(E,D).quarters;")(E,D);
 const e0=E.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
 d0=D.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 if(e0<0||d0<0)throw Error("wrong original physical chart sources");
 const EAll=Function(E.slice(0,e0).replace(" return {frames:base.frames,masks:scalarDonors",
 " return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors")+
 "\nconst g=degreeOneNaturalCompanionQuartets();return graphQuartetOrbitClasses(1,g).allBad.map((r)=>[r,complementaryCoordinatePacket(g,r)]);")();
 const native=Function(D.slice(0,d0)+"\nreturn degreeOneNaturalCompanionQuartets().native;")();
 const assert=(x,s)=>{if(!x)throw Error(s)};
 const dot=(u,v)=>u.reduce((a,x,j)=>a+BigInt(x)*BigInt(v[j]),0n);
 function det(M){
  const n=M.length;if(n<1)return 1n;
  return M[0].reduce((z,x,j)=>x?z+(j%2?-1n:1n)*x*det(M.slice(1).map(w=>w.filter((_,k)=>k!==j))):z,0n);
 }
 function choose(j,k,n){
  if(k===0)return [[]];if(n-j<k)return [];
  return choose(j+1,k-1,n).map(s=>[j,...s]).concat(choose(j+1,k,n));
 }
 const normDet=U=>det(U.map(u=>U.map(v=>dot(u,v))));
 function primitive(U,n){
  return choose(0,U.length,n).some(I=>{const d=det(U.map(r=>I.map(i=>BigInt(r[i]))));return d===1n||d===-1n});
 }
 const ps=[1,2,4,8], non=[3,5,6,9,10,12], H24=[];
 for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])H24.push([a^p,2,d^q,8]);
 const ap=(F,a)=>F.reduce((s,x,j)=>((a>>j)&1)?s^x:s,0);
 
 let S5=0,S4=0;
 const pi=L=>L.length?L.flatMap((x,i)=>pi(L.slice(0,i).concat(L.slice(i+1))).map(w=>[x,...w])):[[]];
 const vec=i=>ps.map((_,j)=>BigInt(i===j+1));
 const C=ps.map((_,i)=>ps.map((_,j)=>1n+BigInt(i===j)));
 const dual5=ps.map((_,i)=>ps.map((_,j)=>5n*BigInt(i===j)-1n));
 const id=ps.map((_,i)=>ps.map((_,j)=>BigInt(i===j)));
 const transpose=A=>A[0].map((_,j)=>A.map(r=>r[j]));
 const prod=(A,B)=>A.map(v=>transpose(B).map(w=>dot(v,w)));
 const eqM=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
 const dif=(u,v)=>u.map((x,j)=>x-v[j]);
 const rootAction=p=>p.slice(1).map(i=>dif(vec(i),vec(p[0])));
 for(const p of pi([0,1,2,3,4])){
  const f=rootAction(p), inv=rootAction([0,1,2,3,4].map(i=>p.indexOf(i))), d=transpose(inv);
  assert(eqM(prod(f,inv),id),"not integral vertex automorphism");
  assert(eqM(prod(prod(f,C),transpose(f)),C),"primal S5 isometry fails");
  assert(eqM(prod(prod(d,dual5),transpose(d)),dual5),"dual S5 isometry fails");
  const xor=f.reduce((a,r)=>a^r.reduce((b,x,j)=>x&1n?b^ps[j]:b,0),0);
  assert(xor===(15^(p[0]?ps[p[0]-1]:0)),"wrong induced full decorated label");
  for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
   const u=prod([dif(vec(i),vec(j))],f)[0], v0=dif(vec(p[i]),vec(p[j]));
   assert(u.every((x,k)=>x===v0[k])&&dot(prod([u],C)[0],u)===2n,"did not carry literal root edge isometrically");
  }
  S5++;if(xor===15)S4++;
 }
 assert(S5===120&&S4===24,"wrong actual full-decoration stabilizer");
 const su=u=>u.reduce((a,x)=>a+BigInt(x),0n);
 function additionalGram(A,B,n){
  if(n!==4)return;
  const g=det(A.map(u=>A.map(v=>dot(u,v)+su(u)*su(v))));
  const q=det(B.map(u=>B.map(v=>5n*dot(u,v)-su(u)*su(v))));
  assert(([1n,2n,0n,0n,5n][A.length])===g,"wrong actual primal root Gram");
  assert(([125n,50n,0n,0n,1n][A.length])===q,"wrong actual reciprocal dual Gram");
  rootGram+=2;
 }

 const C0=[0,0,0,0], chartSet=new Set(), ESet=new Set(),DSet=new Set(), totals={P:[0,0,0,0],X:[0,0,0,0]};
 let totalScalars=0,gramTests=0,primitiveTests=0,pairedRootChecks=0,rootGram=0;
 function checkUnitGram(A,B,n,expect){
  assert(A.length+B.length===n,"true sign dimensions");
  assert(A.every(a=>B.every(b=>dot(a,b)===0n)),"not actual annihilator signs");
  assert(primitive(A,n)&&primitive(B,n),"not original primitive bases");primitiveTests+=2;
  const [x,y]=[normDet(A),normDet(B)];gramTests+=2;
  assert(x===expect&&y===expect,"wrong actual Gram determinant for paired chart");
 }
 function stat(label,T){
  const x=ap(T.A,label);
  const c=x===15?3:non.includes(x)?2:ps.includes(x)?1:0;
  const A=T.P[label],B=T.Q[label];
  assert(A.length===[0,1,1,4][c]&&B.length===4-A.length,"label did not read expected actual graph mark");
  checkUnitGram(A,B,4,c===2?2n:1n);additionalGram(A,B,4);pairedRootChecks++;
  return c;
 }
 const count=T=>T.reduce((o,a)=>{
  o.P[stat(3,a)]++;o.X[stat(2,a)]++;return o;
 },{P:[...C0],X:[...C0]});
 const recordU=X=>{for(const t of X){const a=t.A.join();assert(!chartSet.has(a),"physical chart reused");chartSet.add(a)}return X};
 const add=(a,b)=>a.map((v,j)=>v+b[j]), per=[];
 for(const q of Q){
  const e=[],a=[],j=[];let scalarCount=0;
  for(const d of q.E0.concat(q.E1)){
   const k=d.rep.join(),pick=EAll.find(([r])=>r.join()===k);
   assert(pick&&!ESet.has(k),"missing or duplicate original exceptional packet");ESet.add(k);
   const p=pick[1];assert(p.ambient.length===32,"wrong existing scalar inventory");
   e.push(...p.ambient.slice(0,4));
   for(const t of p.ambient.slice(4)){
    assert(t.d===1,"unexpected non-scalar exceptional suffix");scalarCount++;
    for(const l of [2,3])checkUnitGram(t.P[l],t.Q[l],1,1n);
   }
  }
  for(const [d,store]of [[q.A,a],[q.J,j]]){
   const k=d.r.join();assert(!DSet.has(k),"duplicate original clean donor");DSet.add(k);
   const A=H24.map(g=>g.map(v=>ap(d.r,v)));store.push(...A.map(y=>native(y)));
  }
  const r={E:count(recordU(e)),A:count(recordU(a)),J:count(recordU(j))};
  const W={P:add(add(r.E.P,r.A.P),r.J.P),X:add(add(r.E.X,r.A.X),r.J.X)};
  assert(W.P.join()==="12,12,42,6"&&W.X.join()==="24,24,24,0"&&scalarCount===168,"wrong actual physical quarter census");
  totalScalars+=scalarCount;totals.P=add(totals.P,W.P);totals.X=add(totals.X,W.X);
  per.push({...r,...W,positiveGraphRanks:[W.P[1]+W.P[2]+4*W.P[3],W.X[1]+W.X[2]+4*W.X[3]],scalarCount});
 }
 assert(chartSet.size===288&&ESet.size===24&&DSet.size===8&&totalScalars===672,"wrong literal inventory");
 const rP=totals.P[1]+totals.P[2]+4*totals.P[3],rX=totals.X[1]+totals.X[2]+4*totals.X[3];
 const p=totals.P[2]-totals.X[2];
 assert(rP===312&&rX===192&&p===72,"wrong exact reciprocal metric receipts");
 return {S5,S4,rootGram,rootMetricCovolumeRatio:"10^24", per,totals,totalScalars,graphChartsPerSign:chartSet.size,rawGraphPrimalRank:[rP,rX],
  covolumeRatio:"2^"+p,reciprocalRescalePower:rP-rX,pairedRootChecks,gramTests,primitiveTests};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),a=process.argv.slice(2);
 if(a.length!==3)throw Error("pass original anchor checker, raw E script and raw clean script");
 console.log(JSON.stringify(census(...a.map(x=>fs.readFileSync(x,"utf8"))),null,2));
}
