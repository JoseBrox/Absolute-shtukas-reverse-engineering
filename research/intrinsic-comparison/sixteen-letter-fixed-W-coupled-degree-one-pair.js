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
const frames=[[7,11,8,1],[3,7,12,5]], pair=frames.map(nat),e8=Z(8).map((_,i)=>Z(8).map((_,j)=>+(i===j))),z8=Z(8).map(()=>Z(8));
const put=(i,v)=>i===0?v.concat(Z(4)):Z(4).concat(v);
const P=Object.fromEntries(L.map(l=>[l,pair.flatMap((t,i)=>t.P[l].map(v=>put(i,v)))])),Q=Object.fromEntries(L.map(l=>[l,pair.flatMap((t,i)=>t.Q[l].map(v=>put(i,v)))]));
const diag=H.map(h=>pair.flatMap((t,i)=>t.E[h].map(v=>put(i,v))));
c(Q[5].length===0&&Q[2].length===8&&EQ(diag[1],z8),'wrong common A5 or second image');
const xi=[0,0,1,0], r=[-1,1,0,0], N=Z(8).map(()=>Z(8));
for(let i=0;i<4;i++)for(let j=0;j<4;j++)N[i][4+j]=xi[i]*r[j];
c(P[1].length===1&&eq(P[1][0],put(1,r)),'wrong physical head 1');
c(L.filter(l=>!(l&1)).every(l=>pair[0].P[l].every(w=>!dot(w,xi))),'source potential misses carried root');
function legal(X,Y,C){let tests=0;
 for(const [i,h] of H.entries()){
  const A=C[i];
  c(EQ(mm(A,A),A)&&X[h].every(v=>eq(ap(v,A),v))&&A.every(v=>Y[h].every(a=>!dot(v,a))),'not literal image projection');
  c(C.slice(0,i).every(B=>EQ(mm(A,B),mm(B,A))),'companions fail exact commute');
  for(const l of L)if(!(l&h))for(const v of X[l])for(const a of Y[l]){c(!dot(ap(v,A),a),'required literal carry');tests++;}
 }return tests;
}
function unitRank(A,n){const C=A.map(u=>u.map(BigInt));let d=0;
 for(;d<n&&d<C.length;d++){
  let x=-1,y=-1;for(let i=d;i<C.length&&x<0;i++)for(let j=d;j<n;j++)if(C[i][j]===1n||C[i][j]===-1n){x=i;y=j;break;}
  if(x<0)break;
  [C[d],C[x]]=[C[x],C[d]];for(const u of C)[u[d],u[y]]=[u[y],u[d]];
  for(let i=d+1;i<C.length;i++){const z=C[i][d]*C[d][d];for(let j=d;j<n;j++)C[i][j]-=z*C[d][j];}
 }
 c(C.slice(d).every(u=>u.slice(d).every(x=>!x)),'nonunit cut rank');return d;
}
const W=[4,9,12],U=[1,5,13],I=U.concat(W);
const shapes=[U,W,I].map(X=>[3,2].map(h=>8-unitRank([h,...X].flatMap(l=>P[l]),8)));
c(JSON.stringify(shapes)==='[[0,0],[0,2],[0,0]]','wrong true-dual cut profiles');
const yw=[put(0,[0,1,1,0]),put(1,[1,1,1,1])];
c(yw.every(y=>W.every(l=>P[l].every(a=>!dot(y,a))))&&yw[0][2]===1&&yw[1][4]===1,'wrong primitive W target basis');
const report=[];
for(const eps of [0,1,-1,2]){
 const C=[diag[0].map((u,i)=>u.map((x,j)=>x+eps*N[i][j])),diag[1],diag[2]],D=C.map(A=>sub(e8,tr(A)));
 const primalChecks=legal(P,Q,C),dualChecks=legal(Q,P,D),H0=mm(D[0],D[2]);
 const ell=tr(H0)[2],start=tr(mm(sub(e8,tr(diag[0])),D[2]))[2];
 c(eq(ell.map((x,i)=>x-start[i]),[0,0,0,0,eps,-eps,0,0]),'off-diagonal gauge did not move hostile covector');
 c(eq(ap(ell,tr(D[0])),ell)&&eq(ap(ell,tr(D[2])),ell),'scalar pullback loses companion eigenstate');
 c(yw.every(y=>eq(ap(y,H0),y)),'literal W image not fixed by pulled projection');
 report.push({eps,primalChecks,dualChecks,ell});
}
const ee=E.indexOf('const R=degreeOneNaturalCompanionQuartets(),atlas=');
const rawE=Function(E.slice(0,ee)+'\nconst R=degreeOneNaturalCompanionQuartets();return complementaryCoordinatePacket(R,[3,5,9,14]);')();
const occ=new Set();for(const p of ps(A))for(const F of rawE.frames)occ.add(F.map(u=>gp(p,u)).join());
const aff=[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1],[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]];
for(const p of aff)for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)
for(const b of [0,2])for(const c0 of [0,2])occ.add([a^b,2,d^c0,8].map(u=>gp(p,u)).join());
c(occ.size===288&&frames.every(F=>!occ.has(F.join())),'old paid physical chart collision');
console.log(JSON.stringify({frames,shapes,yw,report,oldStock:occ.size,unbookedEachSign:20160-occ.size,usedNewSignedCharts:2},null,2));
