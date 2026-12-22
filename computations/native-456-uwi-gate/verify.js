#!/usr/bin/env node
"use strict";
// Exact replay of the literal U/W/I gate on the primary signed 456-core.
// Usage: node verify.js <repository-root>
const assert=require("node:assert/strict"), fs=require("node:fs"), crypto=require("node:crypto"), path=require("node:path");
if(process.argv.length!==3){
 console.error("Usage: node verify.js <repository-root>");
 process.exit(2);
}
const root=path.resolve(process.argv[2]);
function pinned(rel,pin){
 const buf=fs.readFileSync(path.join(root,rel));
 const id=crypto.createHash("sha1").update("blob "+buf.length+"\0").update(buf).digest("hex");
 assert.equal(id,pin,rel);
 return buf.toString("utf8");
}
const i="research/intrinsic-comparison/", a="research/foundations-rebuild/";
const pub=pinned(i+"sixteen-letter-compatible-outgoing-comparison.js","6e60551abe5ece6be170b5b3cd3254f2b4a03231");
const ex=pinned(i+"sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js","5bfdcda3130ace3ce3671444882e0fb5add23fe7");
const clean=pinned(i+"sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js","4f8479776deb26dcb086e4b751b2b1c1ad38b71a");
const old=pinned(i+"sixteen-letter-eight-donor-small-integral-isomorphism.json","2eb2fd3e7697220d80fe8a58e2b364be239e489c");
const helpers=pinned(i+"sixteen-letter-fixed-W-scalar-obstruction.js","6466990b322bf5b560f12a62bab930aa28b7e556");
const rebuild=pinned(a+"rebuild-joint-uw32.js","e35fdb6fc2d4954d322f10fa75e21a9bb8c35d93");
const {herm,annih,coords,mm,big,row,tr}=new Function(helpers.slice(helpers.indexOf("const ck="),helpers.indexOf("const W="))+
  "\nreturn {herm,annih,coords,mm,big,row,tr};")();
const Q=new Function("E","D","S",pub.slice(0,pub.indexOf('const fs=require("node:fs")'))+
  "\nreturn auditSmall(E,D,JSON.parse(S));")(ex,clean,old);
assert.equal(Q.seed,2195225099); assert.equal(Q.rawPeak[3],"9");
const {finitePorts,targetUWI}=new Function(rebuild.slice(0,rebuild.lastIndexOf("if(require.main===module)"))+
  "\nreturn {finitePorts,targetUWI};")();
const z=finitePorts(), refTargets=targetUWI(Q,z,{big,coords,row});
const types=Q.T, nodes=Q.nodes, n=456, labs={U:[1,5,13],W:[4,9,12],I:[1,5,13,4,9,12]};
const zz=n=>Array(n).fill(0n), pad=(x,b)=>[...zz(b),...x,...zz(n-b-x.length)];
const rows=(B,W,nloc)=>mm(W,tr(B,nloc),B.length);
const pivUnits=(V,j)=>{const H=herm(V,j); return {rank:H.r,nUnits:H.P.filter((k,i)=>H.B[i][k]===1n).length,piv:H.P};};
const same=(A,B,n)=>{const ah=herm(A,n),bh=herm(B,n); assert.equal(ah.r,bh.r);
 const ap=coords(ah.B,n),bp=coords(bh.B,n); for(const v of A) bp(v); for(const v of B) ap(v);
};
const table={P:{},X:{}}, rhs={P:{},X:{}}, report={P:{},X:{}};
const allSlots={P:{},X:{}}, localSourceCuts={};
for(const [ep,idx] of [["P",3],["X",2]]) for(const [name,ls]of Object.entries(labs)){
 const bound=ep.toLowerCase(), slots=[];
 table[ep][name]=[];rhs[ep][name]=[];
 if(ep==="P")localSourceCuts[name]=[];
 for(const [i,j] of nodes.entries()){
  const t=types[j.a], B=big(t.M[idx]), A=big(ls.flatMap(l=>t.A[l])), C=rows(B,A,t.n);
  const K=annih(C,B.length), ordinary=K.map(v=>pad(v,j[bound]));
  if(ep==="P")localSourceCuts[name][i]={K,B,offset:table.P[name].length,rawRank:t.n};
  table[ep][name].push(...ordinary);rhs[ep][name].push(...C.map(v=>pad(v,j[bound])));
  const r=pivUnits(tr(C,B.length),C.length); assert.equal(r.rank,r.nUnits);
  assert.equal(K.length+r.rank,B.length);
  const native=z.type(j.a,[idx,...ls],true).map(v=>coords(B,t.n)(v.map(BigInt)));
  same(K,native,B.length);
  slots.push(K.length);
 }
 allSlots[ep][name]=slots;
 const r=pivUnits(table[ep][name],456); assert.equal(r.rank,r.nUnits);
 report[ep][name]={rank:r.rank,unitPivots:r.nUnits,constraintRank:456-r.rank};
}

const endpointSums={};
for(const [ep,expected] of [["P",212],["X",230]]){
 const q=pivUnits([...table[ep].U,...table[ep].W],n);
 assert.equal(q.rank,expected);
 assert.equal(q.nUnits,q.rank);
 endpointSums[ep]={rank:q.rank,unitPivots:q.nUnits};
}

const J={}, mixed={}, frozenRowChecks={};
const dot=(u,v)=>u.reduce((a,x,i)=>a+(x&&v[i]?x*v[i]:0n),0n);
const sparse=v=>v.flatMap((x,k)=>x?[[k,String(x)]]:[]);
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);for(;b;){let r=a%b;a=b;b=r;}return a;}
function echelon(A,n){
 A=A.filter(v=>v.some(Boolean)).map(v=>v.slice()); let r=0;const piv=[];

 for(let j=0;j<n&&r<A.length;j++){
  const h=A.findIndex((v,i)=>i>=r&&v[j]); if(h<0)continue;
  [A[r],A[h]]=[A[h],A[r]]; const u=A[r], a=u[j];
  for(let i=r+1;i<A.length;i++){
   let v=A[i],b=v[j];if(!b)continue;const d=gcd(a,b);
   for(let k=j;k<n;k++)v[k]=(a*v[k]-b*u[k])/d;
   let g=v.slice(j).reduce(gcd,0n);if(g>1n)for(let k=j+1;k<n;k++)v[k]/=g;
  }
  piv.push(j);r++;
 }
 return {rows:A.slice(0,r),piv};
}
const rank=(A,n)=>echelon(A,n).piv.length;
for(const [name,B]of Object.entries(table.P)){
 J[name]=mm(B,Q.Z,n);
 // Check the original prescribed raw source vectors against their
 // prescribed outputs, using the newly reconstructed cut bases.
 const R=refTargets.filter(q=>q.name===name).map(q=>{
  const L=localSourceCuts[name][q.i];
  const src=zz(L.rawRank), expected=zz(n);
  for(const [k,x]of q.v)src[k]=BigInt(x);
  for(const [k,x]of q.b)expected[k]=BigInt(x);
  const c=coords(L.K,L.B.length)(coords(L.B,L.rawRank)(src));
  const image=row(c,J[name].slice(L.offset,L.offset+L.K.length),n);
  assert.deepEqual(image,expected);
  return expected;
 });
 frozenRowChecks[name]=R.length;
 for(const V of [J[name],R]){
  assert.equal(V.length,B.length);
  for(const v of V)for(const e of rhs.X[name])assert.equal(dot(v,e),0n);
 }
 assert.equal(rank(J[name],n),B.length);
 const targetCutRank=table.X[name].length;
 report[name]={sourceImageRank:B.length,targetCutRank,freeCokernel:targetCutRank-B.length};
}

function raw(v){
 return nodes.flatMap(j=>row(v.slice(j.x,j.x+j.h),big(types[j.a].M[2]),types[j.a].n));
}
const T=table.X.I, Y=coords(T,n), C=J.I.map(Y);
const H=echelon(C,T.length);
const rankI=H.piv.length; assert.equal(rankI,40);
const short=s=>{
 const a=zz(T.length);a[s]=1n;
 for(let r=rankI-1;r>=0;r--){
  const v=H.rows[r],j=H.piv[r],x=-dot(v,a);
  for(let k=j+1;k<a.length;k++)a[k]*=v[j];
  a[j]=x;
  const g=a.reduce(gcd,0n);
  if(g>1n)for(let k=j;k<a.length;k++)a[k]/=g;
 }
 for(const v of C)assert.equal(dot(v,a),0n);
 return a;
};
const options=Array.from({length:T.length},(_,i)=>i).filter(i=>!H.piv.includes(i)).map(short).map(a=>{
 const g=a.reduce(gcd,0n); return a.map(x=>x/g);
}).sort((a,b)=>sparse(a).length-sparse(b).length);
assert(options.length);
const detector=options[0], by=herm(detector.map(v=>[v]),1,true);assert.equal(by.B[0][0],1n);
const w=by.up[0], loc=raw(row(w,T,n));
function locIdx(rawIndex){let o=0;for(const [i,j]of nodes.entries()){const len=types[j.a].n;if(rawIndex<o+len)return [i,rawIndex-o];o+=len;}throw Error("not a raw coordinate");}
assert.equal(dot(detector,w),1n);
report.I.witness={raw:sparse(loc).map(([k,x])=>[locIdx(k),x]),liftedXICutCoordinates:sparse(w),detectorInCheckerXICutCoordinates:sparse(detector)};

function minor(A,n,p){
 let O=A.map((v,id)=>[v.map(x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p))),id]).filter(([v])=>v.some(Boolean));
 const M=[],R=[];let r=0;
 for(let j=0;j<n&&r<O.length;j++){
  const h=O.findIndex(([v],i)=>i>=r&&v[j]);if(h<0)continue;
  [O[h],O[r]]=[O[r],O[h]];M.push(j);R.push(O[r][1]);
  const u=O[r][0];let inv=1;while(inv*u[j]%p!==1)inv++;
  for(let i=r+1;i<O.length;i++){
   const v=O[i][0];if(!v[j])continue;const c=v[j]*inv%p;
   for(let k=j;k<n;k++)v[k]=((v[k]-c*u[k])%p+p)%p;
  }r++;
 }
 const B=R.map(i=>M.map(j=>A[i][j]));
 let ov=1n,sgn=1n;
 for(let j=0;j<r-1;j++){
  const i=B.findIndex((v,i)=>i>=j&&v[j]);if(i<0)throw Error("modular pivot chose singular minor");
  if(i!==j){[B[i],B[j]]=[B[j],B[i]];sgn=-sgn;}
  const a=B[j][j];
  for(let i=j+1;i<r;i++){
   const c=B[i][j];
   for(let k=j+1;k<r;k++){
    const num=a*B[i][k]-c*B[j][k];
    assert.equal(num%ov,0n,"nonintegral Bareiss step");
    B[i][k]=num/ov;
   }
   B[i][j]=0n;
  }
  ov=a;
 }
 return {p,rank:r,det:String(r?sgn*B[r-1][r-1]:1n)};
}
for(const [A,B] of [["U","W"],["W","U"]]){
 const C=rows(J[A],rhs.X[B],n), count=rank(C,J[A].length);
 const minors=[], modulo=[];let common=0n;
 for(const p of [2,3,5,7,11,13,17,19,23,29,31]){
  const m=minor(C,J[A].length,p);if(m.rank===count){minors.push(m);common=gcd(common,BigInt(m.det));}
  else modulo.push({p,rank:m.rank});
  if(common===1n)break;
 }
 mixed[A+"sourceImageMeet"+B+"targetCut"]={rank:J[A].length-count,freeOverJ_I:J[A].length-count-40,primitiveMixedSum:common===1n,commonMinorDivisor:String(common),minors,modulo};
}
assert.deepEqual(frozenRowChecks,{U:90,W:162,I:40});
assert.deepEqual([report.U.freeCokernel,report.W.freeCokernel,report.I.freeCokernel],[38,6,26]);
assert.deepEqual(Object.values(mixed).map(x=>[x.rank,x.commonMinorDivisor]),[[40,"1"],[66,"1"]]);
assert.deepEqual(Object.values(mixed).map(x=>x.minors.map(y=>y.det)),[["-3","-4"],["-25","25","4"]]);
console.log(JSON.stringify({report,frozenRowChecks,endpointSums,slotCutRanks:allSlots,mixed},null,2));