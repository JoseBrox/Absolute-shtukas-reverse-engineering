#!/usr/bin/env node
"use strict";
// node check.js [CP409 original quarter checker] [raw E JS] [raw clean JS] [self-complement data JSON]
const fs=require("node:fs");
function check(S,E,D,data){
 const boundary=S.indexOf('const fs=require("node:fs"),Esource=');
 if(boundary<0)throw Error("wrong pinned original checker");
 let source=S.slice(0,boundary);
 for(const [a,b] of [
  ["let carry=0,raw=0;","let carry=0,raw=0;const strictArrows=[];"],
  ["  raw++;\n  for(const l","  raw++;strictArrows.push({i,j,D});\n  for(const l"],
  ["nodes,sectors:[0,1].map(Qblocks)","nodes,strictArrows,sectors:[0,1].map(Qblocks)"]
 ]){
  if(source.split(a).length!==2)throw Error("pinned checker landmark mismatch");
  source=source.replace(a,b);
 }
 const fn=new Function("E","D","data",source+"\n"+verify.toString()+"\nreturn verify(E,D,data);");
 return fn(E,D,data);
}
function verify(E,D,data){
 const Q=directRawQuarter(E,D), nodes=Q.nodes,T=Q.T;
 if(Q.strictArrows.length!==210||data.J.length!==112)throw Error("wrong original raw seed count");
 function mate(i){
  const a=nodes[i].a,k=nodes.slice(0,i).filter(v=>v.a===a).length;
  return nodes.flatMap((v,j)=>v.a===(a^1)?[j]:[])[k];
 }
 const dot=(u,v)=>u.reduce((z,x,i)=>z+x*v[i],0n);
 const coordinates=T.map(z=>icoords(big(z.M[2]),z.n));
 const Gr=T.map(z=>z.Q.map(big));
 const H=new Map(),cid=(i,j)=>i+"/"+j;
 function entry(i,j){
  const k=cid(i,j);
  if(!H.has(k))H.set(k,{i,j,M:Array.from({length:T[nodes[i].a].n},()=>Array(T[nodes[j].a].n).fill(0n))});
  return H.get(k).M;
 }
 function insert(i,j,M){
  const A=entry(i,j),B=entry(mate(j),mate(i));
  for(let p=0;p<M.length;p++)for(let q=0;q<M[p].length;q++){
   A[p][q]+=M[p][q];B[q][p]-=M[p][q];
  }
 }
 for(const k of data.J){const a=Q.strictArrows[k];insert(a.i,a.j,a.D);}
 function bareiss(A){
  const B=A.map(r=>[...r]),n=B.length;let s=1n,d=1n;
  for(let k=0;k<n-1;k++){
   let i=k;while(i<n&&!B[i][k])i++;if(i===n)return 0n;
   if(i!==k){[B[k],B[i]]=[B[i],B[k]];s=-s;}
   const q=B[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    const v=q*B[i][j]-B[i][k]*B[k][j];
    if(v%d)throw Error("nonintegral Bareiss step");B[i][j]=v/d;
   }
   for(let i=k+1;i<n;i++)B[i][k]=0n;d=q;
  }
  return n?s*B[n-1][n-1]:1n;
 }
 function quotient(h){
  const S=Q.sectors[h],ks=S.map,F=Array.from({length:90},()=>Array(90).fill(0n));
  function block(i,j,B){
   const U=ks[i],V=ks[j],[r]=S.off[i],[_,c]=S.off[j];
   if(!U.oldP.length||!V.oldOut[0]?.length)return;
   const M=bmm(bmm(U.oldP,B).map(coordinates[nodes[j].a]),V.oldOut);
   for(let i=0;i<M.length;i++)for(let j=0;j<M[i].length;j++)F[r+i][c+j]+=M[i][j];
  }
  for(let i=0;i<nodes.length;i++)block(i,i,Gr[nodes[i].a][1]);
  for(const {i,j,M}of H.values())block(i,j,M);
  return bareiss(F);
 }
 let dets=[quotient(0),quotient(1)], trail=[dets.map(String)];
 if(String(dets[0])!==data.initial || dets[0]*dets[0]!==dets[1]*dets[1])throw Error("wrong paired initial determinant");
 const dense=(node,sp)=>{const a=Array(T[nodes[node].a].n).fill(0n);for(const [i,x]of sp)a[i]=BigInt(x);return a;};
 for(const z of data.steps){
  const i=z.i,f=dense(i,z.sourceF);
  if(String(dets[0])!==z.before)throw Error("wrong input determinant for pencil");
  for(const [j,co,sp]of z.target){
   const v=dense(j,sp),u=BigInt(co)*BigInt(z.multiply);
   const M=f.map(x=>v.map(y=>u*x*y));
   if(!bmm(M,Gr[nodes[j].a][2]).every(r=>r.every(x=>!x)))throw Error("pencil not pure q4-zero");
   insert(i,j,M);
  }
  dets=[quotient(0),quotient(1)];trail.push(dets.map(String));
  if(String(dets[0])!==z.after||dets[0]*dets[0]!==dets[1]*dets[1])throw Error("incorrect exact pencil determinant");
 }
 if(dets.some(d=>d!==1n&&d!==-1n))throw Error("comparison not unimodular");
 let checks=0, live=0, peak=0n;
 const zero=M=>M.every(v=>v.every(x=>!x));
 const same=(M,N)=>M.every((v,i)=>v.every((x,j)=>x===N[i][j]));
 for(const {i,j,M}of H.values()){
  const U=nodes[i].a,V=nodes[j].a, A=Gr[U],B=Gr[V],other=H.get(cid(mate(j),mate(i)))?.M;
  if(!other||!M.every((v,p)=>v.every((x,q)=>x===-other[q][p])))throw Error("global complementary-adjoint failure");
  if(zero(M))continue;
  live++;
  if(!zero(bmm(A[1],M))||!same(bmm(M,B[1]),M)||![0,2].every(k=>same(bmm(A[k],M),bmm(M,B[k]))))
   throw Error("not a strict actual marked variation");
  for(const l of [1,4,5,8,9,12,13])for(const w of bmm(big(T[U].M[l]),M))for(const a of big(T[V].A[l])){
   if(dot(w,a))throw Error("literal original carry fails");
   checks++;
  }
 }
 for(let i=0;i<nodes.length;i++)entry(i,i);
 for(const {i,j,M}of H.values())for(let p=0;p<M.length;p++)for(let q=0;q<M[p].length;q++){
  const x=M[p][q]+(i===j?Gr[nodes[i].a][1][p][q]:0n),y=x<0n?-x:x;
  if(y>peak)peak=y;
 }
 const labels=fourfoldPhysical(E,D);
 return {trail, checks, live, peak:String(peak), quarters:labels.quarters.length, seedIndices:data.J.length};
}
if(typeof require!=="undefined"&&require.main===module){
 const [p,e,d,w]=process.argv.slice(2).map(f=>fs.readFileSync(f,"utf8"));
 console.log(JSON.stringify(check(p,e,d,JSON.parse(w)),null,2));
}
