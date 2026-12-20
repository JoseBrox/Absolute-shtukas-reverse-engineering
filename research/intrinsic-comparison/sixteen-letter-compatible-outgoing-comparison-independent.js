// Usage: node this.js [author five-K seed checker JS] [original E44 JS] [original clean540 JS] [published max9 JSON] [34-line outgoing scalar JSON]
// Exact shared source inverse, literal U/W/I cuts, seed raw K maps and simultaneous budgets. All independent relative evaluation.
"use strict";
const fs=require("node:fs"),[M,E,D,SMJ,PANEL]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const k=M.indexOf('const fs=require("node:fs")');if(k<0)throw Error('wrong author five-K source');
const boot=M.slice(0,k),body=String.raw`

function quarterTypes(E,D){
 const T=intTypes(E,D).T,[r]=readAdditionalClean(D,[[1,7,8,2]]), donor=getRaw(r,1), sys=integerRaw(T.concat(donor));
 const nodes=[4,4,2,2,1,1,1,1].flatMap((w,a)=>Array.from({length:w},()=>({a})));
 const hom=T.map((S,i)=>{
  const k=sys.system(i,8), vars=k.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)]))),
        bar=vars.map(([f,v])=>({f,v,quot:[]})),
        ms=components(k).flatMap(p=>exactKernelPart(p).B);
  return {bar,ms};
 });
 return {T,donor,hom,nodes,LA:nodes.map(()=>[]),Y:{drop:[[]]},raw:r};
}
const g=quarterTypes(E,D),seeds=[1040770205,634154587,4223375785,3080044039,3260963085],cand=seeds.map(s=>fromSeed(g,s));
function rawRelativePre(Q,labels){
 const P=Q.T.map(t=>big(t.M[3])),X=Q.T.map(t=>big(t.M[2])),Gr=Q.T.map(t=>t.Q.map(big)),N=Q.T.map(t=>t.n);
 const id=Q.T.map(t=>big(Id(t.n)));
 const comp=(t,j,a)=>a?Gr[t][j]:id[t].map((r,i)=>minus(r,Gr[t][j][i],1n));
 const asRows=(M,n)=>{const H=hermiteRows(M,n,false);return H.R.slice(0,H.d);};
 const kerRows=(M,n)=>{const H=hermiteRows(M,n,true);return H.U.slice(H.d);};
 const mDef=Q.T.map((t,i)=>{
   const A=big(tr(labels.flatMap(l=>t.A[l]))),U=kerRows(bmm(X[i],A),A[0].length);
   const v=X[i].length,V=U.length?tr(U):Array.from({length:v},()=>[]);
   return {dim:U.length,U,ann:kerRows(V,U.length)};
 });
 const po=456,xo=456, pad=(o,v,n)=>Array(o).fill(0n).concat(v,Array(n-o-v.length).fill(0n));
 const L=[];
 const Px=Q.T.map((t,i)=>icoords(P[i],N[i])), Ltarget=Q.nodes.flatMap(I=>mDef[I.a].U.map(u=>pad(I.x,u,xo)));
 const modRows=Ltarget.map(y=>{
   const x=Array(456).fill(0n);
   for(const H of Q.parts){
    const y90=Q.nodes.flatMap(I=>bmm([y.slice(I.x,I.x+I.h)],H.L[I.a].oldOut)[0]);
    if(y90.length!==90)throw Error('wrong actual target quotient length');
    const k=bmm([y90],H.inv)[0];
    for(const [j,I]of Q.nodes.entries()){
     const M=H.L[I.a].oldIn;
     if(!M.length)continue;
     const r=bmm([k.slice(H.R[j],H.R[j]+M.length)],M)[0];
     for(let i=0;i<I.r;i++)x[I.p+i]+=r[i];
    }
   }
   const z=minus(y,bmm([x],Q.Z)[0],1n);
   for(const I of Q.nodes){
    const w=Px[I.a](I.h?bmm([z.slice(I.x,I.x+I.h)],X[I.a])[0]:Array(N[I.a]).fill(0n));
    for(let i=0;i<I.r;i++)x[I.p+i]+=w[i];
   }
   const w=bmm([x],Q.Z)[0];if(w.some((v,i)=>v!==y[i]))throw Error('bad exact preimage of X^M');
   return x;
 });
 return {labels,modRows,mDef};
}
const Q=auditSmall(E,D,JSON.parse(SMJ));
const scalar=JSON.parse(PANEL), U0=[1,5,13], W0=[4,9,12], I0=[1,4,5,9,12,13], LL0=Array.from({length:15},(_,j)=>j+1);
const rg=[U0,W0,I0];
const pDot=(u,v)=>u.reduce((z,x,j)=>z+x*v[j],0n),plusBit=z=>1<<(z-1), recs=[];
const rawS=Q.T.map(t=>t.Q.map(big));
const pred=(M,om)=>M.some(l=>om.includes(l));
let tests=0;
for(const a of scalar.assignment){
 const I=Q.nodes[a.slot], S=Q.T[I.a], F=Array(S.n).fill(0n);
 for(const [j,v]of a.f)F[j]=BigInt(v);
 if(a.f.some(([,v])=>v!=="1"&&v!=="-1")||new Set(a.f.map(r=>r[0])).size!==a.f.length)throw Error("wrong sparse scalar function");
 const occ=LL0.filter(l=>a.mask&plusBit(l)), om=LL0.filter(l=>!occ.includes(l));
 if(om.join()!==a.omitted.join()||om.length!==2||!occ.includes(2))throw Error("wrong raw original mask");
 for(let j=0;j<S.n;j++){
  const t=rawS[I.a];
  if(pDot(t[1][j],F)!==0n||pDot(t[0][j],F)!==BigInt(+occ.includes(1))*F[j]||pDot(t[2][j],F)!==BigInt(+occ.includes(4))*F[j])
   throw Error("not literal scalar strict and companion conditions");
 }
 for(const l of [1,4,5,8,9,12,13])if(!occ.includes(l))for(const r of S.M[l]){
  if(pDot(r.map(BigInt),F)!==0n)throw Error("actual scalar raw carry failure");tests++;
 }
 recs.push({I,om,F:Psmall(S.M[3],F)});
}
function Psmall(A,F){return A.map(v=>pDot(v.map(BigInt),F));}
const X=big(g.donor.M[2]), n=g.donor.n, FX=icoords(X,n);
function kec(A,C){
 if(!A.length||!C.length)return A;const R=hermiteRows(bmm(A,tr(C)),C.length,true);
 return A.length>R.d?bmm(R.U.slice(R.d),A):[];
}
const srcAmbient=Q.nodes.map((I,k)=>g.T[I.a].M[3].map(r=>r.map(BigInt)));
const details=[];
function hermUnit(R,n){
 const A=R.map(r=>[...r]); let k=0;
 for(;k<n&&k<A.length;k++){
  let a=-1,b=-1;
  for(let i=k;i<A.length&&a<0;i++)for(let j=k;j<n;j++)if(A[i][j]===1n||A[i][j]===-1n){a=i;b=j;break;}
  if(a<0)break;
  [A[k],A[a]]=[A[a],A[k]];
  for(const z of A)[z[k],z[b]]=[z[b],z[k]];
  for(let i=k+1;i<A.length;i++)if(A[i][k]){
   const c=A[i][k]*A[k][k];for(let j=k;j<n;j++)A[i][j]-=c*A[k][j];
  }
 }
 const residue=A.slice(k).map(r=>r.slice(k)), H=hermiteRows(residue,n-k,false), r=H.d;
 if(!r)return {rank:k,units:k,allPrimitive:true,residual:0};
 const B=H.R.slice(0,r);
 // Reduce off-diagonal entries before dual HNF. This only uses unimodular operations.
 for(let j=1;j<r;j++){
  const p=H.piv[j],d=B[j][p];for(let i=0;i<j;i++)if(B[i][p])B[i]=minus(B[i],B[j],B[i][p]/d);
 }
 const L=hermiteRows(tr(B),r,false);
 if(L.d!==r||L.piv.some((p,i)=>p!==i))throw Error("wrong full-rank dual lattice");
 const u=L.piv.map((i,j)=>String(L.R[j][i]));
 return {rank:k+r,units:k+u.filter(x=>x==="1").length,allPrimitive:u.every(x=>x==="1"),residual:r,dualHermite:u};
}
for(const [i,M]of rg.entries()){
 const P=rawRelativePre(Q,M), pR=P.modRows,
       Psource=Q.nodes.reduce((v,I,j)=>v+kec(srcAmbient[j],M.flatMap(l=>Q.T[I.a].A[l].map(u=>u.map(BigInt)))).length,0),
       Xrel=pR.length, deficit=Xrel-Psource;
 const SR=recs.filter(a=>pred(M,a.om)).map(a=>pR.map(v=>pDot(v.slice(a.I.p,a.I.p+a.I.r),a.F)));
 const KAnn=M.flatMap(l=>big(g.donor.A[l])),Nker=kec(X,KAnn).map(FX);
 const Kdrop=Nker.length?tr(hermiteRows(tr(Nker),Nker.length,true).U.slice(Nker.length)):bId(X.length); // Ann of actual integral source word.
 const KR=[];
 for(const a of cand){
  const nK=Kdrop[0].length;
  const KZ=Array.from({length:Xrel},()=>Array(nK).fill(0n));
  for(const [j,{slot,A}]of a.blocks.entries()){
   const I=Q.nodes[slot], Pm=srcAmbient[slot], AP=bmm(bmm(Pm,A).map(FX),Kdrop);
   for(const [h,y]of pR.entries()){
    const out=bmm([y.slice(I.p,I.p+I.r)],AP)[0];
    for(let k=0;k<nK;k++)KZ[h][k]+=out[k];
   }
  }
  KR.push(...tr(KZ));
 }
 const stack=hermUnit(SR.concat(KR),Xrel),scalar=hermUnit(SR,Xrel);
 details.push({M,source:Psource,target:Xrel,deficit,Srows:SR.length,Krows:KR.length,stack,scalar,KtargetCut:Nker.length});
 if(stack.rank!==deficit||!stack.allPrimitive)throw Error("not simultaneous primitive on actual U/W/I");
}

function exactBudget(E,data){
 const B=buildE(E),v=Array.from({length:15},(_,j)=>j+1),bit=l=>1<<(l-1),count=new Map();
 for(const a of B.ambient)if(a.d===1)for(const M of [a.P,a.Q]){
  const m=v.reduce((r,l)=>r+(M[l].length?bit(l):0),0);count.set(m,24+(count.get(m)??0));
 }
 if(count.size!==40)throw Error('wrong occupied actual signed exceptional masks');
 const b=84875n*3041604n*2n*20160n*4n,d=4055472n*210n*998935n,panel=new Map();
 for(const a of data.assignment){
  if(!(a.mask&bit(2)))throw Error('one outgoing target does not contain label2');
  panel.set(a.mask,(panel.get(a.mask)??0)+1);
 }
 const rows=[];
 for(const [m,w]of panel){
  const occ=count.get(m)??0, qty=4*w;
  if(BigInt(occ+qty)*d>b)throw Error('fourfold original scalar target overspent');
  rows.push({omit:v.filter(l=>!(m&bit(l))),w,existing:occ,this:qty,total:occ+qty});
 }
 const incomingOmit=[[2,6],[2,9],[2,10],[2,12],[2,8],[2,4]];
 for(const mm of incomingOmit){
  const m=v.reduce((r,l)=>r+(!mm.includes(l)?bit(l):0),0);
  if(panel.has(m)||count.has(m))throw Error('incoming scalar sources duplicate the existing actual signed outgoing or exceptional mask');
 }
 return {rows,den:"28541",stockNumerator:"1396800",maskCount:count.size};
}
return {tests,details,budget:exactBudget(E,JSON.parse(PANEL))};


`;

console.log(JSON.stringify(new Function("E","D","SMJ","PANEL",boot+body)(E,D,SMJ,PANEL),null,2));
