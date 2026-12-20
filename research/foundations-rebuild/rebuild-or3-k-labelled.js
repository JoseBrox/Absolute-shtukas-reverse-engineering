"use strict";
// Replay with Node.js. Argument: directory containing the pinned intrinsic-comparison files.
const fs=require("node:fs"), path=require("node:path"), {createHash}=require("node:crypto");
const dir=process.argv[2]||".";
const pins={
 "max11-k-prime-seven-four-copy-repair.js":"984bad3db25c0fa9158bcd861f72a9f73ff74a09",
 "adjoint-compatible-incoming-and-outgoing.js":"602c0238065c1cd5e7b4c4ba733b8b33533b4353",
 "exceptional-graph-coordinate-fourth-head-unit.js":"5bfdcda3130ace3ce3671444882e0fb5add23fe7",
 "degree-one-clean-orbit-fourth-head-unit.js":"4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
 "eight-donor-complementary-transpose.json":"e25c02053d367d50ae02205775ebdf8050a992aa",
 "adjoint-compatible-W-incoming-extension.js":"a1d3e2fd903900e747899e2a2607750f5d7c286e",
 "integral-incoming-U-and-W.json":"5022436fd73ff13e757d9444be7af8877f1e451c",
 "primitive-outgoing-on-the-blind-lattice.js":"af5e6c2b598a4a7d24d49c040c17cf75f837bd7c"
};
const files=Object.fromEntries(Object.entries(pins).map(([name,sha])=>{
 const raw=fs.readFileSync(path.join(dir,"sixteen-letter-"+name));
 if(createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex")!==sha)throw Error("wrong blob "+name);
 return [name,raw.toString("utf8")];
}));

function makeOR3AP(){

const xor=(a,b)=>{let r=0;for(let i=0;i<4;i++)r^=(a>>i&1)&(b>>i&1);return r;};
const lin=([f,g,h,j],m)=>(m&1?f:0)^(m&2?g:0)^(m&4?h:0)^(m&8?j:0);
const e=(n,i)=>Array.from({length:n},(_,j)=>BigInt(i===j));
const Z0=n=>e(n,-1),E=Array.from({length:8},(_,i)=>e(8,i));
const M0=(u,v)=>u.map((x,i)=>x-v[i]);
const T0=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const I0=n=>Array.from({length:n},(_,i)=>e(n,i));
const tens=(A,B)=>A.flatMap(u=>B.map(v=>u.flatMap(x=>v.map(y=>x*y))));
const wordEvent=(x,y)=>xor(x&7,y);
function graphCopy(x){return E.map((r,y)=>BigInt(y===0)-BigInt(wordEvent(x,y)));}
function subspace(x,n){
 if((x>>3)===0)return E.filter((_,y)=>wordEvent(x,y)!==n);
 if(n===0)return [graphCopy(x)];
 return E.slice(1).map((u,i)=>u.map((v,y)=>y===0?BigInt(wordEvent(x,i+1)):v));
}
function foldedRoute(F,name){
 const x=lin(F,name),k=Array.from({length:16},(_,i)=>i).find(i=>[1,2,4,8].every(b=>xor(lin(F,b),i)=== +(b===name))),
 branch=k>>3, j=k&7, sigma=BigInt(2*branch-1);
 if((x>>3)===0)return E.map((u,y)=>{
  if(y===0)return (branch?E.map((_,z)=>BigInt(wordEvent(x,z))):Z0(8));
  return wordEvent(x,y)?u:E[y^j].map(v=>sigma*v);
 });
 const tag=graphCopy(x);
 return E.map((u,y)=>tag.map(v=>v*(y===0?BigInt(branch):y===j?sigma:0n)));
}
function wordOR(F,n){
 const R=[1,2,4].map(l=>{
  const c=foldedRoute(F,l);const u=E.map((v,i)=>M0(v,c[i])),w=tens(u,u);
  return n?T0(w):I0(64).map((v,i)=>M0(v,w[i]));
 });
 const marks=Array.from({length:16},(_,l)=>{
  if(!l)return [];
  const b=subspace(lin(F,l),n);return n?tens(b,b):tens(b,E).concat(tens(E,b));
 });
 return {R,marks};
}
const same=(A,B)=>A.length===B.length&&A.every((r,i)=>r.length===B[i].length&&r.every((x,j)=>x===B[i][j]));

 const add=(...rs)=>rs[0].map((x,i)=>rs.reduce((a,r)=>a+r[i],0n));
 const sc=(t,row)=>row.map(x=>t*x), d=(a,b)=>M0(add(E[a],E[b]),E[a^b]);
 const prod=(a,b)=>tens([a],[b])[0], grp=(...j)=>add(...j.map(i=>E[i]));
 const g=d(1,2);
 const port={
  x:prod(E[2],E[3]),u3:prod(E[3],M0(grp(4,5,6,7),E[0])),
  f3:sc(-1n,prod(g,E[4])),phi:sc(-1n,prod(g,g)),
  A83:prod(g,d(2,6)),A91:prod(g,add(grp(2,4,6),sc(2n,grp(0,1)))),
  A95:sc(2n,prod(g,E[4])),b:sc(-1n,prod(g,d(2,4))),
  obs:[prod(d(1,4),E[4]),prod(E[4],d(1,4))],
  z2:[add(prod(grp(2,3,4),E[7]),prod(E[5],grp(4,5,6))),prod(grp(2,3,4,5),E[5])]
 };
 return {port,orbase:(F,s)=>{
  const a=wordOR(F,s),b=wordOR(F,1-s);
  return {Q:a.R,marks:a.marks,ann:b.marks,i:64};
 }};
}

function inject(source) {
 const begin="const work=String.raw" + String.fromCharCode(96);
 const end=String.fromCharCode(96)+";\nconst got=";
 const l=source.indexOf(begin), r=source.indexOf(end,l+begin.length);
 if(l<0||r<0)throw Error("wrong native work anchors");
 let w=source.slice(l+begin.length,r);
 function rep(a,b) {
  if(w.split(a).length!==2)throw Error("absent or ambiguous native replacement: "+a);
  w=w.replace(a,b);
 }
 const freeze="const P=orSource();\nconst M={Q:P.A.map(B=>sub(bId(64),tr(B))), M:P.C, C:P.M};";
 if(!w.includes(freeze))throw Error("native OR1 C0/M gate not frozen");
 rep("const S=Alt.orbase([8,9,2,4],0), Sd=Alt.orbase([8,9,2,4],1);",
     "const S=AP.orbase([8,9,2,4],0), Sd=AP.orbase([8,9,2,4],1);");
 rep("const N=Alt.orbase([8,1,2,4],0), Nd=Alt.orbase([8,1,2,4],1);",
     "const N=Alt.orbase([8,1,2,4],0), Nd=Alt.orbase([8,1,2,4],1);\n"+
     "for(const [V,s] of [[N,0],[Nd,1]]){const a=AP.orbase([8,1,2,4],s);\n"+
     "if(!V.Q.every((m,j)=>m.toString()===a.Q[j].toString())||\n"+
     "!Object.keys(V.marks).every(j=>V.marks[j].toString()===a.marks[j].toString()&&V.ann[j].toString()===a.ann[j].toString()))throw Error('frozen OR1 control');}");
 rep("const x=vec(64,[19],[]), w=", "const x=AP.port.x, w=");
 rep("const phi=vec(64,[11,19,25,26],[9,10,17,18,27]), v=", "const phi=AP.port.phi, v=");
 rep("const u3=vec(64,[28,29,30,31],[24]), f3=vec(64,[28],[12,20]), t3=", "const {u3,f3}=AP.port, t3=");
 rep([
  "const rule=OW.infos[Q.nodes[i].a===1?0:1], C=Array.from({length:64},()=>Array(type[i].n).fill(0n));",
  " for(const [j,z]of rule.rows)for(const [k,a]of z)C[j][k]=BigInt(a);",
  ' assert0(eq0(C,f3.map(a=>t3.map(b=>a*b))),"old OR3 input does not factor");'
 ].join("\n"),[
  "const rule=OW.infos[Q.nodes[i].a===1?0:1], nativeC=Array.from({length:64},()=>Array(type[i].n).fill(0n));",
  " for(const [j,z]of rule.rows)for(const [k,a]of z)nativeC[j][k]=BigInt(a);",
  " const C=f3.map(a=>t3.map(b=>a*b));",
  ' assert0(eq0(C,nativeC),"AP physical input differs from literal native input");'
 ].join("\n"));
 const al=w.indexOf("const A83=vec("), ah=w.indexOf("const BA=",al);
 if(al<0||ah<=al)throw Error("bad port anchors");
 w=w.slice(0,al)+"const {A83,A91,A95,b}=AP.port;\n"+w.slice(ah);
 rep("const z2=[vec(64,[23,31,39,44,45,46],[]),vec(64,[21,29,37,45],[])];","const {z2}=AP.port;");
 rep("X=Alt.orbase(F,0), Y=Alt.orbase(F,1);","X=AP.orbase(F,0), Y=AP.orbase(F,1);");
 rep("pv=[vec(64,[12,36],[44]),vec(64,[33,36],[37])].map(push22)","pv=AP.port.obs.map(push22)");
 rep("const obs=[vec(64,[12,36],[44]),vec(64,[33,36],[37])];","const {obs}=AP.port;");
 rep("receipts.push({label:'dyadic-pp-observation',depthPairs,ppChecks});",[
  "receipts.push({label:'dyadic-pp-observation',depthPairs,ppChecks});",
  "const quartet=[1,5,13,9], obsSpan=quartet.flatMap(j=>S.marks[j]);",
  "const quartetLengths=[];",
  "for(let h=1;h<=7;h++){const z=obsLogImage(obsSpan,h);assert0(z===48*h-9,'coordinate-join failure');quartetLengths.push(z);}",
  "for(let mask=1;mask<15;mask++){const ids=quartet.filter((_,i)=>mask>>i&1), z=ids.flatMap(j=>S.marks[j]);const s=64-(8-ids.length)**2;",
  " for(let h=1;h<=3;h++)assert0(obsLogImage(z,h)===s*h,'proper quartet subfamily not primitive');}",
  "receipts.push({label:'AP-coordinate-join-obstruction',quartet,quartetLengths});"
 ].join("\n"));
 const factory="const AP=("+makeOR3AP.toString()+")();\n";
 return source.slice(0,l+begin.length)+factory+w+source.slice(r);
}

const out=[];
new Function("require","process","console",inject(files["max11-k-prime-seven-four-copy-repair.js"]))(require,process,{log:s=>out.push(s)});
if(out.length!==1)throw Error("unexpected native output");
const rr=JSON.parse(out[0]);
const labels=["UW-head-stable","prime-seven-four-copy-repair","dyadic-pp-observation","raw-typed-alphabet-test","AP-coordinate-join-obstruction"];
const receipts=labels.map(label=>{const x=rr.markedProfiles.find(t=>t.label===label);if(!x)throw Error("missing "+label);return x;});
console.log(JSON.stringify({oldCarries:rr.oldCarries,newCarries:rr.newCarries,kCarry:rr.kCarry,receipts},null,2));
