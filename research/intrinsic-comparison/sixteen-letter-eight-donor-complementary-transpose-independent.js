#!/usr/bin/env node
"use strict";
// Usage: node independent-check.js original-integral-isomorphism.js raw-E-source.js raw-clean-source.js compact-self-complement-data.json
// The three primary JS files are respectively Git blobs dfbe80c573a644af2c185ce8eb7a427c40172530, 5bfdcda3130ace3ce3671444882e0fb5add23fe7, 4f8479776deb26dcb086e4b751b2b1c1ad38b71a.
// This proof uses raw original seed coefficient enumeration, but not the candidate's checker or its quotient coordinates.
// Independent raw P3 -> X2 determinant check in both full q4 eigenspaces.
// Raw mode enumeration only is read from the pinned original CP409 seed code.
function audit(CP,E,D,data) {
const end=CP.indexOf('const fs=require("node:fs"),Esource=');
if(end<0) throw Error("wrong original CP409 source");
const original=Function("E","D",CP.slice(0,end)+
  "\nreturn {w:integralWitness(E,D,'coefficients',true),g:intTypes(E,D),gen:integerRaw,"+
  "oldSigns:gaugeSigns(E,D), oldCover:fourfoldPhysical(E,D), basisBuild: getRaw};")(E,D);
const {w,g,gen,oldSigns,oldCover}=original,T=g.T;
const assert=(c,s)=>{if(!c)throw Error(s)}, ids=n=>Array.from({length:n},(_,i)=>i);
const z=(r,c=r)=>ids(r).map(()=>Array(c).fill(0n)), one=n=>ids(n).map(i=>ids(n).map(j=>i===j?1n:0n));
const big=A=>A.map(r=>r.map(BigInt));
function prod(v,M){const w=Array(M[0].length).fill(0n);for(let i=0;i<v.length;i++)if(v[i])for(let j=0;j<w.length;j++)if(M[i][j])w[j]+=v[i]*M[i][j];return w}
const mm=(U,V)=>U.map(u=>prod(u,V)), same=(A,B)=>A.length===B.length&&A.every((u,i)=>u.length===B[i].length&&u.every((x,j)=>x===B[i][j])),
 zero=A=>A.every(u=>u.every(x=>!x)), transpose=A=>ids(A[0].length).map(j=>A.map(r=>r[j])),
 dual=A=>transpose(A).map((u,i)=>u.map((x,j)=>BigInt(i===j)-x)), neg=A=>A.map(u=>u.map(x=>-x));
const dot=(a,b)=>{let r=0n;for(let i=0;i<a.length;i++)if(a[i]&&b[i])r+=a[i]*b[i];return r};
function scaledAdd(v,w,c){for(let j=0;j<v.length;j++)if(w[j])v[j]+=c*w[j]}
function reduce(A,n,track=false){
 const B=A.map(u=>[...u]), U=track?one(B.length):null,P=[];let k=0;
 function swap(i,j){[B[i],B[j]]=[B[j],B[i]];if(U)[U[i],U[j]]=[U[j],U[i]]}
 for(let j=0;j<n&&k<B.length;j++){
  const i=B.findIndex((u,i)=>i>=k&&u[j]);if(i<0)continue;swap(i,k);
  for(let i=k+1;i<B.length;i++)while(B[i][j]){
   const q=B[i][j]/B[k][j];scaledAdd(B[i],B[k],-q);
   if(U)scaledAdd(U[i],U[k],-q);
   if(B[i][j])swap(i,k);
  }
  if(B[k][j]<0n){B[k]=B[k].map(a=>-a);if(U)U[k]=U[k].map(a=>-a)}
  P.push(j);k++;
 }
 return {B:B.slice(0,k),U,P};
}
function coord(A,n){
 if(A.length===0)return u=>{assert(zero([u]),"left empty literal target");return []};
 const a=reduce(A,n,true);assert(a.P.length===A.length,"dependent literal basis");
 return u=>{
  const v=[...u],c=Array(A.length).fill(0n);
  for(let i=0;i<a.P.length;i++){
   const j=a.P[i],q=a.B[i][j];assert(v[j]%q===0n,"not in literal integral span");
   const d=v[j]/q; if(d){scaledAdd(v,a.B[i],-d);scaledAdd(c,a.U[i],d)}
  }
  assert(zero([v]),"not in literal span");return c;
 };
}
function unitFrontDet(A){
 let s=1n;const M=A.map(r=>[...r]),n=M.length;let k=0;
 for(;k<n;k++){
  let a=-1,b=-1;
  for(let i=k;i<n&&a<0;i++)for(let j=k;j<n;j++)
   if(M[i][j]===1n||M[i][j]===-1n){a=i;b=j;break}
  if(a<0)break;
  if(a!==k){[M[a],M[k]]=[M[k],M[a]];s=-s;}
  if(b!==k){for(const r of M)[r[b],r[k]]=[r[k],r[b]];s=-s}
  const q=M[k][k];s*=q;
  for(let i=k+1;i<n;i++)if(M[i][k]) {
   const c=-M[i][k]*q;M[i][k]=0n; for(let j=k+1;j<n;j++)if(M[k][j])M[i][j]+=c*M[k][j];
  }
 }
 if(k===n)return [s,k];
 const N=M.slice(k).map(r=>r.slice(k)),d=N.length;
 let p=1n;
 for(let a=0;a<d-1;a++){
  let i=a;while(i<d&&!N[i][a])i++;
  if(i===d)return [0n,k];
  if(i!==a){[N[a],N[i]]=[N[i],N[a]];s=-s}
  const q=N[a][a];
  for(let i=a+1;i<d;i++)for(let j=a+1;j<d;j++){
   const v=q*N[i][j]-N[i][a]*N[a][j];
   assert(v%p===0n,"bad exact residual division");N[i][j]=v/p;
  }
  for(let i=a+1;i<d;i++)N[i][a]=0n;
  p=q;
 }
 return [s*N[d-1][d-1],k];
}
const K=[1,4,5,8,9,12,13], G=T.map(a=>a.Q.map(big)), M=T.map(a=>Object.fromEntries(ids(15).map(l=>[l+1,big(a.M[l+1])]))),
 AN=T.map(a=>Object.fromEntries(ids(15).map(l=>[l+1,big(a.A[l+1])]))), idsN=T.map(a=>one(a.n));
const order=w.weights.flatMap((n,i)=>Array(n).fill(i));
assert(order.join()==="0,0,0,0,1,1,1,1,2,2,3,3,4,5,6,7"&&w.selection.length===210,"wrong raw normalized order");
const mate=[4,5,6,7,0,1,2,3,10,11,8,9,13,12,15,14];
assert(mate.every((j,i)=>order[j]===(order[i]^1)&&mate[j]===i),"wrong signed physical pairing");
let originalPairs=0;
for(let a=0;a<T.length;a++){
 const n=T[a].n,b=a^1;
 assert(n===T[b].n&&G[a].every((Q,h)=>same(dual(Q),G[b][h])),"not true complementary transpose");
 for(let l=1;l<=15;l++){
  const A=M[a][l],B=M[b][l];
  assert(same(AN[a][l],B)&&A.length+B.length===n,"original dual rank or marked matrix mismatch");
  assert(A.every(u=>B.every(v=>!dot(u,v))),"nonorthogonal true dual mark");
  const aa=coord(A,n);
  assert(A.every((u,i)=>aa(u)[i]===1n),"marked basis failed full coordinate round trip");
  originalPairs+=A.length*B.length;
 }
}
const H=new Map(), key=(i,j)=>i*16+j;
function put(i,j,D,c=1n){
 const k=key(i,j);if(!H.has(k))H.set(k,z(T[order[i]].n,T[order[j]].n));
 const A=H.get(k);for(let p=0;p<D.length;p++)scaledAdd(A[p],D[p],c);
}
function anti(i,j,D){put(i,j,D); put(mate[j],mate[i],transpose(D),-1n)}
const R=gen(T), caches=new Map();
function sourceArrow(i,j,C){
 const a=order[i],b=order[j],k=a*8+b;
 if(!caches.has(k))caches.set(k,R.system(a,b).J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)]))));
 const D=z(T[a].n,T[b].n),m=caches.get(k);
 for(const [h,cv] of C){const [f,v]=m[h], c=BigInt(cv);for(let p=0;p<f.length;p++)if(f[p])scaledAdd(D[p],v,c*f[p])}
 return D;
}
assert(data.J.length===112&&new Set(data.J).size===112,"incorrect antisymmetric raw seed indices");
for(const r of data.J){const [i,j,C]=w.selection[r];anti(i,j,sourceArrow(i,j,C))}
function sumV(A,B){return A.map((u,i)=>u.map((x,j)=>x+B[i][j]))}
function sectorData(l){
 return T.map((a,i)=>[0,1].map(h=>{
  const F=h?G[i][2]:sumV(idsN[i],neg(G[i][2]));
  const E=mm(M[i][l],F),B=reduce(E,a.n).B;
  const V=coord(B,a.n);
  for(const u of E)V(u);
  return B;
 }));
}
const source=sectorData(3), target=sectorData(2),
 XC=T.map((a,i)=>coord([...target[i][0],...target[i][1]],a.n)),
 blockAt=(i,h)=>order.slice(0,i).reduce((a,c)=>a+source[c][h].length,0),
 colAt=(i,h)=>order.slice(0,i).reduce((a,c)=>a+target[c][h].length,0);
const PD=[0,1].map(h=>blockAt(order.length,h)),XD=[0,1].map(h=>colAt(order.length,h));
assert(PD.join()===XD.join()&&PD[0]+PD[1]===456,"wrong raw fourth-eigenspace ranks");
function compare4(h){
 const B=z(PD[h]);
 for(let i=0;i<16;i++){
  const a=order[i],row=blockAt(i,h),P=source[a][h];
  for(let j=0;j<16;j++){
   const h0=H.get(key(i,j)), Q=i===j? h0?sumV(h0,G[a][1]):G[a][1]:h0;
   if(!Q)continue;
   const b=order[j],col=colAt(j,h), [m0,m1]=target[b].map(w=>w.length),ini=h?m0:0,n=h?m1:m0;
   for(let p=0;p<P.length;p++){
    const c=XC[b](prod(P[p],Q));
    assert(c.slice(0,ini).every(x=>!x)&&c.slice(ini+n).every(x=>!x),"bad range, off-fourth component");
    for(let k=0;k<n;k++)B[row+p][col+k]+=c[ini+k];
   }
  }
 }
 return unitFrontDet(B);
}
const ss=()=>[0,1].map(compare4).map(([v,n])=>[String(v),n]);let trace=[ss()];
for(const step of data.steps){
 const i=step.i,a=order[i],f=Array(T[a].n).fill(0n);for(const [k,c] of step.sourceF)f[k]=BigInt(c);
 for(const [j,c,sp] of step.target){
  const b=order[j],v=Array(T[b].n).fill(0n);
  for(const [k,x]of sp)v[k]=BigInt(x)*BigInt(c)*BigInt(step.multiply);
  const F=f.map(x=>v.map(y=>x*y));
  assert(zero(mm(F,G[b][2]))&&zero(mm(G[a][2],F)),"one pencil has cross or nonzero q4 component");
  anti(i,j,F);
 }
 trace.push(ss());
}
const abs=x=>x[0]==="-"?x.slice(1):x;
const expect=[String(BigInt(data.initial)<0n?-BigInt(data.initial):BigInt(data.initial)),"49117","1"];
assert(trace.every((B,k)=>B.every(([x,unit])=>abs(x)===expect[k]&&unit>130)),"incorrect direct full-sector determinant trail");
let live=0,carries=0,strictChecks=0;
for(const [k,Q]of H){
 const i=k>>4,j=k%16,a=order[i],b=order[j];
 assert(same(Q,neg(transpose(H.get(key(mate[j],mate[i]))))),"global raw anti-adjoint failed");
 if(zero(Q))continue;
 live++;
 assert(zero(mm(G[a][1],Q))&&same(mm(Q,G[b][1]),Q),"wrong integrated strict head variation");
 for(const u of [0,2])assert(same(mm(G[a][u],Q),mm(Q,G[b][u])),"wrong exact companion commutator");
 strictChecks+=4;
 for(const l of K){
  for(const x of mm(M[a][l],Q))for(const y of M[b^1][l]){
   assert(!dot(x,y),"actual signed carried mark fails");carries++;
  }
 }
}
assert(live===166&&carries===664574,"unexpected independent raw counts");

let peak=0n;
for(let i=0;i<16;i++)for(let j=0;j<16;j++){
 const B=H.get(key(i,j)), Q=i===j?B?sumV(G[order[i]][1],B):G[order[i]][1]:B;
 if(Q)for(const w of Q)for(const x of w){const a=x<0n?-x:x;if(a>peak)peak=a}
}
const powers=[1,2,4,8], lab=ids(15).map(x=>x+1);
const ap=(f,x)=>f.reduce((y,v,i)=>((x>>i)&1)?y^v:y,0);
const reframe=(f,P)=>P.map(p=>p.map(x=>ap(f,x)));
const eqarr=(a,b)=>a.join()===b.join();
const egsrc=E.slice(0,E.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="))
 .replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
const originalE=Function(egsrc+"\nconst g=degreeOneNaturalCompanionQuartets(); return "+
 "graphQuartetOrbitClasses(1,g).allBad.map(rep=>[rep,complementaryCoordinatePacket(g,rep)]);")();
const ndsrc=D.slice(0,D.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D="));
const native=Function(ndsrc+"\nreturn degreeOneNaturalCompanionQuartets().native;")();
const orig4=original.basisBuild;
const HH=[];for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
const marks=(graphs,s,l)=>{const n=4*graphs.length;return graphs.flatMap((G,i)=>G[s?"Q":"P"][l].map(u=>{
 const a=Array(n).fill(0n);for(let j=0;j<4;j++)a[4*i+j]=BigInt(u[j]);return a
}))};
const blockGraph=(graphs,h)=>{const n=graphs.length*4;const Q=z(n);for(const [i,t]of graphs.entries())for(let j=0;j<4;j++)for(let k=0;k<4;k++)Q[4*i+j][4*i+k]=BigInt(t.E[h][j][k]);return Q};
const charts=new Set(), er=new Set(), dr=new Set();
let physCarries=0,physStrict=0,physMarks=0,physPairing=0,physArrows=0;
function transform(D,p,q,s,t){const B=z(p.length,q.length);for(let i=0;i<p.length;i++)for(let j=0;j<q.length;j++)B[p[i]][q[j]]=s[i]*t[j]*D[i][j];return B}
function move(x,p,s){const w=Array(p.length).fill(0n);for(let i=0;i<p.length;i++)w[p[i]]=s[i]*x[i];return w}
function unitRank(A,n){ // primitive witness by full unit elimination, any columns
 const B=A.map(u=>[...u]);let k=0;
 for(;k<B.length;k++){
  let a=-1,b=-1;
  for(let i=k;i<B.length&&a<0;i++)for(let j=k;j<n;j++)
   if(B[i][j]===1n||B[i][j]===-1n){a=i;b=j;break}
  if(a<0)break;
  [B[a],B[k]]=[B[k],B[a]];
  if(b!==k)for(const u of B)[u[b],u[k]]=[u[k],u[b]];
  for(let i=k+1;i<B.length;i++)if(B[i][k])scaledAdd(B[i],B[k],-B[i][k]*B[k][k]);
 }
 assert(k===A.length,"no unit primitive flag witness");
}
for(let t=0;t<T.length;t++){
 for(const l of lab)unitRank(M[t][l],T[t].n);
 unitRank(reduce([...M[t][3],...M[t][2]],T[t].n).B,T[t].n);
}
let oppositePairingDets=[];
for(let i=0;i<T.length;i+=2){
 const r=G[i][2],f=G[i+1][2],old=idsN[i],n=T[i].n;
 const V=[reduce(sumV(old,neg(r)),n).B,reduce(r,n).B], U=[reduce(sumV(old,neg(f)),n).B,reduce(f,n).B];
 for(let k=0;k<2;k++){
  assert(V[k].length===U[1-k].length&&V[k].every(v=>U[k].every(w=>!dot(v,w))),"wrong opposite fourth pairing");
  const [det]=unitFrontDet(V[k].map(v=>U[1-k].map(w=>dot(v,w))));
  assert(det===1n||det===-1n,"nonunimodular raw sector pairing");oppositePairingDets.push(String(det));
 }
}
for(const quarter of oldCover.quarters){
 const P=[],Q=[],MM=[],Ps=[];
 function onE(spec,ii,jj){
  const rep=spec.rep,a=originalE.find(([r])=>eqarr(r,rep))[1],f=spec.p,canon=g.raw.E.frames,fr=reframe(f,canon);
  assert(!er.has(rep.join()),"exceptional original placement used twice");er.add(rep.join());
  for(const x of a.frames){assert(!charts.has(x.join()),"reused original exceptional chart");charts.add(x.join())}
  const p=fr.flatMap(x=>powers.map(v=>4*a.frames.findIndex(w=>eqarr(w,x))+powers.indexOf(ap(f,v)))).concat(ids(28).map(i=>16+i));
  const sg=ids(44).map(i=>BigInt(i<16?spec.chart[i>>2]:spec.other.includes(i)?-1:1));
  assert(new Set(p).size===44&&Math.min(...p)===0&&Math.max(...p)===43,"actual exceptional morphism not unimodular");
  const physical=[0,1].map(s=>orig4(a,s));
  for (const [s,j]of [ii,jj].entries()){
   P[j]=p;Ps[j]=sg;Q[j]=physical[s].Q.map(big);MM[j]=Object.fromEntries(lab.map(l=>[l,big(physical[s].M[l])]));
   for(const k of [0,1,2])assert(same(transform(G[order[j]][k],p,p,sg,sg),Q[j][k]),"changed actual frozen exceptional signed gauge");
  }
 }
 for(const [j,s]of quarter.E0.entries())onE(s,j,j+4);
 for(const [j,s]of quarter.E1.entries())onE(s,j+8,j+10);
 function onD(spec,i,di){
  const F=reframe(spec.r,HH),a=order[i],p=reframe(spec.p,g.bases[di].frames).flatMap(x=>
    powers.map(v=>4*F.findIndex(w=>eqarr(w,x))+powers.indexOf(ap(spec.p,v))));
  assert(new Set(p).size===96&&Math.min(...p)===0&&Math.max(...p)===95,"actual clean chart not transported by a permutation");
  assert(!dr.has(spec.r.join()),"original clean orbit used twice");dr.add(spec.r.join());
  for(const x of F){assert(!charts.has(x.join()),"clean/exceptional reuse");charts.add(x.join())}
  const rd=F.map(f=>native(f)),sg=Array(96).fill(1n),n4=blockGraph(rd,4);
  for(const [k,l,x]of g.bases[di].n4)n4[p[k]][p[l]]+=BigInt(x);
  assert(same(n4,transform(G[a][2],p,p,sg,sg)),"changed physical published clean fourth gauge");
  assert(same(blockGraph(rd,2),transform(G[a][1],p,p,sg,sg)),"changed physical clean natural second gauge");
  const q1=transform(G[a][0],p,p,sg,sg); // whole-comparison transport of the installed clean first retraction
  Q[i]=[q1,blockGraph(rd,2),n4];Q[i+1]=Q[i].map(dual);
  for(const s of [0,1]){
   P[i+s]=p;Ps[i+s]=sg;MM[i+s]=Object.fromEntries(lab.map(l=>[l,marks(rd,s,l)]));
   for(const k of [0,1,2])assert(same(transform(G[order[i+s]][k],p,p,sg,sg),Q[i+s][k]),"changed frozen clean signed gauge");
  }
 }
 onD(quarter.A,12,0);onD(quarter.J,14,1);
 for(let i=0;i<16;i++){
  const m=mate[i],p=P[i],s=Ps[i];
  assert(eqarr(p,P[m])&&eqarr(s,Ps[m])&&s.every(x=>x*x===1n),"wrong physical hyperbolic transport on a signed pair");
  assert(Q[i].every((r,k)=>same(dual(r),Q[m][k])),"physical companion not complementary transpose");
  for(const l of lab){
   const A=M[order[i]][l], target=MM[i][l], B=MM[m][l];
   assert(A.length===target.length&&target.length+B.length===p.length,"wrong physical mark dimensions");
   unitRank(target,p.length);
   for(const u of A){const v=move(u,p,s);for(const w of B){assert(!dot(v,w),"transport changes an actual literal mark");physMarks++}}
  }
  physPairing+=p.length;
 }
 for(const [k,Z0]of H){
  if(zero(Z0))continue;
  const i=k>>4,j=k%16, R=transform(Z0,P[i],P[j],Ps[i],Ps[j]),A=Q[i],B=Q[j];
  physArrows++;
  assert(same(R,neg(transpose(transform(H.get(key(mate[j],mate[i])),P[mate[j]],P[mate[i]],Ps[mate[j]],Ps[mate[i]])))),"wrong transported antisymmetry");
  assert(zero(mm(A[1],R))&&same(mm(R,B[1]),R),"physical strictness fails");
  for(const v of [0,2]) assert(same(mm(A[v],R),mm(R,B[v])),"physical frozen commutator fails");
  physStrict+=4;
  for(const l of K)for(const x of mm(MM[i][l],R))for(const y of MM[mate[j]][l]){
   assert(!dot(x,y),"actual transported marked carry fails");physCarries++;
  }
 }
 }
assert(er.size===24&&dr.size===8&&charts.size===288&&physArrows===664&&physCarries===2658296&&physPairing===3648,"wrong fourfold physical scope/counts");
return {trace,PD,XD,live,carries,strictChecks,originalPairs,peak:String(peak),oppositePairingDets,physCarries,physMarks,physPairing,physStrict,physArrows,extra:er.size,donors:dr.size,charts:charts.size};

}

if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),names=process.argv.slice(2);
 if(names.length!==4)throw Error("pass original anchor checker, raw E script, raw clean script, compact data");
 const [CP,E,D,data]=names.map(n=>fs.readFileSync(n,"utf8"));
 console.log(JSON.stringify(audit(CP,E,D,JSON.parse(data)),null,2));
}
