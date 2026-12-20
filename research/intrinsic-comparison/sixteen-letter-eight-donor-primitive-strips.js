// Usage: node this.js original-E44.js original-clean-540.js
// Original public JS inputs from d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"), [EText,DText]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
const ei=EText.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
 d0=DText.indexOf("const data=["),d1=DText.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
const E=new Function(EText.slice(0,ei).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors")+
 "\nconst G=degreeOneNaturalCompanionQuartets(),A=graphQuartetOrbitClasses(1,G);return A.allBad.map(a=>[a,complementaryCoordinatePacket(G,a)]);")();
const D=new Function(DText.slice(0,d0)+DText.slice(d0,d1)+
 "\nconst G=degreeOneNaturalCompanionQuartets(),p=g1Head14PhysicalOrbits(G);"+
 "\nreturn [[1,7,2,8],[3,4,9,5]].map(rep=>{const C=p.classes.find(a=>a.rep.join()===rep.join()),r=data.find(a=>a.rep.join()===rep.join()),Q=C.Qs.map(f=>G.atlas(f.A)),W=Q.flatMap(z=>z.W);"+
 "\nreturn {rep,frames:W.map(t=>t.A),local4:W.map(t=>t.E[4]),changes:r.n4,qs0:Q.map(z=>z.R),geometry:W.map(t=>[t.P,t.Q])};});")();


const assert=(x,s)=>{if(!x)throw Error(s)};
const LL=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],K=[1,4,5,8,9,12,13], PS=[0,1,2,4,8];
const v=n=>Array.from({length:n},(_,i)=>i), gp=(F,l)=>F.reduce((s,x,i)=>s^((l>>i)&1?x:0),0);
const O=(m,n=m)=>v(m).map(()=>Array(n).fill(0n)), id=n=>v(n).map(i=>v(n).map(j=>BigInt(i===j))),
 tr=A=>Array.from({length:A[0].length},(_,i)=>A.map(v=>v[i])),
 eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]), EQ=(A,B)=>A.length===B.length&&A.every((u,i)=>eq(u,B[i])),
 vecZero=u=>u.every(x=>x===0n), Z=A=>A.every(vecZero);
function mul(u,Q){const w=Array(Q[0].length).fill(0n);for(let i=0;i<u.length;i++)if(u[i])for(let j=0;j<w.length;j++)if(Q[i][j])w[j]+=u[i]*Q[i][j];return w;}
const MM=(A,B)=>A.map(u=>mul(u,B)), dot=(u,w)=>u.reduce((s,x,i)=>s+x*w[i],0n);
const plus=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j])), Exact=A=>A.map(u=>u.map(BigInt));
const CP=A=>id(A.length).map((u,i)=>u.map((x,j)=>x-A[j][i])), negtr=A=>tr(A).map(u=>u.map(x=>-x));
function block(Q){
 const n=Q.reduce((s,B)=>s+B.length,0),A=O(n);let r=0;
 for(const B of Q){for(let i=0;i<B.length;i++)for(let j=0;j<B.length;j++)A[r+i][r+j]=BigInt(B[i][j]);r+=B.length;}
 return A;
}
function Natural(F,h){
 const l=gp(F,h);if(!roots.has(l))return l===15?e:O(4);
 const p=PS.slice(1).map(z=>BigInt(!!(LL.find(j=>gp(F,j)===z)&h))), u=roots.get(l)[0][0],d=dot(p,u);
 assert(d===1n||d===-1n,"natural graph head not transverse");
 return p.map(x=>u.map(y=>x*y*d));
}
const e=id(4),pvec=[Array(4).fill(0n),...e],roots=new Map();
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){
 const u=pvec[j].map((x,z)=>x-pvec[i][z]),b=u.findIndex(x=>x);
 roots.set(PS[i]^PS[j],[[u],e.flatMap((w,k)=>k===b?[]:[w.map((x,z)=>x-u[k]*u[b]*e[b][z])])]);
}
function mark(F,l,s){const k=gp(F,l);return (roots.get(k)??(k===15?[e,[]]:[[],e]))[s];}
function embed(F,l,s){
 const n=F.length*4, W=[];
 for(let i=0;i<F.length;i++)for(const g of mark(F[i],l,s))W.push(v(n).map(j=>(j>>2)===i?g[j%4]:0n));
 return W;
}
function auth(t,l,s){
 const n=t.frames.length*4,W=[];
 for(let i=0;i<t.frames.length;i++)for(const g of t.geometry[i][s][l])W.push(v(n).map(j=>(j>>2)===i?BigInt(g[j%4]):0n));
 return W;
}
function span(A,B,Ann){return A.length===B.length&&A.every(v=>Ann.every(w=>dot(v,w)===0n));}
function unit(A,want=null){
 const M=A.map(v=>[...v]);let k=0;
 if(!A.length)return 0;
 for(;k<Math.min(M.length,M[0].length);k++){
  let a=-1,b=-1;
  for(let j=k;j<M[0].length&&b<0;j++)for(let i=k;i<M.length;i++)if(M[i][j]===1n||M[i][j]===-1n){a=i;b=j;break;}
  if(b<0)break;
  [M[a],M[k]]=[M[k],M[a]];
  for(const u of M)[u[b],u[k]]=[u[k],u[b]];
  for(let i=k+1;i<M.length;i++){const c=M[i][k]*M[k][k];if(c)for(let j=k;j<M[i].length;j++)M[i][j]-=c*M[k][j];}
 }
 for(let i=k;i<M.length;i++)for(let j=k;j<M[i].length;j++)assert(!M[i][j],"nonzero unit-pivot residual");
 if(want!==null)assert(k===want,"unexpected actual unit rank: "+[k,want]);
 return k;
}
const T0=O(96), rawS=[60,57,52,49,42,34,25,17,12,10,4,2],rawV=[2,10,18,30,34,42,50,62,66,74,82,94],
 rawC=[-1,1,1,-1,1,1,1,-1,-1,1,1,1].map(BigInt);
for(const [i,s]of rawS.entries())T0[s][rawV[i]]=rawC[i];
const rawN=[[0,1,2,3],[8,9,10,11],[16,17,18],[28,30],[32,33,34,35],[40,41,42,43],
 [48,49,50],[60,62,63],[64,65,66,67],[72,73,74,75],[80,82,83],[92,94]].map(I=>v(96).map(i=>BigInt(I.includes(i))));
const Iold=[6,14,22,26,38,46,54,58,70,78,86,90], byP=[15,14,13,12,10,8,6,4,3,2,1,0];
const T=D.map(t=>{
 assert(t.frames.length===24,"not physical H24 source");
 for(const l of LL)for(const s of [0,1])assert(span(embed(t.frames,l,s),auth(t,l,s),auth(t,l,1-s)),"public and independent raw marked spaces differ");
 const R=[block(t.qs0.map(z=>z[0])),block(t.qs0.map(z=>z[1])),block(t.local4)];for(const [i,j,x]of t.changes)R[2][i][j]+=BigInt(x);
 assert(EQ(R[1],block(t.frames.map(F=>Natural(F,2)))),"natural e2 not physical");
 return {...t,R};
});
const Q0=T.map(t=>[t.R,t.R.map(CP)]), A=T[0],B=T[1], U=id(96);
const AP=auth(A,3,0),JP=auth(B,3,0),Jn=auth(B,3,1),An=auth(A,3,1);
for(const i of v(12)){
 assert(eq(mul(AP[byP[i]],T0),U[rawV[i]])&&vecZero(mul(AP[byP[i]],A.R[2])),"not A+ prescribed primitive pivot");
 assert(eq(mul(rawN[i],Q0[1][1][0]),rawN[i])&&eq(mul(rawN[i],Q0[1][1][2]),rawN[i]),"not J− joint identity");
 assert(JP.every(w=>dot(rawN[i],w)===0n)&&vecZero(mul(rawN[i],Q0[1][1][1])),"not the true J− natural partner kernel");
 assert(rawV.every((j,k)=>rawN[i][j]===BigInt(i===k)),"J− basis has no specified integral splitting coordinates");
 const u=mul(rawN[i],negtr(T0));
 assert(eq(AP.map(w=>dot(w,u)),v(24).map(j=>-BigInt(j===byP[i]))),"negative unit sign/order not literal");
 assert(eq(mul(JP[i],B.R[1]),U[Iold[i]].map(x=>mul(JP[i],B.R[1])[Iold[i]]*x))&&
   (mul(JP[i],B.R[1])[Iold[i]]===1n||mul(JP[i],B.R[1])[Iold[i]]===-1n),"natural J+ complement not primitive");
}
assert(AP.filter((_,i)=>!byP.includes(i)).every(u=>vecZero(mul(u,T0))),"unselected positive source does not vanish");
assert(unit(MM(Jn,Q0[1][1][1]),72)===72&&Jn.length===84&&An.length===72,"wrong true negative source ranks");
const pf=a=>a.length?a.flatMap((x,i)=>pf(a.filter((_,j)=>j!==i)).map(v=>[x,...v])):[[]];
const G=[];
for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])G.push([a^p,2,d^q,8]);
const act=(F,h)=>h.map(x=>gp(F,x)),sets=F=>F.map(f=>f.join()).sort().join(";");
const EUsed=new Set(E.flatMap(([_,z])=>z.frames.map(f=>f.join()))),Used=new Set();
assert(E.length===24&&EUsed.size===96,"bad exceptional inventory");
const P=[
 [[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],
 [[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]]
];
const trans=P.map((S,u)=>S.map(f=>{
 const c=T[u],F=G.map(g=>act(f,g)),r=pf(PS.slice(1)).find(g=>sets(c.frames.map(a=>act(g,a)))===sets(F));
 assert(r,"no original chart vertex transport");
 for(const p of F){const k=p.join();assert(!Used.has(k)&&!EUsed.has(k),"reused physical frame");Used.add(k);}
 const pi=c.frames.flatMap(a=>PS.slice(1).map(x=>4*F.findIndex(f=>f.join()===act(r,a).join())+PS.slice(1).indexOf(gp(r,x))));
 assert(new Set(pi).size===96&&Math.min(...pi)===0,"not exact chart permutation");
 function mv(g){const u=Array(96).fill(0n);for(let i=0;i<96;i++)u[pi[i]]=g[i];return u;}
 function cout(A){const Q=O(96);for(let i=0;i<96;i++)for(let j=0;j<96;j++)Q[pi[i]][pi[j]]=A[i][j];return Q;}
 for(const l of LL)for(const s of [0,1])assert(span(embed(c.frames,l,s).map(mv),embed(F,l,s),embed(F,l,1-s)),"actual integral physical mark not carried");
 const R=c.R.map(cout);
 assert(EQ(R[1],block(F.map(F=>Natural(F,2)))),"transported second head not physical");
 return {f,F,R,pi,mv,r};
}));
assert(Used.size===192,"wrong newly grouped raw support");
const sum=(u,v)=>u+v;
const basE=E.map(z=>{
 const t=z[1];return [0,1].map(s=>{
 const R=s?CP(Exact(t.R[1])):Exact(t.R[1]),p=[];
 let i=0;for(const w of t.ambient){for(const g of w[s?"Q":"P"][3])p.push(v(44).map(j=>j>=i&&j<i+w.d?BigInt(g[j-i]):0n));i+=w.d;}
 return unit(MM(p,R),s?23:7);
 });
});
const audit=[];
for(let i=0;i<4;i++){
 const a=trans[0][i],b=trans[1][i],T=O(96);
 for(let x=0;x<96;x++)for(let y=0;y<96;y++)T[a.pi[x]][b.pi[y]]=T0[x][y];
 const pair=[];
 for(const s of [0,1]){
  const ar=s?a.R.map(CP):a.R, br=s?b.R.map(CP):b.R;
  const u=s?negtr(T):T, src=s?b:a,tgt=s?a:b, R=s?br:ar,Q=s?ar:br;
  assert(Z(MM(R[1],u))&&EQ(MM(u,Q[1]),u),"actual physical row-action kill/landing");
  for(const k of [0,2])assert(EQ(MM(R[k],u),MM(u,Q[k])),"commutator with transported frozen gauge");
  let carry=0,allOldCarry=0;
  for(const l of K){
   const M=embed(src.F,l,s), A=embed(tgt.F,l,1-s);
   assert(M.every(v=>A.every(w=>dot(mul(v,u),w)===0n)),"actual physical original mark carry");
   carry+=M.length*A.length;
  }
  for(const [d,rr]of [[a,ar],[b,br]])for(const [j,h]of H.entries()){
   const Q=rr[j], A=embed(d.F,h,1-s), M=embed(d.F,h,s);
   assert(EQ(MM(Q,Q),Q)&&EQ(MM(M,Q),M)&&Q.every(v=>A.every(w=>dot(v,w)===0n)),"old literal transported retraction");
   for(const l of LL)if(!(l&h)){const V=embed(d.F,l,s), W=embed(d.F,l,1-s);
    assert(V.every(v=>W.every(w=>dot(mul(v,Q),w)===0n)),"old physical carry");
    allOldCarry+=V.length*W.length;
   }
  }
  const C=block([ar[1],br[1]]);
  for(let j=0;j<96;j++)for(let k=0;k<96;k++){
   if(!s)C[j][96+k]+=u[j][k];else C[j+96][k]+=u[j][k];
  }
  const P=embed(a.F,3,s).map(u=>u.concat(Array(96).fill(0n))).concat(embed(b.F,3,s).map(u=>Array(96).fill(0n).concat(u))),
    X=embed(a.F,2,s).map(u=>u.concat(Array(96).fill(0n))).concat(embed(b.F,2,s).map(u=>Array(96).fill(0n).concat(u)));
  assert(EQ(MM(C,C),C)&&EQ(MM(X,C),X),"global paired literal image not fixed");
  const old=unit(MM(P,block([ar[1],br[1]])),s?144:12), current=unit(MM(P,C),s?156:24);
  pair.push({s,old,current,dims:[P.length,X.length],carry,allOldCarry});
 }
 audit.push({i,physical:[a.f,b.f],template:[a.r,b.r],pair});
}
const oldTotal=basE.flat().reduce(sum,0)+audit.flatMap(a=>a.pair.map(u=>u.old)).reduce(sum,0),
 newTotal=basE.flat().reduce(sum,0)+audit.flatMap(a=>a.pair.map(u=>u.current)).reduce(sum,0);
assert(oldTotal===1344&&newTotal===1440,"wrong original integral primitive comparison ranks");
console.log(JSON.stringify({rawInventory:[EUsed.size,Used.size],oldTotal,newTotal,newUnitDirections:96,
  originalSquareDim:1824,frozenStripResidual:1728,audit},null,2));
