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

const Uw=[1,5,13], mask=xl=>xl.reduce((z,x)=>z|(1<<(x-1)),0), full=32767;
const pairs=[];for(let i=1;i<16;i++)for(let j=i+1;j<16;j++)pairs.push([i,j]);
const tris=pairs.filter(([i,j])=>(i^j)>j).map(([i,j])=>[i,j,i^j]), occ=[];
for(const L of [[],...pairs,...tris])for(const s of [0,1]){
 const m=mask(L)^(s?full:0);
 if(![...Uw,3].every(x=>m&(1<<(x-1)))||m&(1<<(2-1)))continue;
 occ.push({excluded:L,mark:K.filter(l=>m&(1<<(l-1)))});
}
assert(occ.length===14,"wrong coordinate eligible mask census");
const BGeom=[er.ambient.map(w=>w.d===4?{...w,f:w.A}:w),er.ambient.map(w=>w.d===4?{...w,f:w.A}:w),...ds.map(t=>t.root.frames.map(f=>({d:4,f})))];
const cp=slots.map(T=>coord(T.marks[3],T.n));
const Eflags=pen.allMultiplicities.map(j=>[BGeom[j>>1],j&1]);
const encode=(u,k=0)=>u.reduce((a,x,i)=>x&1n?a|(1n<<BigInt(k+i)):a,0n);
const rank2=U=>{const P=[];for(let w of U)while(w){const k=w.toString(2).length-1;if(!P[k]){P[k]=w;break;}w^=P[k];}return P.filter(Boolean).length;};
const XP=Eflags.flatMap(([B,s],i)=>word(B,[2,...Uw],s).map(u=>encode(cq[i](u),xc[i]))), 
 PP=Eflags.flatMap(([B,s],i)=>word(B,[3,...Uw],s).map(u=>encode(mul(cp[i](u),F.slice(pc[i],pc[i]+slots[i].marks[3].length)))));

function kernelRaw(U,Q){
 const A=U.map(u=>mul(u,Q)), P=U.map(v=>[...v]);let k=0;
 if(!A.length)return [];
 for(;k<Math.min(A.length,A[0].length);k++){
  let a=-1,b=-1;
  for(let j=k;j<A[0].length&&b<0;j++)for(let i=k;i<A.length;i++)if(A[i][j]===1n||A[i][j]===-1n){a=i;b=j;break;}
  if(b<0)break;
  [A[a],A[k]]=[A[k],A[a]];[P[a],P[k]]=[P[k],P[a]];
  for(const u of A)[u[b],u[k]]=[u[k],u[b]];
  for(let i=k+1;i<A.length;i++){const c=A[i][k]*A[k][k];if(c){for(let j=k;j<A[i].length;j++)A[i][j]-=c*A[k][j];for(let j=0;j<P[i].length;j++)P[i][j]-=c*P[k][j];}}
 }
 for(let i=k;i<A.length;i++)for(let j=k;j<A[i].length;j++)assert(!A[i][j],"nonprimitive scalar-port kernel saturation residual");
 const R=P.slice(k);for(const r of R)assert(vecZero(mul(r,Q)),"not actual q4 kernel");
 return R;
}
const ports=[];
for(const [i,[B,s]] of Eflags.entries()){
 const R4=slots[i].Q[2],R1=slots[i].Q[0];
 for(const [j,O]of occ.entries()){
  const U=word(B,[2,...O.mark],s), V=O.mark.includes(4)?U:kernelRaw(U,R4);
  for(const v of V){
   assert(eq(mul(v,R1),v)&&eq(mul(v,R4),O.mark.includes(4)?v:Array(v.length).fill(0n)),"scalar full legal companion condition");
   ports.push({slot:i,mask:j,v});
  }
 }
}
const R=ports.map(({slot,mask,v})=>encode(cq[slot](v),xc[slot]));
const part=Eflags.map((_,i)=>rank2(ports.filter(p=>p.slot===i).map(({slot,mask,v})=>encode(cq[slot](v),xc[slot]))));
const o=Object.fromEntries(["XP","PP","R","PR"].map((k,i)=>[k,rank2([XP,PP,R,PP.concat(R)][i])]));
assert(o.XP===128&&o.PP===90,"wrong actual quarter P_U/X_U");

const QW=Eflags.map(([B,s])=>word(B,[2,...Uw],s));
let dd=0;const qu=QW.map(r=>{const x=dd;dd+=r.length;return x;});
const cu=slots.map((T,i)=>coord(QW[i],T.n));
const pxFromTarget=(src)=>{
 const dst=Array(dd).fill(0n);
 for(const [j,T]of slots.entries()){
  const x=src.slice(xc[j],xc[j]+T.marks[2].length);
  const u=T.marks[2].length?mul(x,T.marks[2]):Array(T.n).fill(0n);
  const z=cu[j](u);
  for(const [k,v]of z.entries())dst[qu[j]+k]=v;
 }
 return dst;
};
const exactBase=Eflags.flatMap(([B,s],i)=>word(B,[3,...Uw],s).map(u=>pxFromTarget(mul(cp[i](u),F.slice(pc[i],pc[i]+slots[i].marks[3].length)))));
const rawRows=ports.map(({slot,mask,v})=>{
 const w=Array(dd).fill(0n), x=cu[slot](v);
 for(const [j,a]of x.entries())w[qu[slot]+j]=a;
 return w;
});
assert(exactBase.length===90&&dd===128,"wrong integer U denominator");
const select=exactBase.map(v=>[...v]).concat(rawRows.map(v=>[...v])),
 ids=Array.from({length:select.length},(_,i)=>i);
const available=occ.map(({excluded})=>excluded.length===3?5:excluded.join()==="2,7"?0:12);
const pool=occ.map(O=>occ.flatMap((f,i)=>f.mark.join()===O.mark.join()?[i]:[]));
const charges=occ.map(()=>0), picked=[];

let euclideanSteps=0;
function normalizePrimitiveBase(Q,d){
 const n=Q[0].length;
 const swapCol=(i,j)=>{if(i!==j)for(const r of Q)[r[i],r[j]]=[r[j],r[i]];};
 const rowAdd=(i,j,c)=>{if(c)for(let k=0;k<n;k++)Q[i][k]+=c*Q[j][k];};
 const colAdd=(i,j,c)=>{if(c)for(const r of Q)r[i]+=c*r[j];};
 for(let k=0;k<d;k++){
  let a=-1,b=-1;
  for(let j=k;j<n&&b<0;j++)for(let i=k;i<d;i++)if(Q[i][j]===1n||Q[i][j]===-1n){a=i;b=j;break;}
  if(b<0)for(let j=k;j<n&&b<0;j++)for(let i=k;i<d;i++)if(Q[i][j]){a=i;b=j;break;}
  assert(b>=0,"actual integral base lost rank");
  [Q[k],Q[a]]=[Q[a],Q[k]];swapCol(k,b);
  for(;;){
   let changed=false;
   for(let i=k+1;i<d;i++)if(Q[i][k]){
    rowAdd(i,k,-Q[i][k]/Q[k][k]);euclideanSteps++;
    if(Q[i][k]){[Q[k],Q[i]]=[Q[i],Q[k]];changed=true;break;}
   }
   if(changed)continue;
   for(let j=k+1;j<n;j++)if(Q[k][j]){
    colAdd(j,k,-Q[k][j]/Q[k][k]);euclideanSteps++;
    if(Q[k][j]){swapCol(k,j);changed=true;break;}
   }
   if(changed)continue;
   if(Q[k][k]===1n||Q[k][k]===-1n)break;
   let r=-1;for(let i=k+1;i<d&&r<0;i++)for(let j=k+1;j<n;j++)if(Q[i][j]%Q[k][k]){r=i;break;}
   assert(r>=0,"base image is not primitive in actual U target");
   rowAdd(k,r,1n);euclideanSteps++;
  }
  if(Q[k][k]===-1n)Q[k]=Q[k].map(x=>-x);
 }
 for(let i=0;i<d;i++)assert(Q[i].every((x,j)=>x===BigInt(i===j)),"wrong exact fixed primitive inclusion");
}
normalizePrimitiveBase(select,90);
function smithDiag(A){
 const n=A[0].length, m=A.length,D=[];
 const swapCol=(i,j)=>{if(i!==j)for(const r of A)[r[i],r[j]]=[r[j],r[i]];};
 const rowAdd=(i,j,c)=>{if(c)for(let k=0;k<n;k++)A[i][k]+=c*A[j][k];};
 const colAdd=(i,j,c)=>{if(c)for(const r of A)r[i]+=c*r[j];};
 for(let k=0;k<Math.min(n,m);k++){
  let a=-1,b=-1;
  for(let j=k;j<n&&b<0;j++)for(let i=k;i<m;i++)if(A[i][j]===1n||A[i][j]===-1n){a=i;b=j;break;}
  if(b<0)for(let j=k;j<n&&b<0;j++)for(let i=k;i<m;i++)if(A[i][j]){a=i;b=j;break;}
  if(b<0)break;
  [A[k],A[a]]=[A[a],A[k]];swapCol(k,b);
  for(;;){
   let changed=false;
   for(let i=k+1;i<m;i++)if(A[i][k]){
    rowAdd(i,k,-A[i][k]/A[k][k]);
    if(A[i][k]){[A[k],A[i]]=[A[i],A[k]];changed=true;break;}
   }
   if(changed)continue;
   for(let j=k+1;j<n;j++)if(A[k][j]){
    colAdd(j,k,-A[k][j]/A[k][k]);
    if(A[k][j]){swapCol(k,j);changed=true;break;}
   }
   if(changed)continue;
   if(A[k][k]===1n||A[k][k]===-1n)break;
   let r=-1;for(let i=k+1;i<m&&r<0;i++)for(let j=k+1;j<n;j++)if(A[i][j]%A[k][k]){r=i;break;}
   if(r<0)break;
   rowAdd(k,r,1n);
  }
  D.push(A[k][k]<0n?-A[k][k]:A[k][k]);
 }
 assert(D.every((d,i)=>!i||d%D[i-1]===0n),"wrong exact scalar Smith divisibility");
 return D;
}
const scalarSmith=smithDiag(select.slice(90).map(v=>v.slice(90)));
assert(scalarSmith.filter(x=>x&1n).length===o.PR-o.PP,"Smith/binary image mismatch");

let idx=90;
for(;idx<128;idx++){
 let a=-1,b=-1,m=-1;
 const top=idx<90?90:select.length;
 for(let j=idx;j<128&&b<0;j++)for(let i=idx;i<top;i++)if(select[i][j]===1n||select[i][j]===-1n){
  if(idx>=90){const j0=ports[ids[i]-90].mask, owner=pool[j0].find(x=>charges[x]<available[x]);if(owner===undefined)continue;m=owner;}
  a=i;b=j;break;
 }
 if(b<0)break;
 if(idx>=90){
  const u=ports[ids[a]-90];
  assert(occ[u.mask].mark.join()===occ[m].mark.join(),"inexact donor substitution");
  picked.push([u.slot,m,u.v.flatMap((x,i)=>x?[[i,String(x)]]:[])]);charges[m]++;
 }
 [select[idx],select[a]]=[select[a],select[idx]];[ids[idx],ids[a]]=[ids[a],ids[idx]];
 for(const v of select)[v[idx],v[b]]=[v[b],v[idx]];
 const d=select[idx][idx];for(let i=idx+1;i<select.length;i++){const c=select[i][idx]*d;if(c)for(let j=idx;j<128;j++)select[i][j]-=c*select[idx][j];}
}
assert(idx>=90,"base did not yield exact unit pivots");

assert(idx===120&&scalarSmith.length===32&&scalarSmith.every(x=>x===1n),"wrong primitive 30-panel and full scalar module");
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;};
const diffvect=select.slice(idx).map((w,j)=>({w:w.slice(idx),u:ports[ids[idx+j]-90]})).filter(x=>x.w.some(Boolean));
const pairContent=(a,b)=>{
 let g=0n;for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++)g=gcd(g,a[i]*b[j]-a[j]*b[i]);
 return g;
};
function allocate(L){
 const C=charges.slice(),M=[];
 for(const a of L){
  const k=pool[a.u.mask].find(j=>C[j]<available[j]);if(k===undefined)return null;C[k]++;M.push(k);
 }
 return M;
}
let chosen=[],gg=null;
outer:for(let i=0;i<diffvect.length;i++)for(let j=i+1;j<diffvect.length;j++){
 const L=[diffvect[i],diffvect[j]];if(!allocate(L))continue;
 const v=pairContent(L[0].w,L[1].w);if(v&&(!gg||v<gg)){gg=v;chosen=L;if(gg===1n)break outer;}
}
assert(gg!==null,"no legal scalar independent 2-row panel");
while(gg!==1n){
 let b=null,bb=gg;
 for(const x of diffvect)if(!chosen.includes(x)&&allocate(chosen.concat(x))){
  let g=bb;for(const y of chosen)g=gcd(g,pairContent(x.w,y.w));if(g<bb){b=x;bb=g;}
  if(bb===1n)break;
 }
 assert(b&&bb<gg,"cannot realize primitive scalar remainder at original capacities");
 chosen.push(b);gg=bb;
}
assert(smithDiag(chosen.map(t=>[...t.w])).join()==="1,1","remaining selected scalar arrows not a primitive 2-plane");
const m=allocate(chosen);const appended=chosen.map((t,i)=>{
 charges[m[i]]++;return [t.u.slot,m[i],t.u.v.flatMap((x,j)=>x?[[j,String(x)]]:[])];
});
console.log(JSON.stringify({occ,rank32:scalarSmith.length,fullSmith:scalarSmith.map(String),
 initialPrimitiveDirections:idx-90,extraCount:chosen.length,charges,picked: picked.concat(appended),appended,
 rank32OutgoingSourceCount:picked.length+appended.length},null,2));
