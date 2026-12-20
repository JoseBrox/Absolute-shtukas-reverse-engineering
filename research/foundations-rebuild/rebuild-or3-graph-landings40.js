"use strict";
// Node.js. Pass the pinned research/intrinsic-comparison directory.
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const pins={
  "adjoint-compatible-incoming-and-outgoing.js": "602c0238065c1cd5e7b4c4ba733b8b33533b4353",
  "exceptional-graph-coordinate-fourth-head-unit.js": "5bfdcda3130ace3ce3671444882e0fb5add23fe7",
  "degree-one-clean-orbit-fourth-head-unit.js": "4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
  "integral-incoming-U-and-W.json": "5022436fd73ff13e757d9444be7af8877f1e451c"
};
const dir=process.argv[2]||".";
function read(name) {
 const b=fs.readFileSync(path.join(dir,"sixteen-letter-"+name));
 if(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")!==pins[name])
   throw Error("wrong primary blob "+name);
 return b.toString("utf8");
}
const host=read("adjoint-compatible-incoming-and-outgoing.js");
const marker='const fn=new Function("E","D","data","panel","O",';
const begin=host.indexOf(marker),end=host.lastIndexOf('");\nconst r=fn');
const source=JSON.parse(host.slice(begin+marker.length,end+1));
const stop=source.indexOf("function combined(");
if(begin<0||end<=begin||stop<0)throw Error("wrong immutable typed-stock anchors");
const code=source.slice(0,stop);
const work=String.raw`
function rebuildOR36(perm){
 const which=[1,2,4,8], phys=x=>perm.reduce((r,y,i)=>r^((x&which[i])?y:0),0), pole=phys(8);
 const masks=Array.from({length:16},(_,i)=>i), H=masks.filter(y=>!(y&pole)), ind=y=>H.indexOf(y);
 const comb=x=>ind(phys(x)), zero=n=>Array(n).fill(0n);
 const e=(n,i)=>Array.from({length:n},(_,j)=>BigInt(j===i)), E=Array.from({length:8},(_,i)=>e(8,i));
 const parity=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
 const lin=(F,x)=>F.reduce((a,y,i)=>a^((x&which[i])?y:0),0);
 const add=(...R)=>R[0].map((x,i)=>R.reduce((a,r)=>a+r[i],0n));
 const sub=(u,v)=>u.map((x,i)=>x-v[i]),sc=(t,r)=>r.map(x=>t*x),T=M=>M[0].map((_,i)=>M.map(r=>r[i]));
 const tens=(A,B)=>A.flatMap(u=>B.map(v=>u.flatMap(x=>v.map(y=>x*y))));
 const tap=x=>H.map(y=>BigInt(y===0)-BigInt(parity(x,y)));
 function mark(x,s){
  if(!(x&pole))return E.filter((_,i)=>parity(x,H[i])!==s);
  if(!s)return [tap(x)];
  return E.slice(1).map((u,i)=>u.map((v,j)=>j===0?BigInt(parity(x,H[i+1])):v));
 }
 function route(F,h){
  const x=lin(F,h),k=masks.find(z=>which.every(b=>parity(lin(F,b),z)===Number(b===h)));
  const branch=Number(Boolean(k&pole)),j=k^(branch?pole:0),s=BigInt(2*branch-1);
  if(!(x&pole)) return H.map((y,i)=>{
   if(!y)return branch?H.map(z=>BigInt(parity(x,z))):zero(8);
   return parity(x,y)?E[i]:sc(s,E[ind(y^j)]);
  });
  const a=tap(x);
  return H.map(y=>sc(!y?BigInt(branch):y===j?s:0n,a));
 }
 function wordOR(F,s){
  const R=[1,2,4].map(h=>{
   const t=route(F,h),u=E.map((r,i)=>sub(r,t[i])),w=tens(u,u);
   return s?T(w):w.map((r,i)=>sub(e(64,i),r));
  });
  const marks=masks.map(l=>{
   if(!l)return [];
   const m=mark(lin(F,l),s);return s?tens(m,m):tens(m,E).concat(tens(E,m));
  });
  return {R,marks};
 }
 const d=(a,b)=>sub(add(E[comb(a)],E[comb(b)]),E[comb(a^b)]), prod=(u,v)=>tens([u],[v])[0], grp=(...I)=>add(...I.map(i=>E[comb(i)]));
 const g=d(1,2),port={
  x:prod(E[comb(2)],E[comb(3)]),u3:prod(E[comb(3)],sub(grp(4,5,6,7),E[comb(0)])),
  f3:sc(-1n,prod(g,E[comb(4)])),phi:sc(-1n,prod(g,g)),
  A83:prod(g,d(2,6)),A91:prod(g,add(grp(2,4,6),sc(2n,grp(0,1)))),A95:sc(2n,prod(g,E[comb(4)])),b:sc(-1n,prod(g,d(2,4))),
  obs:[prod(d(1,4),E[comb(4)]),prod(E[comb(4)],d(1,4))],
  z2:[add(prod(grp(2,3,4),E[comb(7)]),prod(E[comb(5)],grp(4,5,6))),prod(grp(2,3,4,5),E[comb(5)])]
 };
 return {phys,pole,H,ind,comb,wordOR,port,orbase:(F,s)=>{
  const a=wordOR(F,s),b=wordOR(F,1-s);return {Q:a.R,marks:a.marks,ann:b.marks,i:64};
 }};
}


const ok=(b,s)=>{if(!b)throw Error(s);}, seq=n=>Array.from({length:n},(_,i)=>i);
const eq=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
const EQ=(A,B)=>A.length===B.length&&A.every((r,i)=>eq(r,B[i]));
const zero=r=>r.every(x=>!x), e=(n,i)=>seq(n).map(j=>BigInt(i===j));
const from=n=>Array(n).fill(0n);
const spt=r=>r.flatMap((v,i)=>v?[[i,String(v)]]:[]);
const outer=(r,s)=>r.map(x=>s.map(y=>x*y));
const negT=M=>tr(M).map(r=>r.map(x=>-x));
const {T,raw}=intTypes(E,D); // Does not read the packed comparison or any landing.
const ds=raw.E.ambient.map(v=>v.d);
ok(ds.slice(0,4).join()==="4,4,4,4"&&ds.slice(4).every(n=>n===1)&&ds.reduce((a,b)=>a+b)===44,
 "named graph quartet must precede all 28 scalar lanes");
const free=[5,16,36], CARRY=[1,4,5,8,9,12,13], seeds=[];
function targetEquations(V,la){
 return la.flatMap(l=>V.A[l].map((r,i)=>({name:[l,i],r:r.map(BigInt)}))).concat(
 V.Q.flatMap((G,h)=>tr(G.map((r,j)=>r.map((v,k)=>BigInt(v-Number(j===k&&h!==0)))))
 .map((r,i)=>({name:[16+h,i],r}))));
}
function solveByUnits(rows,n,free){
 const F=new Map(free.map((j,i)=>[j,e(free.length,i)])),steps=[];
 for(;;){
  if(F.size===n)break;
  const before=F.size;
  for(let i=0;i<rows.length;i++){
   const r=rows[i].r, left=r.flatMap((v,j)=>v&&!F.has(j)?[j]:[]);
   if(left.length!==1||r[left[0]]**2n!==1n)continue;
   const j=left[0],v=from(free.length);
   for(const [k,a] of F)for(let l=0;l<v.length;l++)v[l]-=r[j]*r[k]*a[l];
   F.set(j,v);steps.push([j,...rows[i].name]);
  }
  if(F.size===before)throw Error("signed unit elimination did not finish");
 }
 const B=tr(seq(n).map(j=>F.get(j)));
 ok(rows.every(({r})=>B.every(t=>!dot0(r,t))),"residual equation");
 return {B,steps};
}
const phases=[[1,2,4,8],[1,4,2,8],[8,2,4,1],[1,4,8,2],[2,8,1,4]];
const chart=phases.map(p=>{
 const O=rebuildOR36(p), F=[8,9,2,4].map(O.phys), S=O.orbase(F,0),Sd=O.orbase(F,1);
 const {f3:f,u3:u,z2:z}=O.port;
 const eig=S.Q.map(M=>M.map(r=>dot0(r,f)));
 ok(zero(eig[0])&&zero(eig[1])&&eq(eig[2],f)&&dot0(u,f)===1n
  &&z.every(x=>!dot0(x,f)),"local eigen-covector, origin or radical");
 const active=ls=>ls.map(l=>({l,g:S.marks[l].map(r=>dot0(r,f))}));
 const A=active(CARRY).filter(v=>v.g.some(Boolean));
 ok(A.every(v=>v.g.some(x=>x**2n===1n))&&A.map(v=>v.l).join()==="4,8,9,12,13","literal unit mark reads");
 const allUnit=active(seq(15).map(i=>i+1)).filter(v=>v.g.some(x=>x**2n===1n)).map(v=>v.l);
 return {O,F,S,Sd,f,u,z,allUnit,active:A.map(v=>[v.l,v.g.findIndex(x=>x**2n===1n)])};
});
let edges=0, transportedRawEntries=0;
for(let i=1;i<chart.length;i++)for(let j=i+1;j<chart.length;j++){
 const X=chart[i],Y=chart[j], inv=m=>seq(16).find(k=>X.O.phys(k)===m);
 const line=X.O.H.map(m=>Y.O.ind(Y.O.phys(inv(m))));
 const perm=seq(64).map(k=>8*line[k>>3]+line[k&7]);
 ok(new Set(perm).size===64&&X.F.every((m,k)=>Y.O.phys(inv(m))===Y.F[k]),"literal word edge");
 for(const [U,V] of [[X.S,Y.S],[X.Sd,Y.Sd]])for(let q=0;q<3;q++)
  for(let k=0;k<64;k++)for(let l=0;l<64;l++){
   ok(U.Q[q][k][l]===V.Q[q][perm[k]][perm[l]],"true moved head");transportedRawEntries++;
  }
 ok(perm.every((k,r)=>X.f[r]===Y.f[k]&&X.u[r]===Y.u[k]),
  "recomputed forward and signed-mate landing not the same physical edge");
 edges++;
}
const active=chart[0].active.map(a=>a[0]), strict=(X,Y,M)=>bmm(X[1],M).every(zero)&&
 EQ(bmm(M,Y[1]),M)&&[0,2].every(k=>EQ(bmm(X[k],M),bmm(M,Y[k])));
let splitChecks=0;
function split(M,N,n){
 for(const l of CARRY){
  const A=big(M[l]),B=big(N[l]);
  function s(R){return !R.length||smith0(R).length===R.length&&smith0(R).every(x=>x==="1");}
  ok(A.length||B.length,"missing signed mark");
  // Some native raw lists have redundant generators; compress before checking primitive span.
  const norm=R=>R.length?(()=>{const h=hermiteRows(R,n,false);return h.R.slice(0,h.d);})():[];
  const AA=norm(A),BB=norm(B);
  ok(AA.length+BB.length===n&&s(AA)&&s(BB)&&AA.every(a=>BB.every(b=>!dot0(a,b))),
    "opposite mark lattice is not a split actual annihilator");
  splitChecks++;
 }
}
chart.forEach(X=>split(X.S.marks,X.Sd.marks,64));
for(let i=0;i<4;i++)split(T[i].M,T[i].A,T[i].n);
let signedChecks=0, headChecks=0;
function carry(X,Y,C) {
 for(const l of CARRY)for(const r of bmm(big(X[l]),C))for(const z of big(Y[l])){
  ok(!dot0(r,z),"signed mark carry");signedChecks++;
 }
}
const receipts=seq(4).map(i=>{
 const V=T[i], opp=T[i^1], rows=targetEquations(V,active);
 // Exact Smith is an independent rank/kernel check and serves the positive types.
 const S=smith0(rows.map(({r})=>r.slice(0,16)));
 ok(S.length===16-i%2&&S.every(x=>x==="1"),"finite graph-compartment Smith");
 if(!(i%2))return {type:i,graphSmith:["1",16],eligible:false};
 const {B,steps}=solveByUnits(rows,44,free);
 const smith=smith0(rows.map(({r})=>r));
 ok(smith.length===41&&smith.every(x=>x==="1"),"finite full raw Smith");
 const normalized=B[0];
 ok(eq(normalized.slice(16),from(28))&&free.every((j,k)=>eq(B.map(r=>r[j]),e(3,k))),
  "normalization is not an integral graph lift");
 ok(B[1][16]===1n&&B[2][36]===1n&&zero(B[2].slice(0,16)),
  "hostile scalar completion controls");
 ok(normalized[5]===1n&&normalized[1]===1n,"orientation");
 for(const X of chart){
  const ext=targetEquations(V,X.allUnit).map(({r})=>B.map(t=>dot0(r,t)));
  const d=smith0(ext);
  ok(d.join()==="1,1,1","unit-active extra marks did not kill every raw mode");
  for(const t of B){
   const C=outer(X.f,t), M=negT(C);
   ok(strict(X.S.Q,V.Q.map(big),C)&&strict(opp.Q.map(big),X.Sd.Q,M),"true signed companions");
   carry(X.S.marks,V.A,C);carry(opp.M,X.Sd.ann,M);
   ok(X.z.every(z=>zero(bmm([z],C)[0]))&&eq(bmm([X.u],C)[0],t),"raw read or dyadic radical changed");
   headChecks+=8;
  }
 }
 seeds.push({type:i,t:normalized,rows,B});
 return {type:i,eligible:true,graphSmith:["1",15],rawSmith:["1",41],steps,
  landing:spt(normalized),singleScalarTail:spt(B[1]),otherScalarTail:spt(B[2])};
});
const weights=[4,4,2,2,1,1,1,1], types=weights.flatMap((w,i)=>Array(w).fill(i)),
 eligible=types.flatMap((it,i)=>receipts[it]?.eligible?[i]:[]);
const mates=eligible.map(i=>types.flatMap((t,j)=>t===(types[i]^1)?[j]:[])[types.slice(0,i).filter(t=>t===types[i]).length]);
const staleCov=chart[3].f, staleSource=chart[2].S;
const witness=staleSource.Q[1].map(r=>dot0(r,staleCov));
const staleRaw=witness.findIndex(v=>v**2n===1n);
ok(staleRaw>=0,"stale chart covector accidentally passes the literal strict equation");
// Independent prime-power ranks: unit row reduction in the finite ring, no use of Smith estimates.
function ppRank(rows,p,h) {
 const q=p**BigInt(h), rem=x=>(x%q+q)%q, A=rows.map(r=>r.map(rem));
 function inv(x){let a=q,b=x,c=0n,d=1n;while(b){let u=a/b;[a,b]=[b,a-u*b];[c,d]=[d,c-u*d];}
  ok(a===1n,"nonunit pivot");return rem(c);}
 let r=0;
 for(let j=0;j<A[0].length&&r<A.length;j++){
  const i=A.findIndex((v,i)=>i>=r&&v[j]%p!==0n);if(i<0)continue;
  [A[r],A[i]]=[A[i],A[r]];
  const z=inv(A[r][j]);A[r]=A[r].map(x=>rem(x*z));
  for(let i=r+1;i<A.length;i++){const c=A[i][j];if(c)for(let k=j;k<A[i].length;k++)A[i][k]=rem(A[i][k]-c*A[r][k]);}
  r++;
 }
 ok(A.slice(r).every(zero),"nonunit remainder at finite depth");
 return r;
}
let ppChecks=0;
for(const p of [2n,3n,7n])for(let h=1;h<=7;h++)for(let ty=0;ty<4;ty++){
 const rows=targetEquations(T[ty],active).map(({r})=>r);
 ok(ppRank(rows.map(r=>r.slice(0,16)),p,h)===16-ty%2,"finite graph replay");ppChecks++;
 if(ty%2){ok(ppRank(rows,p,h)===41,"finite raw replay");ppChecks++;}
}
return {receipts,eligible,mates,splitChecks,signedChecks,headChecks,ppChecks,edges,transportedRawEntries,
 chartReads:chart.map(X=>({pole:X.O.pole,F:X.F,active:X.active,fullUnitActive:X.allUnit})),
 stale:{sourcePole:chart[2].O.pole,readerPole:chart[3].O.pole,row:staleRaw,col:5,value:String(witness[staleRaw])},
 nativeBlocks:seeds.map(({type,t})=>({type,entries:outer(chart[0].f,t).flatMap((r,i)=>r.some(Boolean)?[[i,spt(r)]]:[])}))};
`;

const result=new Function("E","D",code+work)(read("exceptional-graph-coordinate-fourth-head-unit.js"),
 read("degree-one-clean-orbit-fourth-head-unit.js"));
// Only here load the packed landing file; an output control, never a solver input.
const ctl=JSON.parse(read("integral-incoming-U-and-W.json"));
if(result.nativeBlocks.length!==2||result.nativeBlocks.some((r,i)=>JSON.stringify(r.entries)!==JSON.stringify(ctl.infos[i].rows))||
 JSON.stringify(result.eligible)!==JSON.stringify(ctl.allSixPerQuarter.map(r=>r[0]))||
 ctl.allSixPerQuarter.some(r=>r[1].join()!=="3"))throw Error("independently recovered landings disagree with packed control");
result.nativeCoefficientControl=true;
console.log(JSON.stringify(result,null,2));
