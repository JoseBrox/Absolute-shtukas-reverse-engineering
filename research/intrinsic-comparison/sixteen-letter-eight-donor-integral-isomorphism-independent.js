// Usage: node this.js original-E44.js original-clean-540.js odd-determinant-driver.js pencils.json E-transport.json
// Original public JS inputs from d06538cfddd4c3744e62a5e4a090a937ccd5cdc3.
"use strict";
const fs=require("fs"), [EText,DText,seedText,pencilText,signText]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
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

const pen=JSON.parse(pencilText), transData=JSON.parse(signText);
const end=seedText.lastIndexOf("const fs=require('fs');const args=");
assert(end>=0,"wrong original integral witness driver");
const marker="if(opt==='matrix')return {...base,matrix:rows.map(r=>r.map(Number))};";
assert(seedText.includes(marker),"wrong seed raw assembly layout");
const build=seedText.slice(0,end).replace("if(opt==='coefficients')selection.push","if(opt==='coefficients'||opt==='raw')selection.push")
 .replace(marker,"if(opt==='raw')return {base, rows, selection, raw:T, varJ:systems.map(x=>x.map(y=>y.J))};\n "+marker);
const seeded=new Function("Esource","Dsource",build+"\nreturn integralWitness(Esource,Dsource,'raw',true);")(EText,DText);
assert(pen.seed===2195225099&&seeded.base.seed===pen.seed&&seeded.base.size.join()==="456,456","not prescribed odd quarter");
const pf=a=>a.length?a.flatMap((x,i)=>pf(a.filter((_,k)=>i!==k)).map(v=>[x,...v])):[[]];
const act=(F,h)=>h.map(x=>gp(F,x)),key=F=>F.map(f=>f.join()).sort().join(";");
const er=E.find(z=>z[0].join()==="3,5,9,14")[1], dict=new Map(E.map(z=>[key(z[1].frames),z]));
const rawSeen=new Set(),Egeom=new Map();
const allE=pf(PS.slice(1)).map(p=>{
 const fs=er.frames.map(f=>act(p,f)), tuple=dict.get(key(fs));assert(tuple,"missing raw transformed E chart");
 const [rep,t]=tuple,perm=fs.flatMap(f=>PS.slice(1).map(x=>4*t.frames.findIndex(w=>w.join()===f.join())+PS.slice(1).indexOf(gp(p,x)))).concat(v(28).map(i=>16+i));
 assert(new Set(perm).size===44&&Math.min(...perm)===0,"nonpermutation");
 for(const f of t.frames){const k=f.join();assert(!rawSeen.has(k),"duplicate literal E graph chart");rawSeen.add(k);}
 assert(t.ambient.slice(4).every((w,i)=>w.A.join()===er.ambient[i+4].A.join()),"changed actual scalar mask");
 function markE(t,l,s){let off=0;const R=[];for(const w of t.ambient){
   for(const g of w[s?'Q':'P'][l])R.push(v(44).map(j=>j>=off&&j<off+w.d?BigInt(g[j-off]):0n));off+=w.d;
  }return R;
 }
 for(const l of LL)for(const s of [0,1]){
  const X=markE(er,l,s).map(u=>{const w=Array(44).fill(0n);for(let i=0;i<44;i++)w[perm[i]]=u[i];return w;});
  assert(span(X,markE(t,l,s),markE(t,l,1-s)),"literal graph/scalar mark not preserved");
 }
 const Q=t.R.map(M=>perm.map(i=>perm.map(j=>BigInt(M[i][j]))));
 Egeom.set(p.join(),{p,rep,q:Q,perm,t});
 return Q;
});
function eMark(l,s){const rows=[];let off=0;for(const w of er.ambient){for(const x of w[s?'Q':'P'][l])rows.push(v(44).map(j=>j>=off&&j<off+w.d?BigInt(x[j-off]):0n));off+=w.d;}return rows;}
const EC=transData.classes.map(g=>Egeom.get(g[0].p.join()).q);
assert(rawSeen.size===96&&transData.classes.map(g=>g.length).join()==="16,8","wrong physical E inventory");
const seenE=new Set();
for(const [i,G]of transData.classes.entries())for(const row of G){
 const z=Egeom.get(row.p.join()),sigma=row.expandedSigns.map(BigInt);
 assert(z.rep.join()===row.rep.join()&&z.perm.join()===row.actualRawPermutation.join()&&!seenE.has(row.p.join()),"invalid independent E placement certificate");
 assert(sigma.length===44&&sigma.every(x=>x===1n||x===-1n)&&v(16).every(i=>sigma[i]===sigma[4*(i>>2)]),"non-mark-preserving signs");
 for(const k of v(3))assert(z.q[k].every((u,a)=>u.every((x,b)=>x===sigma[a]*EC[i][k][a][b]*sigma[b])),"actual E frozen gauge does not conjugate integrally");
 seenE.add(row.p.join());
}
const ds=D.map(t=>{
 for(const l of LL)for(const s of [0,1])assert(span(embed(t.frames,l,s),auth(t,l,s),auth(t,l,1-s)),"invented clean label basis");
 const q=[block(t.qs0.map(a=>a[0])),block(t.qs0.map(a=>a[1])),block(t.local4)];
 for(const [i,j,x]of t.changes)q[2][i][j]+=BigInt(x);
 assert(EQ(q[1],block(t.frames.map(F=>Natural(F,2)))),"natural clean e2 not literal");
 return {q,root:t};
});
const folds=[];
const H24=[];for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])H24.push([a^p,2,d^q,8]);
const picks=[
 [[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],
 [[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]]
];
const seenClean=new Set(), comp=picks.map((G,i)=>G.map(f=>{
 const t=ds[i],F=H24.map(g=>act(f,g)),r=pf(PS.slice(1)).find(g=>key(t.root.frames.map(a=>act(g,a)))===key(F));
 assert(r,"no original clean vertex-transport");
 for(const a of F){const k=a.join();assert(!rawSeen.has(k)&&!seenClean.has(k),"physical support repeated");seenClean.add(k);}
 const perm=t.root.frames.flatMap(a=>PS.slice(1).map(x=>4*F.findIndex(f=>f.join()===act(r,a).join())+PS.slice(1).indexOf(gp(r,x))));
 assert(new Set(perm).size===96&&Math.min(...perm)===0,"invalid raw clean transport");
 function move(u){const w=Array(96).fill(0n);for(let i=0;i<96;i++)w[perm[i]]=u[i];return w;}
 for(const l of LL)for(const s of [0,1])assert(span(auth(t.root,l,s).map(move),embed(F,l,s),embed(F,l,1-s)),"clean vertex transport changed literal marked spaces");
 return {f,r,perm};
}));
assert(seenClean.size===192,"wrong all-8 support");
for(let k=0;k<4;k++)folds.push([transData.classes[0].slice(4*k,4*k+4).map(x=>x.rep),transData.classes[1].slice(2*k,2*k+2).map(x=>x.rep),comp[0][k].f,comp[1][k].f]);
const types=[...EC.map(q=>({q,where:null,mark:eMark})),...ds.map(t=>({...t,mark:(l,s)=>auth(t.root,l,s)}))].flatMap(t=>[0,1].map(s=>({
 Q:s?t.q.map(CP):t.q,marks:Object.fromEntries(LL.map(l=>[l,t.mark(l,s)])),ann:Object.fromEntries(LL.map(l=>[l,t.mark(l,1-s)])),n:t.q[0].length
})));
for(const [i,t]of types.entries()){
 const r=seeded.raw[i];assert(t.n===r.n&&t.Q.every((A,k)=>EQ(A,Exact(r.Q[k]))),"anchor uses other frozen integer gauge");
 for(const l of LL)assert(EQ(t.marks[l],Exact(r.M[l]))&&EQ(t.ann[l],Exact(r.A[l])),"anchor uses other literal marks");
 assert(t.Q.every(Q=>EQ(MM(Q,Q),Q)),"old gauge idempotence");
 for(const [j,h]of H.entries()){const R=t.Q[j];assert(EQ(MM(t.marks[h],R),t.marks[h])&&R.every(u=>t.ann[h].every(w=>!dot(u,w))),"wrong literal old own projection");
  for(let k=0;k<j;k++)assert(EQ(MM(R,t.Q[k]),MM(t.Q[k],R)),"wrong frozen old commutator");
  for(const l of LL)if(!(l&h))assert(t.marks[l].every(u=>t.ann[l].every(w=>!dot(mul(u,R),w))),"old operator fails carry");
 }
}
const slots=pen.allMultiplicities.map(i=>types[i]);
assert(slots.length===16&&pen.allMultiplicities.join()==="0,0,0,0,1,1,1,1,2,2,3,3,4,5,6,7","wrong anchor slot order");
const q0=new Map(), extra=new Map();let counts0=0,countsH=0,comm=0; const k=(i,j)=>i*slots.length+j;
function put(M,i,j){const h=k(i,j);if(!M.has(h))M.set(h,O(slots[i].n,slots[j].n));return M.get(h);}
function strict(A,i,j){
 const S=slots[i],T=slots[j];
 assert(Z(MM(S.Q[1],A))&&EQ(MM(A,T.Q[1]),A),"wrong actual row-action natural kill/landing");
 for(const k of [0,2])assert(EQ(MM(S.Q[k],A),MM(A,T.Q[k])),"wrong original frozen commutator");
 let carry=0;
 for(const l of K){
  for(const u of S.marks[l]){
   const w=mul(u,A);assert(T.ann[l].every(a=>!dot(w,a)),"actual integral carried mark fails");
   carry+=T.ann[l].length;
  }
 }
 comm+=S.n;return carry;
}
for(const [i,j,co]of seeded.selection){
 const A=put(q0,i,j), ni=pen.allMultiplicities[i],nj=pen.allMultiplicities[j];
 const modes=seeded.varJ[ni][nj].flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)])));
 for(const [h,c]of co){
  const [u,v]=modes[h],b=BigInt(c);for(let x=0;x<u.length;x++)if(u[x])for(let y=0;y<v.length;y++)if(v[y])A[x][y]+=b*u[x]*v[y];
 }
 counts0+=strict(A,i,j);
}
assert(q0.size===210,"wrong number of actual integral anchor blocks");
let pencilStats=[];
for(const p of pen.corrections){
 const i=p.source,S=slots[i],f=Array(S.n).fill(0n);for(const [r,x]of p.sourceFunctional)f[r]=BigInt(x);
 const alpha=BigInt(p.multiply);assert(f.some(Boolean)&&alpha,"zero alleged rank-one correction");
 assert(S.Q[0].every((w,j)=>dot(w,f)===BigInt(p.commonEigenFirst)*f[j])&&
   S.Q[2].every((w,j)=>dot(w,f)===BigInt(p.sector)*f[j]),"wrong actual linear functional idempotent sector");
 const local=new Map();
 for(const [j,c,sp]of p.target){
  const T=slots[j];if(!local.has(j))local.set(j,Array(T.n).fill(0n));const u=local.get(j);
  for(const [r,x]of sp)u[r]+=BigInt(c)*BigInt(x);
 }
 let checks=0;
 for(const [j,u]of local){
  const T=slots[j];assert(u.some(Boolean)&&eq(mul(u,T.Q[0]),u.map(v=>BigInt(p.commonEigenFirst)*v))&&
    eq(mul(u,T.Q[2]),u.map(v=>BigInt(p.sector)*v)),"wrong actual target idempotent sector");
  const A=f.map(v=>u.map(x=>alpha*v*x));
  checks+=strict(A,i,j);const H=put(extra,i,j);for(let a=0;a<H.length;a++)for(let b=0;b<H[a].length;b++)H[a][b]+=A[a][b];
 }
 countsH+=checks;pencilStats.push([p.sector, p.source,[...local.keys()],String(alpha),checks]);
}
assert(pen.corrections.length===4&&extra.size===5,"wrong sparse additions");
function coord(U,n){
 const R=U.map((v,i)=>v.concat(id(U.length)[i])), P=[];
 for(let h=0;h<U.length;h++){
  let a=-1,b=-1;
  for(let j=0;j<n&&b<0;j++)if(!P.includes(j))for(let i=h;i<U.length;i++)if(R[i][j]===1n||R[i][j]===-1n){a=i;b=j;break;}
  assert(b>=0,"target actual basis not primitive");
  [R[a],R[h]]=[R[h],R[a]];P.push(b);
  if(R[h][b]===-1n)R[h]=R[h].map(x=>-x);
  for(let j=0;j<U.length;j++)if(j!==h&&R[j][b]){const x=R[j][b];R[j]=R[j].map((v,i)=>v-x*R[h][i]);}
 }
 return u=>{
 const z=u.slice(),out=Array(U.length).fill(0n);
 for(let h=0;h<P.length;h++){const x=z[P[h]];if(x){for(let j=0;j<n;j++)z[j]-=x*R[h][j];for(let j=0;j<out.length;j++)out[j]+=x*R[h][n+j];}}
 assert(vecZero(z),"outside actual literal target basis");return out;
 };
}
const pc=[],xc=[];let p=0,x=0;
for(const t of slots){pc.push(p);xc.push(x);p+=t.marks[3].length;x+=t.marks[2].length;}
assert(p===456&&x===456,"wrong raw quarter comparison dimensions");
const cq=slots.map(T=>coord(T.marks[2],T.n)), A=O(456), F=O(456);
for(const [i,S]of slots.entries())for(const [j,T]of slots.entries()){
 const B=q0.get(k(i,j))??O(S.n,T.n), H=extra.get(k(i,j))??O(S.n,T.n);
 for(const [a,w]of S.marks[3].entries()){
  const b=mul(w,B),h=mul(w,H), e=i===j?mul(w,S.Q[1]):Array(T.n).fill(0n);
  const old=cq[j](b.map((v,k)=>v+e[k])), now=cq[j](b.map((v,k)=>v+e[k]+h[k]));
  for(let l=0;l<old.length;l++){A[pc[i]+a][xc[j]+l]=old[l];F[pc[i]+a][xc[j]+l]=now[l];}
 }
}
assert(EQ(A,seeded.rows),"independent full raw seed comparison disagrees with original");
function determinant(A){
 const M=A.map(v=>[...v]);let k=0,u=1n,n=M.length;
 for(;k<n;k++){
  let r=-1,c=-1;
  for(let j=k;j<n&&c<0;j++)for(let i=k;i<n;i++)if(M[i][j]===1n||M[i][j]===-1n){r=i;c=j;break;}
  if(c<0)break;
  if(r!==k){[M[r],M[k]]=[M[k],M[r]];u=-u;}
  if(c!==k){for(const v of M)[v[c],v[k]]=[v[k],v[c]];u=-u;}
  const t=M[k][k];u*=t;
  const supp=v(n-k-1).map(j=>j+k+1).filter(j=>M[k][j]);
  for(let i=k+1;i<n;i++){const c=M[i][k]*t;if(c){for(const j of supp)M[i][j]-=c*M[k][j];M[i][k]=0n;}}
 }
 const unitPivots=k;
 let prev=1n;
 for(;k<n-1;k++){
  let r=k;while(r<n&&!M[r][k])r++;if(r===n)return {unitPivots:unitPivots,det:"0"};
  if(r!==k){[M[r],M[k]]=[M[k],M[r]];u=-u;}
  const d=M[k][k];
  for(let i=k+1;i<n;i++){
   for(let j=k+1;j<n;j++){const v=d*M[i][j]-M[i][k]*M[k][j];assert(v%prev===0n,"Bareiss exact division failed");M[i][j]=v/prev;}
   M[i][k]=0n;
  }
  prev=d;
 }
 return {unitPivots,det:String(unitPivots===n?u:u*M[n-1][n-1])};
}
const old=determinant(A), final=determinant(F);
assert(final.det==="1"||final.det==="-1","not a direct integral unit");
console.log(JSON.stringify({folds, old,final,counts0,countsH,comm,anchorBlocks:q0.size,additionalBlocks:extra.size,pencilStats},null,2));
