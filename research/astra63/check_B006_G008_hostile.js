"use strict";
const A=require("node:assert/strict"), ns=n=>Array.from({length:n},(_,i)=>i);
const mod=(a,p)=>(a%p+p)%p;
const cols=[[1,0],[1,2],[0,1],[1,-1]], flags=[[0,0],[1,1],[2,2],[1,0]];
const sc=[[7,5,1],[8,4,3],[9,5,5],[7,3,1]], flat=(z)=>z.flatMap(x=>x);
const Id=n=>ns(n).map(j=>ns(n).map(k=>+(j===k)));
function basisData(n,ds){
 const d=ds, n123=Math.max(0,d[0]+d[1]+d[2]-2*n);
 const n12=Math.max(0,d[0]+d[1]-n), n13=Math.max(0,d[0]+d[2]-n), n23=Math.max(0,d[1]+d[2]-n);
 const sum=Math.min(n,d[0]+d[1]+d[2]), p=d[0]+d[1]+d[2]-n12-n13-n23+n123-sum;
 const counts=[n-sum,d[0]-n12-n13+n123-p,d[1]-n12-n23+n123-p,n12-n123,
   d[2]-n13-n23+n123-p,n13-n123,n23-n123,n123];
 A(counts.every(x=>Number.isInteger(x)&&x>=0));A(p>=0);
 A.equal(counts.reduce((x,y)=>x+y,0)+2*p,n);const U=Id(n), steps=[[],[],[]], tails=[[],[],[]];
 let at=0;
 for(let m=0;m<8;m++)for(let q=0;q<counts[m];q++,at++){
   for(let j=0;j<3;j++)((m&(1<<j))?steps:tails)[j].push(U[at]);
 }
 for(let q=0;q<p;q++,at+=2){
    const x=U[at], y=U[at+1], z=x.map((a,i)=>a+y[i]);
    steps[0].push(x);tails[0].push(y);steps[1].push(y);tails[1].push(x);
    steps[2].push(z);tails[2].push(x);
 }
 A.deepEqual(steps.map(a=>a.length),ds);
 return {counts,p,frames:steps.map((f,i)=>f.concat(tails[i]))};
}
function rmod(xs,p){
 const v=xs.map(a=>a.map(x=>mod(x,p))), dim=v[0]?.length??0;
 let r=0;
 for(let j=0;j<dim;j++){
   const k=v.findIndex((a,i)=>i>=r&&a[j]!==0);
   if(k<0)continue;
   [v[k],v[r]]=[v[r],v[k]];
   for(let i=r+1;i<v.length;i++)if(v[i][j]){
     const x=v[r][j], y=v[i][j];
     for(let q=j;q<dim;q++)v[i][q]=mod(x*v[i][q]-y*v[r][q],p);
   }
   r++;
 }
 return r;
}
function exact(xs){
 const v=xs.map(a=>a.map(BigInt)),dim=v[0]?.length??0;
 let r=0;
 for(let j=0;j<dim;j++){
   const k=v.findIndex((a,i)=>i>=r&&a[j]!==0n);
   if(k<0)continue;
   [v[k],v[r]]=[v[r],v[k]];
   for(let i=r+1;i<v.length;i++)if(v[i][j]){
     const x=v[r][j], y=v[i][j];
     for(let q=j;q<dim;q++)v[i][q]=x*v[i][q]-y*v[r][q];
   }
   r++;
 }
 return r;
}
function determinant(v){
 if(v.length===0)return 1n;
 let ans=0n;
 for(const [i,x] of v[0].entries())if(x!==0n){
   const minor=v.slice(1).map(row=>row.filter((_,k)=>k!==i));
   ans+=((i%2)?-x:x)*determinant(minor);
 }
 return ans;
}
function tensor(E,F,j,i,k){
 return cols[j].flatMap(a=>E[flags[j][0]][i].flatMap(b=>F[flags[j][1]][k].map(c=>a*b*c)));
}
function entries(n,d){
 return ns(4).flatMap(j=>ns(n).flatMap(i=>ns(d).map(k=>({j,i,k,z:sc[j][0]-sc[j][1]*i-sc[j][2]*k}))))
  .sort((a,b)=>b.z-a.z||a.i+a.k-b.i-b.k||a.j-b.j||a.i-b.i);
}
function profile(E,F,p,L){
 const X=[];
 return L.map(({j,i,k})=>{X.push(tensor(E,F,j,i,k));return p?rmod(X,p):exact(X);});
}
function tuple(xs,n){if(!n)return [[]];return xs.flatMap(a=>tuple(xs,n-1).map(z=>[a,...z]));}
function allLineFrames(p,n=2){
 const seen=new Set(), out=[];
 for(const a of tuple(ns(p),n)){
   const wide=ns(p).map(j=>a.map(x=>mod(j*x,p)).join(",")).sort().join(";");
   if(a.every(x=>!x)||seen.has(wide))continue;
   seen.add(wide);
   let b=[a];
   for(const e of Id(n))if(rmod(b.concat([e]),p)>b.length)b.push(e);
   A.equal(b.length,n);out.push(b);
 }
 return out;
}
const E=basisData(2,[1,1,1]).frames, L=entries(2,2);
const Q=profile(E,E,0,L);let tinyChecks=0;
const gaps={};
for(const p of [2,3]){
 const M=profile(E,E,p,L), F=tuple(allLineFrames(p),3);
 for(const a of F)for(const b of F){
   const r=profile(a,b,p,L);
   r.forEach((v,i)=>{A(v<=M[i]);tinyChecks++;});
 }
 const D=Q.map((x,j)=>x-M[j]), delta=Math.max(...D);
 gaps[p]=[delta,D.indexOf(delta)+1];
}
A.deepEqual(gaps,{2:[1,8],3:[2,7]});
const orderedBasis=[];let rank=0;const selectedCounts=[0,0,0,0];
for(const [i,c] of L.entries())if(Q[i]>rank){
 orderedBasis.push(tensor(E,E,c.j,c.i,c.k));rank=Q[i];selectedCounts[c.j]++;
}
A.equal(rank,8);const rawDet=determinant(orderedBasis.map(a=>a.map(BigInt)));
const absDet=rawDet<0n?-rawDet:rawDet;
A.equal(absDet,18n); A.deepEqual(selectedCounts,[2,3,1,2]);
const w4=[[2,1,0,1],[0,2,1,1]];
for(const [i,row] of w4.entries()){
 A.equal(row.reduce((x,y)=>x+y,0),4);
 row.forEach((v,j)=>{if(v)A(cols[j][i]!==0);});
}
for(let j=0;j<4;j++)A.equal(w4[0][j]+w4[1][j],selectedCounts[j]);
A(4**2<2*3**2);
const hostile=E.slice();hostile[1]=[[1,2],[1,1]];
const hostileQ=profile(hostile,hostile,0,L), hostile2=profile(hostile,hostile,2,L);
A.deepEqual(hostileQ,Q);A(hostile2.some((v,i)=>v<profile(E,E,2,L)[i]));
function allFrames3(p,k){
 const subjects=tuple(ns(p),3).filter(a=>a.some(x=>x)), vals=tuple(ns(p),k), seen=new Set(), out=[];
 function rec(rows){
   if(rows.length<k){
    for(const a of subjects)if(rmod(rows.concat([a]),p)>rows.length)rec(rows.concat([a]));return;
   }
   const key=vals.map(c=>ns(3).map(i=>mod(c.reduce((v,x,j)=>v+x*rows[j][i],0),p)).join("")).sort().join(";");
   if(seen.has(key))return;
   seen.add(key);let b=rows.slice();
   for(const e of Id(3))if(rmod(b.concat([e]),p)>b.length)b.push(e);
   A.equal(b.length,3);out.push(b);
 }
 rec([]);return out;
}
let unequalChecks=0, unequalProfiles=[];
const p=2, list3=entries(2,2);
function groupedProfile(E,F,ds){
 const X=[];
 return list3.map(({j,i,k})=>{
   const d=ds[flags[j][0]], lo=i===0?0:d, hi=i===0?d:3;
   for(let q=lo;q<hi;q++)X.push(tensor(E,F,j,q,k));
   return rmod(X,2);
 });
}
for(const dims of [[1,1,2],[1,2,2],[1,2,1],[2,2,2]]){
 const D=basisData(3,dims), alt=dims.map(k=>allFrames3(p,k)), R=groupedProfile(D.frames,E,dims);
 unequalProfiles.push([dims,D.p,D.counts]);
 for(const x of alt[0])for(const y of alt[1])for(const z of alt[2]){
   const W=groupedProfile([x,y,z],E,dims);
   W.forEach((v,i)=>{A(v<=R[i]);unequalChecks++;});
 }
}
const dyadicCases=[[1,2,3],[1,3,3],[2,2,2],[2,2,3],[3,3,3]];
for(const ds of dyadicCases){
 const D=basisData(4,ds);
 for(const f of D.frames)A.equal(determinant(f.map(v=>v.map(BigInt)))**2n,1n);
}
console.log(JSON.stringify({tinyChecks,unequalChecks,unequalProfiles,dyadicCases,gaps,
  selectedCounts,determinant:absDet.toString(),
  scalarSlackExact:"(4/3)^2<2"}));
