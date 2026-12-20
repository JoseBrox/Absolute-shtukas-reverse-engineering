"use strict";
const fs=require('node:fs'),path=require('node:path'),{createHash}=require('node:crypto');
const dir=process.argv[2]||'.';
function read(f,id){const b=fs.readFileSync(path.join(dir,f));if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==id)throw Error('wrong blob '+f);return b.toString('utf8');}
const D=read('sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js','4f8479776deb26dcb086e4b751b2b1c1ad38b71a');
const E=read('sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js','5bfdcda3130ace3ce3671444882e0fb5add23fe7');
const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],A=[1,2,4,8],V=[0,...A],Z=n=>Array(n).fill(0);
const e=Z(4).map((_,i)=>Z(4).map((_,j)=>+(i===j))),zero=Z(4).map(()=>Z(4));
const gp=(F,l)=>F.reduce((s,x,i)=>s^((l>>i)&1?x:0),0),dot=(u,v)=>u.reduce((n,x,i)=>n+x*v[i],0);
const tr=M=>M[0].map((_,j)=>M.map(v=>v[j])),mm=(A,B)=>A.map(u=>tr(B).map(v=>dot(u,v))),sub=(A,B)=>A.map((v,i)=>v.map((x,j)=>x-B[i][j]));
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]), EQ=(a,b)=>a.length===b.length&&a.every((u,i)=>eq(u,b[i]));
const Vraw=[Z(4),...e], edges=new Map();
for(const [i,x] of V.entries())for(let j=i+1;j<V.length;j++)edges.set(x^V[j],{i,j,raw:Vraw[j].map((z,k)=>z-Vraw[i][k])});
const ps=a=>a.length?a.flatMap((x,i)=>ps(a.slice(0,i).concat(a.slice(i+1))).map(z=>[x,...z])):[[]];
const ap=(v,P)=>tr(P).map(a=>dot(v,a));
const perm4=ps([0,1,2,3]).map(p=>[p,(-1)**p.reduce((r,x,i)=>r+p.slice(i+1).filter(t=>t<x).length,0)]);
const det=M=>perm4.reduce((n,[p,s])=>n+s*M.reduce((v,r,i)=>v*r[p[i]],1),0);
const end=D.indexOf('const graph=degreeOneNaturalCompanionQuartets(), D=');
const nat=new Function(D.slice(0,end)+'\nreturn degreeOneNaturalCompanionQuartets().native;')();
const c=(x,m)=>{if(!x)throw Error(m);};
const tally=H.map(()=>({active:0,full:0,empty:0}));let frames=0,forestChecks=0,hostile;
const F0=[3,7,12,5];
function verify(F){
 frames++;const X=nat(F);
 for(const [a,h]of H.entries()){
  const l=gp(F,h),head=edges.get(l),P=X.E[h];
  if(!head){c(EQ(P,l===15?e:zero),'wrong inactive projection');tally[a][l===15?'full':'empty']++;continue;}
  tally[a].active++;
  const inv=Array(16);for(let i=0;i<16;i++)inv[gp(F,i)]=i;
  const uf=V.map((_,i)=>i),find=i=>uf[i]===i?i:(uf[i]=find(uf[i])),forest=[];
  for(const [l,u]of edges)if(!(inv[l]&h)){
    const r=find(u.i),s=find(u.j);if(r!==s){uf[r]=s;forest.push({label:inv[l],raw:u.raw});}
  }
  const B=forest.map(q=>q.raw).concat([head.raw]),d=det(B);
  c(B.length===4&&(d===1||d===-1),'carried forest plus head not unimodular');
  c(B.slice(0,3).every(u=>eq(ap(u,P),Z(4)))&&eq(ap(B[3],P),B[3]),'native mark action mismatch');forestChecks+=4;
  if(eq(F,F0)&&h===1)hostile={F,forest,head:head.raw,det:d,old:P};
 }
}
function go(F,V){if(F.length===4){verify(F);return;}for(let j=1;j<=15;j++)if(!V.includes(j))go([...F,j],[...V,...V.map(x=>x^j)]);}
go([],[0]);
c(frames===20160&&tally.every(v=>v.active===13440&&v.full===1344&&v.empty===5376),'wrong physical chart census');
const X=nat(F0), row=edges.get(gp(F0,1)).raw, alt=Z(4).map((_,i)=>row.map(x=>+(i===1)*x));
c(EQ(mm(alt,alt),alt)&&eq(ap(row,alt),row)&&!EQ(alt,hostile.old),'not an altered projection');
for(const h of [2,4])c(EQ(mm(alt,X.E[h]),mm(X.E[h],alt)),'hostile control fails fixed companions');
const dual=sub(e,tr(alt)),fail=(M,A,P)=>L.filter(l=>!(l&1)&&M[l].some(r=>A[l].some(a=>dot(ap(r,P),a))));
const failure=fail(X.P,X.Q,alt),dFailure=fail(X.Q,X.P,dual);
c(failure.join()==='10'&&dFailure.join()==='10','expected exactly one lost carry in each sign');
const ee=E.indexOf('const R=degreeOneNaturalCompanionQuartets(),atlas=');
const rawE=Function(E.slice(0,ee)+'\nconst R=degreeOneNaturalCompanionQuartets();return complementaryCoordinatePacket(R,[3,5,9,14]);')();
const occ=new Set();for(const p of ps(A))for(const F of rawE.frames)occ.add(F.map(u=>gp(p,u)).join());
const aff=[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1],[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]];
for(const p of aff)for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)
for(const b of [0,2])for(const c0 of [0,2])occ.add([a^b,2,d^c0,8].map(u=>gp(p,u)).join());
c(occ.size===288&&!occ.has(F0.join()),'fixture is not unused in fixed old allocations');
console.log(JSON.stringify({frames,tally,forestChecks,stock:{occupiedEachSign:occ.size,unbookedEachSign:20160-occ.size},hostile:{...hostile,alt,dual,failure,dFailure}},null,2));
