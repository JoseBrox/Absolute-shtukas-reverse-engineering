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

const QW=[4,9,12];
function meet(F,L,s){
 let A=L.map(l=>gp(F,l));
 if(!s){
   if(A.some(l=>l!==15&&!roots.has(l)))return [];
   A=A.filter(l=>roots.has(l));
   if(!A.length)return e;
   if(A.some(x=>x!==A[0]))return [];
   return roots.get(A[0])[0];
 }
 if(A.includes(15))return [];
 const p=[0,1,2,3,4];
 for(const x of A)if(roots.has(x)){
  const [u,w]=PS.map((z,j)=>[z,j]).flatMap(([z,j])=>PS.slice(j+1).map((w,k)=>[z^w,j,j+k+1])).find(u=>u[0]===x).slice(1);
  const a=p[u],b=p[w];for(const k of v(5))if(p[k]===b)p[k]=a;
 }
 return [...new Set(p)].filter(a=>a!==p[0]).map(a=>PS.slice(1).map((_,i)=>BigInt(p[i+1]===a)));
}
function word(discs,L,s){
 const n=discs.reduce((z,x)=>z+x.d,0),P=[];let off=0;
 for(const t of discs){
  const A=t.d===4?meet(t.f,L,s):(L.every(l=>t[s?"Q":"P"][l].length)?[[1n]]:[]);
  for(const a of A)P.push(v(n).map(j=>j>=off&&j<off+t.d?a[j-off]:0n));
  off+=t.d;
 }
 return P;
}
const embA=F=>F.map(f=>({d:4,f}));
function cut(B,L,s){return word(B,L.concat(QW,[1]),s).concat(word(B,L.concat(QW,[5]),s));}
const cap=(A,B)=>unit(A)+unit(B)-unit(A.concat(B));
function cutTable(B,s,N,M,e4){
 const U=cut(B,[3],s), V=cut(B,[2],s), C=word(B,[2,3],s);
 const rU=unit(U),rV=unit(V),rC=unit(C),rN=unit(N),rM=unit(M);
 assert(EQ(MM(U,e4),U)&&EQ(MM(V,e4),V),"word not inside actual positive q4 image");
 for(const W of [C,N,M])if(W.length)assert(unit(W.concat(MM(W,e4)))===unit(W),"quotient choice not q4-stable");
 assert(unit(C.concat(N))===rC+rN&&unit(C.concat(M))===rC+rM,"common identity not direct in frozen subspaces");
 const uN=cap(U,N),vM=cap(V,M),uC=cap(U,C),vC=cap(V,C);
 const uu=cap(U,C.concat(N)),vv=cap(V,C.concat(M));
 assert(uu===uN+uC&&vv===vM+vC,"mixing intersections with C invalid");
 return {pre:[rU,rV],cutStrip:[uN,vM],cutCommon:[uC,vC],cutSum:[uu,vv],final:[rU-uu,rV-vv],source:U,target:V};
}
const omit=([tag,s,z])=>[tag,s,Object.fromEntries(Object.entries(z).filter(([k])=>k!=="source"&&k!=="target"))];
const tuples=[], vis=[];
for(const [a,t]of E)for(const s of [0,1]){
 const Q=s?CP(Exact(t.R[2])):Exact(t.R[2]),B=t.ambient.map(w=>w.d===4?{...w,f:w.A}:w);
 tuples.push(["E"+a.join(),s,cutTable(B,s,[],[],Q)]);
}
const canonicalPos=byP.map(i=>AP[i]), canonicalPosOut=canonicalPos.map(v=>mul(v,T0)),
  canonicalNeg=rawN,canonicalNegOut=rawN.map(v=>mul(v,negtr(T0)));
for(let i=0;i<4;i++){
 const a=trans[0][i],b=trans[1][i], af=embA(a.F),bf=embA(b.F);
 const az=a.mv,bz=b.mv;
 tuples.push(["A"+i,0,cutTable(af,0,canonicalPos.map(az),[],a.R[2])]);
 const an=cutTable(af,1,[],canonicalNegOut.map(az),CP(a.R[2]));
 tuples.push(["A"+i,1,an]);
 tuples.push(["J"+i,0,cutTable(bf,0,[],canonicalPosOut.map(bz),b.R[2])]);
 const jn=cutTable(bf,1,canonicalNeg.map(bz),[],CP(b.R[2]));
 tuples.push(["J"+i,1,jn]);
 const u=unit(jn.source),v=unit(an.target);
 const ids=canonicalNeg.map(bz).flatMap((b,j)=>unit(jn.source.concat([b]))===u?[j]:[]);
 assert(ids.join()==="0,2,6,7,8,10"&&jn.cutStrip[0]===ids.length,"wrong actual negative-source visibility");
 const destAll=canonicalNegOut.map(az).every(b=>unit(an.target.concat([b]))===v);
 assert(destAll,"a frozen J− target pivot escapes the actual positive-sector word");
 vis.push(ids);
}
const groups={};
for(const [id,s,t]of tuples){const k=id[0]+s,z=omit([id,s,t])[2];
 if(groups[k])assert(JSON.stringify(groups[k])===JSON.stringify(z),"rank table variation at actual physical gauge");
 else groups[k]=z;
}
const tot={};for(const k of ["pre","cutStrip","cutCommon","cutSum","final"]){tot[k]=[0,1].map(s=>tuples.reduce((z,a)=>z+a[2][k][s],0));}
assert(tot.pre[0]===tot.pre[1]&&tot.final[0]-tot.final[1]===24,"wrong true frozen-branch dimension defect");
console.log(JSON.stringify({groups,tot,visibleCoordinatePivotsByJ:vis,intertwinedPositiveQuotientDefect:24,wholeUpper:1800},null,2));
