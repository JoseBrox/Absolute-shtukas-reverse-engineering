"use strict";
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const dir=process.argv[2]||".", ck=(p,m)=>{if(!p)throw Error(m)};
function pin(f,h){const x=fs.readFileSync(path.join(dir,f));ck(createHash("sha1").update("blob "+x.length+"\0").update(x).digest("hex")===h,"pin "+f);return x.toString("utf8");}
const pub=pin("sixteen-letter-compatible-outgoing-comparison.js","6e60551abe5ece6be170b5b3cd3254f2b4a03231");
const E=pin("sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js","5bfdcda3130ace3ce3671444882e0fb5add23fe7");
const D=pin("sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js","4f8479776deb26dcb086e4b751b2b1c1ad38b71a");
const S=JSON.parse(pin("sixteen-letter-eight-donor-small-integral-isomorphism.json","2eb2fd3e7697220d80fe8a58e2b364be239e489c"));
const nat=pin("sixteen-letter-fixed-UW-integral-signed-second-head.js","759be211f6c56c283e7ea868634e2ea6fff217f1");
const w5=pin("sixteen-letter-w5-historical-scalar-read-unit.js","642fec4f5eea53400d24da6960cfcfdbbff86d7c");
const auto=pin("sixteen-letter-fixed-W-scalar-obstruction.js","6466990b322bf5b560f12a62bab930aa28b7e556");
const comb=pin("sixteen-letter-adjoint-compatible-W-incoming-extension.js","a1d3e2fd903900e747899e2a2607750f5d7c286e");
const or=pin("sixteen-letter-or3-or1-signed-unit.js","ae955c6abae02083e7b92d6b1803db3ed94f5888");
const panel=JSON.parse(pin("incoming-intersection-replay/scalar-panel.json","ffc114fefcd0686bc587ba11c050fe40a253e6da"));
const ic=JSON.parse(pin("relative-U-degree-two-replay/intersection-certificate.json","a8c7a36d6a5bf65710d546579b18e57bb4f27d6c"));
const Q=Function("E","D","S",pub.slice(0,pub.indexOf('const fs=require("node:fs")'))+"\nreturn auditSmall(E,D,S);")(E,D,S);
const bridge=or.slice(or.indexOf("source.slice(start,end)+")+"source.slice(start,end)+".length,or.indexOf(")();"));
const prefix=JSON.parse(bridge).split("const S=one(8)")[0];
const G=Function(comb.slice(comb.indexOf("const ck="),comb.indexOf("const {T,G,M,order,mate}=R"))+prefix+"return G;")();
const setup=JSON.parse(nat.match(/const setup=(\[[^\n;]+\]);/)[1]);
const om=JSON.parse(nat.match(/\bom=(\[[0-9,]+\])/)[1]), tri=JSON.parse(nat.match(/const tr22=(\[[0-9,]+\])/)[1]);
const bw=w5.split("const insert=")[1].split(";\nconst src")[0], w=JSON.parse(bw), z=JSON.parse(w.match(/const zMask24=(\[[0-9,]+\])/)[1]);
ck(w.includes("length:12")&&w.includes("setup[+(i>=6)]"),"actual W5 repeats");
const old=auto.match(/const retired=new Set\((\[[0-9,]+\])\), changed=(\d+);/), retired=new Set(JSON.parse(old[1])), changed=Number(old[2]);
ck(auto.includes("omit:[2,8]"),"actual intersection scalar mask");
const sc=panel.picked.flatMap(([,k],i)=>{const a=panel.occ[k].excluded;return !retired.has(i)&&i!==changed&&[4,9,12].every(l=>!a.includes(l))?[a]:[];}).concat(ic.extension.map(()=>[2,8]));
const scalar=[om,tri,...Array.from({length:6},()=>setup.flat()).flat(),...sc.flatMap(a=>[a,z])];
ck(sc.length===26&&scalar.length===102,"actual scalar inventory");
const labels=Array.from({length:15},(_,i)=>i+1), W=Q.T.map(t=>t.n).concat([64,64,64,64]);
const nc=Q.T.map((_,t)=>Q.nodes.filter(j=>j.a===t).length).concat([1,1,1,1]);
const marks=Q.T.map(t=>Object.fromEntries(labels.map(l=>[l,t.M[l].map(w=>w.map(BigInt))]))).concat(G.map(g=>g.marks));
ck(nc.join()==="4,4,2,2,1,1,1,1,1,1,1,1"&&W.reduce((s,n,i)=>s+n*nc[i],0)+2*scalar.length===1372,"raw typed census");
let stacks=0,pivots=0;
function unitRank(A,n){
 const R=A.map(v=>v.slice());stacks++;
 let k=0;
 for(;k<n&&k<R.length;k++){
  let h=-1,b=-1;
  search:for(let i=k;i<R.length;i++)for(let j=k;j<n;j++)if(R[i][j]===1n||R[i][j]===-1n){h=i;b=j;break search;}
  if(h<0)break;
  [R[k],R[h]]=[R[h],R[k]];
  for(const u of R)[u[k],u[b]]=[u[b],u[k]];
  const d=R[k][k], cols=[];for(let j=k+1;j<n;j++)if(R[k][j])cols.push(j);
  for(let i=k+1;i<R.length;i++)if(R[i][k]){const v=R[i][k]*d;for(const j of cols)R[i][j]-=v*R[k][j];R[i][k]=0n;}
  for(const j of cols)R[k][j]=0n;
 }
 ck(R.slice(k).every(w=>w.slice(k).every(z=>z===0n)),"unsigned nonunit residue");pivots+=k; return k;
}
const pair=labels.map(_=>labels.map(_=>0));
for(const [i,t] of marks.entries()){
 const N=W[i], r=labels.map(l=>unitRank(t[l],N));
 for(const l of labels){pair[l-1][l-1]+=nc[i]*r[l-1];for(const k of labels)if(l<k)
  pair[l-1][k-1]+=nc[i]*(r[l-1]+r[k-1]-unitRank(t[l].concat(t[k]),N));}
}
for(const l of labels)for(const k of labels)if(l<=k){pair[l-1][k-1]+=scalar.filter(M=>M.includes(l)===M.includes(k)).length;pair[k-1][l-1]=pair[l-1][k-1];}
ck(stacks===1440&&pivots===68000&&pair.every((u,i)=>u[i]===686),"whole-carrier rank receipt");
const sig=pair.map((u,i)=>[u.reduce((a,b)=>a+b,0)-u[i],Math.min(...u.filter((_,k)=>k!==i))]);
ck(new Set(sig.map(t=>t.join())).size===15&&pair[1][2]===310&&pair[1][5]===417,"all labels distinct; physical swap hostile");
ck(createHash("sha1").update(JSON.stringify(pair)).digest("hex")==="9d9399db2a04b673d180c7f60e3b4032a2b6fba3","independent full table digest");
const key=a=>a.slice().sort((x,y)=>x-y).join(","), census={};
for(const a of scalar)census[key(a)]=(census[key(a)]??0)+1;
function rank(S){let b=Array(4).fill(0),j=0;for(let i of S)for(let k=3;k>=0;k--)if(i>>k&1){if(b[k])i^=b[k];else{b[k]=i;j++;break;}}return j;}
const min=[102,102], arg=[[],[]], stab=[];let total=0;
for(const a of labels)for(const b of labels)for(const c of labels)for(const d of labels){
 const v=[a,b,c,d];if(rank(v)!==4)continue;total++;
 const g=l=>v.reduce((z,x,j)=>z^(l>>j&1?x:0),0), rev={};
 for(const M of scalar){const w=key(M.map(g));rev[w]=(rev[w]??0)+1;}
 const cost=Object.entries(rev).reduce((s,[w,n])=>s+Math.max(0,n-(census[w]??0)),0);
 if(!cost){stab.push(v);continue;}
 for(const j of (v.every(x=>[1,2,4,8].includes(x))?[0,1]:[0])){if(cost<min[j]){min[j]=cost;arg[j]=[];}if(cost===min[j])arg[j].push(v);}
}
ck(total===20160&&JSON.stringify(stab)==="[[1,2,4,8]]"&&min.join()==="20,52","typed scalar orbit receipt");
console.log(JSON.stringify({stacks,pivots,signature:sig,pair,census,total,stab,min,arg}));
