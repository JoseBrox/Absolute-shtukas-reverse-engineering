#!/usr/bin/env node
"use strict";
// node check.js exceptional-fourth-head.js clean-fourth-head.js joint-first-fourth.js
// All three files must be read from d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
const [ep,cp,jp]=process.argv.slice(2);
const fs=require("node:fs");
const result=check(...[ep,cp,jp].map(p=>fs.readFileSync(p,"utf8")));
console.log(JSON.stringify(result,null,2));
function check(Esrc,Csrc,Jsrc){
const assert=(v,s)=>{if(!v)throw Error(s);};
const catalog=s=>JSON.parse(s.split(/\r?\n/).find(x=>x.startsWith("const data=")).slice(11).replace(/;\s*$/,""));
const frame=[1,2,4,8], K=[1,4,5,8,9,12,13], bits=Array.from({length:128},(_,i)=>K.filter((_,k)=>(i>>k)&1)); 
const es=Esrc.split("const R=degreeOneNaturalCompanionQuartets(),atlas=")[0]
 .replace("return {frames:base.frames,masks:scalarDonors.map","return {W,Q,frames:base.frames,masks:scalarDonors.map");
const E=new Function(es+`
 const g=degreeOneNaturalCompanionQuartets(), a=graphQuartetOrbitClasses(1,g);
 return a.allBad.map(f=>{let b=complementaryCoordinatePacket(g,f);return {rep:f,W:b.W,q4:b.Q[2]};});
`)();
assert(E.length===24&&E.every(x=>x.q4.length===44),"exceptional inventory");
const cs=Csrc.split("function g1Head14DirectVerify(")[0];
const T=[...catalog(Csrc),{rep:[1,2,4,9]},...catalog(Jsrc)];
const H=new Function("T",cs+`
const g=degreeOneNaturalCompanionQuartets(), D=g1Head14PhysicalOrbits(g);
return T.map(t=>{
 const d=D.classes.find(d=>d.rep.join()===t.rep.join());
 if(!d||d.nbad||d.Qs.length!==6)throw Error("non-clean data");
 const W=d.Qs.flatMap((f,j)=>g.atlas(f.A,t.gauge?.[j]??{}).W);
 for(const w of W)w.d=4;
 const q4=Array.from({length:96},(_,i)=>Array.from({length:96},(_,j)=>(i>>2)===(j>>2)?W[i>>2].E[4][i%4][j%4]:0));
 for(const [i,j,x] of (t.n4??[]))q4[i][j]+=x;
 return {rep:d.rep,W,q4,count:d.n,actualQ4:t.n4!==undefined};});
`)(T);
assert(H.length===46&&H.reduce((s,x)=>s+x.count,0)===660,"approved clean inventory");
assert(new Set(H.map(x=>x.rep.join())).size===46,"duplicate decoration");
const rs=B=>bits.map(S=>[0,1].flatMap(d=>[3,2].map(a=>B.W.reduce((r,w)=>r+rank2(w,
 [a,...S],d),0))));
function rank2(w,L,d){
 let v=0;for(let x=0;x<(1<<w.d);x++)if(L.every(l=>w[d?"P":"Q"][l].every(u=>
 u.reduce((s,a,j)=>s+a*((x>>j)&1),0)%2===0)))v++;
 return Math.log2(v);
}
const minus=([a,b,c,d])=>a-b+c-d;
const EC=E.map(rs),D=[EC[0],...H.map(rs)].map(x=>x.map(minus));
assert(EC.every(x=>JSON.stringify(x)===JSON.stringify(EC[0])),"all 24 E raw ranks");
const cut=(r,u,v)=>r[u]+r[v]-r[u|v], C=(u,v)=>D.map(r=>cut(r,u,v));
const col=H.map((b,i)=>({rep:b.rep,count:b.count,A4:D[i+1][2],W:D[i+1][50],
 simpleSum:cut(D[i+1],51,54),certificate:-11*D[i+1][2]+18*cut(D[i+1],54,115)}));
const ecert=-11*D[0][2]+18*cut(D[0],54,115);
assert(ecert===32&&col.every(x=>x.certificate>=-168),"linear lower bound");
const ix=f=>{const j=H.findIndex(o=>o.rep.join()===f.join());assert(j>=0,"class missing");return j;};
const a=ix([1,7,2,8]), b=ix([1,15,2,4]), b2=ix([1,15,2,7]);
let weakN=0,weakMax=-Infinity,weakEq=0;
for(let u=0;u<128;u++)for(let v=u;v<128;v++){
 const t=C(u,v), z=24*t[0]+4*t[a+1]+t[b+1];weakN++;weakMax=Math.max(weakMax,z);weakEq+=+(z===0);
}
assert(weakN===8256&&weakMax===0&&weakEq===192&&24*D[0][2]+4*D[a+1][2]+D[b+1][2]===0,"five-donor pure certificate");
assert(D[0].every((x,i)=>12*x+D[a+1][i]<=0),"12+1 pure cuts");
assert(12*cut(D[0],51,54)+cut(D[a+1],51,54)===12,"12+1 mixed witness");
const elig=col.map((x,i)=>i).filter(i=>col[i].certificate+168<=72);
const feasible=[]; let first=0;
function seek(k,L,y,s){
 if(L.length===5){if(y!==-48)return;first++;
  for(let u=0;u<128;u++)for(let v=u;v<128;v++)
   if(L.reduce((q,i)=>q+cut(D[i+1],u,v),24*cut(D[0],u,v))>0)return;
  feasible.push(L);return;
 }
 for(let p=k;p<elig.length;p++){
  const i=elig[p], c=col[i];
  if(s+c.certificate+168<=72&&L.filter(j=>i===j).length<c.count)
   seek(p,[...L,i],y+c.A4,s+c.certificate+168);
 }
}
seek(0,[],0,0);
const sorted=L=>[...L].sort((a,b)=>a-b).join();
assert(first===10&&feasible.length===2&&feasible.some(L=>sorted(L)===sorted([a,a,a,a,b]))&&
 feasible.some(L=>sorted(L)===sorted([a,a,a,a,b2])),"all five-donor possibilities");
const Qcut=([S,T],B,kind="image")=>[0,1].flatMap(dual=>[3,2].map(l=>{
 const N=B.q4.length;if(!B.q4)throw Error("no q4");
 const q=B.q4.map((v,i)=>v.reduce((z,x,j)=>((dual?(+(i===j)-B.q4[j][i]):x)&1)?z^(1n<<BigInt(j)):z,0n));
 const selected=[];let off=0;
 for(const w of B.W){for(const L of [S,T])for(let x=1;x<(1<<w.d);x++){
  if(![l,...L].every(k=>w[dual?"P":"Q"][k].every(u=>u.reduce((s,a,j)=>s+a*((x>>j)&1),0)%2===0)))continue;
  const raw=Array.from({length:w.d},(_,j)=>j).reduce((z,j)=>((x>>j)&1)?z^(1n<<BigInt(off+j)):z,0n);
  const image=Array.from({length:w.d},(_,j)=>j).reduce((z,j)=>((x>>j)&1)?z^q[off+j]:z,0n);
  if(kind==="image")selected.push(image);else if(kind==="kernel"&&!image)selected.push(raw);
 }off+=w.d;}
 return binaryRank(selected,N);
}));
function binaryRank(rows,N){
 const p=Array(N).fill(0n);let count=0;
 for(let v of rows)for(let j=N-1;j>=0;j--)if((v>>BigInt(j))&1n){
  if(p[j])v^=p[j];else{p[j]=v;count++;break;}
 }return count;
}
assert([a,b,b2].every(i=>H[i].actualQ4),"actual frozen map not loaded");
const WQ=[[1,12],[4,5,12]], Eproj=E.map(B=>Qcut(WQ,B)), ABproj=[H[a],H[b],H[b2]].map(B=>Qcut(WQ,B));
assert(Eproj.every(v=>v.join()==="9,4,10,13")&&ABproj.map(x=>x.join()).join(";")==="0,0,24,48;0,0,52,0;0,0,52,0","frozen q4 obstruction");
assert(ABproj.slice(1).every(x=>24*minus(Eproj[0])+4*minus(ABproj[0])+minus(x)===4),"five-donor failure");

// Seven-donor lower bound: extend the same exhaustive tests to six.
let sixFirst=0; const sixCut=[];
function seek6(k,L,y,s){
 const n=6-L.length;
 if(y-24*n>-48||y+48*n< -48)return;
 if(!n){if(y!==-48)return;sixFirst++;
  for(let u=0;u<128;u++)for(let v=u;v<128;v++)
   if(L.reduce((q,i)=>q+cut(D[i+1],u,v),24*cut(D[0],u,v))>0)return;
  sixCut.push(L);return;
 }
 for(let i=k;i<H.length;i++){
  const c=col[i];
  if(s+c.certificate+168<=240&&L.filter(j=>i===j).length<c.count)
   seek6(i,[...L,i],y+c.A4,s+c.certificate+168);
 }
}
seek6(0,[],0,0);
assert(sixFirst===91&&sixCut.length===11,"all six-donor unprojected tests");
const witnesses=[[[1,12],[4,5,12]],[[1,9,12],[4,5,9,12]],[[1,4],[12]]];
const wsIndex=[[33,38],[49,54],[3,32]];
const PE=witnesses.map(W=>E.map(B=>minus(Qcut(W,B))));
assert(PE.every((v,i)=>v.every(n=>n===[2,3,0][i])),"all original E q4 witness ranks");
const q1s=new Map();
for(const i of new Set(sixCut.flat())){
 assert(H[i].actualQ4,"unknown q4 in six-donor survivor");
 q1s.set(i,witnesses.map(W=>minus(Qcut(W,H[i]))));
}
const sixPost=sixCut.filter(L=>[0,1].every(j=>L.reduce((s,i)=>s+q1s.get(i)[j],24*PE[j][0])<=0));
assert(sixPost.length===4,"two projected cuts leave four six-donor candidates");
let sixKernel=sixPost.map(L=>{
 const [u,v]=wsIndex[2], val=(r,z)=>cut(r,u,v)-z;
 return L.reduce((s,i)=>s+val(D[i+1],q1s.get(i)[2]),24*val(D[0],PE[2][0]));
});
assert(sixKernel.every(x=>x===24),"all remaining six-donor menus fail actual kernel cut");
const cmp=(a,b)=>{for(let i=0;i<4;i++)if(a[i]!=b[i])return a[i]-b[i];return 0;};
const xor=(f,l)=>f.reduce((z,x,i)=>z^((l>>i)&1?x:0),0),comp=(f,g)=>g.map(v=>xor(f,v));
const perm=a=>!a.length?[[]]:a.flatMap((x,i)=>perm(a.filter((_,j)=>i!==j)).map(s=>[x,...s]));
const right=[1,4,5].flatMap(a=>[1,4,5].filter(d=>d!==a).flatMap(d=>[0,2].flatMap(p=>[0,2].map(q=>[a^p,2,d^q,8]))));
assert(new Set(right.map(f=>f.join())).size===24,"right-coset packet");
const orbit=(seed,R)=>{let O=new Map;for(const p of perm(frame)){const s=comp(p,seed), row=R.map(h=>comp(s,h)).sort(cmp);O.set(row[0].join(),row);}return [...O.values()].sort((a,b)=>cmp(a[0],b[0]));};
const flat=X=>X.flat().map(v=>v.join()), physical=[a,b,b2].map(i=>orbit(H[i].rep,right));
assert(physical.map(x=>x.length).join()==="4,12,12","actual coset counts");
const res=[[3,5,9,2],[1,3,12,4],[1,3,12,7],[1,2,12,5]].map(f=>orbit(f,right));
for(const f of [[3,5,12,11],[3,5,12,14],[3,7,12,9]])res.push(orbit(f,[frame]));
res.push(E.map(e=>e.W.filter(w=>w.d===4).map(w=>w.A)));
for(let i=0;i<physical.length;i++){
 const F=new Set(flat(physical[i]));
 assert(F.size===24*physical[i].length,"coset overlap");
 for(const Y of [...res,...physical.filter((_,j)=>i!==j)])assert(flat(Y).every(r=>!F.has(r)),"forbidden physical overlap");
}
return {cleanClasses:H.length,cleanCosets:H.reduce((q,z)=>q+z.count,0),col,ecert,physical:physical.map(a=>a.map(o=>o[0])),
 fiveBeforeAllCuts:first,fiveAfter:feasible.map(L=>L.map(i=>H[i].rep)),weakN,weakMax,weakEq,Eproj:Eproj[0],ABproj,sixFirst,sixUnprojected:sixCut.length,sixPost:sixPost.map(U=>U.map(i=>H[i].rep)),sixKernel};
}
