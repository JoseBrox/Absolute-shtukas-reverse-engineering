#!/usr/bin/env node
"use strict";
// Independent integer reconstruction of every original target mark; no raw target generator or gauges imported.
function verifyTargets(){
const a=(c,s)=>{if(!c)throw Error(s)}, v=n=>Array.from({length:n},(_,i)=>i), ls=v(16).slice(1);
const L=[1,2,4,8,9,12,13], miss=5;
const e=n=>v(n).map(i=>v(n).map(j=>i===j?1n:0n)), ip=(x,y)=>x.reduce((s,z,i)=>s+z*y[i],0n);
const bit=x=>{let b=0;while(x){b^=1;x&=x-1}return b};
const comb=(n,k,from=0)=>k===0?[[]]:v(n-from).map(i=>i+from).flatMap(i=>comb(n,k-1,i+1).map(r=>[i,...r]));
const cross=(A,B)=>A.flatMap((x,i)=>B.map((y,j)=>({x,y,i,j})));
const tensor=(x,y)=>x.flatMap(a=>y.map(b=>a*b));
function det(A){
 if(!A.length)return 1n;
 return A[0].reduce((z,x,j)=>x?z+(j%2?-1n:1n)*x*det(A.slice(1).map(w=>w.filter((_,k)=>k!==j))):z,0n);
}
const W=(B,k,S)=>comb(B.length,k).map(T=>det(S.map(i=>T.map(j=>B[i][j]))));
function adapt(u,j){
 const I=e(u.length), B=[u,...I.filter((_,i)=>i!==j)],
 D=[I[j],...I.flatMap((x,i)=>i===j?[]:[x.map((a,k)=>a-(j===k?u[i]:0n))])];
 a(u[j]===1n&&B.every((r,i)=>D.every((s,j)=>ip(r,s)===BigInt(i===j))),"wrong exact adapted dual");
 return [B,D];
}
const rootV=[0,1,2,4,8];
const edges=new Map(comb(5,2).map(([i,j])=>[rootV[i]^rootV[j],[i,j]]));
const basic8=new Map(), square=new Map(), quota=new Map(), g2=new Map();
for(const l of ls){
 let B,D,mark,k;
 if(l<8){
  B=e(8);D=e(8);mark=v(8).map(y=>bit(l&y));k=2;
 }else{
  const x=l&7, u=v(8).map(y=>y===0?1n:BigInt(-bit(x&y)));
  [B,D]=adapt(u,0);mark=v(8).map(j=>+(j===0));k=1;
 }
 basic8.set(l,[B.filter((_,i)=>mark[i]),D.filter((_,i)=>!mark[i])]);
 square.set(l,[cross(B,B).filter(t=>mark[t.i]||mark[t.j]).map(t=>tensor(t.x,t.y)),
  cross(D,D).filter(t=>!mark[t.i]&&!mark[t.j]).map(t=>tensor(t.x,t.y))]);
 quota.set(l,[comb(8,3).filter(S=>S.reduce((a,j)=>a+mark[j],0)>=k).map(S=>W(B,3,S)),
  comb(8,3).filter(S=>S.reduce((a,j)=>a+mark[j],0)<k).map(S=>W(D,3,S))]);
 if(edges.has(l)){
  const [i,j]=edges.get(l),u=v(4).map(x=>BigInt((x===j-1?1:0)-(x===i-1?1:0)));
  const [P,Q]=adapt(u,j-1);
  g2.set(l,[comb(4,2).filter(S=>S[0]===0).map(S=>W(P,2,S)),
   comb(4,2).filter(S=>S[0]!==0).map(S=>W(Q,2,S))]);
 } else {
  const full=[13,14,15].includes(l);
  g2.set(l,full?[e(6),[]]:[[],e(6)]);
 }
}
for(const [n,M] of [[8,basic8],[64,square],[56,quota],[6,g2]])
 for(const [l,[A,B]] of M)a(A.length+B.length===n&&A.every(r=>B.every(s=>ip(r,s)===0n)),"wrong actual two signs or rank "+[n,l]);
const ap=(F,l)=>F.reduce((s,x,i)=>l&(1<<i)?s^x:s,0),
 gp=(P,F)=>F.map(l=>ap(P,l)), all=[], norm=new Map();
for(const i of ls)for(const j of ls)if(i!==j){
 const L=[0,i,j,i^j];
 for(const p of ls)if(!L.includes(p)){
  const H=L.concat(L.map(x=>x^p));
  for(const q of ls)if(!H.includes(q)){
   const F=[i,j,p,q], n=F.reduce((a,x,i)=>x&8?a|(1<<i):a,0);
   all.push(F);if(!norm.has(n))norm.set(n,F);
  }
 }
}
a(all.length===20160&&norm.size===15,"wrong binary chart/normal inventory");
const perm=x=>x.length?x.flatMap((z,i)=>perm(x.slice(0,i).concat(x.slice(i+1))).map(y=>[z,...y])):[[]];
const G=perm(rootV).map(p=>p.slice(1).map(x=>x^p[0])).filter(P=>[13,14,15].every(l=>[13,14,15].includes(ap(P,l))));
a(G.length===12&&G.every(F=>[...edges.keys()].every(l=>edges.has(ap(F,l)))),"wrong decorated graph stabilizer");
const seen=new Set(), reps=[];
for(const F of all)if(!seen.has(F.join())){
 reps.push(F);for(const P of G){const u=gp(P,F).join();a(!seen.has(u),"overlapping actual decorated coset");seen.add(u);}
}
a(seen.size===20160&&reps.length===1680,"wrong original degree-two chart orbit");
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a}
function primitive(r){let g=0n;for(const z of r){g=gcd(g,z);if(g===1n)break}return g>1n?r.map(x=>x/g):r;}
function reducer(n){
 const base=Array(n).fill(null);let rank=0;
 function reduce(u,t=false){
  let r=[...u];
  for(let i=0;i<n;i++)if(r[i]){
   const w=base[i];
   if(!w){if(t){base[i]=primitive(r);rank++;}return false;}
   const b=w[i],d=r[i],g=gcd(b,d),l=b/g,k=d/g;
   for(let j=i;j<n;j++)r[j]=l*r[j]-k*w[j];r=primitive(r);
  }
  return true;
 }
 return {reduce,get rank(){return rank}};
}

function unitSpan(rows,n) {
 const A=rows.map(u=>[...u]);let k=0;
 for(;k<n;k++){
  let h=-1,b=-1;
  for(let i=k;i<A.length&&h<0;i++)for(let j=k;j<n;j++)
   if(A[i][j]===1n||A[i][j]===-1n){h=i;b=j;break;}
  if(h<0)return k;
  [A[h],A[k]]=[A[k],A[h]];
  if(b!==k)for(const u of A)[u[b],u[k]]=[u[k],u[b]];
  for(let i=k+1;i<A.length;i++)if(A[i][k]){
   const c=A[i][k]*A[k][k];A[i][k]=0n;
   for(let j=k+1;j<n;j++)if(A[k][j])A[i][j]-=c*A[k][j];
  }
 }
 return k;
}

const result=[];
let unitPivots=0;
for(const [name,n,M,frames]of [
 ["comb",8,basic8,[...norm.values()]],["tied upper tensor square",64,square,[...norm.values()]],
 ["third exterior quota",56,quota,[...norm.values()]],["decorated G2",6,g2,reps]]){
 const spectra=[{},{}];let tests=0;
 for(const F of frames)for(const s of [0,1]){
  const bs=L.flatMap(l=>M.get(ap(F,l))[s^1]);
  const R=reducer(n);for(const x of bs)R.reduce(x,true);
  const k=unitSpan(bs,n);if(k!==n)throw Error("exact unit test failed for "+[name,F,s,k]);unitPivots+=k;
  for(const x of M.get(ap(F,miss))[s^1])a(R.reduce(x),name+" literal target exception "+[F,s]);
  const b=n-R.rank;spectra[s][b]=(spectra[s][b]??0)+1;tests++;
 }
 result.push({name,tests,spectra});
}
return {normals:norm.size,G2stabilizer:G.length,unitPivots,cases:result};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(verifyTargets(),null,2));
