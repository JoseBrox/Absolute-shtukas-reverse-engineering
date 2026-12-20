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

function makeOR3AP(){return rebuildOR36([1,2,4,8]);}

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

function rebuildK36(perm,SUPP){

const O=rebuildOR36(perm), {phys,comb,wordOR}=O;
const xor=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;},lin=(F,m)=>F.reduce((r,z,i)=>r^((m&(1<<i))?z:0),0);
const e=(n,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)),E=Array.from({length:8},(_,i)=>e(8,i));
const I0=n=>Array.from({length:n},(_,i)=>e(n,i));
const M0=(u,v)=>u.map((x,i)=>x-v[i]),tens=(A,B)=>A.flatMap(u=>B.map(v=>u.flatMap(x=>v.map(y=>x*y))));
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
const K=kFromLabels([1,7,8,2].map(phys)),I=I0(96),q4=K.P4nat.map(r=>r.slice());
for(const [i,j,x]of SUPP)q4[i][j]+=BigInt(x);
const q1=K.P1,q2=K.P2,N=[q1,q2,q4].map(Q=>I.map((v,i)=>diff(v,Tt(Q)[i]))); 
ck(EQ(mm(q1,q1),q1)&&EQ(mm(q4,q4),q4)&&EQ(mm(q1,q4),mm(q4,q1)), 'frozen released heads mismatched');
ck(q2.every(iz),'expected K natural q2 blind');
const P=K.P,Q=K.Q,U=[1,5,13],W=[4,9,12];
const cu=kernelUnit(U.flatMap(i=>P[i]),96).U,cw=kernelUnit(W.flatMap(i=>P[i]),96).U;
const L=Q[3].concat(cu,cw), C=[I,N[0],N[2],mm(N[0],N[2])].flatMap(M=>mm(L,M)), ker=kernelUnit(C,96);
const support=u=>u.flatMap((x,i)=>x?[[i,String(x)]]:[]), fmt=A=>A.map(support);
const AP=wordOR([8,9,2,4].map(phys),0),AM=wordOR([8,9,2,4].map(phys),1), d=M0(E[comb(1)].map((x,i)=>x+E[comb(2)][i]),E[comb(3)]),phi=tens([d],[d])[0].map(x=>-x);
const lam=AM.R.map(m=>{const r=apply(phi,m);return eq(r,phi)?1:iz(r)?0:99;});ck(lam.join()==='1,1,0','phi eigenvalues');
const labels=[1,4,5,8,9,12,13],active=labels.filter(l=>AP.marks[l].some(r=>dot(phi,r)!==0n));
const A=q1.map((r,i)=>diff(r,I[i])).concat(q4,active.flatMap(l=>P[l])); 
const port=f=>f.map(c=>phi.map(y=>c*y)), portDual=f=>Tt(port(f)).map(r=>r.map(x=>-x));
function coord(F,v){const i=K.frames.findIndex(z=>eq(z.F,F.map(phys))),j=Aks.indexOf(phys(v));ck(i>=0&&j>=1,'missing frame vertex');return 4*i+j-1;}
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

const gp=(...z)=>E[0].map((x,i)=>z.reduce((s,j)=>s+E[comb(j)][i],0n));
const aD=(i,j)=>diff(E[comb(i)].map((x,k)=>x+E[comb(j)][k]),E[comb(i^j)]), T=(r,s)=>tens([r],[s])[0], d12x=aD(1,2);
const yA=[T(d12x,aD(2,6)),T(d12x,E[2].map((_,i)=>gp(2,4,6)[i]+2n*gp(0,1)[i])),xp(T(d12x,E[comb(4)]),2n)], yB=xp(T(d12x,aD(2,4)),-1n);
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
 return {out, f, BA, BB, frames:K.frames.map(z=>z.F), xK:e(96,i), rawK:K, named:(F,v)=>coord(F,v), kClosure:C, kStable:ker.U, receipts:{
   label:'AP-K-labelled-decoder',frames:K.frames.length,closureRows:C.length,freeReader:fmt(ker.U),
   legacy:support(f),alternate:support(alt),hostileWord:jAlt,visibleValues:[0,-1],
   legacyAmbientRank:mainKer.rank,legacyCarries:carry,sourceAxesA:AX,sourceAxesB:BX,
   aHeadRank:hA.rank,aCarryRank:fA.rank,bRank:fB.rank,correctionCarries:[checkB(BA),checkB(BB)]
 }};

}




function certifyPole36(ctx){
 const {S,Sd,N,Nd,legacyOR,oldK,oldKD,stable,H0,t3,
   bmm,tr,big,bId,markSpan,ker0,icoords,smith0,strict,altSM,hermiteRows,carried,dot0,vp}=ctx;
 const ck=(ok,msg)=>{if(!ok)throw Error(msg);};
 const e=(n,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)),Z=n=>e(n,-1);
 const eq=(r,s)=>r.length===s.length&&r.every((v,i)=>v===s[i]),EQ=(A,B)=>A.length===B.length&&A.every((r,i)=>eq(r,B[i]));
 const zz=u=>u.every(x=>x===0n),neg=u=>u.map(x=>-x),diff=(u,v)=>u.map((x,i)=>x-v[i]);
 const show=r=>r.flatMap((v,i)=>v?[[i,String(v)]]:[]), outer=(f,g)=>f.map(x=>g.map(v=>x*v));
 const dual=B=>tr(B).map(neg), id=i=>i;
 const letters=[1,2,4,8],verts=[0,...letters],F0=[8,9,2,4],K0=[1,7,8,2], act=(p,x)=>p.reduce((r,y,i)=>r^((x&(1<<i))?y:0),0);
 const c1=e(64,11).map((x,i)=>x+BigInt(i===25||i===27));
 ck(eq(t3,e(44,1).map((x,i)=>x+BigInt([5,9,13].includes(i)))),'fixed old core anchor');
 function sameL(U,V,n,msg){
  const A=markSpan(big(U),n),B=markSpan(big(V),n),a=icoords(A,n),b=icoords(B,n);
  ck(A.length===B.length,msg);A.forEach(b);B.forEach(a);
 }
 function carry(X,Y,M){
  ck(strict(X,Y,M),'actual strict head equation');
  let n=0;for(const l of carried)for(const r of bmm(big(X.marks[l]),M))for(const s of big(Y.ann[l])){
   ck(dot0(r,s)===0n,'actual chart carry');n++;
  }
  return n;
 }
 function reconstruct(p){
  const O=rebuildOR36(p),F=F0.map(O.phys),KF=K0.map(O.phys), A=O.orbase(F,0),B=O.orbase(F,1),K=rebuildK36(p,[]),P=O.port;
  const LX=markSpan(big(B.marks[2]),64);
  const cut=ls=>{const mat=ls.flatMap(i=>B.ann[i]).map(v=>LX.map(u=>dot0(u,v)));
    ck(smith0(mat).every(x=>x==='1'),'literal split before taking cut');return bmm(ker0(mat,LX.length),LX);
  };
  const U=cut([1,5,13]),W=cut([4,9,12]),seed=bmm(big(B.marks[3]),B.Q[1]).concat(U,W);
  const C=markSpan([bId(64),B.Q[0],B.Q[2],bmm(B.Q[0],B.Q[2])].flatMap(M=>bmm(seed,M)),64);
  ck(U.length===16&&W.length===0&&C.length===33&&smith0(C.map(icoords(LX,64))).filter(x=>x!=='1').join()==='2,2','literal opposite closure');
  const raw=tr(A.Q[1]).concat(A.ann[3],C),D=ker0(raw,64),obs=P.obs,z=P.z2;
  ck(D.length===16&&smith0(D).every(x=>x==='1'),'actual stable reader kernel');
  ck(z.every((u,i)=>raw.every(r=>dot0(r,u)%2n===0n)&&obs.every((v,j)=>dot0(v,u)===-BigInt(i===j))),'literal normalized detectors');
  ck([P.x,P.u3].every(u=>zz(vp(u,A.Q[1]))&&A.ann[3].every(v=>dot0(u,v)===0n))&&!dot0(P.x,P.f3)&&dot0(P.x,P.phi)===1n&&dot0(P.u3,P.f3)===1n&&!dot0(P.u3,P.phi),'literal receiver read and natural kernel');
  ck(D.every(r=>dot0(r,P.phi)===0n),'literal phi stable vanishing');
  const H=hermiteRows(bmm(U,B.Q[2]),64,true);
  const c=icoords(H.R.slice(0,H.d),64), lifts=bmm(bmm(obs.map(r=>c(r.map(x=>2n*x))),H.U.slice(0,H.d)),U);
  const V=bmm(H.U.slice(H.d),U);
  ck(H.d===4&&V.length===12&&lifts.every((r,i)=>eq(vp(r,B.Q[2]),obs[i].map(x=>2n*x))),'fresh integral dyadic lifts');
  const e83=K.named([8,7,6,2],8),e67=K.named([8,7,1,2],8), order=[e(96,e83),e(96,e67)];
  ck(K.kStable.length===2&&K.kStable.every(r=>order.some(s=>eq(r,s))),'marked K stable axes');
  const OR1=outer(P.phi,c1),core=outer(P.f3,t3),KO=outer(K.f,P.phi);
  const carries=carry(A,N,OR1)+carry(Nd,B,dual(OR1))+carry(K.out[0],B,KO)+carry(A,K.out[1],dual(KO));
  ck(carries===24704,'legacy chart carries');
  return {p,O,F,KF,A,B,K,U,W,C,raw,D,P,lifts,V,OR1,core,KO,order,axis:[e83,e67],carries};
 }
 const Z0=reconstruct([1,2,4,8]),X=reconstruct([1,4,2,8]),Y=reconstruct([8,2,4,1]);
 ck(Z0.A.Q.every((M,i)=>EQ(M,S.Q[i]))&&Z0.B.Q.every((M,i)=>EQ(M,Sd.Q[i]))&&EQ(Z0.K.BA,oldK.BA)&&EQ(Z0.K.BB,oldK.BB)&&EQ(Z0.OR1,legacyOR),'native source equations mismatch');
 sameL(Z0.C,stable[1].C,64,'pinned native opposite closure');sameL(Z0.D,stable[1].D,64,'pinned native stable readers');
 const oldAxis=oldKD.receipts.freeReader.map(r=>r.reduce((u,[i,x])=>(u[i]=BigInt(x),u),Z(96)));
 sameL(Z0.order,oldAxis,96,'pinned native K stable lattice');
 ck(X.O.pole===8&&Y.O.pole===1&&eq(Y.O.H,[0,2,4,6,8,10,12,14])&&eq(X.axis,[83,67])&&eq(Y.axis,[80,64]),'genuine pole and reader change');
 ck(EQ(X.OR1,Y.OR1)&&EQ(X.core,Y.core)&&eq(X.P.f3,Y.P.f3)&&eq(X.P.phi,Y.P.phi),'fixed literal boundary arrows');
 function edge(A,B){
  const w=Array(16).fill(-1),v=Array(16).fill(-1);
  for(let m=0;m<16;m++){const x=act(A.F,m),y=act(B.F,m);ck(w[x]===-1&&v[y]===-1,'frame labels not a basis');w[x]=y;v[y]=x;}
  const idx=(i,X,Y,u)=>8*Y.O.ind(u[X.O.H[i>>3]])+Y.O.ind(u[X.O.H[i&7]]);
  const row=i=>idx(i,A,B,w), back=i=>idx(i,B,A,v),perm=(r,to)=>{let o=Z(r.length);r.forEach((x,i)=>o[to(i)]=x);return o;};
  const bmap=(i,X,Y,u)=>{
   const f=X.K.frames[i>>2].map(x=>u[x]),m=Y.K.frames.findIndex(z=>eq(z,f));ck(m>=0,'wrong moved frame');
   return m*4+verts.indexOf(u[verts[(i&3)+1]])-1;
  };
  const kr=i=>bmap(i,A,B,w),ks=i=>bmap(i,B,A,v),tx=r=>perm(r,row),ix=r=>perm(r,back),tk=r=>perm(r,kr);
  ck(w[A.O.pole]===B.O.pole&&[...Array(64).keys()].every(i=>back(row(i))===i)&&[...Array(96).keys()].every(i=>ks(kr(i))===i),'edge evaluation bijections');
  ck(A.axis.every((i,k)=>kr(i)===B.axis[k]),'left boundary roles not preserved');
  return {w,v,row,back,kr,ks,tx,ix,tk};
 }
 const zs=edge(Z0,X),xy=edge(X,Y);
 const pp=xy.w;
 ck(eq(letters.map(i=>pp[i]),[8,4,2,1]),'not the stated pole-moving physical permutation');
 let count=0,rows=0;
 function natural(A,B,idx,tx){
  const n=A.Q[0].length;
  for(let h=0;h<3;h++)for(let i=0;i<n;i++){ck(eq(tx(A.Q[h][i]),B.Q[h][idx(i)]),'full signed head does not commute');count+=n;}
  for(let l=1;l<16;l++){
   sameL(A.marks[l].map(tx),B.marks[l],n,'literal moving mark');
   sameL(A.ann[l].map(tx),B.ann[l],n,'literal moving annihilator');
   rows+=A.marks[l].length+A.ann[l].length;
  }
 }
 natural(X.A,Y.A,xy.row,xy.tx);natural(X.B,Y.B,xy.row,xy.tx);
 for(let i=0;i<2;i++)natural(X.K.out[i],Y.K.out[i],xy.kr,xy.tk);
 for(const [M,J,from,to,forward,back]of [
  [X.OR1,Y.OR1,xy.row,id,xy.tx,r=>r],[X.core,Y.core,xy.row,id,xy.tx,r=>r],
  [X.KO,Y.KO,xy.kr,xy.row,xy.tk,xy.tx],[X.K.BA,Y.K.BA,xy.kr,xy.row,xy.tk,xy.tx],[X.K.BB,Y.K.BB,xy.kr,xy.row,xy.tk,xy.tx]]){
  ck(M.every((r,i)=>eq(back(r),J[from(i)]))&&dual(M).every((r,i)=>eq(forward(r),dual(J)[to(i)])),'actual local arrows/true opposite under moved pole');
 }
 sameL(X.K.kClosure.map(xy.tk),Y.K.kClosure,96,'literal K receiver closure edge');
 for(const [A,B] of [[X.C,Y.C],[X.U,Y.U],[X.raw,Y.raw]])sameL(A.map(xy.tx),B,64,'literal opposite equations');
 ck(eq(xy.tx(X.P.x),Y.P.x)&&EQ(X.P.obs.map(xy.tx),Y.P.obs)&&EQ(X.P.z2.map(xy.tx),Y.P.z2),'actual receiver and dyadic tags');
 const vc=icoords(Y.V,64),Koff=X.lifts.map((r,i)=>vc(diff(xy.tx(r),Y.lifts[i])));
 // Compare the entire stable return using only the pinned 85-reader boundary and fresh local shapes.
 const I=Array.from({length:75},(_,i)=>i).concat(Array.from({length:10},(_,i)=>171+i));
 const L=I.map(i=>I.map(j=>H0[i][j])), cl=I.map(i=>Array.from({length:6},(_,j)=>H0[i][79+16*j]));
 ck(dot0(stable[1].D[4],Z0.P.f3)===1n&&H0.every(r=>Array.from({length:6},(_,j)=>stable[1].D.every((z,k)=>r[75+16*j+k]===r[79+16*j]*dot0(z,Z0.P.f3))).every(Boolean)),'old core boundary form');
 const a=[172n,-97n,214n,295n],bb=[[1n,-2n],[2n,2n],[3n,-1n],[0n,4n]];
 function assemble(G,joint,order=G.order){
  const R=Array.from({length:181},()=>Z(181));
  for(let i=0;i<85;i++)for(let j=0;j<85;j++)R[I[i]][I[j]]=L[i][j];
  for(let i=0;i<85;i++)for(let j=0;j<6;j++)for(let k=0;k<16;k++){
   const r=75+16*j+k,v=cl[i][j]*dot0(G.D[k],G.P.f3);
   R[I[i]][r]=v;R[r][I[i]]=-v;
  }
  if(joint)for(let i=0;i<4;i++)for(const [z,j] of [0,4].entries()){
   const M=G.K.BA.map((row,l)=>row.map((v,k)=>(j===0?a[i]:0n)*v+bb[i][z]*G.K.BB[l][k]));
   ck(G.P.z2.every(v=>zz(vp(v,dual(M)))),'repair affects dyadic reader');
   for(let p=0;p<2;p++)for(let k=0;k<16;k++){
    const l=173+2*i+p,r=75+16*j+k,v=dot0(vp(order[p],M),G.D[k]);R[l][r]+=v;R[r][l]-=v;
   }
  }
  return R;
 }
 function full(P){const M=bId(181);for(let n=0;n<6;n++)for(let i=0;i<16;i++)for(let j=0;j<16;j++)M[75+16*n+i][75+16*n+j]=P[i][j];return M;}
 const anchor=full(stable[1].D.map(zs.tx).map(icoords(X.D,64)));
 ck(EQ(assemble({...Z0,D:stable[1].D},false),H0)&&EQ(bmm(bmm(anchor,assemble(X,false)),tr(anchor)),H0),'baseline pinned actual stable return');
 ck(EQ(bmm(bmm(anchor,assemble(X,true)),tr(anchor)),assemble({...Z0,D:stable[1].D},true)),'baseline repaired actual stable return');
 const P=X.D.map(xy.tx).map(icoords(Y.D,64)),Pinv=Y.D.map(xy.ix).map(icoords(X.D,64));
 ck(EQ(bmm(P,Pinv),bId(16))&&EQ(bmm(Pinv,P),bId(16)),'integral stable transition');
 const Q=full(P),A0=assemble(X,false),A1=assemble(X,true),B0=assemble(Y,false),B1=assemble(Y,true);
 ck(EQ(bmm(bmm(Q,B0),tr(Q)),A0)&&EQ(bmm(bmm(Q,B1),tr(Q)),A1),'actual 181 pole-moving paired forms');
 const old=altSM(B0).map(String),fix=altSM(B1).map(String);
 ck(old.join()==='1,1,1,1,1,1,1,7'&&fix.join()==='1,1,1,1,1,1,1,1','actual prime-seven form');
 // Hostile tests on independently rebuilt target.
 function physicalRank(G,w){
  const l=[...Array(16).keys()].find(i=>act(G.F,i)===w);
  return [markSpan(G.A.marks[l],64).length,markSpan(G.B.marks[l],64).length];
 }
 const marks=[8,1].map(w=>[w,physicalRank(X,w),physicalRank(Y,w)]);
 ck(JSON.stringify(marks)==='[[8,[15,49],[48,16]],[1,[48,16],[15,49]]]','unexpected literal-form rank pairs');
 const cc=icoords(markSpan(Y.K.kClosure,96),96);
 X.axis.forEach(i=>cc(e(96,i)));
 ck(EQ(assemble(Y,true,X.order),B0)&&dot0(Y.K.f,e(96,64))===1n&&!dot0(X.K.f,e(96,64)),'stale K raw-axis negative control');
 const stale=X.P.z2.map(r=>Y.raw.findIndex(v=>dot0(r,v)%2n!==0n));
 ck(stale.every(i=>i>=0)&&X.P.z2.every(r=>Y.P.obs.every(v=>dot0(r,v)===0n)),'stale dyadic detector control');
 return {X,Y,receipt:{
  source:{F:X.F,K:X.KF,pole:X.O.pole,H:X.O.H,x:show(X.P.x),axis:X.axis},
  target:{F:Y.F,K:Y.KF,pole:Y.O.pole,H:Y.O.H,x:show(Y.P.x),axis:Y.axis},
  physical:letters.map(i=>pp[i]),horizontal:X.O.H.map(y=>Y.O.ind(pp[y])),count,markRows:rows,
  carries:[X.carries,Y.carries],correctedCarries:[X.K.receipts.correctionCarries,Y.K.receipts.correctionCarries],
  old,fix,zero:165,marks,firstOffset:Koff.slice(0,1).map(show),stale,staleDot:stale.map((i,j)=>String(dot0(Y.raw[i],X.P.z2[j]))),
  staleKReturn:altSM(assemble(Y,true,X.order)).map(String)
 }};
}


function poleWork36(source){
 const begin="const work=String.raw"+String.fromCharCode(96), end=String.fromCharCode(96)+";\nconst got=";
 const l=source.indexOf(begin),r=source.indexOf(end,l+begin.length);
 const s=source.indexOf("const oldNoOR3=[",l), t=source.indexOf("function obsLogImage(A,h)",s), v=source.indexOf("const ppChecks=[];let depthPairs=0;",t),u=source.indexOf("\nreturn receipts;",v);
 if(l<0||r<0||s<0||t<0||v<0||u<0)throw Error('wrong pole36 isolation anchors');
 const body=[
 'const pole=certifyPole36({S,Sd,N,Nd,legacyOR:B,oldK:KN,oldKD:KD,stable,H0:stableForm,t3,bmm,tr,big,bId,markSpan,ker0,icoords,smith0,strict,altSM,hermiteRows,carried,dot0,vp});',
 source.slice(t,v),
 'const ppReceipts=[];for(const chart of [pole.X,pole.Y]){const rawA=chart.raw,{obs,z2}=chart.P;',
 source.slice(v,u).replace("receipts.push({label:'dyadic-pp-observation'","ppReceipts.push({label:'dyadic-pp-observation'"),
 'for(let h=2;h<=7;h++)for(let k=1;k<h;k++){',
 ' const g=1n<<BigInt(k),raw=rawA.map(r=>r.concat([0n,0n])),cols=obs.map((r,j)=>r.concat(j?[0n,g]:[g,0n]));',
 ' assert0(obsLogImage(raw.concat(cols),h)-obsLogImage(raw,h)===2*(h-k),"output-only pp control on rebuilt pole");',
 '}}',
 'return {result:pole.receipt,pp:ppReceipts};',
 '})();\nreturn markedProfiles;\n'
 ].join('\n');
 return source.slice(0,l+begin.length)+rebuildOR36.toString()+"\n"+rebuildK36.toString()+"\n"+certifyPole36.toString()+"\n"+source.slice(l+begin.length,s)+body+source.slice(r);
}
const out=[];
new Function("require","process","console",poleWork36(injectK(inject(files["max11-k-prime-seven-four-copy-repair.js"]))))(require,process,{log:s=>out.push(s)});
if(out.length!==1)throw Error("unexpected receipt stream");
console.log(JSON.stringify(JSON.parse(out[0]),null,2));
