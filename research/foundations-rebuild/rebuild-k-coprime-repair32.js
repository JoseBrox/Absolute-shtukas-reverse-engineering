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

function K31(SUPP){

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

const ZERO=0n,ONE=1n,seq=n=>Array.from({length:n},(_,i)=>i);
const diff=(a,b)=>a.map((x,j)=>x-b[j]),dot=(a,b)=>a.reduce((r,x,i)=>r+x*b[i],0n),apply=(u,A)=>A[0].map((x,i)=>u.reduce((z,a,j)=>z+a*A[j][i],0n));
const Tt=A=>A[0].map((_,i)=>A.map(r=>r[i]));
const Aks=[0,1,2,4,8], vv=Aks.map((v,i)=>e(4,i-1));
const xp=(u,t)=>u.map(x=>t*x), eq=(u,v)=>u.length===v.length&&u.every((x,j)=>x===v[j]), mm=(A,B)=>A.map(u=>apply(u,B)), EQ=(A,B)=>A.length===B.length&&A.every((u,i)=>eq(u,B[i])), iz=u=>u.every(x=>x===ZERO);
const eIx=Object.fromEntries(Aks.flatMap((v,i)=>Aks.flatMap((w,j)=>i<j?[[v^w,{i,j,ev:diff(vv[j],vv[i])}]]:[])));
const id4=I0(4),zero=I=>I0(I).map(u=>u.map(()=>0n)), subj=[1,2,4];
function HFrame(F){
 const P=[],Q=[];
 for(let l=0;l<=15;l++){
  const t=lin(F,l), z=eIx[t];
  if(t===15){P[l]=id4;Q[l]=[];continue;}
  if(!z){P[l]=[];Q[l]=id4;continue;}
  const {i,j,ev}=z,pivot=ev.findIndex(x=>x!==0n);
  P[l]=[ev];
  Q[l]=seq(4).filter(k=>k!==pivot).map(k=>e(4,k).map((w,a)=>a===pivot?-ev[k]*ev[pivot]:w));
 }
 const cuts={};
 for(const h of subj){
  const k=seq(16).find(k=>[1,2,4,8].every(b=>xor(lin(F,b),k)===+(b===h)));
  const beta=Aks.slice(1).map(v=>BigInt(xor(k,v))),z=eIx[lin(F,h)];
  let E;
  if(!z)E=lin(F,h)===15?id4:zero(4);
  else {const v=z.ev, den=dot(beta,v);if(den!==1n&&den!==-1n)throw Error('nontransverse natural split');E=beta.map(x=>xp(v,x*den));}
  cuts[h]={k,beta,E};
 }
 return {F,P,Q,cuts};
}
function orderedQuartets(A){
 const Y=[1,4,5], all=[];
 for(const a of Y)for(const d of Y)if(a!==d)for(const p of [0,2])for(const q of [0,2])all.push([a^p,2,d^q,8].map(x=>lin(A,x)));
 const shifts=[0,2,4,6], used=new Set(), qs=[];
 for(const F of all)if(!used.has(F.join())){
  const block=shifts.map(s=>[F[0]^lin(F,s),...F.slice(1)]);
  for(const z of block)used.add(z.join());
  qs.push({F,block,shifts});
 }
 if(qs.length!==6||used.size!==24)throw Error('atlas partition');
 return qs;
}
function buildQat(q){
 const W=q.block.map(HFrame), beta=W[0].cuts[1].beta, part=[0n,...beta];
 if(W.some(z=>!eq(z.cuts[1].beta,beta)))throw Error('changing beta');
 const occ=W.map(z=>z.P[1].length!==0), live=occ.flatMap((x,i)=>x?[i]:[]), dead=occ.flatMap((x,i)=>x?[]:[i]), r=live.length,full=W.findIndex(z=>z.P[1].length===4);
 const eff=[2,4].filter(h=>{
  const z=eIx[lin(q.F,h)];if(!z)return false;
  const p=part[z.i],b=[0n,...W[0].cuts[h].beta].filter((x,i)=>part[i]!==p);
  return new Set(b).size>1;
 });
 if(full>=0&&eff.length===2)throw Error('bad quartet');
 const selector=W.map(z=>{
  const real=eIx[lin(z.F,1)];
  if(real)return xp(real.ev,dot(beta,real.ev));
  const w=Object.values(eIx).sort((a,b)=>(Aks[a.i]^Aks[a.j])-(Aks[b.i]^Aks[b.j])).find(a=>dot(beta,a.ev)!==0n);
  let u=xp(w.ev,dot(beta,w.ev));
  for(const h of [2,4])if(eIx[lin(z.F,h)])u=diff(u,apply(u,z.cuts[h].E));
  if(dot(beta,u)!==ONE)throw Error('unit split missing');
  return u;
 });
 function redistribution(s){
  if(occ[s])return e(4,s);
  if(r===0)return e(4,-1);
  if(r===1||r===3)return occ.map(BigInt);
  if(r===2)return e(4,live[dead.indexOf(s)]);
  throw Error('occupancy');
 }
 const phase=s=>eff.length&&(q.shifts[s]&eff[0])?-1n:1n;
 const P1=I0(16).map((_,i)=>{
  const s=i>>2,b=i&3,t=beta[b],x=e(4,b),res=diff(x,xp(selector[s],t)),red=redistribution(s);
  return W.flatMap((_,j)=>selector[j].map((v,k)=>t*red[j]*v+(j===full?res[k]*(beta[k]?phase(s)*phase(full):1n):0n)));
 });
 const native=h=>I0(16).map((_,i)=>W.flatMap((z,j)=>j===i>>2?z.cuts[h].E[i&3]:e(4,-1)));
 return {P1,P2:native(2),P4:native(4),W,full,eff,occ,selector};
}
function kFromLabels(rep){
 const q=orderedQuartets(rep).map(buildQat);
 const diag=key=>I0(96).map((_,i)=>q.flatMap((x,j)=>j===i>>4?x[key][i&15]:e(16,-1)));
 const P1=diag("P1"),P2=diag("P2"),P4nat=diag("P4"), frames=q.flatMap(x=>x.W);
 function marks(side){
  return seq(16).map(l=>frames.flatMap((z,i)=>z[side][l].map(row=>seq(96).map(j=>j>>2===i?row[j&3]:0n))));
 }
 return {q,frames,P1,P2,P4nat,P:marks("P"),Q:marks("Q")};
}

const ck=(b,s)=>{if(!b)throw Error(s)};
function kernelUnit(A,n){
 const B=A.map(u=>u.slice()),J=seq(n);let k=0;
 for(;k<n&&k<B.length;k++){
  let h=-1,b=-1;
  for(let i=k;i<B.length&&h<0;i++)for(let j=k;j<n;j++)
   if(B[i][j]===1n||B[i][j]===-1n){h=i;b=j;break;}
  if(h<0){ck(B.slice(k).every(row=>row.slice(k).every(x=>!x)),'nonunit residual');break;}
  [B[h],B[k]]=[B[k],B[h]];
  if(b!==k){for(const row of B)[row[b],row[k]]=[row[k],row[b]];[J[b],J[k]]=[J[k],J[b]];}
  if(B[k][k]===-1n)B[k]=B[k].map(x=>-x);
  for(let i=k+1;i<B.length;i++)if(B[i][k]){const x=B[i][k];for(let j=k;j<n;j++)B[i][j]-=x*B[k][j];}
 }
 const U=[];
 for(let h=k;h<n;h++){
  const u=e(n,h),v=e(n,-1);
  for(let i=k-1;i>=0;i--)u[i]=-dot(u,B[i]);
  J.forEach((j,i)=>v[j]=u[i]);ck(A.every(row=>dot(v,row)===0n),'kernel arithmetic');U.push(v);
 }
 return {rank:k,U};
}
const K=kFromLabels([1,7,8,2]),I=I0(96),q4=K.P4nat.map(r=>r.slice());
for(const [i,j,x]of SUPP)q4[i][j]+=BigInt(x);
const q1=K.P1,q2=K.P2,N=[q1,q2,q4].map(Q=>I.map((v,i)=>diff(v,Tt(Q)[i]))); 
ck(EQ(mm(q1,q1),q1)&&EQ(mm(q4,q4),q4)&&EQ(mm(q1,q4),mm(q4,q1)), 'frozen released heads mismatched');
ck(q2.every(iz),'expected K natural q2 blind');
const P=K.P,Q=K.Q,U=[1,5,13],W=[4,9,12];
const cu=kernelUnit(U.flatMap(i=>P[i]),96).U,cw=kernelUnit(W.flatMap(i=>P[i]),96).U;
const L=Q[3].concat(cu,cw), C=[I,N[0],N[2],mm(N[0],N[2])].flatMap(M=>mm(L,M)), ker=kernelUnit(C,96);
const support=u=>u.flatMap((x,i)=>x?[[i,String(x)]]:[]), fmt=A=>A.map(support);
const AP=wordOR([8,9,2,4],0),AM=wordOR([8,9,2,4],1), d=M0(E[1].map((x,i)=>x+E[2][i]),E[3]),phi=tens([d],[d])[0].map(x=>-x);
const lam=AM.R.map(m=>{const r=apply(phi,m);return eq(r,phi)?1:iz(r)?0:99;});ck(lam.join()==='1,1,0','phi eigenvalues');
const labels=[1,4,5,8,9,12,13],active=labels.filter(l=>AP.marks[l].some(r=>dot(phi,r)!==0n));
const A=q1.map((r,i)=>diff(r,I[i])).concat(q4,active.flatMap(l=>P[l])); 
const port=f=>f.map(c=>phi.map(y=>c*y)), portDual=f=>Tt(port(f)).map(r=>r.map(x=>-x));
function coord(F,v){const i=K.frames.findIndex(z=>eq(z.F,F)),j=Aks.indexOf(v);ck(i>=0&&j>=1,'missing frame vertex');return 4*i+j-1;}
const FA=[8,7,1,2],i=coord(FA,8),flip=(F,b)=>[F[0]^lin(F,b),...F.slice(1)];
const aTest=[];
for(const s of [0,2,4,6]){
 const j=coord(flip(FA,s),8);
 if(j===i)continue;
 const G=A.map(r=>[r[i],r[j]]);
 const ker=kernelUnit(G,2);
 aTest.push({s,frame:flip(FA,s),j,basis:fmt(ker.U),selectedCols:G.flatMap((r,k)=>iz(r)?[]:[[k,...r.map(String)]])});
}
const j=coord(flip(FA,4),8);
const f=diff(e(96,i),e(96,j));ck(A.every(a=>dot(a,f)===0n),'reconstructed port violates constraints');
const B=port(f),BD=portDual(f);
ck(mm(q2,B).every(iz)&&EQ(mm(B,AM.R[1]),B)&&EQ(mm(q1,B),mm(B,AM.R[0]))&&EQ(mm(q4,B),mm(B,AM.R[2])),'forward head');
ck(mm(AP.R[1],BD).every(iz)&&EQ(mm(BD,N[1]),BD)&&EQ(mm(AP.R[0],BD),mm(BD,N[0]))&&EQ(mm(AP.R[2],BD),mm(BD,N[2])),'mate head');
let carry=0;
for(const l of labels){
 for(const [Z0,Y0,C0]of [[P,AP.marks,B],[AP.marks,P,BD]])for(const u of mm(Z0[l],C0))for(const y of Y0[l]){
  // same sign in opposite carry because Y0 is target's actual annihilator.
  ck(dot(u,y)===0n,'literal port carry '+l);carry++;
 }
}
const mainKer=kernelUnit(A,96);

function kernelRat(A,n){
 const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a<0n?-a:a;}, B=A.map(r=>r.slice()),piv=[];let k=0;
 for(let j=0;j<n;j++){
  const i=B.findIndex((r,i)=>i>=k&&r[j]!==0n);if(i<0)continue;
  [B[i],B[k]]=[B[k],B[i]];
  for(let t=k+1;t<B.length;t++)if(B[t][j]){
   const g=gcd(B[k][j],B[t][j]), a=B[k][j]/g,b=B[t][j]/g;
   B[t]=B[t].map((x,i)=>a*x-b*B[k][i]);
   const d=B[t].reduce((z,x)=>gcd(z,x),0n);if(d)B[t]=B[t].map(x=>x/d);
  }
  piv.push(j);k++;
 }
 const U=[];
 for(const a of seq(n).filter(x=>!piv.includes(x))){
  let v=e(n,a);
  for(let i=k-1;i>=0;i--){
   const j=piv[i],c=dot(B[i],v),d=B[i][j],g=gcd(c,d);
   v=xp(v,(d>0n?d:-d)/g);v[j]=(d>0n?-c:c)/g;
  }
  const g=v.reduce((z,x)=>gcd(z,x),0n);v=v.map(x=>x/g);
  ck(A.every(r=>dot(r,v)===0n),'exact free witness');U.push(v);
 }
 return {rank:k,U};
}

const gp=(...z)=>E[0].map((x,i)=>z.reduce((s,j)=>s+E[j][i],0n));
const aD=(i,j)=>diff(E[i].map((x,k)=>x+E[j][k]),E[i^j]), T=(r,s)=>tens([r],[s])[0], d12x=aD(1,2);
const yA=[T(d12x,aD(2,6)),T(d12x,E[2].map((_,i)=>gp(2,4,6)[i]+2n*gp(0,1)[i])),xp(T(d12x,E[4]),2n)], yB=xp(T(d12x,aD(2,4)),-1n);
const place=(i,v)=>e(96,i).map(a=>xp(v,a)), vec0=R=>R.flat(), difm=(A,B)=>A.map((r,i)=>diff(r,B[i]));
function columnTest(axes, base, full){
 const tests=axes.flatMap(i=>base.map(u=>place(i,u)));
 const rows=tests.map(B=>{
  const head=[difm(mm(q1,B),mm(B,AM.R[0])),difm(mm(q4,B),mm(B,AM.R[2])),difm(mm(B,AM.R[1]),B)].flatMap(vec0);
  if(!full)return head;
  const carry=[];for(const l of labels)for(const u of mm(P[l],B))for(const v of AP.marks[l])carry.push(dot(u,v));
  return head.concat(carry);
 });
 const A=Tt(rows).filter(r=>!iz(r));
 const sol=kernelRat(A,tests.length);
 return {n:tests.length,rank:sol.rank,basis:fmt(sol.U),eqs:A.length};
}
const AX=[coord([8,7,6,2],8),coord([14,7,6,2],8),coord([9,7,6,2],8)];
const BX=[coord([8,7,1,2],8),coord([14,7,1,2],8)];
const hA=columnTest(AX,yA,false),fA=columnTest(AX,yA,true),hB=columnTest(BX,[yB],false),fB=columnTest(BX,[yB],true);
const yAExpected=AX.reduce((A,k,i)=>A.map((u,j)=>j===k?yA[i]:u),Array.from({length:96},()=>e(64,-1)));
const yBExpected=BX.reduce((A,k)=>A.map((u,j)=>j===k?yB:u),Array.from({length:96},()=>e(64,-1)));
const xp0=B=>B.map(r=>r.map(x=>-x));
function checkB(B){
 const M=xp0(Tt(B));
 ck(mm(q2,B).every(iz)&&EQ(mm(B,AM.R[1]),B)&&EQ(mm(q1,B),mm(B,AM.R[0]))&&EQ(mm(q4,B),mm(B,AM.R[2])),'forward head');
 ck(mm(AP.R[1],M).every(iz)&&EQ(mm(M,N[1]),M)&&EQ(mm(AP.R[0],M),mm(M,N[0]))&&EQ(mm(AP.R[2],M),mm(M,N[2])),'mate head');
 let count=0;for(const l of labels)for(const [X,Y,Br]of [[P,AP.marks,B],[AP.marks,P,M]])for(const u of mm(X[l],Br))for(const v of Y[l]){
  ck(dot(u,v)===0n,'literal typed wedge');count++;
 }
 return count;
}

 const apCarryAlternate=kernelRat(A.map(r=>[r[i],r[coord([15,7,1,2],8)]]),2);
 const jAlt=coord([15,7,1,2],8),alt=diff(e(96,i),e(96,jAlt));
 ck(apCarryAlternate.rank===1&&A.every(r=>dot(r,alt)===0n),'alternate source port not legal');
 ck(P[3].some(u=>eq(u,e(96,jAlt)))&&iz(apply(e(96,jAlt),q2))&&dot(alt,e(96,jAlt))===-1n&&dot(f,e(96,jAlt))===0n,'declared natural witness');
 ck(ker.U.every(u=>dot(u,f)===dot(u,alt)),'alternate changes stable domain');
 ck(fA.rank===8&&fA.basis.length===1&&fB.rank===1&&fB.basis.length===1,'coupled source shapes not uniquely typed');
 function reconstruct(axes,rows,expected){
  const pool=axes.flatMap(i=>rows.map(v=>place(i,v)));
  const c=expected.basis[0].reduce((r,[i,x])=>(r[i]=BigInt(x),r),Array(pool.length).fill(0n));
  ck(c[0]===1n,'wrong positive normalization');
  return pool[0].map((r,i)=>r.map((_,j)=>pool.reduce((a,b,k)=>a+c[k]*b[i][j],0n)));
 }
 const BA=reconstruct(AX,yA,fA),BB=reconstruct(BX,[yB],fB);
 ck(EQ(BA,yAExpected)&&EQ(BB,yBExpected),'decoded port disagrees with independent physical shape');
 const out=[{Q:[q1,q2,q4], marks:P,ann:Q},{Q:N,marks:Q,ann:P}];
 return {out, f, BA, BB, frames:K.frames.map(z=>z.F), xK:e(96,i), receipts:{
   label:'AP-K-labelled-decoder',frames:K.frames.length,closureRows:C.length,freeReader:fmt(ker.U),
   legacy:support(f),alternate:support(alt),hostileWord:jAlt,visibleValues:[0,-1],
   legacyAmbientRank:mainKer.rank,legacyCarries:carry,sourceAxesA:AX,sourceAxesB:BX,
   aHeadRank:hA.rank,aCarryRank:fA.rank,bRank:fB.rank,correctionCarries:[checkB(BA),checkB(BB)]
 }};

}

function injectK(source) {
 const begin="const work=String.raw"+String.fromCharCode(96), end=String.fromCharCode(96)+";\nconst got=";
 const l=source.indexOf(begin),r=source.indexOf(end,l+begin.length);
 if(l<0||r<0)throw Error('wrong K31 native anchors');
 let w=source.slice(l+begin.length,r);
 function rep(a,b){if(w.split(a).length!==2)throw Error('absent/ambiguous K31 replacement '+a);w=w.replace(a,b);}
 rep("const kg=[0,1].map(s=>{const t=getRaw(KR,s);return {Q:t.Q.map(big),marks:t.M,ann:t.A};});",[
  "const KN=K31([]), KD=K31(KR.n4), kg=KD.out;",
  "assert0(KD.frames.every((f,j)=>f.join()===KR.frames[j].join()),'K31 changed chart order');",
  "assert0(!KR.n4.some(([,j])=>[67,71,75,79,83,91,95].includes(j)),'release touches named port coordinates');",
  "assert0(JSON.stringify(KN.receipts.freeReader)===JSON.stringify(KD.receipts.freeReader)&&KN.f.toString()===KD.f.toString()&&eq0(KN.BA,KD.BA)&&eq0(KN.BB,KD.BB),'natural and released K stable graphs differ');",
  "for(const s of [0,1]){const k=getRaw(KR,s), u=kg[s];",
  " assert0(k.Q.every((r,j)=>r.toString()===u.Q[j].toString())&&Object.keys(k.M).every(l=>k.M[l].toString()===u.marks[l].toString()&&k.A[l].toString()===u.ann[l].toString()),'K31 native shape differs');}"
 ].join("\n"));
 rep("const pK=vec(96,[67],[75]), xK=vec(96,[67],[]), w3=vec(64,[19],[]);",
     "const pK=KN.f, xK=KN.xK, w3=AP.port.x;");
 rep("const rawK=getRaw(KR,1), ks=integerRaw(Q.T.concat(rawK));",[
  "const rawK={Q:kg[1].Q.map(A=>A.map(r=>r.map(Number))),M:Object.fromEntries(Object.entries(kg[1].marks).map(([l,A])=>[l,A.map(r=>r.map(Number))])),",
  " A:Object.fromEntries(Object.entries(kg[1].ann).map(([l,A])=>[l,A.map(r=>r.map(Number))])),n:96,name:KR.rep,s:1}, ks=integerRaw(Q.T.concat(rawK));"
 ].join("\n"));
 rep("const BA=Array.from({length:96},(_,i)=>i===83?A83:i===91?A91:i===95?A95:vec(64,[],[]));",
     "const BA=KN.BA;");
 rep("const BB=Array.from({length:96},(_,i)=>i===67||i===79?b:vec(64,[],[]));",
     "const BB=KN.BB;");
 rep("receipts.push({label:'UW-head-stable',rank:181,congruenceFactors:stableFactors,zero:165,",
     "receipts.push({...KN.receipts,releaseIndependent:true});\nreceipts.push({label:'UW-head-stable',rank:181,congruenceFactors:stableFactors,zero:165,");
 return source.slice(0,l+begin.length)+K31.toString()+"\n"+w+source.slice(r);
}


function certifyK32(H, stable, AP, KN, S, Sd, kg, strict, carried, big, bmm, tr, vp, dot0, altSM, assert0, f3) {
 const ck=(ok,msg)=>{if(!ok)throw Error(msg);};
 const N=4, Z=n=>Array(n).fill(0n), ZZ=(m,n)=>Array.from({length:m},()=>Z(n));
 const eq=(x,y)=>x.length===y.length&&x.every((z,i)=>z===y[i]);
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
 function eg(a,b){let u=0n,v=1n,A=1n,B=0n;
  while(b){const q=a/b;[a,b]=[b,a-q*b];[A,u]=[u,A-q*u];[B,v]=[v,B-q*v];}return a<0n?[-a,-A,-B]:[a,A,B];
 }
 function bez(v){
  let l=Z(v.length), g=0n;
  v.forEach((x,i)=>{const [w,s,t]=eg(g,x);l=l.map(z=>z*s);l[i]+=t;g=w;});
  ck(dot0(l,v)===g,'Bezout');return [g,l];
 }
 const prim=U=>{const g=U.reduce(gcd,0n);return g?U.map(x=>x/g):U;};
 function rz(A,p=0n) {
  const mod=x=>p?(x%p+p)%p:x, M=A.map(r=>r.map(mod)), piv=[];let d=0;
  for(let j=0;j<M[0].length&&d<M.length;j++){
   const k=M.findIndex((r,i)=>i>=d&&r[j]!==0n);if(k<0)continue;[M[k],M[d]]=[M[d],M[k]];
   M[d]=p?M[d].map(x=>mod(x*eg(M[d][j],p)[1])):prim(M[d]);const a=M[d][j];
   for(let i=0;i<M.length;i++)if(i!==d&&M[i][j]){
    const b=M[i][j];M[i]=p?M[i].map((x,z)=>mod(x-b*M[d][z])):prim(M[i].map((x,z)=>a*x-b*M[d][z]));
   }
   piv.push(j);d++;
  }
  return {r:M.slice(0,d),piv,d};
 }
 function nullQ(M){
  const {r,piv}=rz(M), l=r.map((u,i)=>u[piv[i]]).reduce((a,b)=>a/gcd(a,b)*b,1n);
  return M[0].flatMap((_,j)=>{if(piv.includes(j))return [];
   const h=Z(M[0].length);h[j]=l;piv.forEach((v,i)=>h[v]=-r[i][j]*l/r[i][v]);return [prim(h)];
  });
 }
 function m2(u,v){return u.flatMap((x,i)=>u.slice(i+1).map((w,j)=>x*v[i+1+j]-w*v[i]));}
 const ind=Array.from({length:75},(_,i)=>i).concat(Array.from({length:10},(_,i)=>i+171));
 const cols=Array.from({length:6},(_,j)=>79+16*j);
 const L=ind.map(i=>ind.map(j=>H[i][j])),C=ind.map(i=>cols.map(j=>H[i][j]));
 const read=stable[1].D.map(r=>dot0(r,f3)), obs=AP.port.z2;
 ck(read[4]===1n&&H.every(r=>cols.every(j=>read.every((x,i)=>r[j-4+i]===x*r[j])))&&cols.every(i=>cols.every(j=>H[i][j]===0n)),'six old literal reads');
 ck(stable[2].D.every((r,i)=>r.every((v,j)=>v===BigInt(j===[83,67][i]))),'actual K reader axes');
 const aRead=stable[2].D.map(r=>stable[1].D.map(z=>dot0(vp(r,KN.BA),z)));
 const bRead=stable[2].D.map(r=>stable[1].D.map(z=>dot0(vp(r,KN.BB),z)));
 const ar=aRead[0];
 ck(aRead[1].every(z=>z===0n)&&bRead[0].every(z=>z===0n)&&eq(bRead[1],read.map(z=>2n*z)),'actual A/B stable axes');
 ck(ar[4]===0n&&ar[6]===-2n&&ar.reduce(gcd,0n)===2n,'unit splitting of A read');
 ck(obs.every(r=>[KN.BA,KN.BB].every(T=>vp(r,tr(T)).every(z=>z===0n))),'dyadic probes unchanged');
 ck(eq(altSM(L),[1n,7n]),'old L factors');
 const lsel=rz(L).piv;
 ck(eq(lsel,[8,28,34,59]),'four frozen L columns');
 const LF=L.map((row,i)=>lsel.map(j=>row[j]).concat(C[i])), K=nullQ(LF.slice(0,77));
 const residual=K.map(h=>LF.slice(77).map(r=>dot0(r,h))), A=residual.map(r=>r.filter((_,i)=>!(i&1)));
 ck(K.length===2,'frozen rational kernel');
 const a=A[0], b=A[1], d=a[2]*b[3]-a[3]*b[2];
 function project(x,y){
  const l=x*b[3]-y*b[2],r=a[2]*y-a[3]*x;return {v:a.map((z,i)=>z*l+b[i]*r),h:K[0].map((z,i)=>z*l+K[1][i]*r)};
 }
 ck(d!==0n,'two-coordinate residual projection');
 let score=null,U, sols=0;
 // A candidate shorter than the first aperture is a global minimum.
 for(let lim=1;score===null||score>BigInt(Math.floor(lim/2));lim*=2){
  if(lim>1024)throw Error('shortest search aperture cap');
  score=null;sols=0;
  for(let i=-lim;i<=lim;i++)for(let j=-lim;j<=lim;j++){
   if(!i&&!j)continue;const {v}=project(BigInt(i),BigInt(j));
   if(v.some(z=>z%d))continue;const w=v.map(z=>z/d),s=w.reduce((x,y)=>x>abs(y)?x:abs(y),0n);
   if(w.find(z=>z)<0n)continue;
   if(score===null||s<score){score=s;U=w;sols=0;}
   if(s===score)sols++;
  }
 }
 ck(score===295n&&sols===1&&eq(U,[172n,-97n,214n,295n]),'shortest A direction');
 const [gu,ell]=bez(U),G=m2(U,a).reduce(gcd,0n);
 ck(gu===1n&&G>0n,'primitive shortest direction');
 let W=a.map((x,i)=>{const z=x-dot0(ell,a)*U[i];ck(z%G===0n,'saturated generator');return z/G;});
 const s=W[0]/U[0];W=W.map((x,i)=>x-s*U[i]);
 ck(eq(W,[-122n,329n,-159n,1522n])&&m2(U,W).reduce(gcd,0n)===1n,'full integral plane');
 function coef(u){
  const {h}=project(u[2],u[3]), yy=h.slice(4),rr=LF.slice(77).filter((_,i)=>i&1).map(r=>dot0(r,h));
  ck(yy.concat(rr).every(z=>2n*z%d===0n),'square denominator');
  return {Y2:yy.map(z=>2n*z/d),R2:rr.map(z=>2n*z/d),h};
 }
 const CU=coef(U), CW=coef(W), Y0=CU.Y2.map(z=>z/2n), Y1=CW.Y2.map(z=>2n*z), T0=CU.R2.map(z=>-z/4n),T1=CW.R2.map(z=>-z);
 ck(eq(Y0,[-2n,-9n,37n,-17n,7n,-83n])&&eq(Y1,[-1862n,660n,920n,-282n,676n,-2520n])&&eq(T0,[-16n,10n,-13n,28n])&&eq(T1,[267n,372n,521n,370n]),'rational weight laws');
 ck(CU.R2.every(z=>z%4n===0n)&&CW.R2[0]%2n!==0n,'n multiple of four');
 ck(m2(Y0,Y1).reduce(gcd,0n)===2n&&m2(T0,T1).reduce(gcd,0n)===1n,'weight gcd bounds');
 const pL=rz(L,7n).piv, F7=L.map((r,i)=>pL.map(j=>r[j]).concat(C[i])), frozen=rz(F7.slice(0,77),7n);
 ck(eq(pL,[8,34])&&frozen.d===7&&eq(frozen.piv,[0,1,2,3,4,5,6]),'frozen mod-seven kernel');
 const mod=x=>(x%7n+7n)%7n, kk=frozen.r.map(r=>mod(-r[7])).concat(1n), modtail=F7.slice(77).map(r=>mod(dot0(r,kk)));
 ck(eq(kk,[0n,0n,5n,2n,1n,0n,1n,1n])&&eq(modtail,[1n,0n,1n,4n,6n,0n,4n,4n]),'actual modular residual');
 const yy=kk.slice(2), odd=modtail.filter((_,i)=>i&1), even=modtail.filter((_,i)=>!(i&1));
 ck(eq(U.map((u,i)=>mod(u+W[i])),even)&&m2(U,W).some(x=>mod(x)),'mod-seven line');
 ck(eq(CU.Y2.map((v,i)=>mod(v+CW.Y2[i])),yy.map(x=>mod(2n*x)))&&eq(CU.R2.map((v,i)=>mod(v+CW.R2[i])),odd.map(x=>mod(2n*x))),'mod-seven rational law');
 function model(a,B){
  const cc=C.map(r=>r.concat(0n));
  for(let i=0;i<4;i++){const k=77+2*i;cc[k][6]=-2n*a[i];for(let j=0;j<6;j++)cc[k+1][j]+=2n*B[i][j];}
  return L.map((r,i)=>r.concat(cc[i])).concat(tr(cc).map(r=>r.map(x=>-x).concat(Z(7))));
 }
 const old=model(Z(4),ZZ(4,6)), ix=old.flatMap((_,i)=>[78,80,82,84,91].includes(i)?[]:[i]);
 const oldK=altSM(ix.map(i=>ix.map(j=>old[i][j])));
 ck(eq(oldK,[1n,1n,1n,1n,1n,1n,2n,14n]),'constant Smith control');
 const us=Array(8).fill(1n), bad7=Array(7).fill(1n).concat(7n);
 ck(eq(altSM(old),bad7),'fixed mod-two control');
 function gen(m,d){
  m=BigInt(m);d=BigInt(d);
  const a=U.map((v,i)=>m*v+4n*d*W[i]), Y=Y0.map((v,i)=>m*v+d*Y1[i]), T=T0.map((v,i)=>m*v+d*T1[i]);
  const [g,l]=bez(Y);if(T.some(x=>x%g))return null;
  const B=T.map(x=>l.map(y=>y*x/g));return {a,Y,T,B};
 }
 function checks(a,B,j){
  let hs=H.map(r=>r.slice()), checks=0,peak=0n,edges=0;
  for(let k=0;k<4;k++)for(let l=0;l<6;l++){
   let x=l===j?a[k]:0n,y=B[k][l];if(!x&&!y)continue;edges++;
   const N=KN.BA.map((r,i)=>r.map((v,t)=>x*v+y*KN.BB[i][t])),Nm=tr(N).map(r=>r.map(z=>-z));
   for(const v of N.flat())if(abs(v)>peak)peak=abs(v);
   ck(obs.every(z=>vp(z,Nm).every(x=>x===0n)),'actual block touched a dyadic tester');
   for(const [X,Y,Br]of [[kg[0],Sd,N],[S,kg[1],Nm]]){
    ck(strict(X,Y,Br),'actual heads not retained');
    for(const l of carried)for(const u of bmm(big(X.marks[l]),Br))for(const f of big(Y.ann[l])){ck(!dot0(u,f),'actual K32 carry');checks++;}
   }
   for(let p=0;p<2;p++)for(let q=0;q<16;q++){
    const s=173+2*k+p,t=75+16*l+q,v=dot0(vp(stable[2].D[p],N),stable[1].D[q]);hs[s][t]+=v;hs[t][s]-=v;
   }
  }
  const ff=altSM(hs);ck(eq(ff,altSM(model(a,B))),'full stable versus compressed');
  return {checks,edges,peak:String(peak),smith:ff.map(String),zero:H.length-2*ff.length};
 }
 // Optimize exactly with only one affected OR3 receiver. For y_j=1
 // relative coprimality forces the displayed Bezout progression.
 const one=[];
 for(let j=0;j<6;j++){
  const [g,m,d]=eg(Y0[j],Y1[j]);if(g!==1n){one.push({j,gcd:String(g)});continue;}
  const v=U.map((x,i)=>m*x+4n*d*W[i]), slope=U.map((x,i)=>Y1[j]*x-4n*Y0[j]*W[i]);
  const x=T0.map((z,i)=>m*z+d*T1[i]);
  const i=v.findIndex((z,k)=>2n*abs(z)===v.reduce((p,w)=>p>2n*abs(w)?p:2n*abs(w),0n)),peak=2n*abs(v[i]);
  ck(2n*abs(slope[i])>2n*peak&&x.every(z=>abs(z)<=peak)&&mod(m-4n*d)!==0n,'sharp one-landing scalar bound');
  one.push({j,m:String(m),d:String(d),peak:String(peak),decisiveAxis:i,a:v.map(String),b:x.map(String)});
 }
 const best=one.filter(x=>x.peak).sort((a,b)=>Number(a.peak)-Number(b.peak))[0];
 ck(best.j===3&&best.peak==='41884','optimal single receiving node');
 const o=gen(best.m,best.d), B=o.T.map(x=>ZZ(1,6)[0].map((_,j)=>j===best.j?x:0n));
 ck(o.Y[best.j]===1n,'right one-receiver equation');
 const oneReceipt=checks(o.a,B,best.j);
 const pair=[[-2n,1n],[2n,2n],[-1n,3n],[4n,0n]].map(([d,c])=>[c,0n,0n,0n,d,0n]);
 ck(pair.every((r,i)=>dot0(r,Y0)===T0[i]),'two-receiver least B height');
 ck(Array.from({length:6},(_,i)=>i).every(i=>Array.from({length:6-i-1},(_,j)=>j+i+1).every(j=>T0.some(z=>!Array.from({length:49},(_,k)=>BigInt(k%7-3)*Y0[i]+BigInt(Math.floor(k/7)-3)*Y0[j]).includes(z)))),'no two-receiver B height <=3');
 const pairReceipt=checks(U,pair,0);
 const neg=gen(1n,2n), invalid=pair.map(r=>r.slice());invalid[0][0]++;
 ck(eq(altSM(model(neg.a,neg.B)),bad7)&&gen(2n,1n)===null&&altSM(model(U,invalid)).length===9,'hostile integral/dyadic, mod-seven and rank controls');
 ck(oneReceipt.checks===49152&&oneReceipt.edges===4&&oneReceipt.peak==='41884'&&oneReceipt.zero===165&&oneReceipt.smith.every(z=>z==='1'),'one-receiver full positive replay');
 ck(pairReceipt.checks===98304&&pairReceipt.edges===8&&pairReceipt.peak==='590'&&pairReceipt.zero===165&&pairReceipt.smith.every(z=>z==='1'),'two-receiver full positive replay');
 const stat={unit:0,persistentSeven:0,noIntegralWeights:0};
 for(let m=-11n;m<=11n;m++)for(let d=-11n;d<=11n;d++)if(m||d){
  const g=gcd(m,d),h=gen(m,d),yes=(m/g)%2n!==0n;
  ck(Boolean(h)===yes,'integral B existence');
  if(!h){stat.noIntegralWeights++;continue;}
  const bad=mod(m-4n*d)===0n,F=altSM(model(h.a,h.B));
  ck(eq(F,bad?bad7:us),'exact arithmetic weight criterion');
  if(bad)stat.persistentSeven++;else stat.unit++;
 }
 return {label:'AP-K-coprime-weight-lattice',frozenRationalRank:8,frozenModSevenRank:7,constantSmith:oldK.map(String),shortest:U.map(String),second:W.map(String),Y0:Y0.map(String),Y1:Y1.map(String),T0:T0.map(String),T1:T1.map(String),one,oneReceipt,pairReceipt,stat};
}


function weightBlind(source) {
 const begin="const work=String.raw"+String.fromCharCode(96), end=String.fromCharCode(96)+";\nconst got=";
 const l=source.indexOf(begin),r=source.indexOf(end,l+begin.length);
 const s=source.indexOf("const oldNoOR3=[",l), t=source.indexOf("const {obs}=AP.port;",s), u=source.indexOf("\nreturn receipts;",t);
 if(l<0||r<0||s<0||t<0||u<0)throw Error('wrong K32 isolation anchors');
 const body=[
 'const z2=AP.port.z2, {A83,A91,A95,b}=AP.port;',
 'const result32=certifyK32(stableForm, stable, AP, KN, S, Sd, kg, strict, carried, big, bmm, tr, vp, dot0, altSM, assert0, f3);',
 source.slice(t,u),
 'const pp=receipts.find(x=>x.label==="dyadic-pp-observation");return {result32,pp};',
 '})();\nreturn markedProfiles;\n'
 ].join('\n');
 return source.slice(0,l+begin.length)+certifyK32.toString()+"\n"+source.slice(l+begin.length,s)+body+source.slice(r);
}
const out=[];
new Function("require","process","console",weightBlind(injectK(inject(files["max11-k-prime-seven-four-copy-repair.js"]))))(require,process,{log:s=>out.push(s)});
if(out.length!==1)throw Error("unexpected receipt stream");
console.log(JSON.stringify(JSON.parse(out[0]),null,2));
