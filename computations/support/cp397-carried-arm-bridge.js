#!/usr/bin/env node
// Fixed CP-397 carried-arm bridge. Dependency-free exact bounded replay.
const result = (() => {
"use strict";
const A=(c,m="assertion")=>{if(!c)throw Error(m)};
const S=[0,1,2,3], abs=Math.abs, eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
const perm=a=>a.length===0?[[]]:a.flatMap((x,i)=>perm(a.filter((_,k)=>k!==i)).map(w=>[x,...w]));
const tags=perm(S), cores=tags.map(d=>d.join(""));
const sig=i=>i===2?3:i===3?2:i;
const freezeSlot=[2,3,1];
const addressing=tags.flatMap(d=>[[d[0],null,null], ...S.filter(t=>t!==d[0]).flatMap(t=>[[d[0],t,0],[d[0],t,1]])].map(([s,t,b])=>({id:d.join(""),s,t,b})));
A(addressing.length===168); A(new Set(addressing.map(z=>JSON.stringify(z))).size===168);
const same=([[0,1,2,1],[1,2,2,1],[2,3,2,1],[3,0,1,1]]).reduce((a,[s,t,k,l])=>{
 for(const b of [0,1]){a[[s,t,b]]=b<k?"T":"K";a[[t,s,b]]=b<l?"T":"K";}
 return a;
},Object.create(null));
const oldSel=(s,t,b)=>same[[s,t,b]]||".";
const refSel=(s,t,b)=>oldSel(sig(s),sig(t),b);
const readVertex=(v,t)=>t===null?(v===1?0:-1):[v,t].sort((a,b)=>a-b).join("")==="01"?1:[v,t].sort((a,b)=>a-b).join("")==="23"?2:-1;
const modeNames=["old","ref","both","tie","kill","free"];
const plans={old:[oldSel],ref:[refSel],both:[oldSel,refSel],tie:[oldSel,refSel],kill:[oldSel,refSel],free:[oldSel,refSel]};
const statuses=(mode,z)=> {
 if(z.t===null)return [false,false];
 let marks=plans[mode].map(f=>f(z.s,z.t,z.b));
 if(eq([z.s,z.t,z.b],freezeSlot)) {
  if(mode==="tie")marks=marks.filter(c=>c!=="K");
  if(mode==="kill")marks=marks.filter(c=>c!=="T");
  if(mode==="free")marks=[];
 }
 return ["T","K"].map(c=>marks.includes(c));
};
function literal(mode){
 const self=addressing.map(z=>statuses(mode,z));
 const anchors=new Set(addressing.filter((z,i)=>self[i].every(Boolean)).map(z=>z.id));
 const columns=new Map(),types=[0,0,0,0];
 for(const [i,z] of addressing.entries()){
  const [tied,killed]=self[i];let key;
  if(z.t===null){if(!anchors.has(z.id)){key=z.id;types[0]++;}else types[3]++;}
  else if(killed||(tied&&anchors.has(z.id)))types[3]++;
  else if(tied){key=z.id;types[1]++;}
  else{key=[z.id,z.t,z.b].join("/");types[2]++;}
  if(key!==undefined){
    if(!columns.has(key))columns.set(key,[]);
    columns.get(key).push(i);
  }
 }
 const obs=(v)=>addressing.reduce((y,z,i)=>{const a=readVertex(z.s,z.t);if(a>=0)y[a]+=v[i];return y},[0,0,0]);
 const basis=Array.from(columns,([k,ix])=>{
  const raw=addressing.map((_,i)=>+ix.includes(i));return {k,raw,out:obs(raw),n:ix.length};
 });
 return {types,anchors,obs,basis};
}
const L=Object.fromEntries(modeNames.map(k=>[k,literal(k)]));
const counts={old:[24,66,48,30],ref:[24,66,48,30],both:[12,54,0,102],tie:[18,78,0,72],kill:[18,72,0,78],free:[18,72,6,72]};
for(const k of modeNames){A(eq(L[k].types,counts[k]),k+" raw counts "+L[k].types);A(L[k].basis.length===L[k].types[0]+L[k].types[2]);}
const weights={old:[4,4,4,3],ref:[4,4,3,4],both:[5,6],tie:[5,6,5],kill:[5,6,4],free:[5,6,4]};
for(const k of modeNames)for(const d of tags){
 const g=L[k].basis.find(u=>u.k===d.join(""));
 A((g?.n||0)===(weights[k][d[0]]||0),k+" weight "+d);
}
A(L.free.basis.filter(b=>b.k.includes("/")).length===6);
for(const b of L.free.basis.filter(b=>b.k.includes("/"))){A(b.n===1&&eq(b.out,[0,0,1]));A(b.k[0]==="2"&&b.k.endsWith("/3/1"));}
const norm=(a,q)=>((a%q)+q)%q; const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
const key=x=>x.join(","); const gcd=(a,b)=>b?gcd(b,a%b):abs(a);
const closure=(C,q)=>{
 const ds=[...new Set(C.map(key))].map(x=>x.split(",").map(Number)).filter(x=>x.some(Boolean));
 let Q=new Set(["0,0,0"]);
 for(const d of ds){
  const next=new Set();
  for(const z of Q){const a=z.split(",").map(Number);for(let n=0;n<q;n++)next.add(key(a.map((x,i)=>norm(x+n*d[i],q))));}
  Q=next;
 }
 return Q;
};
const moduli=[2,3,4,5,8,9,16,25];
const caps=[],horiz=[];
let lift_checks=0,allImageChecks=0,horizontalSetChecks=0;
for(const q of moduli){
 const out=modeNames.map(k=>closure(L[k].basis.map(v=>v.out),q));
 const p=Array.from({length:q},(_,i)=>i);
 const Q=out.map(x=>x.size);
 A(eq(Q,modeNames.map(k=>q*q/gcd(2,q)*(k==="both"?1:k==="tie"?q/gcd(2,q):q))));
 for(const j of p)for(const a of p)for(const v of p){
  const dy=norm(a-j,gcd(2,q))===0,yd=norm(v,gcd(2,q))===0;
  [true,true,v===0,yd,true,true].forEach((ok,i)=>{A(out[i].has(key([j,a,v]))===(dy&&ok));allImageChecks++;});
 }
 const C=L.free.basis;
 const jcol=C.find(b=>b.k===cores.find(d=>d[0]==="1"));
 const acol=C.find(b=>b.k===cores.find(d=>d[0]==="0"));
 const vcol=C.find(b=>b.k.includes("/"));
 A(eq(jcol.out,[1,1,0])&&eq(acol.out,[0,2,0])&&eq(vcol.out,[0,0,1]));
 for(const j of p)for(const x of p)for(const v of p){
  const raw=jcol.raw.map((n,i)=>n*j+acol.raw[i]*x+vcol.raw[i]*v);
  A(eq(L.free.obs(raw).map(n=>norm(n,q)),[j,norm(2*x+j,q),v]));
  for(const [i,z] of addressing.entries()){
   if(z.t===null) continue;
   const [t,k]=statuses("free",z),s=raw[i-(i%7)];
   A(!t||norm(raw[i]-s,q)===0);A(!k||norm(raw[i],q)===0);
  }
  lift_checks++;
 }
 caps.push([q,...Q]);
 const Iold=closure([[6,6,0],[0,12,0],[0,0,48]],q);
 const Ifree=closure([[6,6,0],[0,12,0],[0,0,30]],q);
 for(const I of [Iold,Ifree]){
  for(const u of I){A(out[0].has(u));horizontalSetChecks++;}
 }
 horiz.push([q,Iold.size,Ifree.size,Iold.has("0,0,1"),Ifree.has("0,0,1")]);
}
const W=(k,j,a,y,D=240)=>{
 const src=k==="old"?[20*(a-j),40*j,15*y,10*y]:
  k==="ref"?[20*(a-j),40*j,10*y,15*y]:
  [20*(a-j),40*j,({both:0,tie:20,kill:40,free:8}[k])*y,0];
 const free=k==="free"?32*y:0;
 const ask=[0,0,0];let raw=[];
 for(const col of L[k].basis){
  const t=col.k.includes("/")?free:src[Number(col.k[0])];
  if(!raw.length)raw=col.raw.map(x=>x*t);else raw=raw.map((x,i)=>x+col.raw[i]*t);
 }
 const lam=k==="old"||k==="ref"?[160*j-40*(a-j),40*(a-j),30*y]:
  [240*j-50*(a-j),50*(a-j),({both:0,tie:50,kill:160,free:32}[k])*y];
 A(eq(L[k].obs(raw),[D*j,D*a,D*y]),k+" raw marked");
 for(const b of L[k].basis){A(dot(raw,b.raw)===dot(lam,b.out),k+" orthogonality");}
 const E=dot(raw,raw);A(E===D*dot(lam,[j,a,y]),k+" squared");
 return {raw,E};
};
const marks=Array.from([["e3",[0,0,0,1]],["e1+e3",[0,1,0,1]],["e2",[0,0,1,0]],["e0+e2",[1,0,1,0]]],([name,src])=>{
 const raw=addressing.map(()=>0);
 for(const [s,k] of src.entries()){
  const tag=cores.find(d=>d[0]===String(s));
  L.old.basis.find(b=>b.k===tag).raw.forEach((v,i)=>{raw[i]+=v*k});
 }
 return [name,L.old.obs(raw)];
});
const txt=(n,d=57600)=>{const g=gcd(n,d);return (n/g)+"/"+(d/g)};
const energies=marks.map(([name,m])=>[name,m,...["old","ref","tie","kill","free"].map(k=>txt(W(k,...m).E)),txt(W("free",...m).E-W("old",...m).E)]);
let orthogonality=0,domain_checks=0;
for(let j=-9;j<=9;j++)for(let a=-9;a<=9;a++)for(let y=-9;y<=9;y++){
 const A0=W("old",j,a,y),B0=W("free",j,a,y);
 A(B0.E-A0.E===2400*(a-j)**2+19200*j*j+480*y*y);
 const h=(b)=>b.raw.every(v=>v%240===0);
 A(h(A0)===(j%6===0&&(a-j)%12===0&&y%48===0));
 A(h(B0)===(j%6===0&&(a-j)%12===0&&y%30===0));
 if(y===0)W("both",j,a,y);
 orthogonality+=L.old.basis.length+L.free.basis.length+(y===0?L.both.basis.length:0);domain_checks+=2;
}
const slotTests=[];
for(const q of [2,4,5,25]){
 const charts=["both","tie","kill","free"].map(k=>closure(L[k].basis.map(v=>v.out),q));
 slotTests.push([q,...[1,2,5].map(y=>charts.map(x=>x.has(key([0,0,norm(y,q)]))))]);
}
return {raw:counts,weights,lift_checks,allImageChecks,horizontalSetChecks,caps,horiz,energies,orthogonality,domain_checks,slotTests};
})();
console.log(JSON.stringify(result, null, 2));
