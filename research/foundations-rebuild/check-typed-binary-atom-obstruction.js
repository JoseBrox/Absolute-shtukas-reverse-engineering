#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),{createHash}=require('node:crypto');
const file=fs.readFileSync(process.argv[2]||'rebuild-or3-routing41.js');
if(createHash('sha1').update('blob '+file.length+'\0').update(file).digest('hex')!=='4005dc3175af88dd566d20477c1164f832d1f42c')throw Error('wrong routing41 Git blob');
const src=file.toString('utf8'), from=src.indexOf('function rebuildOR36('), end=src.indexOf('function rebuildK36(',from);
if(from<0||end<=from)throw Error('missing exact OR head builder');
const OR=new Function(src.slice(from,end)+'\nreturn rebuildOR36;')();
const inds=Array.from({length:64},(_,i)=>i), id=inds.map(i=>inds.map(j=>BigInt(i===j)));
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const ck=(ok,s)=>{if(!ok)throw Error(s);};
const act=(M,b)=>M.map(row=>row.reduce((t,x,i)=>t+x*b[i],0n));
const charts=[[1,4,2,8],[8,2,4,1],[1,4,8,2],[2,8,1,4]].map(p=>{const O=OR(p),F=[8,9,2,4].map(O.phys);return {O,p,F,S:[O.orbase(F,0),O.orbase(F,1)]};});
function perm(G,T){const x=w=>G.p.reduce((a,b,i)=>a^((w&b)?T.p[i]:0),0);return inds.map(i=>8*T.O.ind(x(G.O.H[i>>3]))+T.O.ind(x(G.O.H[i%8])));}
const base=charts[0];
ck(base.F.join()==='8,9,4,2'&&base.O.H.join()==='0,1,2,3,4,5,6,7','wrong CHAIN45 chart');
let edges=0,qentries=0,marks=0,adjoints=0,projectionRows=0;
for(let a=0;a<4;a++)for(let b=a+1;b<4;b++){
 const G=charts[a],T=charts[b],P=perm(G,T);ck(new Set(P).size===64,'not a raw-word bijection');edges++;
 const moved=row=>{const out=Array(64);P.forEach((v,i)=>out[v]=row[i]);return out;};
 for(let s=0;s<2;s++){
  const L=G.S[s],R=T.S[s];
  for(let h=0;h<3;h++)for(const i of inds)for(const j of inds){ck(L.Q[h][i][j]===R.Q[h][P[i]][P[j]],'head edge');qentries++;}
  for(let f=1;f<=15;f++){
   const A=L.marks[f].map(r=>moved(r).join()).sort(),B=R.marks[f].map(r=>r.join()).sort();
   ck(eq(A,B),'mark multiset edge');marks+=A.length;
  }
 }
 for(const name of ['x','u3','f3','phi','A83','A91','A95','b']){ck(eq(moved(G.O.port[name]),T.O.port[name]),'port edge '+name);marks++;}
 for(const name of ['obs','z2'])for(let i=0;i<2;i++){ck(eq(moved(G.O.port[name][i]),T.O.port[name][i]),'probe or mate edge');marks++;}
}
const receipts=[];
for(const T of charts){const [A,B]=T.S.map(S=>S.Q),P=perm(base,T),ix=P[47],iy=P[42];
 ck(T.O.pole===T.p[3]&&T.F.join()===[T.p[3],T.p[0]^T.p[3],T.p[1],T.p[2]].join(),'physical frame');
 for(let h=0;h<3;h++)for(const i of inds)for(const j of inds){ck(A[h][i][j]+B[h][j][i]===id[i][j],'opposite transpose');adjoints++;}
 const bit=i=>Number(!!(T.O.H[i>>3]&T.p[1]));
 for(let s=0;s<2;s++){
  const Q=[A,B][s],b=[0,1].map(a=>inds.map(i=>BigInt(bit(i)===a)));
  for(let h=0;h<3;h++)for(let j=h;j<3;j++)for(const w of id){
   ck(eq(act(Q[h],act(Q[j],w)),h===j?act(Q[h],w):act(Q[j],act(Q[h],w))),'idempotence or commutation');projectionRows++;
  }
  const vals=(w,i)=>w.map(r=>Number(r[i]));
  const W=Array.from({length:8},(_,k)=>b.map(w=>Q.reduce((v,M,j)=>k>>j&1?act(M,v):v,w)));
  ck(eq(vals(W[0],ix),[0,1])&&eq(vals(W[0],iy),[0,1]),'marked bit');
  if(s){const c=(i)=>b.map(row=>Number(row[i]-act(Q[1],row)[i]));ck(eq(c(iy),[1,0])&&eq(c(ix),[0,1]),'raw equation block must surject onto binary classes');}
 const d=W.flatMap((w,k)=>eq(vals(w,ix),vals(w,iy))?[]:[[k,vals(w,ix),vals(w,iy)]]);
  ck(JSON.stringify(d)===(s?'[[2,[0,0],[-1,1]],[3,[0,0],[-1,1]]]':'[]'),'wrong marked atom differences');
  receipts.push([T.O.pole,s,ix,iy,d]);
 }
}
console.log({edges,qentries,marks,adjoints,projectionRows,receipts});
