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

 return (()=>{
 const j=Q.nodes[0], a=j.a, n=N[a];
 ck(a===0&&n===44,'wrong canonical E0+ source slot');
 const v=Id(n)[30], om=[3,5], mate=[...om];
 const u=h=>v.map((x,k)=>x-dot(G[a][h][k],v)), u1=u(0),u4=u(2);
 ck(eq(u1,dense(n,[[28,-1]]))&&eq(u4,dense(n,[[4,-1],[5,-1],[6,-1],[7,-1]])),'wrong sparse companion corrections');
 const Q2=G[a][1], P1=G[a][0], P4=G[a][2];
 ck(x[a].every(w=>!dot(w,v))&&Q2.every(w=>!dot(w,v))&&marks[a][5].every(w=>!dot(w,v)),'second read is not strict and carried');
 ck(marks[a][3].every(w=>!dot(w,u4)),'fourth correction loses A3');
 const orig=Q2.concat(marks[a][5],mm(marks[a][3],ds(Id(n),P4),n));
 const dims=[orig,orig.concat(ds(Id(n),P1)),orig.concat(ds(Id(n),P4))].map(A=>n-herm(A,n).r);
 ck(dims.join()==='12,0,0','wrong local both-companion necessity');
 const ys=B.map(f=>dot(praw(row(f,oldPre,456),j),v)*-1n);
 ck(ys[3]===-683129n&&ys[7]===-2207580n&&-193109n*ys[3]+59757n*ys[7]===1n,'nonprimitive actual W read');
 const oldN=B[3].map((x,k)=>-193109n*x+59757n*B[7][k]),oldRead=L.map(l=>dot(l,oldN));
 ck(eq(oldRead,dense(12,[[3,-193109],[7,59757]])),'wrong W5 restored-I lift');
 const has=(omit,l)=>!omit.includes(l),sd=(o,X,h)=>+[h,...X].every(l=>has(o,l));
 const valid=(s,t)=>!has(s,2)&&has(t,2)&&[1,4].every(l=>has(s,l)===has(t,l))&&K.every(l=>!has(s,l)||has(t,l));
 const setup=[[[2,9],[3,7],[2,8],[3,9]],[[2,12],[3,10],[2,11],[3,12]]];
 for(const [D,T,Dp,Tp] of setup){
  ck(valid(D,T)&&valid(Dp,T)&&valid(D,Tp),'bad W5 restored-I scalar unit');
  ck(sd(Dp,I,3)&&sd(Dp,W,3)&&sd(T,I,2)&&!sd(Tp,W,2)&&sd(Tp,U,2),'wrong W5 balanced cut');
 }
 ck(sd(om,W,2)&&![U,W,I].some(X=>sd(om,X,3))&&![U,I].some(X=>sd(om,X,2)),'new scalar is not W-only target');
 ck(![U,W,I].some(X=>[2,3].some(h=>+[h,...X].every(l=>mate.includes(l)))),'true signed natural mate changes a relative cut');
 const scalar=Function('E',pub.slice(0,cut)+'\nreturn buildE(E);')(E).ambient.filter(z=>z.d===1),seen=new Map();
 for(const a of scalar)for(const m of [a.P,a.Q]){const k=labels.filter(l=>m[l].length).join();seen.set(k,(seen.get(k)??0)+24);}
 const Ecost=seen.get(labels.filter(l=>has(om,l)).join())??0,mateCost=seen.get(mate.join())??0;
 const priorOmit=Panel.picked.filter((_,k)=>!retired.has(k)).map(([,k])=>Panel.occ[k].excluded).concat(Icert.extension.map(()=>[2,8]),setup.flat());
 ck(seen.size===40&&Ecost===0&&mateCost===0&&priorOmit.every(o=>o.join()!==om.join())&&4n*28541n<1396800n,'occupied signed scalar stock');
 return {sourceSlot:0,sourceType:0,read:ys.map(String),unit:'1',hostile:{dimensions:dims},stock:{Ecost,mateCost,availableNumerator:1396800,denominator:28541},U:[164,164],I:[78,78],W:[212,181]};
 })();`;
check(wa.includes("return {fixedSource:") && wa.includes('if(typeof process!=='),"wrong scalar obstruction replay pin");
const result=new Function(wa.slice(0,wa.indexOf('if(typeof process!==')).replace("return {fixedSource:",extra+"\nreturn {fixedSource:")+"\nreturn audit;")()(...base.slice(0,3),...base.slice(3).map(JSON.parse));
console.log(JSON.stringify(result,null,2));
