// Usage: node this.js [five-K author deterministic checker] [original E44 JS] [original clean540 JS].
// The author JS exports only the raw seeded matrices; all actual comparisons and physical replay below are independent.
"use strict";
const fs=require("node:fs"),[M,E,D]=process.argv.slice(2).map(p=>fs.readFileSync(p,"utf8"));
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

function comparePhysical(E,D){
 const path0=D.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 const native=new Function(D.slice(0,path0)+"\nreturn degreeOneNaturalCompanionQuartets().native;")();
 const Q=g.raw, e=buildE(E), W=[1,2,4,8],S=new Set();
 const p0=(L,x)=>L.reduce((s,w,j)=>s^((x>>j)&1?w:0),0);
 const comp0=(L,F)=>F.map(x=>p0(L,x));const markId=F=>F.join(',');
 const allPerms=a=>a.length?a.flatMap((x,i)=>allPerms(a.slice(0,i).concat(a.slice(i+1))).map(z=>[x,...z])):[[]];
 const per=allPerms(W);
 for(const p of per)for(const F of e.frames){
  const k=markId(comp0(p,F));assert(!S.has(k),"two original S exceptional slots share chart");S.add(k);
 }
 assert(S.size===96,"bad E count");
 const $=[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1],[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]];
 const phys=[];
 for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const b of [0,2])for(const c of [0,2])phys.push([a^b,2,d^c,8]);
 for(const p of $)for(const F of phys){
  const k=markId(comp0(p,F));assert(!S.has(k),"approved A/J collision in actual original atlas");S.add(k);
 }
 assert(S.size===288,"bad original source signed graph support");
 const target=new Set(),cosets=[];let checks=0,fullCorrections=0;
 const Qd=g.donor.Q.map(big), n=g.donor.n;
 for(const [j,p]of per.entries()){
  const idx=p.map(k=>W.indexOf(k)), jmap=(u)=>u-4*(u>>2);
  const push=u=>W.map((_,j)=>u[idx.indexOf(j)]);
  const Nt=Q.frames.map(F=>native(comp0(p,F)));
  const permRow=j=> (j&~3)+idx[jmap(j)], mat=n=>Array.from({length:n},()=>Array(n).fill(0n));
  const carried=Qd.map(A=>{const R=mat(n);for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(A[i][j])R[permRow(i)][permRow(j)]=A[i][j];return R;});
  for(const [z,F]of Q.frames.entries()){
   const f=comp0(p,F),n0=Nt[z],k=markId(f);
   assert(!S.has(k)&&!target.has(k),"approved K return reuses an existing graph chart");
   target.add(k);
   for(let l=1;l<16;l++)for(const q of [0,1]){
    const B=q?n0.Q[l]:n0.P[l],A=q?n0.P[l]:n0.Q[l], C=Q.marks[z][q][l];
    assert(C.length===B.length&&C.every(v=>A.every(w=>dot(push(v),w)===0)),"integer vertex transport changes an actual K label");
   }
   for(const h of [1,2,4])assert(Q.e[z][h].every((u,i)=>push(u).every((x,j)=>x===n0.E[h][idx[i]][j])),"integer vertex transport changes a natural K head axis");
  }
  // Recover the literal acted-on K marks in this physical transport, not from its conjugated retraction.
  const markRows=(l,q)=>Nt.flatMap((w,i)=>(q?w.Q[l]:w.P[l]).map(u=>Array.from({length:n},(_,j)=>(j>>2)===i?BigInt(u[j%4]):0n)));
  for(const [i,h]of [1,2,4].entries()){
   const A=carried[i], M=markRows(h,1),N=markRows(h,0);
   assert(eq(mprod(A,A),A)&&eq(mprod(M,A),M)&&
     (N.length===0||zz(mprod(A,tr(N)))),"transported actual negative K companion changes literal image");
   for(const l of Array.from({length:15},(_,j)=>j+1).filter(x=>!(x&h))){
    const U=markRows(l,1),V=markRows(l,0);
    if(U.length&&V.length)assert(zz(mprod(mprod(U,A),tr(V))),"transported actual negative K gauge does not carry a native mark");
    checks+=U.length*V.length;
   }
   for(let a=0;a<i;a++)assert(eq(mprod(carried[a],A),mprod(A,carried[a])),"full transported frozen companions fail");
  }
  fullCorrections+=Q.n4.length;
  cosets.push({rep:comp0(p,Q.rep),p});
 }
 assert(target.size===576&&cosets.length===24&&Q.n4.length===65,"wrong original K physical stock");
 return {solved:S.size,unusedK:target.size,cosets:cosets.length,chose:cosets.slice(0,20),left:cosets.slice(20),carriedPairs:checks,replayedFullQ4Corrections:fullCorrections};
}

const assert=(x,m)=>{if(!x)throw Error(m)};
const ks=[1,4,5,8,9,12,13], cut=[1,5,13], Qs=g.T.map(t=>t.Q.map(big)), Qd=g.donor.Q.map(big);
const dots=(u,v)=>u.reduce((z,x,j)=>z+x*v[j],0n);
const mprod=(U,V)=>U.map(u=>{
 const z=Array(V[0].length).fill(0n);
 for(let i=0;i<u.length;i++)if(u[i])for(let j=0;j<z.length;j++)if(V[i][j])z[j]+=u[i]*V[i][j];
 return z;
});
const eq=(x,y)=>x.length===y.length&&x.every((u,i)=>u.every((z,j)=>z===y[i][j]));
const zz=A=>A.every(u=>u.every(x=>x===0n));
const audit=[];
for(const w of cand){
 let nn=0,cc=0,max=0n;
 for(const {slot,A}of w.blocks){
  const i=g.nodes[slot].a,S=g.T[i],Q=Qs[i];
  assert(zz(mprod(Q[1],A))&&eq(mprod(A,Qd[1]),A)&&[0,2].every(k=>eq(mprod(Q[k],A),mprod(A,Qd[k]))),"wrong original strict and frozen companion condition");
  for(const l of ks)for(const y of S.M[l]){
   const z=mprod([y.map(BigInt)],A)[0];
   for(const a of g.donor.A[l]){
    assert(dots(z,a.map(BigInt))===0n,"raw actual K2 mark fails");cc++;
   }
  }
  for(const r of A)for(const x of r)if(x){nn++;if(bmax(x)>max)max=bmax(x);}
 }
 audit.push({seed:w.seed,checks:cc,entries:nn,max:String(max)});
}
function kerRow(A,U){
 if(!A.length||!U.length)return A;const AA=mprod(A,tr(U)),H=hermiteRows(AA,U.length,true);
 return H.d<A.length?mprod(H.U.slice(H.d),A):[];
}
const X=big(g.donor.M[2]),AC=cut.flatMap(l=>big(g.donor.A[l])),Z=kerRow(X,AC), x=X.length;
const Cx=icoords(X,g.donor.n),Z0=Z.map(Cx),Y=hermiteRows(tr(Z0),Z0.length,true);
const D0=tr(Y.U.slice(Y.d)); // a Z-basis of Ann_X(X∩U), gives primitive quotient coordinates.
const cap=[1,4,8,9,12,13].flatMap(l=>big(g.donor.A[l])), B=kerRow(X,cap), B5=kerRow(B,big(g.donor.A[5])), b=B.length;
const BC=icoords(B,g.donor.n),B50=B5.map(BC),BY=hermiteRows(tr(B50),B50.length,true),BD=tr(BY.U.slice(BY.d));
const eslots=g.nodes.flatMap((t,i)=>t.a===0||t.a===2?[i]:[]);
const A=eslots.flatMap(slot=>[26,30].map(j=>cand.flatMap(w=>{
 const R=w.blocks.find(x=>x.slot===slot),row=R?R.A[j]:Array(g.donor.n).fill(0n);
 assert(cap.every(r=>!dots(row,r)),"rail image should lie in literal six-mark B");
 return mprod([Cx(row)],D0)[0];
})));
const G=eslots.flatMap(slot=>[26,30].map(j=>cand.flatMap(w=>{
 const R=w.blocks.find(x=>x.slot===slot),row=R?R.A[j]:Array(g.donor.n).fill(0n);
 return mprod([BC(row)],BD)[0];
})));
function primitiveM(Z){
 const M=hermiteRows(tr(Z),Z.length,false),diag=M.piv.map((i,k)=>String(M.R[k][i]));
 return {dim:M.d,diag,columns:Z[0].length,primitive:M.d===Z.length&&diag.every(v=>v==="1")};
}
const p=primitiveM(A),r=primitiveM(G);assert(p.primitive&&r.primitive&&B.length===16&&B5.length===12,"not a primitive literal K marked rail comparison");
const physical=comparePhysical(E,D);
return {physical,audit,Sslots:eslots,target:[X.length,Z.length,B.length,B5.length],railActual:p,railNarrow:r,small:G.map(v=>v.map(String))};

`;

console.log(JSON.stringify(new Function("E","D",boot+body)(E,D),null,2));
