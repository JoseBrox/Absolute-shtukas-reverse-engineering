"use strict";
const fs=require("node:fs"), path=require("node:path"), {createHash}=require("node:crypto");
const dir=process.argv[2]||".";
const pins={
 "adjoint-compatible-incoming-and-outgoing.js":"602c0238065c1cd5e7b4c4ba733b8b33533b4353",
 "exceptional-graph-coordinate-fourth-head-unit.js":"5bfdcda3130ace3ce3671444882e0fb5add23fe7",
 "degree-one-clean-orbit-fourth-head-unit.js":"4f8479776deb26dcb086e4b751b2b1c1ad38b71a",
 "eight-donor-complementary-transpose.json":"e25c02053d367d50ae02205775ebdf8050a992aa",
 "adjoint-compatible-W-incoming-extension.js":"a1d3e2fd903900e747899e2a2607750f5d7c286e",
 "integral-incoming-U-and-W.json":"5022436fd73ff13e757d9444be7af8877f1e451c",
 "primitive-outgoing-on-the-blind-lattice.js":"af5e6c2b598a4a7d24d49c040c17cf75f837bd7c"
};
const read=name=>{
 const f=fs.readFileSync(path.join(dir,"sixteen-letter-"+name));
 if(createHash("sha1").update("blob "+f.length+"\0").update(f).digest("hex")!==pins[name])
   throw Error("wrong pinned blob "+name);
 return f.toString("utf8");
};
const host=read("adjoint-compatible-incoming-and-outgoing.js");
const marker='const fn=new Function("E","D","data","panel","O",';
const start=host.indexOf(marker), end=host.lastIndexOf('");\nconst r=fn');
if(start<0||end<=start)throw Error("wrong pinned adjoint replay");
let code=JSON.parse(host.slice(start+marker.length,end+1));
const finish=code.indexOf("function combined(");
if(finish<0||!code.includes("const F0=[1,2,8,12];"))throw Error("wrong pinned OR source");
code=code.slice(0,finish).replace("const F0=[1,2,8,12];","const F0=[8,1,2,4];");
const c=read("adjoint-compatible-W-incoming-extension.js");
const low=c.indexOf("const ck="), high=c.indexOf("const {T,G,M,order,mate}=R");
if(low<0||high<=low)throw Error("wrong OR projector source");
code+="\nconst Alt=(function(){"+c.slice(low,high)+"\nreturn {orbase,basis,nullspace};})();\n";
const srcK=read("primitive-outgoing-on-the-blind-lattice.js");
for(const [a,b] of [["function chooseCoeffs(","function matMod("],["function fromSeed(","function chooseExact("]]){const i=srcK.indexOf(a),j=srcK.indexOf(b);if(i<0||j<=i)throw Error("wrong K source");code+="\n"+srcK.slice(i,j)+"\n";}
const startAllocation=srcK.indexOf("function chooseKCosets("), endAllocation=srcK.indexOf("\nconst fs=require",startAllocation);
if(startAllocation<0||endAllocation<=startAllocation)throw Error("wrong K allocation source");
code+="\n"+srcK.slice(startAllocation,endAllocation)+"\n";
// The landing file is excluded from all computations until final control.
const work=String.raw`function rebuildOR36(perm){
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
function certifyFourPole39(ctx){
 const {S,Sd,N,Nd,legacyOR,oldK,oldKD,stable,H0,t3,routes41,targetTypes41,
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

 const Z0=reconstruct([1,2,4,8]),A=reconstruct([1,4,2,8]),B=reconstruct([8,2,4,1]),C=reconstruct([1,4,8,2]),D=reconstruct([2,8,1,4]),charts=[A,B,C,D];
 ck(Z0.A.Q.every((M,i)=>EQ(M,S.Q[i]))&&Z0.B.Q.every((M,i)=>EQ(M,Sd.Q[i]))&&EQ(Z0.K.BA,oldK.BA)&&EQ(Z0.K.BB,oldK.BB)&&EQ(Z0.OR1,legacyOR),'native source equations mismatch');
 sameL(Z0.C,stable[1].C,64,'pinned native opposite closure');sameL(Z0.D,stable[1].D,64,'pinned native stable readers');
 const oldAxis=oldKD.receipts.freeReader.map(r=>r.reduce((u,[i,x])=>(u[i]=BigInt(x),u),Z(96)));
 sameL(Z0.order,oldAxis,96,'pinned native K stable lattice');
 ck(charts.map(X=>X.O.pole).join()==='8,1,2,4'&&charts.map(X=>X.axis.join()).join(';')==='83,67;80,64;81,65;82,66','four genuinely distinct poles and raw K reader pairs');
 ck(EQ(A.OR1,B.OR1)&&EQ(A.core,B.core)&&!EQ(B.OR1,C.OR1)&&!EQ(B.core,C.core),'which literal local taps must change');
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

 function verifyLocal(X,Y){
  const g=edge(X,Y), sig=letters.map(i=>g.w[i]);let headEntries=0,markRows=0;
  function natural(A,B,idx,tx){
   const n=A.Q[0].length;
   for(let h=0;h<3;h++)for(let i=0;i<n;i++){ck(eq(tx(A.Q[h][i]),B.Q[h][idx(i)]),'full signed head does not commute');headEntries+=n;}
   for(let l=1;l<16;l++){
    sameL(A.marks[l].map(tx),B.marks[l],n,'literal moving mark');
    sameL(A.ann[l].map(tx),B.ann[l],n,'literal moving annihilator');
    markRows+=A.marks[l].length+A.ann[l].length;
   }
  }
  natural(X.A,Y.A,g.row,g.tx);natural(X.B,Y.B,g.row,g.tx);
  for(let i=0;i<2;i++)natural(X.K.out[i],Y.K.out[i],g.kr,g.tk);
  for(const [M,J,from,to,forward,back]of [
   [X.OR1,Y.OR1,g.row,id,g.tx,r=>r],[X.core,Y.core,g.row,id,g.tx,r=>r],
   [X.KO,Y.KO,g.kr,g.row,g.tk,g.tx],[X.K.BA,Y.K.BA,g.kr,g.row,g.tk,g.tx],[X.K.BB,Y.K.BB,g.kr,g.row,g.tk,g.tx]]){
   ck(M.every((r,i)=>eq(back(r),J[from(i)]))&&dual(M).every((r,i)=>eq(forward(r),dual(J)[to(i)])),'actual local arrows/true opposite under moved pole');
  }
  sameL(X.K.kClosure.map(g.tk),Y.K.kClosure,96,'literal K receiver closure edge');
  for(const [A,B] of [[X.C,Y.C],[X.U,Y.U],[X.raw,Y.raw]])sameL(A.map(g.tx),B,64,'literal opposite equations');
  ck(eq(g.tx(X.P.x),Y.P.x)&&EQ(X.P.obs.map(g.tx),Y.P.obs)&&EQ(X.P.z2.map(g.tx),Y.P.z2),'actual receiver and differential dyadic tags');
  const P=X.D.map(g.tx).map(icoords(Y.D,64)),Pinv=Y.D.map(g.ix).map(icoords(X.D,64));
  ck(EQ(bmm(P,Pinv),bId(16))&&EQ(bmm(Pinv,P),bId(16)),'integral stable transition');
  const K=X.V.map(g.tx).map(icoords(Y.V,64)),Ki=Y.V.map(g.ix).map(icoords(X.V,64));
  const liftDiff=X.lifts.map((r,i)=>diff(g.tx(r),Y.lifts[i])), D=liftDiff.map(icoords(Y.V,64));
  ck(EQ(bmm(K,Ki),bId(12))&&EQ(bmm(Ki,K),bId(12))&&EQ(bmm(D,Y.V),liftDiff),'actual affine dyadic transition');
  const firstOdd=liftDiff[0].flatMap((x,i)=>x%2n!==0n&&x%7n!==0n?[[i,String(x)]]:[])[0];
  ck(firstOdd,'coincident choices not hostile');
  const staleY=icoords(markSpan(Y.K.kClosure,96),96);
  X.axis.forEach(i=>staleY(e(96,i)));
  return {sig,g,P,K,D,headEntries,markRows,firstOdd};
 }

 const pairs=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)pairs.push([i,j]);
 const E=Object.fromEntries(pairs.map(([i,j])=>[[i,j],verifyLocal(charts[i],charts[j])]));
 const triangles=[];
 for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)for(let k=j+1;k<4;k++){
  const [a,b,c]=[[i,j],[j,k],[i,k]].map(e=>E[e]);
  ck([...Array(64).keys()].every(v=>b.g.row(a.g.row(v))===c.g.row(v))&&[...Array(96).keys()].every(v=>b.g.kr(a.g.kr(v))===c.g.kr(v)),'physical triangle of actual edges');
  const T=bmm(a.D,b.K).map((u,l)=>u.map((v,m)=>v+b.D[l][m]));
  ck(EQ(bmm(a.P,b.P),c.P)&&EQ(bmm(a.K,b.K),c.K)&&EQ(T,c.D),'three independently checked stable+affine paths disagree');
  triangles.push([i,j,k]);
 }
 ck(triangles.length===4,'not full tetrahedral compatibility');
 const I=Array.from({length:75},(_,i)=>i).concat(Array.from({length:10},(_,i)=>171+i));
 const L=I.map(i=>I.map(j=>H0[i][j])), cl=I.map(i=>Array.from({length:6},(_,j)=>H0[i][79+16*j]));
 ck(dot0(stable[1].D[4],Z0.P.f3)===1n&&H0.every(r=>Array.from({length:6},(_,j)=>stable[1].D.every((z,k)=>r[75+16*j+k]===r[79+16*j]*dot0(z,Z0.P.f3))).every(Boolean)),'old core boundary form');
 const a=[172n,-97n,214n,295n],bb=[[1n,-2n],[2n,2n],[3n,-1n],[0n,4n]];
 function assemble(G,joint,order=G.order,route=[0,1,2,3,4,5]){
  const R=Array.from({length:181},()=>Z(181));
  for(let i=0;i<85;i++)for(let j=0;j<85;j++)R[I[i]][I[j]]=L[i][j];
  for(let i=0;i<85;i++)for(let j=0;j<6;j++)for(let k=0;k<16;k++){
   const r=75+16*j+k,v=cl[i][route[j]]*dot0(G.D[k],G.P.f3);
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


 for(const X of charts){
  X.return0=assemble(X,false);X.return1=assemble(X,true);
  ck(altSM(X.return0).map(String).join()==='1,1,1,1,1,1,1,7'&&altSM(X.return1).map(String).join()==='1,1,1,1,1,1,1,1','actual prime-seven form');
  const cc=icoords(markSpan(X.K.kClosure,96),96);
  for(let i=0;i<96;i++)if(!X.axis.includes(i))cc(e(96,i));
  ck(markSpan(X.K.kClosure,96).length===94&&X.K.kClosure.every(r=>X.axis.every(i=>!r[i])),'complete coordinate description of literal K closure');
 }

 const Vgraphs=A.V.map((row,k)=>charts.flatMap((G,i)=>i===0?row:E[[0,i]].g.tx(row)));
 ck(Vgraphs.length===12&&Vgraphs[0].length===256&&EQ(Vgraphs.map(r=>r.slice(0,64)),A.V),'common homogeneous fibre graph');
 const origins=A.lifts.map((row,k)=>charts.map((X,i)=>{
   if(i===0)return row;
   const e=E[[0,i]],z=vp(e.D[k],X.V);
   const v=X.lifts[k].map((x,j)=>x+z[j]);
   ck(eq(v,e.g.tx(row))&&eq(vp(v,X.B.Q[2]),X.P.obs[k].map(x=>2n*x)),'actual common affine lift origin');
   return v;
 }));
 for(const [i,j] of pairs){
  const g=E[[i,j]].g;
  ck(origins.every(v=>eq(g.tx(v[i]),v[j]))&&Vgraphs.every(v=>eq(g.tx(v.slice(64*i,64*i+64)),v.slice(64*j,64*j+64))),'direct edge differs on common affine graph');
 }
 const oldEdge=edge(Z0,A),Q=full(stable[1].D.map(oldEdge.tx).map(icoords(A.D,64)));
 ck(EQ(assemble({...Z0,D:stable[1].D},false),H0)&&EQ(bmm(bmm(Q,A.return0),tr(Q)),H0),'baseline pinned actual stable return');
 ck(EQ(bmm(bmm(Q,A.return1),tr(Q)),assemble({...Z0,D:stable[1].D},true)),'baseline repaired actual stable return');
 const common=[bId(181),...charts.slice(1).map((_,i)=>full(E[[0,i+1]].P))];
 const graph=common[0].map((r,i)=>common.flatMap(b=>b[i]));
 ck(graph.length===181&&graph[0].length===724&&EQ(graph.map(r=>r.slice(0,181)),bId(181)),'split common signed reader graph');
 for(const [i,j] of pairs){
  const u=charts[i],v=charts[j],P=full(E[[i,j]].P);
  ck(EQ(bmm(common[i],P),common[j]),'direct edge does not carry the common reader graph');
  ck(EQ(bmm(bmm(P,v.return0),tr(P)),u.return0)&&EQ(bmm(bmm(P,v.return1),tr(P)),u.return1),'actual 181 paired edge, before and after');
 }
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j){
  const X=charts[i],Y=charts[j],cc=icoords(markSpan(Y.K.kClosure,96),96);
  ck(X.axis.every(a=>!Y.axis.includes(a)),'numeric shared K addresses in distinct poles');
  X.axis.forEach(i=>cc(e(96,i)));
  ck(EQ(assemble(Y,true,X.order),Y.return0),'stale raw K repair should be invisible in every direction');
 }
 const entries=charts.flatMap((X,i)=>i===0?X.raw:X.raw.map(E[[0,i]].g.ix));
 sameL(entries,A.raw,64,'row graph gluing saturated or lost the actual equations');
 const spec=smith0(entries);
 ck(spec.join()===Array(46).fill('1').concat('2','2').join(),'common raw dyadic factors do not survive');
 const bad=D.D.findIndex(r=>{const x=dot0(r,D.P.f3)-dot0(r,C.P.f3);return x%2n!==0n&&x%7n!==0n;});
 const ww=cl.flatMap((r,i)=>r.flatMap((z,j)=>z%7n!==0n?[[i,j,z]]:[]))[0],
  badRead=dot0(D.D[bad],C.P.f3)-dot0(D.D[bad],D.P.f3),mismatch=ww[2]*badRead;
 ck(bad>=0&&mismatch%7n!==0n&&dot0(D.P.x,C.P.phi)===0n&&dot0(D.P.x,D.P.phi)===1n,'stale literal core/OR1 read on pole 4');
 const absolute=(X,x)=>[...Array(16).keys()].find(l=>act(X.F,l)===x),
 dims=(X,x)=>[X.A,X.B].map(Y=>markSpan(Y.marks[absolute(X,x)],64).length);
 const rankCompatible=[...Array(16).keys()].slice(1).filter(x=>charts.every(G=>eq(dims(G,x),dims(A,x))));
 ck(eq(rankCompatible,[15]),'wrong common absolute rank labels');
 const a15=absolute(A,15);
 for(const X of charts){
  const i=absolute(X,15);
  ck(eq(dims(X,15),[15,49])&&EQ(X.A.marks[i],A.A.marks[a15])&&EQ(X.B.marks[i],A.B.marks[a15]),'literal common absolute mark 15 not verified');
 }
 // Compare A→B→D with the actual A→D edge: using an identity on the
 // final B→D stable chart jump cannot replace its exact transition.
 const left=E[[0,1]].P,direct=E[[0,3]].P;
 const wrong=left.flatMap((r,i)=>r.flatMap((v,j)=>{const d=v-direct[i][j];return d%2n!==0n&&d%7n!==0n?[[i,j,String(d)]]:[];}))[0];
 ck(wrong,'omitting final numerical edge had no unit witness');

 let routeChecks=0,routeCarries=0,wordChecks=0;
 for(const route of routes41){
  const pair=charts.map(G=>[assemble(G,false,G.order,route),assemble(G,true,G.order,route)]);
  for(const [u,v]of pair){
   ck(altSM(u).map(String).join()==='1,1,1,1,1,1,1,7'&&altSM(v).map(String).join()==='1,1,1,1,1,1,1,1',
    'rerouted actual signed chart lost its old or repaired factors');
   ck(I.every(i=>I.every(j=>u[i][j]===v[i][j]&&v[i][j]===H0[i][j])),
    'the anchored 85-reader block moved');
  }
  for(const [i,j] of pairs)for(const z of [0,1]){
   const M=full(E[[i,j]].P);
   ck(EQ(bmm(bmm(M,pair[j][z]),tr(M)),pair[i][z]),'literal rerouted four-pole edge');
   routeChecks+=181*181;
  }
  for(const G of charts)for(const slot of route){
   const {target,mate}=targetTypes41[slot],C=outer(G.P.f3,t3),CM=dual(C);
   routeCarries+=carry(G.A,target,C)+carry(mate,G.B,CM);
   ck(G.P.z2.every(z=>zz(vp(z,C))),'rerouting changes a dyadic tester');
   wordChecks++;
  }
 }
 return {charts,receipt:{routeChecks,routeCarries,wordChecks,
  endpoints:charts.map(X=>({F:X.F,K:X.KF,pole:X.O.pole,horizontal:X.O.H,axes:X.axis,receiver:show(X.P.x),carries:X.carries,correctedCarries:X.K.receipts.correctionCarries})),
  edges:pairs.map(ij=>{const r=E[ij];return {ij,physical:r.sig,headEntries:r.headEntries,markRows:r.markRows,firstAffineUnit:r.firstOdd};}),triangles,
  commonReaderGraph:[graph.length,graph[0].length],commonAffineGraph:[Vgraphs.length,Vgraphs[0].length],commonRawSmith:[46,2,2],rankCompatible,
  abs15:[15,49],literalKIntersections:0,omittedBasisEntry:wrong,
  staleCore:{reader:bad,oldRow:I[ww[0]],slot:ww[1],diff:String(mismatch)},staleKFactor:7
 }};
}
function K31(SUPP){return rebuildK36([1,2,4,8],SUPP);}
const AP=(function makeOR3AP(){return rebuildOR36([1,2,4,8]);})();

const R=recover(E,D,data), Q=coordinatesQ(R), Z=relative0(Q,[]);
const P=orSource();
const M={Q:P.A.map(B=>sub(bId(64),tr(B))), M:P.C, C:P.M};
const carried=[1,4,5,8,9,12,13], W=[4,9,12];
const vec=(n,plus,minus)=>Array.from({length:n},(_,i)=>
 BigInt(+plus.includes(i)-+minus.includes(i)));
const a=[
 [8,[33,35,41,43,49,51,57,59],[1,3]],
 [9,[33,35,41,43],[17,19,25,27]],
 [10,[33,35,41,43,49,51,57,59],[1,3]],
 [11,[33,35,41,43],[1,3,17,19,25,27]],
 [17,[17,19,25,27,49,51,57,59],[]]
];
const b=[
 [8,[12,13,14,15,28,29,30,31],[8,24]],
 [9,[12,13,28,29],[10,11,26,27]],
 [10,[12,13,14,15,28,29,30,31],[8,24]],
 [11,[12,13,28,29],[8,10,11,24,26,27]],
 [17,[10,11,14,15,26,27,30,31],[]]
];
const u0=[vec(64,[17,22],[23]),vec(64,[38,40,41],[8,9,32,39])];
const v1=vec(64,[21,30,39,44],[23,28,37,46]);
const v2a=vec(64,[13,37,43],[11,35,45]), v2b=vec(64,[5,29],[1,4,25,28]);
const v2=v2a.map((x,i)=>4484n*x+5747n*v2b[i]);
const u=u0.concat(u0,[v1,v2]);
const type=Q.nodes.map(n=>Q.T[n.a]);
function block(i,rows,c){
 return {i,B:Array.from({length:type[i].n},(_,j)=>{
   const h=rows.find(x=>x[0]===j);
   return h?vec(64,h[1],h[2]).map(x=>x*c):Array(64).fill(0n);
 })};
}
const physical=[[block(2,a,1n)],[block(8,b,-7n),block(9,b,-3n)],[block(1,a,1n),block(0,b,1n),block(2,b,2n),block(9,b,1n)]];
const blocks=physical.concat([physical[2],physical[2],physical[2]]); // four tests on the same third pair
assert0([2,8,9].map(j=>Q.nodes[j].a).join()==="0,2,2","slot orientation");
let carries=0;
function carry(rows,B,ann){
 for(const x of bmm(big(rows),B))for(const y of big(ann)){
  assert0(dot0(x,y)===0n,"raw literal carry"); carries++;
 }
}
for(const L of physical)for(const {i,B}of L){
 const j=R.mate(i),g=R.Gr[Q.nodes[i].a],h=R.Gr[Q.nodes[j].a];
 const V=tr(B).map(r=>r.map(x=>-x)); // strict signed opposite arrow
 assert0(no0(bmm(g[1],B))&&eq0(bmm(B,P.A[1]),B),"raw strict B");
 assert0(no0(bmm(M.Q[1],V))&&eq0(bmm(V,h[1]),V),"raw strict -B*");
 for(const k of [0,2]){
  assert0(eq0(bmm(g[k],B),bmm(B,P.A[k])),"raw companion B");
  assert0(eq0(bmm(M.Q[k],V),bmm(V,h[k])),"raw companion -B*");
 }
 for(const l of carried){
  carry(type[i].M[l],B,P.C[l]);
  carry(M.M[l],V,type[j].A[l]);
 }
}
const y=blocks.map((L,i)=>L.reduce((acc,{i:j,B})=>{
 const t=R.mate(j),J=Q.nodes[t];
 const raw=B.map(r=>-dot0(r,u[i]));
 const z=icoords(big(type[t].M[2]),type[t].n)(raw);
 z.forEach((v,k)=>acc[J.x+k]+=v);
 return acc;
},Array(456).fill(0n)));
const p=y.map(v=>Z.pre(v)); // actual row solutions p_i A = y_i
assert0(p.every((v,i)=>eq0(bmm([v],Q.Z),[y[i]])),"max11 inverse check");
function outgoing(i,j){
 return blocks[j].reduce((r,{i:k,B})=>{
  const n=Q.nodes[k], raw=bmm([p[i].slice(n.p,n.p+n.r)],Z.P[n.a])[0];
  const v=bmm([raw],B)[0];
  return r.map((x,t)=>x-v[t]); // Schur term -C A^{-1} B in row action
 },Array(64).fill(0n));
}
const nat=bmm(P.M[3],P.A[1]), s=[smith0(nat),smith0(bmm(M.M[3],M.Q[1]))];
assert0(s[0].length===15&&s[1].length===16&&s.flat().every(x=>x==="1"),"natural image not primitive");
const XH=hermiteRows(P.M[2],64,false),XB=XH.R.slice(0,XH.d);
const equations=W.flatMap(l=>P.C[l]).map(v=>XB.map(x=>dot0(x,v)));
const WT=bmm(ker0(equations,XB.length),XB);
assert0(WT.length===2&&u.every(v=>
 M.C[3].every(f=>!dot0(v,f))&&no0(bmm([v],M.Q[1]))&&
 nat.every(w=>!dot0(v,w))&&WT.every(w=>!dot0(v,w))&&
 W.some(l=>M.C[l].some(f=>dot0(v,f)!==0n))
),"defect lines/reads or W separation");
const pivot=u.map((_,i)=>u.map((v,j)=>String(dot0(outgoing(i,j),v))));
const f=pivot.map(r=>r.map(BigInt));
const A0=f.slice(0,4).map(r=>r.slice(0,4)), E0=f.slice(0,4).map(r=>r.slice(4));
assert0(f.every((r,i)=>r.every((x,j)=>x===-f[j][i]))&&A0.map(r=>r.map(String)).flat().join()==="0,1,0,0,-1,0,5,0,0,-5,0,1,0,0,-1,0","frozen rank-four block changed");
const inv=signedDetAdj(A0);
assert0(inv.det===1n,"old block not a unit");
const T=bId(6), top=bmm(inv.adj,E0);
for(let i=0;i<4;i++)for(let j=0;j<2;j++)T[i][4+j]=-top[i][j];
const G=bmm(bmm(tr(T),f),T), expected=A0.map(r=>r.concat(0n,0n)).concat([[0n,0n,0n,0n,0n,1n],[0n,0n,0n,0n,-1n,0n]]);
const det=signedDetAdj(f).det;
assert0(carries===58772&&eq0(G,expected)&&det===1n,"wrong fixed-arrow six-unit return");
for(const [i,t] of [17,8].entries()){
 const w=vec(64,[t],[]).map(x=>i?-x:x);
 assert0(P.C[2].every(f=>!dot0(w,f))&&u0.every((z,j)=>dot0(z,w)===BigInt(i===j)),"reads do not split on X2");
}
const g8=vec(64,[21,30,39,44],[23,28,37,46]);
const r8=vec(64,[13,37,43],[11,35,45]), s8=vec(64,[5,29],[1,4,25,28]);
const scale8=(x,t)=>x.map(v=>v*t);
const sum8=(x,y)=>x.map((v,i)=>v+y[i]);
for(const v of [g8,r8,s8])
 assert0(M.C[3].every(z=>!dot0(v,z))&&no0(bmm([v],M.Q[1]))&&
  nat.every(w=>!dot0(v,w))&&WT.every(w=>!dot0(v,w)),
  "six-to-eight reading left the actual natural defect or reads W");
const extra8=[[[1,g8]],[[0,scale8(s8,-172n)],[1,scale8(r8,171n)],
 [2,sum8(scale8(r8,9n),scale8(s8,-329n))]]];
const first8=[...u.map((v,i)=>[[Math.min(i,2),v]]),...extra8];
function in8(terms){
 const y=Array(456).fill(0n);
 for(const [k,v]of terms)for(const {i,B}of physical[k]){
  const j=R.mate(i),J=Q.nodes[j];
  const d=icoords(big(type[j].M[2]),type[j].n)(B.map(w=>-dot0(w,v)));
  d.forEach((v,k)=>y[J.x+k]+=v);
 }
 return y;
}
const S=AP.orbase([8,9,2,4],0), Sd=AP.orbase([8,9,2,4],1);
const N=Alt.orbase([8,1,2,4],0), Nd=Alt.orbase([8,1,2,4],1);
for(const [V,s] of [[N,0],[Nd,1]]){const a=AP.orbase([8,1,2,4],s);
if(!V.Q.every((m,j)=>m.toString()===a.Q[j].toString())||
!Object.keys(V.marks).every(j=>V.marks[j].toString()===a.marks[j].toString()&&V.ann[j].toString()===a.ann[j].toString()))throw Error('frozen OR1 control');}
const x=AP.port.x, w=vec(64,[3,11,18,35],[1,2,9,26,33,34]);
const phi=AP.port.phi, v=vec(64,[11,25,27],[]);
const B=phi.map(t=>v.map(z=>z*t)), Dm=tr(B).map(r=>r.map(z=>-z));
const vp=(u,B)=>bmm([u],B)[0];
const Bx=vp(x,B), Dw=vp(w,Dm);
assert0(dot0(Bx,w)===1n&&dot0(Dw,x)===-1n,"direct signs");
const strict=(X,Y,A)=>no0(bmm(X.Q[1],A))&&eq0(bmm(A,Y.Q[1]),A)&&[0,2].every(j=>eq0(bmm(X.Q[j],A),bmm(A,Y.Q[j])));
assert0(strict(S,N,B)&&strict(Nd,Sd,Dm),"strict/frozen heads");
let newCarries=0;
for(const [X,Y,A]of [[S,N,B],[Nd,Sd,Dm]])for(const l of carried)
 for(const u of bmm(X.marks[l],A))for(const f of Y.ann[l]){assert0(!dot0(u,f),"direct carry");newCarries++;}
for(const [Y,u]of [[S,x],[Nd,w]])assert0(Y.ann[3].every(f=>!dot0(f,u))&&!vp(u,Y.Q[1]).some(Boolean),"natural kernel");
const negNat=bmm(Sd.marks[3],Sd.Q[1]),posNat=bmm(N.marks[3],N.Q[1]);
assert0(negNat.every(z=>!dot0(z,x))&&posNat.every(z=>!dot0(z,w)),"not literal quotient reads");
const K3=ker0(W.flatMap(l=>Sd.ann[l]).map(z=>Sd.marks[2].map(w=>dot0(w,z))),Sd.marks[2].length);
assert0(bmm(K3,Sd.marks[2]).every(z=>!dot0(z,x))&&WT.every(z=>!dot0(z,w))&&[[S,x],[Nd,w]].every(([Y,z])=>W.some(l=>Y.ann[l].some(f=>dot0(f,z)!==0n))),"W separation");
const Cm=AP.port.f3.map(a=>vec(44,[1,5,9,13],[]).map(b=>a*b));
assert0(no0([vp(x,Cm)])&&no0([in8([[0,w]])]),"old mediated input not zero");
const Y8=first8.map(in8), sol=Y8.map(v=>Z.pre(v));
assert0(sol.every((v,i)=>eq0(bmm([v],Q.Z),[Y8[i]])),"old exact solve");
const raw=(v,s)=>Q.nodes.map(I=>bmm([v.slice(I[s],I[s]+(s==="p"?I.r:I.h))],s==="p"?Z.P[I.a]:Z.X[I.a])[0]);
const pl=sol.map(v=>raw(v,"p")), yl=Y8.map(v=>raw(v,"x"));
const F8=pl.map(p=>yl.map(y=>p.reduce((r,z,i)=>z.length&&y[R.mate(i)].length?r+dot0(z,y[R.mate(i)]):r,0n)));
const ex=["0,1,0,0,0,395,0,103","-1,0,5,0,-4,-10799,34,-4305","0,-5,0,1,0,-160,0,-708","0,0,-1,0,-1,10231,10,-2030","0,4,0,1,0,3396,0,219","-395,10799,160,-10231,-3396,0,9517,1474737","0,-34,0,-10,0,-9517,0,-1571","-103,4305,708,2030,-219,-1474737,1571,0"];
assert0(F8.every((r,i)=>r.join()===ex[i]),"old F8 changed");
const border10=first8.map(t=>[-t.reduce((s,[k,z])=>s+(k===0?dot0(z,Bx):0n),0n),0n]);
const F10=F8.map((r,i)=>r.concat(border10[i])).concat([border10.map(r=>-r[0]).concat([0n,1n]),border10.map(r=>-r[1]).concat([-1n,0n])]);
const inv10=signedDetAdj(F8), clear10=bId(10), Q0=bmm(inv10.adj,border10);
for(let i=0;i<8;i++)for(let j=0;j<2;j++)clear10[i][8+j]=-Q0[i][j];
const tidy=bmm(bmm(tr(clear10),F10),clear10), want=F8.map(r=>r.concat(0n,0n)).concat([Array(8).fill(0n).concat(0n,1n),Array(8).fill(0n).concat(-1n,0n)]);
const det10=signedDetAdj(F10).det;
assert0(inv10.det===1n&&det10===1n&&eq0(tidy,want)&&newCarries===12416,"direct 10-axis pivot");
const L1=ker0(tr(M.Q[1]).concat(M.C[3]),64), L3=ker0(tr(S.Q[1]).concat(S.ann[3]),64);
assert0(L1.length===33&&L3.length===33,"literal natural defects");
const n3=[smith0(bmm(S.marks[3],S.Q[1])),smith0(bmm(Sd.marks[3],Sd.Q[1]))];
assert0(n3[0].length===15&&n3[1].length===16&&n3.flat().every(x=>x==="1"),"natural OR3 images not split");
const {u3,f3}=AP.port, t3=vec(44,[1,5,9,13],[]);
const donors=Q.nodes.flatMap((N,j)=>[1,3].includes(N.a)?[j]:[]); // catalogue, not routing
assert0(donors.length===6,"wrong graph-eligible stock");
const Y3=donors.map(i=>{
 const C=f3.map(a=>t3.map(b=>a*b)); // recovered B40, not the native table
 const I=Q.nodes[i]; return pad0(I.x,icoords(big(type[i].M[2]),type[i].n)(vp(u3,C)),456);
});
assert0(!vp(u3,S.Q[1]).some(Boolean)&&S.ann[3].every(z=>!dot0(z,u3))&&dot0(u3,f3)===1n&&dot0(u3,phi)===0n&&dot0(x,f3)===0n&&dot0(x,phi)===1n&&dot0(w,v)===1n,"nonprimitive compressed defect/plane");
const Yfull=physical.flatMap((_,i)=>L1.map(v=>in8([[i,v]]))).concat(Y3);
const pFull=Yfull.map(v=>Z.pre(v));
assert0(pFull.every((p,i)=>eq0(bmm([p],Q.Z),[Yfull[i]])),"full basis solve not exact");
const pr=pFull.map(p=>raw(p,"p")), yr=Yfull.map(y=>raw(y,"x"));
const readPair=(p,y)=>p.reduce((r,z,i)=>z.length&&y[R.mate(i)].length?r+dot0(z,y[R.mate(i)]):r,0n);
const Gfull=pr.map(p=>yr.map(y=>readPair(p,y))), Efull=pl.map(p=>yr.map(y=>readPair(p,y)));
const corr=bmm(bmm(tr(Efull),inv10.adj),Efull);
assert0(Gfull.every((r,i)=>r.every((x,j)=>x+corr[i][j]===0n)),"residual on full reduced generators");

const [KR]=readAdditionalClean(D,[[1,7,8,2]]);
const KN=K31([]), KD=K31(KR.n4), kg=KD.out;
assert0(KD.frames.every((f,j)=>f.join()===KR.frames[j].join()),'K31 changed chart order');
assert0(!KR.n4.some(([,j])=>[67,71,75,79,83,91,95].includes(j)),'release touches named port coordinates');
assert0(JSON.stringify(KN.receipts.freeReader)===JSON.stringify(KD.receipts.freeReader)&&KN.f.toString()===KD.f.toString()&&eq0(KN.BA,KD.BA)&&eq0(KN.BB,KD.BB),'natural and released K stable graphs differ');
for(const s of [0,1]){const k=getRaw(KR,s), u=kg[s];
 assert0(k.Q.every((r,j)=>r.toString()===u.Q[j].toString())&&Object.keys(k.M).every(l=>k.M[l].toString()===u.marks[l].toString()&&k.A[l].toString()===u.ann[l].toString()),'K31 native shape differs');}
const pK=KN.f, xK=KN.xK, w3=AP.port.x;
const HB=pK.map(a=>phi.map(b=>a*b)), HM=tr(HB).map(r=>r.map(a=>-a));
let kCarry=0;
for(const [X,Y,B]of [[kg[0],Sd,HB],[S,kg[1],HM]]){
 assert0(strict(X,Y,B),'strict K/OR3 companions');
 for(const l of carried)for(const z of bmm(big(X.marks[l]),B))for(const f of big(Y.ann[l])){assert0(!dot0(z,f),'K/OR3 carry');kCarry++;}
}
assert0(kCarry===12288&&dot0(vp(xK,HB),w3)===1n&&dot0(vp(w3,HM),xK)===-1n,'direct signs');
for(const [X,Y,z] of [[kg[0],kg[1],xK],[S,Sd,w3]]){
 assert0(no0([vp(z,X.Q[1])])&&big(X.ann[3]).every(v=>!dot0(v,z)),'natural source kernel');
 const YN=bmm(big(Y.marks[3]),Y.Q[1]);
 assert0(smith0(YN).every(a=>a==='1')&&YN.every(v=>!dot0(v,z)),'opposite natural cokernel');
 const h=hermiteRows(big(Y.marks[2]),Y.Q[1].length,false), y2=h.R.slice(0,h.d);
 const d=W.flatMap(l=>Y.ann[l]).map(v=>y2.map(r=>dot0(r,v.map(BigInt))));
 assert0(smith0(d).every(a=>a==='1')&&bmm(ker0(d,y2.length),y2).every(v=>!dot0(v,z)),'opposite literal W quotient');
}
assert0(dot0(w3,f3)===0n,"wrong direct OR3 input");
const F10i=signedDetAdj(F10);
assert0(F10i.det===1n&&eq0(F10i.adj,tr(F10i.adj).map(r=>r.map(a=>-a))),'old inverse not integral alternating');


const stock5=chooseKCosets(E,D,5);
assert0(stock5.solved===288&&stock5.complement===480&&stock5.available===24&&stock5.quarters.every(q=>q.length===5),'wrong charged K allocation');
const rawK={Q:kg[1].Q.map(A=>A.map(r=>r.map(Number))),M:Object.fromEntries(Object.entries(kg[1].marks).map(([l,A])=>[l,A.map(r=>r.map(Number))])),
 A:Object.fromEntries(Object.entries(kg[1].ann).map(([l,A])=>[l,A.map(r=>r.map(Number))])),n:96,name:KR.rep,s:1}, ks=integerRaw(Q.T.concat(rawK));
const hom=Q.T.map((T,i)=>{const s=ks.system(i,8);return {bar:s.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>({f,v,quot:[]})))),ms:components(s).flatMap(c=>exactKernelPart(c).B)};});
assert0(hom.map(r=>r.ms.length).join()==='233,51,233,51,558,0,112,288','K modes');
const gm={LA:Q.nodes.map(()=>[]),hom,Y:{drop:[]},donor:rawK,T:Q.T,nodes:Q.nodes};
const all=[1040770205,634154587,4223375785,3080044039,3260963085].map(s=>fromSeed(gm,s));
const kk=Alt.basis(big(kg[0].marks[3]),96), aa=Alt.nullspace(tr(M.Q[1]).concat(M.C[3]),64);
assert0(kk.length===32&&aa.length===33&&no0(kg[0].Q[1]),'whole K defect');
const kl=type.map(t=>icoords(big(t.M[2]),t.n));
const tup=(y,F=0n,G=0n,P=0n,H=0n)=>y.concat(F,G,P,H);
const z=Array(456).fill(0n);
const D0=physical.flatMap((_,i)=>aa.map(u=>tup(in8([[i,u]]),0n,i===0?dot0(u,v):0n))).concat(Y3.map(y=>tup(y)),[tup(z,1n),tup(z,0n,0n,0n,1n)]);
const DK=all.map((r,j)=>kk.map(u=>{const y=z.slice();for(const {slot,A} of r.blocks){const i=R.mate(slot), I=Q.nodes[i], v=kl[i](A.map(r=>-dot0(u,r)));v.forEach((v,k)=>y[I.x+k]+=v);}return tup(y,0n,0n,j===0?dot0(u,pK):0n,0n);}));
const allRows=D0.concat(...DK), yin=allRows.map(r=>r.slice(0,456)), pKout=yin.map(z=>Z.pre(z));
assert0(pKout.every((r,i)=>eq0(bmm([r],Q.Z),[yin[i]])),'exact inverse');
const rr=pKout.map(z=>raw(z,'p')), tt=yin.map(z=>raw(z,'x'));
const GG=rr.map((r,i)=>tt.map((s,j)=>readPair(r,s)+allRows[i][456]*allRows[j][457]-allRows[i][457]*allRows[j][456]+allRows[i][458]*allRows[j][459]-allRows[i][459]*allRows[j][458]));
assert0(GG.every((row,i)=>row.every((v,j)=>v===-GG[j][i])),'K full form not alternating');
function altSM(A){
 const n=A.length,M=A.map(r=>r.slice()), out=[], absK=x=>x<0n?-x:x;
 const sw=(i,j)=>{if(i===j)return;[M[i],M[j]]=[M[j],M[i]];for(const r of M)[r[i],r[j]]=[r[j],r[i]];};
 const ad=(i,j,a)=>{if(!a)return;for(let t=0;t<n;t++)M[i][t]+=a*M[j][t];for(let t=0;t<n;t++)M[t][i]+=a*M[t][j];};
 for(let k=0;k+1<n;k+=2){
  let x=-1,y=-1,b=0n; search:for(let i=k;i<n;i++)for(let j=i+1;j<n;j++)if(M[i][j]){const z=absK(M[i][j]);if(!b||z<b){b=z;x=i;y=j;}if(b===1n)break search;}
  if(x<0)break;sw(k,x);sw(k+1,y);
  again:for(;;){const d=M[k][k+1];
   for(let j=k+2;j<n;j++){
    if(M[k][j]){ad(j,k+1,-M[k][j]/d);if(M[k][j]){sw(k+1,j);continue again;}}
    if(M[k+1][j]){ad(j,k,M[k+1][j]/d);if(M[k+1][j]){sw(k,j);continue again;}}
   }
   for(let i=k+2;i<n;i++)for(let j=i+1;j<n;j++)if(M[i][j]%d){ad(k,i,1n);continue again;}
   out.push(absK(d));break;
  }
 }
 assert0(out.every((x,j)=>j===0||!(x%out[j-1]))&&M.every((r,i)=>r.every((x,j)=>!x||(i^1)===j)),'alternating diagonal residue');return out;
}
const profiles=[[0],[1],[0,1],[0,1,2],[0,1,2,3],[0,1,2,3,4]].map((J,j)=>{
 const indices=Array.from({length:107},(_,i)=>i).concat(J.flatMap(k=>Array.from({length:32},(_,i)=>107+32*k+i)));
 const A=indices.map(i=>indices.map(l=>GG[i][l]));
 if(j===1){const h=indices.indexOf(106);assert0(A[h].every(x=>!x),'second-alone direct line retained');}
 const factors=altSM(A), units=2*factors.length;
 assert0(factors.every(x=>x===1n)&&units===[44,42,56,68,80,92][j],'wrong K full Smith profile');
 return {copies:J,units,zeros:297+32*J.length-units};
});


const markedProfiles=(()=>{
const O=[{Q:P.A,marks:P.M,ann:P.C},Sd,kg[1]], T=[aa,Alt.nullspace(tr(S.Q[1]).concat(S.ann[3]),64),kk];
const lists={W:[[4,9,12]],U:[[1,5,13]],M:[[1,4,5,9,12,13]],UW:[[4,9,12],[1,5,13]]};
function markSpan(A,n){const h=hermiteRows(A,n,false);return h.R.slice(0,h.d);}
function readBasis(j,key){
 const X=O[j],n=X.Q[1].length,B=markSpan(big(X.marks[2]),n),c=icoords(B,n);
 const C=lists[key].flatMap(L=>{
  const E=L.flatMap(l=>X.ann[l]).map(v=>B.map(r=>dot0(r,v.map(BigInt))));
  assert0(smith0(E).every(v=>v==='1'),'literal cut does not split');
  return ker0(E,B.length);
 });
 const Nmark=bmm(big(X.marks[3]),X.Q[1]).map(c), D=markSpan(Nmark.concat(C),B.length);
 assert0(smith0(D).every(v=>v==='1'),'true opposite marked cokernel not split');
 const Cdim=markSpan(C,B.length).length, K=ker0(bmm(C,B).map(r=>T[j].map(z=>dot0(z,r))),T[j].length), Kraw=bmm(K,T[j]);
 assert0(K.length===B.length-D.length,'not full reader dual');
 return {Cdim,K,Kraw};
}
const rrMarks=Object.fromEntries(Object.keys(lists).map(key=>[key,O.map((_,j)=>readBasis(j,key))]));
const expectReader={W:[31,33,13],U:[33,18,17],M:[33,33,22],UW:[31,18,8]};
const expectCut={W:[2,0,35],U:[0,16,25],M:[0,0,12],UW:[2,16,48]};
for(const k of Object.keys(lists)){
 assert0(rrMarks[k].map(a=>a.K.length).join()===expectReader[k].join()&&rrMarks[k].map(a=>a.Cdim).join()===expectCut[k].join(),'wrong reader/cut dimensions');
}
const layouts=Object.keys(lists).map(k=>[k,Array(3).fill(k),Array(6).fill(k),Array(5).fill(k)]);
layouts.push(['mixed',['W','UW','U'],['U','W','UW','M','W','U'],['UW','W','U','M','W']]);
const receipts=layouts.map(([label, ...byType],j)=>{
 const H=byType.flatMap((perType,t)=>perType.flatMap((key,i)=>{
  const {K,Kraw}=rrMarks[key][t];
  return K.map((row,k)=>{
   const w=Array(GG.length).fill(0n);
   if(t===0)row.forEach((v,z)=>w[33*i+z]=v);
   if(t===1){w[99+i]=dot0(Kraw[k],f3);if(i<2)w[105+i]=dot0(Kraw[k],phi);}
   if(t===2)row.forEach((v,z)=>w[107+32*i+z]=v);
   return w;
  });
 }));
 const form=bmm(bmm(H,GG),tr(H)), S=altSM(form), units=2*S.length;
 const witness=[[28,328],[70,222],[88,319],[24,217],[50,271]][j];
 assert0(S.every(x=>x===1n)&&units===witness[0]&&H.length-units===witness[1],'wrong marked profile');
 return {label,units,zeros:H.length-units};
});
const caught=vec(64,[7,31],[1,6,25,30]), projected=vec(64,[31],[25,30]), killer=vec(64,[1],[9,25,41,57]);
assert0(big(M.C[3]).every(r=>!dot0(r,caught))&&no0([vp(caught,M.Q[1])])&&eq0([vp(caught,M.Q[0])],[projected])&&dot0(projected,killer)===1n,'hostile physical sector witness');


const stable = O.map((X,j)=>{
 const n=X.Q[1].length,I=bId(n),B=markSpan(big(X.marks[2]),n),xc=icoords(B,n);
 const cutRows=lists.UW.flatMap(L=>{
  const E=L.flatMap(l=>X.ann[l]).map(v=>B.map(r=>dot0(r,v.map(BigInt))));
  assert0(smith0(E).every(v=>v==='1'),'literal opposite cut not split');
  return bmm(ker0(E,B.length),B);
 });
 const seeds=bmm(big(X.marks[3]),X.Q[1]).concat(cutRows),a=X.Q[0],d=X.Q[2];
 assert0(eq0(bmm(a,d),bmm(d,a))&&eq0(bmm(a,a),a)&&eq0(bmm(d,d),d),'opposite heads not commuting idempotents');
 const C=markSpan([I,a,d,bmm(a,d)].flatMap(e=>bmm(seeds,e)),n);
 const sf=smith0(C.map(xc)).filter(x=>x!=='1');
 assert0(sf.join()===(j===1?'2,2':''),'closure torsion');
 const A=rrMarks.UW[j].Kraw,E=C.map(c=>A.map(u=>dot0(c,u))),D=bmm(ker0(E,A.length),A);
 assert0(D.length===[25,16,2][j]&&smith0(D).every(x=>x==='1'),'maximal integral domain');
 if(j===1){
  const testers=[vec(64,[23,31,39,44,45,46],[]),vec(64,[21,29,37,45],[])];
  assert0(testers.every(r=>no0([vp(r,S.Q[1]).map(z=>z%2n)])&&S.ann[3].concat(C).every(c=>dot0(r,c)%2n===0n)&&dot0(r,f3)===0n&&dot0(r,phi)===0n),'extra readers not radical');
  assert0(smith0(D.concat(testers)).filter(x=>BigInt(x)%2n===1n).length===18,'extra readers dependent');
 }
 return {D,K:D.map(icoords(T[j],n)),sf,C};
});
const QH=[3,6,5].flatMap((num,t)=>Array.from({length:num},(_,i)=>stable[t].K.map((row,k)=>{
 const w=Array(GG.length).fill(0n);
 if(t===0)row.forEach((v,z)=>w[33*i+z]=v);
 if(t===1){const raw=stable[t].D[k];w[99+i]=dot0(raw,f3);if(i<2)w[105+i]=dot0(raw,phi);}
 if(t===2)row.forEach((v,z)=>w[107+32*i+z]=v);
 return w;
})).flat());
const stableForm=bmm(bmm(QH,GG),tr(QH)), stableFactors=altSM(stableForm).map(String);
assert0(QH.length===181&&stableFactors.join()==='1,1,1,1,1,1,1,7','wrong stable form');
receipts.push({...KN.receipts,releaseIndependent:true});
receipts.push({label:'UW-head-stable',rank:181,congruenceFactors:stableFactors,zero:165,
 oppositeNonunits:stable.map(x=>x.sf),dyadicExtraRadical:12});



assert0(stable[1].D.every(r=>!dot0(r,phi))&&stable[2].D.length===2,'known stable ports');
const ids=[...Array.from({length:75},(_,i)=>i),...Array.from({length:10},(_,i)=>171+i)];
const H=stableForm;
const altB=H.map(r=>r.map(()=>0n));
const a40=[172n,-97n,214n,295n], b40=[[1n,-2n],[2n,2n],[3n,-1n],[0n,4n]];
const pK40=KN; 
for(let i=0;i<4;i++)for(const [u,j]of [0,4].entries()){
 const M=pK40.BA.map((row,l)=>row.map((v,k)=>(j===0?a40[i]:0n)*v+b40[i][u]*pK40.BB[l][k]));
 for(let k=0;k<2;k++)for(let n=0;n<16;n++){
  const p=173+2*i+k, q=75+16*j+n, v=dot0(vp(stable[2].D[k],M),stable[1].D[n]);altB[p][q]+=v;altB[q][p]-=v;
 }
}

function certifyAssignment41(G,PIN){
 const {h,delta,D,C,donors,ker0,markSpan,altSM,hermiteRows,port}=G;
 const ck=(ok,s)=>{if(!ok)throw Error(s);}, seq=n=>Array.from({length:n},(_,i)=>i), same=(a,b)=>a.join()===b.join();
 const N=h.length, S=seq(6), OR=seq(96).map(i=>75+i), OLD=[...seq(75),...seq(10).map(i=>171+i)];
 const F=port.f3, AV=port.A83,BV=port.A91, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0n);
 const pp=seq(16).map(i=>{
  const a=dot(D[i],AV),b=dot(D[i],BV);
  ck(a%2n===0n&&b%2n===0n,"half port is not integral");return [a/2n,b/2n,dot(D[i],F)];
 });
 ck(markSpan(pp,3).length===3,"incomplete primitive probe metadata");
 const index=route=>seq(N).map(i=>i<75||i>=171?i:75+16*route[Math.floor((i-75)/16)]+((i-75)%16));
 const apply=(H,route)=>{const I=index(route);return I.map(i=>I.map(j=>H[i][j]));};
 const make=(route,fix=true)=>apply(h,route).map((row,i)=>row.map((v,j)=>v+(fix?delta[i][j]:0n)));
 const two=[0,4],P=S.filter(i=>!two.includes(i)),pm=P.slice();
 for(let h of P)for(let k of P){
  const q=S.slice();[q[h],q[k]]=[q[k],q[h]];
  ck(apply(delta,q).every((r,i)=>same(r,delta[i])),"passive permutation moves fixed short repair");
 }
 function rank(A,p){
  const mod=x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p)); A=A.map(r=>r.map(mod));
  let r=0;
  for(let j=0;j<A.length&&r<A.length;j++){
    const i=A.findIndex((v,i)=>i>=r&&v[j]);if(i<0)continue;
    [A[i],A[r]]=[A[r],A[i]];
    let q=1;while(q*A[r][j]%p!==1)q++;
    for(let k=j;k<A.length;k++)A[r][k]=A[r][k]*q%p;
    for(let i=r+1;i<A.length;i++){const c=A[i][j];if(c)for(let k=j;k<A[i].length;k++)A[i][k]=(A[i][k]+p*p-c*A[r][k])%p;}
    r++;
  }
  return r;
 }
 const table=[], wins=[];
 for(const a of S)for(const b of S)if(a!==b){
  const passive=S.filter(t=>t!==a&&t!==b);
  const route=Array(6); route[0]=a;route[4]=b;P.forEach((v,i)=>route[v]=passive[i]);
  const M=make(route),ranks=[2,3,7,11].map(p=>rank(M,p));
  const f=altSM(M).map(String), result={a:donors[a],b:donors[b],ranks,f};
  ck(f.length===8||f.length===9,"unexpected repaired rank");
  ck(f.slice(0,8).every(x=>x==="1")&&ranks[2]===16&&ranks[3]===2*f.length,
    "modular ranks disagree with the complete Smith check");
  if(f.length===8)wins.push(route);
  else ck(BigInt(f[8])%7n===0n&&BigInt(f[8])%343n!==0n&&BigInt(f[8])%2n===0n,"wrong bad-pair factor");
  table.push(result);
 }
 function project(r){
  const f=S.map(s=>dot(r.slice(75+16*s,91+16*s),pp.map(x=>x[2])));
  return [dot(r.slice(75,91),pp.map(x=>x[0])),dot(r.slice(75,91),pp.map(x=>x[1])),...f];
 }
 function kgauge(M){
  const MT=seq(N).map(i=>M.map(r=>r[i]));
  const ker=ker0(MT,N);ck(ker.length===165,"not the 165-dimensional repaired kernel");
  const L=markSpan(ker.map(project),8);
  const A=L.find(r=>r[0]!==0n);
  ck(A&&A[0]===7n&&L.length===2&&same(L.find(r=>!r[0]),[0n,1n,...S.map(()=>0n)]),"unexpected projected kernel lattice");
  const y=A.slice(2).map(v=>{ck(v%14n===0n,"invalid seven-gauge");return Number(v/14n);});
  return {y,form:L.map(r=>r.map(String))};
 }
 const cycle=x=>x.length===0?[[]]:x.flatMap((v,i)=>cycle(x.filter((_,k)=>k!==i)).map(y=>[v,...y]));
 const classes=wins.map(r=>{
  const first=kgauge(make(r));
  const variants=cycle(P).map(σ=>{
    const route=r.slice();P.forEach((v,i)=>route[v]=r[σ[i]]);
    const y=first.y.slice();P.forEach((v,i)=>y[v]=first.y[σ[i]]);
    const read49=y.map(v=>(14*v%49+49)%49);
    return {route:route.map(i=>donors[i]), y, read49};
  });
  return {representative:r.map(i=>donors[i]),first,variants};
 });
 return {table,classes,make,apply,rank,kgauge};
}

const proj=certifyAssignment41({h:H,delta:altB,D:stable[1].D,donors,ker0,markSpan,altSM,hermiteRows,port:AP.port});
const routeOf=t=>t.map(x=>donors.indexOf(x));
assert0(proj.classes.length===1&&proj.classes[0].variants.length===24,"blind eligibility was not isolated to one active pair");
const cls=proj.classes[0], L=cls.variants;
const mod49=new Set(L.map(x=>x.read49.join()));
assert0(mod49.size===24,"physical mod49 read fails to separate passive variants");
// Exact replay independently recalculates both full projected kernels after a name-preserving swap.
const chosen=[L[0],L.find(x=>x.route[2]===L[0].route[3]&&x.route[3]===L[0].route[2]&&x.route[1]===L[0].route[1]&&x.route[5]===L[0].route[5])];
for(const x of chosen){
 const M=proj.make(routeOf(x.route));
 assert0(altSM(M).map(String).join()===Array(8).fill("1").join(),"example exact Smith");
 assert0(proj.kgauge(M).y.join()===x.y.join(),"independent actual swap gauge");
}
const x1=proj.make(routeOf(chosen[0].route)),x2=proj.make(routeOf(chosen[1].route));
const diag=ids.every(i=>ids.every(j=>x1[i][j]===x2[i][j]))&&
 x1.some((r,i)=>r.some((v,j)=>v!==x2[i][j]));
assert0(diag&&chosen[0].read49[2]!==chosen[1].read49[2],"literal rerouting not detected at physical j=2");

// Check a direct raw old form calculation, before the stable projection.
const perm=routeOf(chosen[1].route),rowPerm=allRows.map((_,i)=>i>=99&&i<105?99+perm[i-99]:i);
assert0(EQdummy(), "repartitioned literal raw return is not the passive block isomorphism");
function EQdummy(){
 const direct=(i,j)=>{
  const x=allRows[rowPerm[i]],y=allRows[rowPerm[j]];
  return readPair(rr[rowPerm[i]],tt[rowPerm[j]])+x[456]*y[457]-x[457]*y[456]+x[458]*y[459]-x[459]*y[458];
 };
 return allRows.every((_,i)=>allRows.every((_,j)=>GG[rowPerm[i]][rowPerm[j]]===direct(i,j)));
}
const targets=donors.map(i=>{const decode=t=>({Q:t.Q.map(big),marks:t.M,ann:t.A});
 return {target:decode(type[i]),mate:decode(type[R.mate(i)])};});
const four=certifyFourPole39({S,Sd,N,Nd,legacyOR:B,oldK:KN,oldKD:KD,stable,H0:stableForm,t3,
 routes41:chosen.map(x=>routeOf(x.route)),targetTypes41:targets,bmm,tr,big,bId,markSpan,ker0,icoords,smith0,strict,altSM,hermiteRows,carried,dot0,vp});
const passive=[1,2,3,5];
const allDiff=new Set();
for(const u of L)for(const v of L){
 const r=passive.map(j=>(u.y[j]-v.y[j]+1400)%7),head=r.find(Boolean);if(!head)continue;
 const inv=[0,1,4,5,2,3,6][head];
 allDiff.add(r.map(x=>x*inv%7).join());
}
assert0(allDiff.size===57,'two passive linear probes might suffice');
const keep=proj.table.filter(x=>x.f.length===9&&BigInt(x.f[8])%49n===0n);
assert0(keep.length===1&&keep[0].a===5&&keep[0].b===10&&keep[0].f[8]==='392','wrong shallow 7 misalignment');
return {donors,classes:proj.classes,table:proj.table,chosen,rawChecks:allRows.length**2,
 four:four.receipt,passiveDifferenceLines:allDiff.size};

})();return markedProfiles;

`;
const got=new Function("E","D","data",code+work)(
 read("exceptional-graph-coordinate-fourth-head-unit.js"),
 read("degree-one-clean-orbit-fourth-head-unit.js"),
 JSON.parse(read("eight-donor-complementary-transpose.json"))
);
if(!process.argv.includes("--blind")){
 // Independent calibration from the named moved-pole kernel at a = 7 mod 49.
 const measured=[28,21,42], coordinates=[1,2,3];
 const choices=got.classes.flatMap(z=>z.variants).filter(x=>coordinates.every((i,j)=>x.read49[i]===measured[j]));
 if(choices.length!==1)throw Error("named calibration did not determine the routing");
 // The matching is read only after the exhaustive solve and named selection have both finished.
 const control=JSON.parse(read("integral-incoming-U-and-W.json"));
 const given=control.allSixPerQuarter.map(([i])=>i);
 if(given.join()!==choices[0].route.join())throw Error("derived route differs from native control");
 got.nativeControl={coordinates,measured,selected:choices[0].route};
}
console.log(JSON.stringify(got,null,2));
