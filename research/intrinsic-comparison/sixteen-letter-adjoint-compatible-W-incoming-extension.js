#!/usr/bin/env node
"use strict";
function run(core, CP,E,D,data,scalar,source12,source3){
const get=Function("return "+core.slice(core.indexOf("function audit"),core.indexOf("let peak=0n;"))+
 "return {T,G,M,H,order,mate,trace,oldCover};\n}")();
const R=get(CP,E,D,data);
const ck=(b,s)=>{if(!b)throw Error(s)},rng=n=>Array.from({length:n},(_,i)=>i);
const z=(r,c=r)=>rng(r).map(()=>Array(c).fill(0n)), one=n=>z(n).map((u,i)=>(u[i]=1n,u));
const dot=(u,v)=>u.reduce((a,x,i)=>x?a+x*v[i]:a,0n);
const tr=A=>rng(A[0].length).map(j=>A.map(u=>u[j]));
function plus(a,b,t){for(let j=0;j<a.length;j++)if(b[j])a[j]+=t*b[j];}
function prod(u,B){const w=Array(B[0].length).fill(0n);for(let i=0;i<u.length;i++)if(u[i])plus(w,B[i],u[i]);return w}
const mm=(A,B)=>A.map(u=>prod(u,B)), eq=(A,B)=>A.length===B.length&&A.every((u,i)=>u.length===B[i].length&&u.every((x,j)=>x===B[i][j]));
const no=A=>A.every(u=>u.every(x=>!x)), minus=(A,B)=>A.map((v,i)=>v.map((x,j)=>x-B[i][j]));
const neg=A=>A.map(v=>v.map(x=>-x)), dim=A=>A.length;
function units(A,n,aug=null){
 const B=A.map(u=>[...u]), J=rng(n);let k=0;
 for(;k<n&&k<B.length;k++){
  let h=-1,b=-1;
  for(let i=k;i<B.length&&h<0;i++)for(let j=k;j<n;j++)
   if(B[i][j]===1n||B[i][j]===-1n){h=i;b=j;break}
  if(h<0){ck(B.slice(k).every(u=>u.slice(k).every(x=>!x)),"nonunit residual");break}
  [B[h],B[k]]=[B[k],B[h]];
  if(aug)[aug[h],aug[k]]=[aug[k],aug[h]];
  if(b!==k){for(const u of B)[u[b],u[k]]=[u[k],u[b]];[J[b],J[k]]=[J[k],J[b]];}
  if(B[k][k]===-1n){B[k]=B[k].map(x=>-x);if(aug)aug[k]=aug[k].map(x=>-x);}
  for(let i=k+1;i<B.length;i++)if(B[i][k]){
   const s=-B[i][k];plus(B[i],B[k],s);if(aug)plus(aug[i],aug[k],s);
  }
 }
 return {B,J,k};
}
function nullspace(A,n){
 const {B,J,k}=units(A,n), K=[];
 for(let h=k;h<n;h++){
  const u=Array(n).fill(0n),v=Array(n).fill(0n);u[h]=1n;
  for(let i=k-1;i>=0;i--)u[i]=-dot(u,B[i]);
  J.forEach((j,i)=>v[j]=u[i]);ck(A.every(w=>!dot(w,v)),"relative unit nullspace");
  K.push(v);
 }
 return K;
}
function coords(A,n){
 const U=one(A.length),{B,J,k}=units(A,n,U);
 ck(k===A.length,"dependent marked basis");
 return v=>{const a=J.map(j=>v[j]),c=Array(A.length).fill(0n);
  for(let i=0;i<k;i++){let x=a[i];if(x){plus(a,B[i],-x);plus(c,U[i],x);}}
  ck(a.every(x=>!x),"escape from literal receiving span");return c;};
}
function sums(A,n){const q=smith(A,n);ck(q.every(x=>x==="1"),"literal row lattice is not primitive: "+q.filter(x=>x!=="1"));return q.length;}
function basis(A,n){const {B,J,k}=units(A,n);return B.slice(0,k).map(v=>{const u=Array(n).fill(0n);J.forEach((j,i)=>u[j]=v[i]);return u;});}
function rel(T,F,n){T=basis(T,n);return T.length?nullspace(F.map(f=>T.map(v=>dot(v,f))),T.length).map(v=>prod(v,T)):[];}
const annih=(T,V)=>V.flatMap(l=>T[l]);
const g=(F,l)=>F.reduce((s,x,i)=>s^(l&(1<<i)?x:0),0), par=x=>{let b=0;for(;x;x&=x-1)b^=1;return b;};
const H=rng(8).slice(1), L=rng(16).slice(1), v8=one(8), I=[1,2,4,8];
const v=(x)=>rng(8).map(y=>y?BigInt(-par(x&y)):1n);
function cut(l,s){
 if(l<8) return rng(8).filter(i=>par(l&i)===(s?0:1)).map(i=>v8[i]);
 return s?H.map(y=>v8[y].map((x,i)=>i?x:BigInt(par((l&7)&y)))):[v(l&7)];
}
const kron=(A,B)=>A.flatMap(v=>B.map(w=>v.flatMap(x=>w.map(y=>x*y))));
function ormark(l,s){
 const A=cut(l,s);if(s)return kron(A,A);
 return kron(A,v8).concat(kron(v8,A));
}
function combhead(l,h){
 const j=h&7,c=BigInt(+(!!(h&8))), s=2n*c-1n;
 if(l>=8)return rng(8).map(i=>v(l&7).map(x=>x*(i===0?c:i===j?s:0n)));
 return [H.reduce((w,i)=>par(l&i)?(plus(w,v8[i],c),w):w,Array(8).fill(0n)),
         ...H.map(i=>par(l&i)?v8[i]:v8[i^j].map(x=>s*x))];
}
const head=(F,h)=>combhead(g(F,h),L.find(r=>I.every(x=>par(r&g(F,x))===(x===h?1:0))));
function orbase(F,s){
 const Q=I.slice(0,3).map(h=>{
  const B=minus(v8,head(F,h)), q=kron(B,B);return s?tr(q):minus(one(64),q);
 });
 return {Q,marks:Object.fromEntries(L.map(l=>[l,ormark(g(F,l),s)])),
  ann:Object.fromEntries(L.map(l=>[l,ormark(g(F,l),!s)])),i:64};
}
const {T,G,M,order,mate}=R, S=order.map(a=>({Q:G[a],marks:M[a],ann:M[a^1],i:T[a].n})), K=[1,4,5,8,9,12,13], U=[1,5,13], W=[4,9,12], I0=U.concat(W);
const OR3=[8,9,2,4], OR12=[1,2,8,12], Pa=rng(16).map(i=>S[i].marks[3]), Xa=rng(16).map(i=>S[i].marks[2]);
const Pu=Pa.map((a,i)=>rel(a,annih(S[i].ann,U),S[i].i)), Xu=Xa.map((a,i)=>rel(a,annih(S[i].ann,U),S[i].i)),
 Pw=Pa.map((a,i)=>rel(a,annih(S[i].ann,W),S[i].i)), Xw=Xa.map((a,i)=>rel(a,annih(S[i].ann,W),S[i].i));
const prefix=A=>A.map((_,i)=>A.slice(0,i).reduce((s,u)=>s+u.length,0));
const Pi=Pa.map((a,i)=>rel(a,annih(S[i].ann,I0),S[i].i)), Xi=Xa.map((a,i)=>rel(a,annih(S[i].ann,I0),S[i].i));
const ip=prefix(Pa), ix=prefix(Xa), iw=prefix(Xw), iu=prefix(Xu), ii=prefix(Xi);
const ct=(i,A,B)=>coords(B[i],S[i].i)(A);
const pad=(a,n,i)=>Array(i).fill(0n).concat(a,Array(n-i-a.length).fill(0n));
const A=z(456); // Actual full diagonal unit P_S -> X_S, no quotient basis is imported.
for(const [i,t] of S.entries())for(let j=0;j<16;j++){
 const B=R.H.get(i*16+j), F=i===j?B?minus(t.Q[1],neg(B)):t.Q[1]:B;
 if(F){const C=coords(Xa[j],S[j].i),B0=mm(Pa[i],F).map(C);
  for(let k=0;k<B0.length;k++)plus(A[ip[i]+k],pad(B0[k],456,ix[j]),1n);}
}
const uX=128,wX=168,pU=90,pW=162;
const sum=A=>A.reduce((s,v)=>s+v.length,0);
ck([sum(Pu),sum(Xu),sum(Pw),sum(Xw)].join()==="90,128,162,168","literal relative source or target sizes");
function fixed(P,XX,ii,n){
 const C=XX.map((v,i)=>coords(v,S[i].i));
 return P.flatMap((rows,i)=>rows.map(v=>{
  const p=pad(ct(i,v,Pa),456,ip[i]), y=prod(p,A);
  return Xa.flatMap((x,j)=>C[j](x.length?prod(y.slice(ix[j],ix[j]+x.length),x):Array(S[j].i).fill(0n)));
 }));
}
const fu=fixed(Pu,Xu,iu,uX),fw=fixed(Pw,Xw,iw,wX),fi=fixed(Pi,Xi,ii,66);
ck(sum(Pi)===40&&sum(Xi)===66&&sums(fi,66)===40,"wrong common meet source or target sizes");
ck(sums(fu,uX)===pU&&sums(fw,wX)===pW,"fixed relative image without unit splitting");
const fit=(v,i,V,n,o)=>pad(ct(i,v,V),n,o[i]);
function ext(B, donor, i, N){
 const V=S[i], C=donor, D=B; // donor and mate carry actual literal and contragredient marks.
 ck(no(mm(C.Q[1],N))&&eq(mm(N,V.Q[1]),N),"strict incoming head");
 for(const h of [0,2])ck(eq(mm(C.Q[h],N),mm(N,V.Q[h])),"actual incoming companion");
 let carries=0;
 for(const l of K)for(const v of mm(C.marks[l],N))for(const a of V.ann[l]){
  ck(!dot(v,a),"incoming actual K carry");carries++;
 }
 const F=neg(tr(N)),Z=S[mate[i]];
 ck(no(mm(Z.Q[1],F))&&eq(mm(F,D.Q[1]),F),"strict outgoing head");
 for(const h of [0,2])ck(eq(mm(Z.Q[h],F),mm(F,D.Q[h])),"actual outgoing companion");
 for(const l of K)for(const v of mm(Z.marks[l],F))for(const a of D.ann[l]){
  ck(!dot(v,a),"outgoing actual K carry");carries++;
 }
 return carries;
}
const scalarbase=(excluded,s)=>{
 const m=l=>+(excluded.includes(l)===!!s);
 return {Q:I.slice(0,3).map(l=>[[BigInt(m(l))]]),marks:Object.fromEntries(L.map(l=>[l,m(l)?[[1n]]:[]])),ann:Object.fromEntries(L.map(l=>[l,m(l)?[]:[[1n]]]))};
};
const sparse=(n,items)=>{let r=Array(n).fill(0n);for(const [i,v] of items)r[i]=BigInt(v);return r;};
const addOr=(certificate,frame,i)=>{
 const L=certificate.infos[order[i]===1?0:1], N=z(64,S[i].i);
 for(const [a,s] of L.rows)N[a]=sparse(S[i].i,s);
 const CP=orbase(frame,0), CD=orbase(frame,1);
 return {C:CP,D:CD,N,i,ui:rel(CP.marks[3],annih(CP.ann,U),64),
  wi:rel(CP.marks[3],annih(CP.ann,W),64), wout:rel(CD.marks[2],annih(CD.ann,W),64), uout:rel(CD.marks[2],annih(CD.ann,U),64)};
};
let rawChecks=0,groups={old:[],new:[]};
const charges=new Map();
for(const [,j] of scalar.picked){const k=scalar.occ[j].excluded.join();charges.set(k,(charges.get(k)??0)+1);}
charges.set("3,9",1);
ck([...charges.keys()].sort().join(";")==="2,10;2,12;2,6;2,9;3,9","unexpected scalar sources");
const mask=v=>L.reduce((s,l)=>s+(v(l)?(1<<(l-1)):0),0), usedMask=new Set();
for(const s of [S[0],S[4]])for(let j=16;j<44;j++)usedMask.add(mask(l=>s.marks[l].some(u=>u[j]!==0n)));
for(const [k,v] of charges){
 const u=k.split(",").map(Number), a=mask(l=>u.includes(l)), b=32767^a;
 ck(!usedMask.has(a)&&!usedMask.has(b)&&4*28541*v<1396800,"insufficient original separate signed scalar reserve");
}
ck([...charges.values()].reduce((s,x)=>s+x,0)===38,"retuned scalar counts");
for(const [i,j,sp] of scalar.picked){
 const excluded=scalar.occ[j].excluded,C=scalarbase(excluded,0),D=scalarbase(excluded,1),
  n=[sparse(S[i].i,sp)];
 const w=[3,...W].every(l=>!excluded.includes(l)),u=[3,...U].every(l=>!excluded.includes(l));
 ck(u,"retuned scalar incoming not on actual U");
 rawChecks+=ext(D,C,i,n);groups.old.push({C,D,N:n,i,ui:[[1n]],wi:w?[[1n]]:[],wout:[],uout:[]});
}
{
 // e74 bridge is S J-negative → dense signed scalar. Store its actual inverse-adjoint as the incoming block.
 const i=mate[15],C=scalarbase([3,9],1),D=scalarbase([3,9],0),N=[sparse(S[i].i,[[74,-1]])];
 rawChecks+=ext(D,C,i,N);groups.old.push({C,D,N,i,ui:[],wi:[],wout:[],uout:[]});
}
for(const i of [4,5,6,7,10,11]){
 const o=addOr(source12,OR12,i),p=addOr(source3,OR3,i);
 ck(o.ui.length===2&&o.wi.length===0&&p.ui.length===0&&p.wi.length===2,"wrong literal OR relative source basis");
 for(const [q,rs] of [[o,groups.old],[p,groups.new]]){rawChecks+=ext(q.D,q.C,i,q.N);rs.push(q);}
}
function tested(rs,type){
 const V=type==="u"?Xu:type==="w"?Xw:Xi,N=type==="u"?uX:type==="w"?wX:66,J=type==="u"?iu:type==="w"?iw:ii;
 return rs.flatMap(x=>{
  const ins=type!=="i"?x[type+"i"]:rel(x.C.marks[3],annih(x.C.ann,I0),x.N.length);
  return mm(ins,x.N).map(v=>fit(v,x.i,V,N,J));
 });
}
const uo=tested(groups.old,"u"),un=tested(groups.new,"u"),wo=tested(groups.old,"w"),wn=tested(groups.new,"w");
const Ufull=sums(fu.concat(uo,un),uX), Wold=sums(fw.concat(wo),wX), Wfull=sums(fw.concat(wo,wn),wX);
const Iold=sums(fi.concat(tested(groups.old,"i")),66), Inew=sums(fi.concat(tested(groups.old,"i"),tested(groups.new,"i")),66);
ck(Ufull===128&&Wold===162&&Wfull===168&&un.length===0&&Iold===64&&Inew===64,"actual relative simultaneous incoming ranks");

function smith(A,n){
 const R=A.map(r=>[...r]), m=R.length,out=[];
 for(let k=0;k<Math.min(n,m);k++){
  let h=-1,b=-1,best=0n;
  for(let i=k;i<m&&best!==1n;i++)for(let j=k;j<n;j++)if(R[i][j]){
   const v=R[i][j]<0n?-R[i][j]:R[i][j];if(!best||v<best){h=i;b=j;best=v;}if(best===1n)break;
  }
  if(h<0)break;
  const sw=(i,j)=>{if(i!==j)[R[i],R[j]]=[R[j],R[i]]};
  const sc=(i,j)=>{if(i!==j)for(const r of R)[r[i],r[j]]=[r[j],r[i]]};
  sw(h,k);sc(b,k);
  for(;;){
   let go=false;
   for(let i=k+1;i<m;i++)if(R[i][k]){
    const q=R[i][k]/R[k][k];plus(R[i],R[k],-q);
    if(R[i][k]){sw(i,k);go=true;break;}
   }
   if(go)continue;
   for(let j=k+1;j<n;j++)if(R[k][j]){
    const q=R[k][j]/R[k][k];for(const u of R)u[j]-=q*u[k];
    if(R[k][j]){sc(j,k);go=true;break;}
   }
   if(go)continue;
   let bad=-1;
   for(let i=k+1;i<m&&bad<0;i++)for(let j=k+1;j<n;j++)if(R[i][j]%R[k][k]){bad=i;break;}
   if(bad>=0){plus(R[k],R[bad],1n);continue;}
   out.push(String(R[k][k]<0n?-R[k][k]:R[k][k]));break;
  }
 }
 return out;
}
function squareCoord(A){
 const n=A.length, AT=tr(A), cache=[];
 const primes=[1000003,1000033,1000037,1000039,1000081,1000099,1000117,1000121,1000133,1000151,1000159,1000171];
 const mod=(a,p)=>(a%=p)<0?a+p:a;
 function check(p){for(let q=2;q*q<=p;q++)if(p%q===0)return false;return true;}
 function inverse(x,p){let a=1,b=0,y=p;while(y){const q=Math.floor(x/y);[x,y]=[y,x%y];[a,b]=[b,a-q*b];}
  ck(x===1,"nonunit finite pivot");return mod(a,p);}
 function prepare(p){
  ck(check(p),"matrix solve needs a verified prime");
  const x=BigInt(p), T=AT.map(r=>Int32Array.from(r,a=>mod(Number(a%x),p))), V=rng(n), P=Array(n).fill(0);
  for(let k=0;k<n;k++){
   let i=k;while(i<n&&!T[i][k])i++;ck(i<n,"singular fixed S map residue");
   [T[i],T[k]]=[T[k],T[i]];[V[i],V[k]]=[V[k],V[i]];P[k]=inverse(T[k][k],p);
   for(let i=k+1;i<n;i++)if(T[i][k]){
    const q=T[i][k]=mod(T[i][k]*P[k],p);
    for(let j=k+1;j<n;j++)if(T[k][j])T[i][j]=mod(T[i][j]-q*T[k][j],p);
   }
  }
  return y=>{
   const r=Int32Array.from(V,i=>mod(Number(y[i]%x),p));
   for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(T[i][j])r[i]=mod(r[i]-T[i][j]*r[j],p);
   for(let i=n-1;i>=0;i--){
    for(let j=i+1;j<n;j++)if(T[i][j])r[i]=mod(r[i]-T[i][j]*r[j],p);
    r[i]=mod(r[i]*P[i],p);
   }
   return r;
  };
 }
 return y=>{
  let Q=1n,z=Array(n).fill(0n);
  for(const [i,p] of primes.entries()){
   const P=BigInt(p);
   if(!cache[i])cache[i]=prepare(p);
   const v=cache[i](y), inv=inverse(Number(Q%P),p);
   z=z.map((a,j)=>a+Q*BigInt(mod((v[j]-Number(a%P))*inv,p)));Q*=P;
   const ans=z.map(a=>a*2n>Q?a-Q:a);
   // Exact reconstruction check: CRT is acceleration, not a modular rank witness.
   if(eq([prod(ans,A)],[y]))return ans;
  }
  throw Error("not enough finite solve moduli for exact reconstructed preimage");
 };
}
const CA=squareCoord(A);
const preCache=new Map();
function eta(XX,V,rs){
 if(!preCache.has(XX))preCache.set(XX,XX.flatMap((rows,i)=>rows.map(v=>{
  const y=pad(ct(i,v,Xa),456,ix[i]), x=CA(y);ck(eq([prod(x,A)],[y]),"wrong exact full inverse on actual relative mark");
  return Pa.map((u,j)=>u.length?prod(x.slice(ip[j],ip[j]+u.length),u):Array(S[j].i).fill(0n));
 })));
 const pre=preCache.get(XX);
 return rs.flatMap(({C,D,N,i})=>{
  const d=N.length, Z=nullspace(annih(C.marks,V),d);
  const SZ=nullspace(Z,d);
  // Ranks and primitivity of all raw annihilator equations retain the residue-level quotient.
  ck(sums(annih(C.marks,V),d)===SZ.length,"actual true dual cut has wrong sum lattice");
  const Xd=rel(D.marks[2],annih(D.ann,V),d);
  ck(sums(annih(C.marks,V).concat(C.marks[2]),d)===d-Xd.length,"actual dual target pairing is not saturated");
  const Y=mm(SZ,N);
  return Y.map(v=>pre.map(p=>dot(p[mate[i]],v)));
 });
}
const uw=eta(Xu,U,groups.old), uwnew=eta(Xu,U,groups.new),
 ww=eta(Xw,W,groups.old),wwnew=eta(Xw,W,groups.new);
const sv=[smith(uw,128),smith(uw.concat(uwnew),128),smith(uwnew,128),smith(ww,168),smith(ww.concat(wwnew),168)];
const unit=n=>Array(n).fill("1");
ck(sv[0].join()===unit(8).concat("2","2").join()&&sv[1].join()===unit(10).concat("2").join()&&sv[2].join()===unit(5).concat("24").join(),"actual U-out primitive/obstruction profile "+JSON.stringify(sv));
ck(sv[3].join()===unit(6).join()&&sv[4].join()===unit(6).join()&&no(wwnew),"actual W-out primitive comparison changed on added normal3");

const bm=n=>I.reduce((x,h)=>x^(g(n,h)&8?h:0),0), vs=new Set(), old=[[1,2,8,12],[8,9,2,4]], orb=[], oldDo=[];
for(const a of H)for(const b of H)if(a!==b)for(const c of H)if(![a,b,a^b].includes(c))for(let t=0;t<8;t++){
 const F=[a,b,c,8|t], Ch=[v(t),...H.map(y=>{
  const k=H.find(z=>[1,2,4].every(x=>par(x&y)===par(g(F,x)&z)));
  return v8[k].map(x=>par(t&k)?-x:x);
 })];
 for(const [i,A] of old.entries()){
  const B=A.map(x=>g(F,x));ck(bm(B)===[12,3][i],"left map changed physical normal");
  ck(!vs.has(B.join()),"double used original OR chart");vs.add(B.join());
  for(const l of L)for(const w of cut(g(A,l),0))ck(cut(g(B,l),1).every(u=>!dot(prod(w,Ch),u)),"wrong physical transported mark");
  for(const h of [1,2,4])ck(eq(mm(head(A,h),Ch),mm(Ch,head(B,h))),"wrong physical transported companion");
  (i===0?oldDo:orb).push(B);
 }
}
ck(vs.size===2688&&orb.length===24*56&&oldDo.length===24*56,"signed stock coverage");
ck(56n*19520n===1093120n&&1093120n>998935n,"insufficient calibrated stock per sign and normal");
return {fixedQuarterDimensions:[456,456],rawChecks,oldU:iU(Ufull,pU),newW:iU(Wfull,pW),oldW:iU(Wold,pW),
 commonMeetIn:Inew-40,outgoingSmith:sv,scalarChargesPerQuarter:[...charges],stocks:[orb.length,oldDo.length],equalPerGroupUsedFraction:"998935/1093120",groupsPerSignPerFamily:24,physicalCoverage:R.oldCover.chartsPerSign};
function iU(a,b){return a-b}
}
if(typeof process!=="undefined"&&process.argv[1]&&require.main===module){
 const fs=require("fs"), u=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
 console.log(JSON.stringify(run(...u.slice(0,4),...u.slice(4).map(JSON.parse)),null,2));
}
