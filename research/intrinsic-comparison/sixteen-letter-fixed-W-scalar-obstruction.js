#!/usr/bin/env node
"use strict";
function audit(pub,E,D,S,Panel,Icert,O,Graph){
const cut=pub.indexOf('const fs=require("node:fs")');
const Q=Function("E","D","S",pub.slice(0,cut)+"\nreturn auditSmall(E,D,S);")(E,D,S);
const ck=(c,s)=>{if(!c)throw Error(s)}, r=n=>Array.from({length:n},(_,i)=>i), Z=n=>r(n).map(()=>0n), Id=n=>r(n).map(i=>r(n).map(j=>BigInt(i===j)));
const big=A=>A.map(u=>u.map(BigInt)), eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]), EQ=(A,B)=>A.length===B.length&&A.every((v,i)=>eq(v,B[i]));
function add(x,y,t=1n){for(let j=0;j<x.length;j++)if(y[j])x[j]+=t*y[j]}
function row(u,A,n){const w=Z(n??A[0].length);for(let i=0;i<u.length;i++)if(u[i])add(w,A[i],u[i]);return w}
const mm=(A,B,n)=>A.map(u=>row(u,B,n)), sub=(u,v)=>u.map((x,j)=>x-v[j]), ds=(A,B)=>A.map((v,i)=>sub(v,B[i])),
 tr=(A,n)=>r(n??A[0].length).map(j=>A.map(u=>u[j])), dot=(u,v)=>u.reduce((s,x,j)=>x&&v[j]?s+x*v[j]:s,0n);
const no=A=>A.every(u=>u.every(x=>!x));
function herm(A,n,T0=false){
 const B=A.map(u=>[...u]),T=T0?Id(A.length):null,P=[];let k=0;
 const swap=(i,j)=>{[B[i],B[j]]=[B[j],B[i]];if(T)[T[i],T[j]]=[T[j],T[i]]};
 for(let j=0;j<n&&k<B.length;j++){
  let h=B.findIndex((v,i)=>i>=k&&(v[j]===1n||v[j]===-1n));
  if(h<0)h=B.findIndex((v,i)=>i>=k&&v[j]);if(h<0)continue;swap(k,h);
  for(let i=k+1;i<B.length;i++)while(B[i][j]){
   const q=B[i][j]/B[k][j];add(B[i],B[k],-q);if(T)add(T[i],T[k],-q);
   if(B[i][j])swap(i,k);
  }
  if(B[k][j]<0n){B[k]=B[k].map(x=>-x);if(T)T[k]=T[k].map(x=>-x);}
  P.push(j);k++;
 }
 return {r:k,B:B.slice(0,k),P,up:T?.slice(0,k),ker:T?.slice(k)};
}
function ckUnit(A,n){
 const R=herm(A,n);return R.B.every((v,i)=>v[R.P[i]]===1n);
}
const annih=(A,n)=>herm(tr(A,n),A.length,true).ker;
const basis=(A,n)=>herm(A,n).B;
function coords(B,n){
 const q=herm(B,n,true);ck(q.r===B.length,"nonbasis");
 return u=>{
  const x=[...u],out=Z(B.length);
  for(let j=0;j<q.r;j++){const k=q.P[j],b=q.B[j][k];ck(x[k]%b===0n,"not in marked lattice");const c=x[k]/b;if(c){add(x,q.B[j],-c);add(out,q.up[j],c);}}
  ck(x.every(z=>!z),"not in literal span");return out;
 };
}
const W=[4,9,12], U=[1,5,13], I=U.concat(W), labels=r(16).slice(1), K=[1,4,5,8,9,12,13];
const N=Q.T.map(t=>t.n), p=Q.T.map(t=>big(t.M[3])), x=Q.T.map(t=>big(t.M[2])),
 marks=Q.T.map(t=>Object.fromEntries(labels.map(l=>[l,big(t.M[l])]))),
 ann=Q.T.map(t=>Object.fromEntries(labels.map(l=>[l,big(t.A[l])]))), G=Q.T.map(t=>t.Q.map(big));
const rel=(t,B,ws)=>{const F=ws.flatMap(l=>ann[t][l]);return annih(mm(F,tr(B,N[t]),B.length),B.length)};
const relX=x.map((X,t)=>rel(t,X,W)), relP=p.map((P,t)=>rel(t,P,W)),
 pc=p.map((P,t)=>coords(P,N[t])), xc=x.map((X,t)=>coords(X,N[t])), pad=(v,j)=>Z(j).concat(v,Z(456-j-v.length));
const wt=Q.nodes.flatMap(j=>relX[j.a].map(v=>pad(v,j.x))), pt=Q.nodes.flatMap(j=>relP[j.a].map(v=>pad(v,j.p)));
ck(wt.length===168&&pt.length===162&&Q.seed===2195225099&&Q.rawPeak[3]==="9","wrong old max9 relative source/target");
function pre(y){
 const z=Z(456);
 for(const H of Q.parts){
  const u=Q.nodes.flatMap(j=>row(y.slice(j.x,j.x+j.h),H.L[j.a].oldOut,H.L[j.a].oldOut[0]?.length??0));
  ck(u.length===90,"old exact inverse");
  const w=row(u,H.inv,90);
  for(const [i,j] of Q.nodes.entries()){
   const P=H.L[j.a].oldIn;
   if(P.length)row(w.slice(H.R[i],H.R[i]+P.length),P,j.r).forEach((w,k)=>z[j.p+k]+=w);
  }
 }
 const s=sub(y,row(z,Q.Z));
 for(const j of Q.nodes)pc[j.a](row(s.slice(j.x,j.x+j.h),x[j.a],N[j.a])).forEach((w,k)=>z[j.p+k]+=w);
 ck(eq(y,row(z,Q.Z)),"wrong actual full frozen preimage");
 return z;
}
const yraw=(v,j)=>row(v.slice(j.x,j.x+j.h),x[j.a],N[j.a]),
 praw=(v,j)=>row(v.slice(j.p,j.p+j.r),p[j.a],N[j.a]);
function relative(v,s,ws){return Q.nodes.every(j=>ws.every(l=>ann[j.a][l].every(f=>!dot(f,s?yraw(v,j):praw(v,j)))));}
const rail=Q.nodes.filter(j=>[1,3].includes(j.a));
ck(rail.length===6,"wrong E− slots");
const ev=y=>rail.map(j=>yraw(y,j)[9]);
for(const [i,j] of rail.entries()){
 const y=pad(xc[j.a](Id(N[j.a])[9]),j.x);
 ck(relative(y,true,W)&&eq(ev(y),Id(6)[i]),"raw9 not the literal primitive receiving coordinate");
}
const zeroRail=annih(tr(wt.map(ev),6),168).map(v=>row(v,wt,456));
ck(zeroRail.length===162,"W complement rank");
for(const v of pt){const y=row(v,Q.Z);ck(relative(y,true,W)&&ev(y).every(x=>!x),"old W row not in actual raw9 kernel");}
for(const v of zeroRail)ck(relative(pre(v),false,W),"claimed W kernel of selectors is not exhausted integrally by A_W");
function dense(n,a){const u=Z(n);for(const [j,x] of a)u[j]=BigInt(x);return u;}
const retired=new Set([15,28,32,33]), changed=31;
ck(Panel.occ[Panel.picked[31][1]].excluded.join()===Panel.occ[Panel.picked[33][1]].excluded.join(),"not the same original scalar mask");
for(const i of [15,28,31,32,33])ck(Panel.occ[Panel.picked[i][1]].excluded.some(l=>W.includes(l)),"retile changes the W input");
const scal=Panel.picked.flatMap(([node,k,sp],i)=>{
 const omit=Panel.occ[k].excluded;
 return !retired.has(i)&&i!==changed&&W.every(l=>!omit.includes(l))?[{i,node,omit,sp}]:[];
}).concat(Icert.extension.map(({si,raw},i)=>({i:34+i,node:si,omit:[2,8],sp:raw})));
ck(scal.length===26&&scal.every(q=>U.every(l=>!q.omit.includes(l))),"actual old W scalars must all lie on I");
const oldPre=scal.map(({node,sp})=>{
 const j=Q.nodes[node], y=pad(xc[j.a](dense(N[j.a],sp)),j.x);
 ck(relative(y,true,W)&&ev(y).every(x=>!x),"old scalar output not in literal W image");
 const v=pre(y);ck(relative(v,false,W),"old W preimage escaped W");
 return v;
});
const H=r(8).slice(1), e=Id(8), gp=(F,l)=>F.reduce((s,a,j)=>s^(l&(1<<j)?a:0),0), par=x=>{let b=0;for(;x;x&=x-1)b^=1;return b;};
const root8=(x)=>r(8).map(y=>y?BigInt(-par(x&y)):1n);
function cut8(l,s){
 if(l<8)return r(8).filter(i=>par(l&i)===(s?0:1)).map(i=>e[i]);
 return s?H.map(y=>e[y].map((x,j)=>j?x:BigInt(par((l&7)&y)))):[root8(l&7)];
}
const kron=(A,B)=>A.flatMap(u=>B.map(v=>u.flatMap(x=>v.map(y=>x*y))));
function ormark(l,s){const A=cut8(l,s);return s?kron(A,A):kron(A,e).concat(kron(e,A));}
function head8(l,h){
 const j=h&7,c=BigInt(+(!!(h&8))), s=2n*c-1n;
 if(l>=8)return r(8).map(i=>root8(l&7).map(x=>x*(i===0?c:i===j?s:0n)));
 return [H.reduce((w,i)=>par(l&i)?(add(w,e[i],c),w):w,Z(8)),...H.map(i=>par(l&i)?e[i]:e[i^j].map(x=>s*x))];
}
function orbase(F){
 const M=Object.fromEntries(labels.map(l=>[l,ormark(gp(F,l),0)])), A=Object.fromEntries(labels.map(l=>[l,ormark(gp(F,l),1)]));
 const P=[1,2,4].map(h=>{
  const q=labels.find(k=>[1,2,4,8].every(x=>par(k&gp(F,x))===(x===h?1:0))),
  D=ds(e,head8(gp(F,h),q));
  return ds(Id(64),kron(D,D));
 });
 return {n:64,M,A,P};
}
const OR=orbase([8,9,2,4]),OR12=orbase([1,2,8,12]), unitOr=(O,l)=>annih(l.flatMap(k=>O.A[k]),64);
const u=dense(64,[[24,1],[28,-1],[29,-1],[30,-1],[31,-1]]), v=dense(64,[[3,1],[35,-1],[43,-1],[51,-1],[59,-1]]);
const OWP=unitOr(OR,[3,...W]), OWX=unitOr(OR,[2,...W]);
ck(OWP.length===2&&OWX.length===0&&unitOr(OR12,[3,...W]).length===0&&unitOr(OR12,[2,...W]).length===0,"wrong original OR cuts");
ck(herm(OWP.concat([u,v]),64).r===2&&OWP.every(x=>coords([u,v],64)(x).length===2),"supplied literal normal3 W basis is not complete");
const receivers=[4,5,6,7,10,11];
for(const [k,i] of receivers.entries()){
 const j=Q.nodes[i], g=O.infos[j.a===1?0:1], B=r(64).map(a=>{const s=g.rows.find(([i])=>i===a);return s?dense(N[j.a],s[1]):Z(N[j.a]);});
 ck(no(mm(OR.P[1],B))&&EQ(mm(B,G[j.a][1]),B),"actual OR3 strict heads");
 for(const h of [0,2])ck(EQ(mm(OR.P[h],B),mm(B,G[j.a][h])),"actual OR3 fixed companion");
 for(const l of K)for(const y of mm(OR.M[l],B))ck(ann[j.a][l].every(f=>!dot(f,y)),"actual OR3 emitted mark");
 ck(row(u,B)[9]===-1n&&row(v,B).every(x=>!x),"OR3 pivot/kernel vectors not literal");
}
const E4=Id(4), V=[0,1,2,4,8], edges=new Map(V.flatMap((v,i)=>V.slice(i+1).map((w,j)=>[v^w,[i,i+1+j]])));
const choose4=r(4).flatMap(i=>r(4).filter(j=>j>i).map(j=>[i,j]));
const wedge=(a,b)=>choose4.map(([i,j])=>a[i]*b[j]-a[j]*b[i]);
function graphic(l,s){
 const p=edges.get(l);
 if(!p)return [13,14,15].includes(l)!==!!s?Id(6):[];
 const z=[Z(4),...E4], w=sub(z[p[1]],z[p[0]]);
 if(!s)return E4.map(v=>wedge(w,v));
 const A=annih([w],4);
 return A.flatMap((v,i)=>A.slice(i+1).map(w=>wedge(v,w)));
}
ck(Graph.out.length===48&&new Set(Graph.out.map(x=>x.F.join())).size===48,"G2 physical inventory");
for(const {F,sign:s} of Graph.out)for(const d of [3,2]){
 const constraints=[d,...W].flatMap(l=>graphic(gp(F,l),s^1));
 ck(herm(constraints,6).r===6&&ckUnit(constraints,6),"G2 retile is not truly zero on W: "+F);
}
const opts=labels.flatMap(a=>labels.filter(b=>b>a).flatMap(b=>{
 const P=[a,b],c=a^b;
 return (b<c?[P,[a,b,c]]:[P]).filter(O=>O.includes(3)&&!O.includes(2)&&W.every(l=>!O.includes(l))&&U.some(l=>O.includes(l)));
}));
ck(opts.map(x=>x.join()).sort().join(";")==="1,3;3,13;3,13,14;3,5;3,5,6","wrong legal original scalar target family");
const mode=(S,o)=>{
 const q=S.P,n=S.n, Z0=Id(n),e1=o.includes(1)?q[0]:ds(q[0],Z0),e4=ds(q[2],Z0),
  constraints=q[1].concat(e1,e4,o.filter(l=>K.includes(l)).flatMap(l=>S.M[l]));
 return annih(constraints,n);
};
const out=[], parts=[];
for(const M of opts){
 const Rs=[];
 for(const j of Q.nodes)for(const f of mode({P:G[j.a],M:marks[j.a],n:N[j.a]},M)){
  const a=oldPre.map(y=>-dot(f,praw(y,j))).concat(Z(6));if(a.some(Boolean))Rs.push(a);
 }
 const ort=mode(OR,M), x=ort.map(f=>dot(f,v));
 for(const z of x)if(z)for(let k=0;k<6;k++){const a=Z(32);a[26+k]=z;Rs.push(a);}
 out.push(...Rs);
 parts.push([M,herm(Rs,32).r,herm(Rs.map(v=>v.slice(0,26)),26).r,x.some(Boolean)?6:0]);
}
const roster=Object.fromEntries(parts.map(([M,h])=>[M.join(),h]));
ck(roster["1,3"]===18&&roster["3,5"]===0&&roster["3,5,6"]===0&&roster["3,13"]===2&&roster["3,13,14"]===2,"actual mask rank profile");
const RR=herm(out,32).r, blind=annih(out,32);
ck(RR===20&&blind.length===12&&blind.every(v=>out.every(f=>!dot(v,f))),"wrong complete saturated blind kernel");
return {fixedSource:pt.length,raw9:rail.length,oldFullDimensions:[200,168],kernelBasis:[oldPre.length,6],G2OriginalFrames:Graph.out.length,
 options:parts,rank:RR,saturatedKernelRank:blind.length};
}
if(typeof process!=="undefined"&&process.argv[1]&&require.main===module){
 const fs=require("fs"), u=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
 console.log(JSON.stringify(audit(...u.slice(0,3),...u.slice(3).map(JSON.parse)),null,2));
}
