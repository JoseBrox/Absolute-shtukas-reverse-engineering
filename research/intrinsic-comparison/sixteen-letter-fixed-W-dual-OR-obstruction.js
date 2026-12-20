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
  "relative-U-degree-two-replay/graph.js": "f7ebb43436c345908e258b1c02462d68da7551f0"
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
const hostCode = String.raw`
ck(blind.length===12 && blind.every(b=>b.slice(26).every(x=>!x)),"blind OR3-vector tail");
const numeric = B => B.map(u=>u.map(Number));
const slots = Q.nodes.map(j => ({type:j.a, v:blind.map(f=>praw(row(f.slice(0,26),oldPre,456),j).map(x=>-x))}));
const targets=[], profiles=[];
for(let m=1;m<=15;m++){
 let z=1; const k=[1,2,4,8].find(x=>x&m);
 const F=[1,2,4,8].map(x=>{const s=x&m?8:0;if(x===k)return s;const u=z;z*=2;return u|s;});
 const op=orbase(F),o={n:64,M:op.A,A:op.M,P:op.P.map(p=>ds(Id(64),tr(p)))};
 const cuts=(l,X)=>unitOr(o,[l,...X]);
 const dims=[U,W,I].map(X=>[cuts(3,X).length,cuts(2,X).length]);
 profiles.push([m,dims]);
 if(dims[0][0]!==dims[0][1]||dims[1][1]===0)continue;
 const nativeW=mm(cuts(3,W),o.P[1],64);
 const hasUnit=p=>p.some(u=>u.some(x=>x===1n||x===-1n));
 if(dims[0][0])ck(m===6&&dims[0][0]===1&&hasUnit(mm(cuts(3,U),o.P[1],64)),"nonempty U not an integral natural unit");
 if(dims[1][1]===1){
  ck([5,6,10,14].includes(m)&&hasUnit(nativeW),"expected primitive native rank-one W");
  continue;
 }
 ck(m===7&&JSON.stringify(dims)==="[[0,0],[1,16],[0,0]]"&&nativeW.length===1&&hasUnit(nativeW),"unexpected dual W candidate");
 ck(nativeW[0][18]===1n||nativeW[0][18]===-1n,"nonunit dual W coordinate 18");
 const reads=Array.from({length:64},(_,i)=>i);
 targets.push({m,F,reads,O:{n:o.n,Q:o.P.map(numeric),M:Object.fromEntries(labels.map(l=>[l,numeric(o.M[l])])),A:Object.fromEntries(labels.map(l=>[l,numeric(o.A[l])]))}});
}
return {slots,targets,profiles,types:Q.T};`;
check(wa.includes("return {fixedSource:") && wa.includes('if(typeof process!=='), "wrong fixed-W replay pin");
const host = new Function(
  wa.slice(0,wa.indexOf('if(typeof process!==')).replace("return {fixedSource:",hostCode+"\nreturn {fixedSource:")+"\nreturn audit;"
)()(...base.slice(0,3),...base.slice(3).map(JSON.parse));
const engine=read("relative-U-degree-two-replay/graph.js"), end=engine.indexOf("\nconst fs=require('fs')");
check(end>=0,"wrong relative-U graph replay pin");
const replay = String.raw`
return (() => {
const expected={7:[12,4,12,4,60,0,0,0]};
const results=[]; let tested=0;
for(const {m,F,reads,O} of H.targets){
 const ir=integerRaw([...H.types,O]), hdim=[];
 for(const [i,S] of H.types.entries()){
  const sys=ir.system(i,H.types.length), modes=components(sys).flatMap(B=>exactKernelPart(B).B);
  hdim.push(modes.length);
  const trace=A=>A.reduce((n,u,j)=>n+u[j],0);
  const part=(T,j,plus)=>{
   const a=j&2?T.Q[0]:sub(Id(T.n),T.Q[0]),b=j&1?T.Q[2]:sub(Id(T.n),T.Q[2]);
   return trace(mm(plus?T.Q[1]:sub(Id(T.n),T.Q[1]),mm(a,b)));
  };
  if(!sys.J.every(([A,B],j)=>A.length===part(S,j,false)&&B.length===part(O,j,true)))throw Error("incomplete projector modes");
  const atoms=sys.J.flatMap(([A,B])=>A.flatMap(a=>B.map(b=>[a.map(BigInt),b.map(BigInt)])));
  const polys=H.slots.filter(s=>s.type===i).flatMap(s=>s.v)
      .map(w=>w.flatMap((x,j)=>x?[[j,x]]:[]));
  for(const z of modes)for(const col of reads){
   const f=Array(S.n).fill(0n);
   for(const [k,q] of z){
    const [a,b]=atoms[k]; if(!b[col])continue;
    for(let j=0;j<S.n;j++)if(a[j])f[j]+=q*a[j]*b[col];
   }
   for(const p of polys){
    if(p.reduce((s,[j,x])=>s+x*f[j],0n))throw Error("blind direction detected");
    tested++;
   }
  }
 }
 if(String(hdim)!==String(expected[m]))throw Error("wrong legal Hom dimensions");
 results.push({m,F,reads,hdim});
}
if(String(results.map(x=>x.m))!=="7"||tested!==119808)throw Error("wrong replay census");
return {fixedWBlind:12,profiles:H.profiles,results,tested,allZero:true};
})();`;
console.log(JSON.stringify(new Function("H",engine.slice(0,end)+replay)(host),null,2));
