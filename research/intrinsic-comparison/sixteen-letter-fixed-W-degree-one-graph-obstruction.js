"use strict";
const fs = require("node:fs"), path = require("node:path"), {createHash}=require("node:crypto");
const dir = process.argv[2] || ".";
const pins = {
  "sixteen-letter-compatible-outgoing-comparison.js": "6e60551abe5ece6be170b5b3cd3254f2b4a03231",
  "sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js": "5bfdcda3130ace3ce3671444882e0fb5add23fe7",
  "sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js": "4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
  "sixteen-letter-eight-donor-small-integral-isomorphism.json": "2eb2fd3e7697220d80fe8a58e2b364be239e489c",
  "incoming-intersection-replay/scalar-panel.json": "ffc114fefcd0686bc587ba11c050fe40a253e6da",
  "relative-U-degree-two-replay/intersection-certificate.json": "a8c7a36d6a5bf65710d546579b18e57bb4f27d6c",
  "sixteen-letter-integral-incoming-U-and-W.json": "5022436fd73ff13e757d9444be7af8877f1e451c",
  "relative-U-degree-two-replay/arrows.json": "0547f4cb5734fb007127a67f42dc47d02073bb4c",
  "sixteen-letter-fixed-W-scalar-obstruction.js": "6466990b322bf5b560f12a62bab930aa28b7e556",
  "relative-U-degree-two-replay/graph.js": "f7ebb43436c345908e258b1c02462d68da7551f0",
};
const check = (v, s) => { if (!v) throw Error(s); };
const read = f => {
  const b=fs.readFileSync(path.join(dir,f));
  check(createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex")===pins[f],"wrong pinned source "+f);
  return b.toString("utf8");
};
const base = [
  "sixteen-letter-compatible-outgoing-comparison.js",
  "sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js",
  "sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js",
  "sixteen-letter-eight-donor-small-integral-isomorphism.json",
  "incoming-intersection-replay/scalar-panel.json",
  "relative-U-degree-two-replay/intersection-certificate.json",
  "sixteen-letter-integral-incoming-U-and-W.json",
  "relative-U-degree-two-replay/arrows.json"
].map(read);
const wa = read("sixteen-letter-fixed-W-scalar-obstruction.js").replace(/^#![^\n]+\n/, "");
const extra=String.raw`
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
 const norm=v=>{const d=v.reduce(gcd,0n),h=v.find(x=>x);return d?v.map(x=>x/(h<0n?-d:d)):v;};
 const P=Array(26).fill(null), merge=(f,t,j)=>{const g=gcd(f[j],t[j]);return norm(f.map((x,k)=>t[j]/g*x-f[j]/g*t[k]));};
 for(let f of out.map(r=>r.slice(0,26))){f=norm(f);for(let j=0;j<26;j++)if(f[j]){
   if(!P[j]){P[j]=f;break;}f=merge(f,P[j],j);
 }}
 for(let j=25;j>=0;j--)if(P[j])for(let i=0;i<j;i++)if(P[i]?.[j])P[i]=merge(P[i],P[j],j);
 ck(P.every((u,j)=>!!u===(j<14)),"wrong rational pivot profile");
 const f24=[0,0,0,1,1,2,2,2,2,1,3,0], f25=[180867,194641,119632,47300,352606,321239,348657,152855,116793,322378,302565,388188];
 const B=Array.from({length:12},(_,i)=>{
   const y=Array.from({length:12},(_,j)=>BigInt(j===10?f24[i]:j===11?f25[i]:+(i===j)));
   return P.slice(0,14).map((u,j)=>{
     const x=-dot(u.slice(14),y);ck(x%u[j]===0n,"invalid free-lattice witness");return x/u[j];
   }).concat(y);
 });
 const L=Array.from({length:10},(_,i)=>[[14+i,1]]).concat([
 [[11,-329039],[12,-952124],[14,952669],[15,5772762],[16,2392327],[17,736914],[18,693987],[19,3384327],[20,-4320533],[21,-1194524],[22,842684],[23,-5540690],[24,1065326]],
 [[11,1],[14,-1157307],[15,-1245442],[16,-765485],[17,342679],[18,-1610868],[19,-764827],[20,-940263],[21,312606],[22,543354],[23,-1417449],[24,-645343]]
 ]).map(u=>dense(26,u));
 ck(blind.length===12&&blind.every(u=>u.slice(26).every(x=>!x))&&out.every(a=>B.every(y=>dot(a,y.concat(Z(6)))===0n)),"wrong blind lattice witness");
 const M=L.map(u=>B.map(v=>dot(u,v))), M0=Id(12);
 M0[10][10]=0n;M0[10][11]=1n;M0[11][10]=1n;M0[11][11]=2483881n;
 ck(EQ(M,M0),"primitive blind reading failed");
 const oldU=Panel.picked.filter((_,k)=>!retired.has(k)).map(([,k])=>Panel.occ[k].excluded).concat(Icert.extension.map(()=>[2,8]));
 ck(oldU.length===32,"wrong retile masks");
 const Eraw=Function("E",pub.slice(0,cut)+"\nreturn buildE(E);")(E), Ecost=new Map();
 for(const a of Eraw.ambient)if(a.d===1)for(const m of [a.P,a.Q]){
   const k=labels.filter(l=>!m[l].length).join();Ecost.set(k,(Ecost.get(k)??0)+24);
 }
 ck(Ecost.size===40,"wrong E inventory");
 const masks=[[2,9],[2,12],[3,7],[3,10]], budget=masks.map(m=>{
   const k=m.join(), e=Ecost.get(k)??0, u=4*oldU.filter(o=>o.join()===k).length, total=e+u+24;
   ck(e===0&&BigInt(total)*28541n<1396800n,"scalar stock exceeded");return {m,e,u,total};
 });
 ck(String(budget.map(o=>o.total))==="32,40,24,24","wrong budget receipt");
 const has=(m,l)=>!m.includes(l), dim=(m,c,h)=>+[h,...c].every(l=>has(m,l));
 const shapes=masks.map(m=>[U,W,I].map(c=>[dim(m,c,3),dim(m,c,2)]));
 ck(JSON.stringify(shapes)==="[[[1,0],[0,0],[0,0]],[[1,0],[0,0],[0,0]],[[0,1],[0,1],[0,1]],[[0,1],[0,1],[0,1]]]","wrong added cuts");
 const legal=(s,t)=>!has(s,2)&&has(t,2)&&[1,4].every(h=>has(s,h)===has(t,h))&&K.every(l=>!has(s,l)||has(t,l));
 let old=0;
 L.forEach((v,i)=>{const j=i<6?0:1,t=masks[j+2];ck(legal(masks[j],t),"illegal new cancellation arrow");v.forEach((x,k)=>{if(x){ck(legal(scal[k].omit,t),"illegal old-source read");old++;}});});
 ck(old===35,"wrong sparse census");
 return {Q:Q.T,Host:Q.nodes.map((j,i)=>({i,type:j.a,raw:B.map(f=>praw(row(f,oldPre,456),j).map(x=>String(-x)))}))};`;
check(wa.includes("return {fixedSource:") && wa.includes('if(typeof process!=='),"wrong scalar obstruction replay pin");
const result=new Function(wa.slice(0,wa.indexOf('if(typeof process!==')).replace("return {fixedSource:",extra+"\nreturn {fixedSource:")+"\nreturn audit;")()(...base.slice(0,3),...base.slice(3).map(JSON.parse));

const body=String.raw`
return (()=>{
const B6=[1,4,8,9,12,13],W=[4,9,12],I=[1,4,5,9,12,13],axes=[1,2,4,8];
const gp=(F,l)=>F.reduce((s,x,i)=>s^((l>>i)&1?x:0),0);
const k=D.indexOf('const graph=degreeOneNaturalCompanionQuartets(), D=');
const nat=new Function(D.slice(0,k)+'\nreturn degreeOneNaturalCompanionQuartets().native;')();
const occupied=new Set();
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.slice(0,i).concat(a.slice(i+1))).map(z=>[x,...z])):[[]];
for(const p of perms(axes))for(const F of buildE(E).frames)occupied.add(F.map(u=>gp(p,u)).join());
const aff=[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1],[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]];
for(const p of aff)for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)
for(const b of [0,2])for(const c of [0,2])occupied.add([a^b,2,d^c,8].map(u=>gp(p,u)).join());
if(occupied.size!==288)throw Error('wrong occupied physical graph IDs');
const act=H.Host.map(h=>({...h,raw:h.raw.map(u=>u.flatMap((v,j)=>v==='0'?[]:[[j,BigInt(v)]]))}));
const rank=A=>{const [r,z]=unitRankAny(A,4);if(z)throw Error('nonunit pivot on graph chart');return r;};
const trace=A=>A.reduce((n,u,j)=>n+u[j],0);
const dim=(T,j,plus)=>{
 const a=j&2?T.Q[0]:sub(Id(T.n),T.Q[0]),b=j&1?T.Q[2]:sub(Id(T.n),T.Q[2]);
 return trace(mm(plus?T.Q[1]:sub(Id(T.n),T.Q[1]),mm(a,b)));
};
const degrees=[0,1,2,3], oldDimensions=H.Q.map(T=>degrees.map(j=>dim(T,j,false)));
let frames=0,outsideI=0,nativeCases=0,identityCases=0,systems=0,checked=0;const fixture={};
function one(F){
 frames++;
 if(occupied.has(F.join())||[2,...B6].some(l=>gp(F,l)===15))return;
 const a=nat(F),Z={n:4,Q:[1,2,4].map(h=>sub(Id(4),tr(a.E[h]))),M:a.Q,A:a.P};
 if(rank([2,...B6].flatMap(l=>Z.A[l]))===4)return;
 const Y=sourcePrimitiveRows(Z,2,B6);
 if(Y.every(u=>Z.A[5].every(f=>!dot(f,u))))return;
 outsideI++;
 const Pw=sourcePrimitiveRows(Z,3,W),J=sourcePrimitiveRows(Z,2,I),E0=sourcePrimitiveRows(Z,3,W.concat([2]));
 for(const A of [Pw,J,E0,Y])if(rank(A)!==A.length)throw Error('nonprimitive cut basis');
 const Nj=mm(Pw,Z.Q[1]).concat(J),Ej=E0.concat(J),rn=rank(Nj),re=rank(Ej);
 if(rank(Nj.concat(Y))>rn)nativeCases++;
 if(F.join()==='7,1,3,9')Object.assign(fixture,{F,Y,E0,J,nativeW:mm(Pw,Z.Q[1])});
 if(rank(Ej.concat(Y))===re)return;
 identityCases++;
 const forms=exactKernelPart({keys:[0,1,2,3],rows:Ej.map(r=>r.flatMap((x,i)=>x?[[i,x]]:[]))}).B.map(r=>
 Array.from({length:4},(_,j)=>r.find(w=>w[0]===j)?.[1]??0n)).filter(f=>Y.some(u=>u.reduce((n,x,i)=>n+f[i]*BigInt(x),0n)));
 const ir=integerRaw([...H.Q,Z]), newDimensions=degrees.map(j=>dim(Z,j,true));
 for(const [i,S] of H.Q.entries()){
   const h=ir.system(i,H.Q.length);
   if(!h.J.every(([A,B],j)=>A.length===oldDimensions[i][j]&&B.length===newDimensions[j]))throw Error('incomplete rational projector basis');
   const modes=components(h).flatMap(B=>exactKernelPart(B).B);
   const atoms=h.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)])));
   for(const z of modes)for(const f of forms){
      const g=Array(S.n).fill(0n);
      for(const [k,q] of z){const [u,v]=atoms[k], b=q*v.reduce((s,x,j)=>s+x*f[j],0n);if(b)for(let j=0;j<S.n;j++)if(u[j])g[j]+=b*u[j];}
      for(const s of act)if(s.type===i)for(const X of s.raw){
        if(X.reduce((n,[x,v])=>n+v*g[x],0n))throw Error('actual graph read detects old W blind direction');
        checked++;
      }
   }
   systems++;
 }
}
function visit(F,V){if(F.length===4){one(F);return;}for(let j=1;j<=15;j++)if(!V.includes(j))visit([...F,j],[...V,...V.map(x=>x^j)]);}
visit([],[0]);
if(String([frames,outsideI,nativeCases,identityCases,systems,checked])!=='20160,1056,384,576,4608,77760')throw Error('wrong complete census');
if(JSON.stringify(fixture)!==JSON.stringify({F:[7,1,3,9],Y:[[0,0,1,0]],E0:[],J:[],nativeW:[[0,0,1,0]]}))throw Error('wrong native nonidentity fixture');
return {frames,occupied:occupied.size,outsideI,nativeCases,identityCases,systems,checked,fixture,allZero:true};
})();`;
const G=read('relative-U-degree-two-replay/graph.js');
const boundary=G.indexOf("\nconst fs=require('fs')");
if(boundary<0)throw Error('wrong graph helper boundary');
console.log(JSON.stringify(new Function('H','E','D',G.slice(0,boundary)+body)(result,base[1],base[2]),null,2));
