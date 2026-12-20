#!/usr/bin/env node
"use strict";
function audit(C,E,D,ci,bo){
const ck=(x,s)=>{if(!x)throw Error(s)}, r=n=>Array.from({length:n},(_,i)=>i), L=r(16).slice(1), H=L.slice(0,7);
const cp=Function("E","D",C.slice(0,C.indexOf('const fs=require("node:fs"),Esource='))+"\nreturn fourfoldPhysical(E,D);")(E,D);
const es=E.slice(0,E.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="))
 .replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
const ee=Function("reps",es+"\n const G=degreeOneNaturalCompanionQuartets();return reps.map(q=>complementaryCoordinatePacket(G,q));");
const [U,W]=[[1,5,13],[4,9,12]], I=U.concat(W), labels=[1,4,5,8,9,12,13], cuts=[[],U,W,I,...labels.map(l=>[l])];
const zero=()=>cuts.map(()=>[0,0]), plus=(A,B,t=1)=>A.map((v,i)=>[v[0]+t*B[i][0],v[1]+t*B[i][1]]),
 dx=A=>A.map(([p,x])=>p-x), weight=d=>22*d[0]-2*d[4]+23*d[5]+23*d[6]-22*(d[7]+d[8]+d[9]+d[10]);
const ap=(F,l)=>F.reduce((s,x,i)=>s^(l&(1<<i)?x:0),0), par=x=>{let b=0;for(;x;x&=x-1)b^=1;return b;};
const V=[0,1,2,4,8], edges=new Map(V.flatMap((v,i)=>V.slice(i+1).map((w,j)=>[v^w,[i,i+1+j]])));
const HH=[];for(const x of [1,4,5])for(const y of [1,4,5])if(x!==y)for(const a of [0,2])for(const b of [0,2])HH.push([x^a,2,y^b,8]);
const frames=F=>HH.map(T=>T.map(l=>ap(F,l)));
const graph=(F,s)=>{
 function dim(l){
  const marks=l.map(x=>ap(F,x));
  if(!s){if(marks.some(x=>x!==15&&!edges.has(x)))return 0;
   const a=marks.filter(x=>x!==15);return !a.length?4:new Set(a).size===1?1:0;
  }
  if(marks.includes(15))return 0;
  const u=[0,1,2,3,4];for(const x of marks)if(edges.has(x)){const [i,j]=edges.get(x),a=u[i],b=u[j];for(let k=0;k<5;k++)if(u[k]===a)u[k]=b;}
  return new Set(u).size-1;
 }
 return cuts.map(M=>[dim([3,...M]),dim([2,...M])]);
};
const scalar=(M,s)=>{
 const b=l=>M.includes(l)!==!!s;
 return cuts.map(L=>[3,2].map(j=>+(b(j)&&L.every(b))));
};
const id=n=>r(n).map(i=>r(n).map(j=>BigInt(i===j))), e=id(8);
const kron=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
const base=l=>{
 if(l<8)return [e,e,r(8).map(y=>par(l&y))];
 const x=l&7, q=r(8).map(y=>y?BigInt(-par(x&y)):1n);
 return [[q,...e.slice(1)],[e[0],...H.map(y=>e[y].map((x0,j)=>j?x0:BigInt(par(x&y))))],[1,0,0,0,0,0,0,0]];
};
const r8=r(8);
function tensor(l,s){
 const [A,B,a]=base(l);
 return r8.flatMap(i=>r8.flatMap(j=>(s?!a[i]&&!a[j]:a[i]||a[j])?[kron((s?B:A)[i],(s?B:A)[j])]:[]));
}
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
function rank(A,n){
 const p=Array(n).fill(null);let n0=0;
 for(const v of A){
  const u=[...v];
  for(let j=0;j<n;j++)if(u[j]){
   if(!p[j]){p[j]=u;n0++;break;}
   const a=p[j],c=gcd(a[j],u[j]),m=a[j]/c,b=u[j]/c;
   let d=0n;for(let k=j;k<n;k++){u[k]=m*u[k]-b*a[k];d=gcd(d,u[k]);}
   if(d>1n)for(let k=j+1;k<n;k++)u[k]/=d;
  }
 }
 return n0;
}
const ts=[0,1].map(s=>new Map(L.map(l=>[l,tensor(l,s)])));
function or(F,s){
 const ann=l=>ts[s^1].get(ap(F,l)), h=l=>64-rank(l.flatMap(ann),64);
 return cuts.map(M=>[h([3,...M]),h([2,...M])]);
}
function normal(m){
 let a=1;while(!(a&m))a*=2;
 let b=1;
 return [1,2,4,8].map(x=>{const t=x&m?8:0;if(a===x)return t;const u=b;b*=2;return u^t;});
}
function pairOR(m,l,k,s){
 const mk=l=>par(m&l)?1:4,u=mk(l),v=mk(k),x=l===k?u:u===4&&v===4?2:0,
  k0=(8-u-v+x)**2;
 return s?k0:64-(8-u)**2-(8-v)**2+k0;
}
let orb=[], signEqual=0;
for(const m of L){
 const F=normal(m),Q=[0,1].map(s=>or(F,s));
 for(const s of [0,1]){
  const B0=Q[s];
  for(const [j,l] of labels.entries())ck(B0[j+4].join()===[pairOR(m,3,l,s),pairOR(m,2,l,s)].join(),"OR literal two-cut mismatch");
  ck(weight(dx(B0))>=0,"negative OR normal");
 }
 ck(weight(dx(Q[0]))===weight(dx(Q[1])),"wrong true-sign weighting");signEqual++;
 orb.push([m,weight(dx(Q[0]))]);
}
const inM=ci.picked.map(([,j])=>ci.occ[j].excluded).concat([[2,8],[2,8]]),
 outM=bo.assignment.map(v=>v.omitted);
ck(inM.length===36&&inM.every(m=>m.includes(2)&&!m.includes(3))&&outM.length===34&&outM.every(m=>!m.includes(2)),"actual incoming/outgoing source masks");
const recv=[
 [[1,7,8,2],[1,11,4,2],[1,7,8,4],[1,13,2,4],[1,11,4,8]],
 [[1,13,2,8],[2,7,8,1],[2,11,4,1],[2,7,8,4],[2,14,1,4]],
 [[2,11,4,8],[2,14,1,8],[4,7,8,1],[4,13,2,1],[4,7,8,2]],
 [[4,14,1,2],[4,13,2,8],[4,14,1,8],[8,11,4,1],[8,13,2,1]]
];
const seen=new Set(), lock=(F,t)=>{const k=F.join();ck(!seen.has(k),"reused actual physical G1 chart "+t+" "+k);seen.add(k);};
const eused=new Map(),addUse=(M,s,c,A)=>{const T=s?L.filter(x=>!M.includes(x)):M, k=T.join();A.set(k,(A.get(k)??0)+c);};
const quarterly=cp.quarters.map((Q,j)=>{
 const EP=ee(Q.E0.concat(Q.E1).map(t=>t.rep));
 let A=zero(),G=zero(), KR=[null,null];
 for(const p of EP){
  const a=p.ambient.filter(x=>x.d===4),b=p.ambient.filter(x=>x.d===1);
  ck(a.length===4&&b.length===28,"actual E shape");
  for(const {A:F} of a){lock(F,"E");for(const s of [0,1])A=plus(A,graph(F,s));}
  for(const {A:M} of b)for(const s of [0,1]){A=plus(A,scalar(M,s));addUse(M,s,1,eused);}
 }
 for(const T of [Q.A,Q.J])for(const F of frames(T.r)){lock(F,"clean solved");for(const s of [0,1])A=plus(A,graph(F,s));}
 for(const T of recv[j]){
  let B=[zero(),zero()];
  for(const F of frames(T)){lock(F,"clean K");for(const s of [0,1])B[s]=plus(B[s],graph(F,s));}
  if(!KR[0])KR=B;else ck(B.every((v,k)=>JSON.stringify(v)===JSON.stringify(KR[k])),"actual K rep changed physical marked ranks");
  G=plus(plus(G,B[0]),B[1]);
 }
 const inS=inM.reduce((s,M)=>plus(s,scalar(M,1)),zero()), outS=outM.reduce((s,M)=>plus(s,scalar(M,1)),zero()),
   R12=or([1,2,8,12],0),R3=or([8,9,2,4],0), S=plus(plus(plus(plus(G,inS),outS),R12,6),R3,6), all=plus(A,S);
 ck(JSON.stringify(S.slice(0,4))===JSON.stringify([[1112,892],[98,137],[124,195],[36,60]]),"incorrect installed added ranks");
 ck(dx(all).join()==="220,-77,-77,-50,-46,90,-78,44,-85,37,-98","wrong installed whole and carried differences");
 ck(weight(dx(all))===7452,"wrong installed separating value");
 return {originalA:A, K:KR,OR:[R12,R3],inS,outS,added:S,all,w:weight(dx(all))};
});
ck(seen.size===288+480&&[...eused.values()].reduce((s,x)=>s+x,0)===1344,"actual physical graph and scalar count");
const pairs=L.flatMap(a=>L.filter(b=>b>a).map(b=>[a,b]));
const tris=[...new Map(pairs.map(([a,b])=>{const t=[a,b,a^b].sort((a,b)=>a-b);return [t.join(),t];})).values()];
const negC=A=>A.flatMap(M=>[0,1].flatMap(s=>{const c=weight(dx(scalar(M,s)));return c<0?[[M,s,c]]:[];}));
const ps=negC(pairs),tt=negC(tris),tot=A=>A.reduce((s,[, ,c])=>s+c,0);
ck(pairs.length===105&&tris.length===35&&tot(ps)===-484&&tot(tt)===-180,"signed scalar inventory charge");
function ratio(n,d){let g=gcd(n,d);return [n/g,d/g];}
const Cpair=ratio(254625n*20160n*4n,105n*3995740n),
      Ctri=ratio(36120n*20160n*4n,35n*3995740n), COr=ratio(1249280n*20160n*4n,64n*20160n*3995740n);
ck(Cpair.join()==="1396800,28541"&&Ctri.join()==="594432,28541"&&COr.join()==="3904,199787","wrong rank weights, sign or orbit stock");
const lower=4n*7452n*28541n+BigInt(tot(ps))*Cpair[0]+BigInt(tot(tt))*Ctri[0];
ck(lower===67701168n,"wrong fractional dual certificate");

const extension = [
 [[2,11],1,12],[[2,14],1,12],[[2,15],1,12],[[2,8],1,10],[[2,8,10],1,4],
 [[2,4],1,12],[[2,9],1,9],[[2,12],1,5],[[2,4,6],1,5],[[2,9,11],1,5],[[2,12,14],1,1],
 [[2,13],1,12],[[2,4],0,12],[[2,6],0,10]
];
const moreOR=[[5,1,1],[11,1,5],[15,1,5]], charges=[];
for(const M of inM.concat(outM))addUse(M,1,4,eused);
const debits=ps.concat(tt).map(([M,s,w])=>{
 const support=s?L.filter(x=>!M.includes(x)):M;
 return [M,s,w,eused.get(support.join())??0];
}).filter(t=>t[3]);
const debit=debits.reduce((x,[,,w,c])=>x-BigInt(w*c),0n);
ck(debit===10464n&&debits.length===8,"wrong already-installed actual negative mask debit");
const sharper=lower+debit*28541n;
ck(sharper===366354192n,"wrong reduced stock lower bound");
let ext=zero();
for(const [M,s,k]of extension){
 const key=(s?L.filter(x=>!M.includes(x)):M).join(), before=eused.get(key)??0;
 addUse(M,s,4*k,eused);const C=M.length===2?Cpair:Ctri;
 ck(BigInt(eused.get(key))*C[1]<=C[0],"finite candidate used scalar stock twice");
 ext=plus(ext,scalar(M,s),k);charges.push([M,s,before,eused.get(key)]);
}
for(const [m,s,k]of moreOR){
 ck(BigInt(4*k)*COr[1]<1344n*COr[0],"finite candidate used OR stock twice");
 ext=plus(ext,or(normal(m),s),k);
}
ck(dx(ext).slice(0,4).join()==="-220,77,77,50","not the proposed whole/U/W/I balance");
const after=dx(plus(quarterly[0].all,ext));ck(after.join()==="0,0,0,0,-190,27,-134,-136,-23,-3,-166","wrong residual carried dimensions after balancing");
return {graphChartIDsPerSign:seen.size,quarter0:quarterly[0],quarterCharges:quarterly.map(x=>x.w),normalWeights:orb,
 signedNegativePair:ps,signedNegativeTriangle:tt,lower:[String(lower),"28541"],debits,sharpRemaining:[String(sharper),"28541"],extension:dx(ext),after,scalarExtensionUsage:charges,
 q4SectorDifferences:[after[0]-after[5],after[5]]};
}
if(typeof process!=="undefined"&&process.argv[1]&&require.main===module){
 const fs=require("fs"), u=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
 console.log(JSON.stringify(audit(...u.slice(0,3),...u.slice(3).map(JSON.parse)),null,2));
}
