#!/usr/bin/env node
"use strict";
// node check.js published-outgoing-anchor.js original-E.js original-clean.js original-max9.json
function source(pub,E,D,S){
 const cut=pub.indexOf('const fs=require("node:fs")');
 const Q=Function("E","D","S",pub.slice(0,cut)+"\nreturn auditSmall(E,D,S);")(E,D,S);
 const a=(x,s)=>{if(!x)throw Error(s)}, v=n=>Array.from({length:n},(_,i)=>i), I=n=>v(n).map(i=>v(n).map(j=>i===j?1n:0n)),
 big=A=>A.map(u=>u.map(BigInt)), eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]), vec=n=>Array(n).fill(0n);
 function add(x,y,t=1n){for(let j=0;j<x.length;j++)if(y[j])x[j]+=t*y[j]}
 function row(u,A,n){const w=vec(n??A[0].length);for(let i=0;i<u.length;i++)if(u[i])add(w,A[i],u[i]);return w}
 const mm=(A,B,n)=>A.map(u=>row(u,B,n)), sub=(u,v)=>u.map((x,j)=>x-v[j]), subM=(A,B)=>A.map((v,i)=>sub(v,B[i])),
   tr=(A,n)=>v(n??A[0].length).map(j=>A.map(u=>u[j])), dot=(u,v)=>u.reduce((s,x,j)=>x&&v[j]?s+x*v[j]:s,0n);
 function reduce(A,n,tracking=false){
  const B=A.map(u=>[...u]),T=tracking?I(A.length):null,P=[];let k=0;
  const swap=(i,j)=>{[B[i],B[j]]=[B[j],B[i]];if(T)[T[i],T[j]]=[T[j],T[i]]};
  for(let j=0;j<n&&k<B.length;j++){
   let x=B.findIndex((r,i)=>i>=k&&(r[j]===1n||r[j]===-1n));
   if(x<0)x=B.findIndex((r,i)=>i>=k&&r[j]);if(x<0)continue;swap(k,x);
   for(let i=k+1;i<B.length;i++)while(B[i][j]){
    const q=B[i][j]/B[k][j];add(B[i],B[k],-q);if(T)add(T[i],T[k],-q);
    if(B[i][j])swap(i,k);
   }
   if(B[k][j]<0n){B[k]=B[k].map(x=>-x);if(T)T[k]=T[k].map(x=>-x);}
   P.push(j);k++;
  }
  return {r:k,B:B.slice(0,k),P,up:T?.slice(0,k),ker:T?.slice(k)};
 }
 function coords(B,n){
  const q=reduce(B,n,true);a(q.r===B.length,"nonbasis");
  return u=>{const x=[...u],out=vec(B.length);
   for(let j=0;j<q.r;j++){const k=q.P[j],b=q.B[j][k];a(x[k]%b===0n,"not in marked unit span");const c=x[k]/b;if(c){add(x,q.B[j],-c);add(out,q.up[j],c);}}
   a(x.every(z=>!z),"not in literal span");return out;
  };
 }
 const U=[1,5,13], K=[1,4,8,9,12,13], n=Q.T.map(t=>t.n), p=Q.T.map(t=>big(t.M[3])), x=Q.T.map(t=>big(t.M[2])), 
 marks=Q.T.map(t=>Object.fromEntries(v(15).map(l=>[l+1,big(t.M[l+1])]))),
 ann=Q.T.map(t=>Object.fromEntries(v(15).map(l=>[l+1,big(t.A[l+1])]))), G=Q.T.map(t=>t.Q.map(big));
 const ker=(M,n)=>reduce(M,n,true).ker;
 const rel=(t,B)=>{const F=U.flatMap(l=>ann[t][l]);return ker(mm(B,tr(F,n[t]),F.length),F.length)};
 const relX=x.map((X,t)=>rel(t,X)), relP=p.map((P,t)=>rel(t,P));
 const pc=p.map((P,t)=>coords(P,n[t])), pad=(u,j)=>vec(j).concat(u,vec(456-j-u.length));
 const wt=Q.nodes.flatMap(j=>relX[j.a].map(r=>pad(r,j.x)));
 a(wt.length===128&&Q.seed===2195225099&&Q.rawPeak[3]==="9","wrong original fixed diagonal or actual U ranks");
 const pr=wt.map(y=>{
  const z=vec(456);
  for(const H of Q.parts){
   const u=Q.nodes.flatMap(j=>row(y.slice(j.x,j.x+j.h),H.L[j.a].oldOut,H.L[j.a].oldOut[0]?.length??0));
   a(u.length===90,"wrong accepted sector inverse dimensions");const w=row(u,H.inv,90);
   for(const [i,j]of Q.nodes.entries()){
    const P=H.L[j.a].oldIn;
    if(P.length)row(w.slice(H.R[i],H.R[i]+P.length),P,j.r).forEach((w,k)=>z[j.p+k]+=w);
   }
  }
  const r=sub(y,row(z,Q.Z));
  for(const j of Q.nodes)pc[j.a](row(r.slice(j.x,j.x+j.h),x[j.a],n[j.a])).forEach((w,k)=>z[j.p+k]+=w);
  a(eq(y,row(z,Q.Z)),"wrong exact frozen preimage");
  return z;
 });
 const six=Q.T.map((t,i)=>{
  const e=G[i],J=subM(I(n[i]),e[1]), out=[];
  for(const b of [0,1]){
   const h=b?e[2]:subM(I(n[i]),e[2]),F0=mm(mm(J,subM(I(n[i]),e[0])),h),F1=mm(mm(J,e[0]),h);
   out.push(...reduce(tr(F0),n[i]).B);
   for(const l of [5,13]){
    const F=reduce(tr(F1),n[i]).B,M=marks[i][l];
    out.push(...mm(ker(mm(F,tr(M,n[i]),M.length),M.length),F,n[i]));
   }
  }
  return out;
 });
 const tests=Q.nodes.flatMap(j=>six[j.a].map(f=>p[j.a].map(u=>dot(u,f))).filter(u=>u.some(Boolean)).map(f=>({j,f})));
 const V=pr.map(u=>tests.map(({j,f})=>dot(f,u.slice(j.p,j.p+j.r))));
 const red=reduce(V,tests.length,true), blind=mm(red.ker,pr,456);
 a(red.r===26&&blind.length===102,"wrong actual 26 scalar-rank/102 blind rank");
 const raw=(r,j)=>row(r.slice(j.p,j.p+j.r),p[j.a],n[j.a]);
 const rails=blind.map(r=>Q.nodes.filter(j=>j.a===0||j.a===2).flatMap(j=>[raw(r,j)[26],raw(r,j)[30]]));
 const R=reduce(rails,12);
 a(R.r===12&&R.P.every((b,i)=>b===i&&R.B[i][b]===1n),"actual scalar-blind rails fail integral surjectivity");
 let pU=0;
 const receipt=Q.nodes.map((j,i)=>{
  const b=reduce(blind.map(r=>raw(r,j)),n[j.a]).B, P=mm(relP[j.a],p[j.a],n[j.a]);pU+=P.length;
  const extra=j.a<4?(j.a&1?[38]:[26,30]):[];
  const Rp=reduce(P,n[j.a]), E=I(n[j.a]), ge=P.concat(extra.map(k=>E[k]));
  a(reduce(ge,n[j.a]).r===b.length&&reduce(ge.concat(b),n[j.a]).r===b.length,"wrong actual raw blind coordinate span");
  if(j.a<4){
   a(Rp.P.join()===(j.a&1?"19,35,39,43":"23,27,31"),"wrong actual normalized E relative rails");
   if(j.a&1)a(eq(row(E[38],G[j.a][1]),E[38]),"true dual extra coordinate not killed by outgoing");
   else for(const k of extra){
    for(const l of K)a(ann[j.a][l].every(u=>!dot(E[k],u)),"primal extra lacks one literal carry");
    a(ann[j.a][5].some(u=>dot(E[k],u))&&[0,2].every(h=>eq(row(E[k],G[j.a][h]),E[k])),"wrong missing A5/frozen companion eigensign");
   }
  }
  return {i,type:j.a,relative:P.length,blindProjection:b.length,rawCoordinatePivots:b.length?reduce(b,n[j.a]).P:[]};
 });
 const oldP=Q.nodes.flatMap(j=>relP[j.a].map(u=>pad(u,j.p)));
 a(oldP.length===90&&pU===90,"wrong primitive old relative rank");
 for(const u of oldP){
  const uA=row(u,Q.Z);
  for(const j of Q.nodes){
   const t=j.a, w=row(uA.slice(j.x,j.x+j.h),x[t],n[t]);
   a(U.every(l=>ann[t][l].every(v=>!dot(v,w))),"old relative not inside inverse relative module");
  }
  a(tests.every(({j,f})=>!dot(f,u.slice(j.p,j.p+j.r))),"old relative not scalar blind");
 }
 return {anchor:Q.rawPeak,relative:pr.length,scalarTests:tests.length,scalarRank:red.r,blind:blind.length,pU,integralRails:R.P.map((j,i)=>String(R.B[i][j])),receipt};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),[P,E,D,A]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
 console.log(JSON.stringify(source(P,E,D,JSON.parse(A)),null,2));
}
