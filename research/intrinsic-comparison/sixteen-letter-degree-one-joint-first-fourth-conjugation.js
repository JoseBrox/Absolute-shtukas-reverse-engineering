
function degreeOneNaturalCompanionQuartets(){
const L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],P=[3,5,7],V=[0,1,2,4,8],S=[0,2,4,6],d=4,n=16;
const v=(n,g)=>Array.from({length:n},(_,j)=>g(j)), id=n=>v(n,i=>v(n,j=>+(i===j))),I=id(4),I0=id(n),z=n=>Array(n).fill(0);
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const ap=(x,M)=>{
 const u=z(M[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*M[i][j];return u;
};
const tr=M=>v(M[0].length,j=>M.map(w=>w[j])),minus=(a,b)=>a.map((x,j)=>x-b[j]),is0=x=>x.every(y=>!y);
const gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
const avec=[z(4),...I],edges=new Map();
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges.set(V[i]^V[j],{v:minus(avec[j],avec[i]),ij:[i,j]});
function inv(A){
 const n=A.length,B=A.map((v,j)=>v.concat(id(n)[j]));
 for(let i=0;i<n;i++){
  const j=B.findIndex((v,j)=>j>=i&&Math.abs(v[i])===1);if(j<0)throw Error('not integral unit basis');[B[i],B[j]]=[B[j],B[i]];
  if(B[i][i]===-1)B[i]=B[i].map(x=>-x);
  for(let k=0;k<n;k++)if(k!==i&&B[k][i]){const c=B[k][i];B[k]=B[k].map((x,t)=>x-c*B[i][t]);}
 }return B.map(v=>v.slice(n));
}
const Pos={},Ann={};
for(const x of L)if(!edges.has(x)){
 Pos[x]=x===15?I:[];Ann[x]=x===15?[]:I;
}else{
 const a=edges.get(x).v,t=a.findIndex(v=>Math.abs(v)===1);
 const B=[a,...I.filter((_,j)=>j!==t)];
 Pos[x]=[a];Ann[x]=tr(inv(B)).slice(1);
}
function native(A){
 const mask=Object.fromEntries(H.map(h=>[h,L.find(k=>L.every(l=>bt(k,gp(A,l))===+(!!(l&h))))]));
 const ps=Object.fromEntries(H.map(h=>[h,V.slice(1).map(l=>bt(mask[h],l))]));
 const E=Object.fromEntries(H.map(h=>{
  const l=gp(A,h);
  if(!edges.has(l))return [h,I.map(u=>u.map(x=>(l===15?x:0)))];
  const a=edges.get(l).v,p=ps[h],den=dot(p,a);if(Math.abs(den)!==1)throw Error("not active vertex comparison");
  return [h,p.map(x=>a.map(y=>x*y*den))];
 }));
 const P=Object.fromEntries(L.map(l=>[l,Pos[gp(A,l)]])),Q=Object.fromEntries(L.map(l=>[l,Ann[gp(A,l)]]));
 return {A,mask,ps,E,P,Q};
}
function coords(B){
 if(!B.length)return _=>[];
 const R=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
 for(let j=0;j<4;j++){let i=h;while(i<R.length&&Math.abs(R[i][j])!==1)i++;
  if(i===R.length){if(R.slice(h).some(a=>a[j]))throw Error('not unit target coordinates');continue;}
  [R[h],R[i]]=[R[i],R[h]];if(R[h][j]===-1)R[h]=R[h].map(x=>-x);
  for(let z=0;z<R.length;z++)if(z!==h&&R[z][j]){const c=R[z][j];R[z]=R[z].map((x,k)=>x-c*R[h][k]);}h++;ps.push(j);
 }
 if(h!==B.length)throw Error('target basis not full');
 const M=R.map(v=>v.slice(4));return x=>ap(ps.map(j=>x[j]),M);
}
function det0(A){
 const n=A.length;if(A.some(v=>v.length!==n))throw Error('not square');if(!n)return 1n;
 const R=A.map(v=>v.map(BigInt));let d=1n,s=1n;
 for(let k=0;k<n-1;k++){
  let j=k;while(j<n&&!R[j][k])j++;
  if(j===n)return 0n;if(j!==k){[R[k],R[j]]=[R[j],R[k]];s=-s;}
  const q=R[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const B=q*R[i][j]-R[i][k]*R[k][j];if(B%d)throw Error('not Bareiss divisible');R[i][j]=B/d;
  }
  for(let i=k+1;i<n;i++)R[i][k]=0n;d=q;
 }
 return s*R[n-1][n-1];
}
function atlas(A){
 const F=S.map(t=>[A[0]^gp(A,t),...A.slice(1)]),W=F.map(native),p=W[0].ps[1],parts=[0,...p],
  occ=S.map((s,i)=>W[i].P[1].length!==0),H0=occ.flatMap((x,j)=>x?[j]:[]),r=H0.length,q=occ.findIndex((_,j)=>W[j].P[1].length===4);
 if(W.some(T=>p.some((x,j)=>T.ps[1][j]!==x)))throw Error('not same phi1');
 function cross(h){
  const u=edges.get(gp(A,h));if(!u)return false;
  const r=parts[u.ij[0]],v=[0,...W[0].ps[h]].filter((_,j)=>parts[j]!==r);
  return new Set(v).size>1;
 }
 const effective=[2,4].filter(cross);
 if(q>=0&&effective.length===2)return {bad:true,part:parts,full:q,F,occ};
 const u=W.map(T=>{
  const a=edges.get(gp(T.A,1));
  if(a){const z=dot(p,a.v);if(Math.abs(z)!==1)throw Error('head not transverse');return a.v.map(x=>x*z);}
  const b=[...edges.values()].find(v=>Math.abs(dot(p,v.v))===1);
  let u=b.v.map(x=>x*dot(p,b.v));
  for(const h of [2,4])if(edges.has(gp(T.A,h)))u=minus(u,ap(u,T.E[h]));
  if(dot(p,u)!==1)throw Error('no integral unit split');return u;
 });
 function M(s){
  if(occ[s])return v(4,j=>+(j===s));
  if(r===0)return z(4);
  if(r===1||r===3)return occ.map(Number);
  if(r===2){const m=occ.flatMap((x,j)=>!x?[j]:[]);return v(4,j=>+(j===H0[m.indexOf(s)]));}
  throw Error('unhandled scalar occupancy');
 }
 const d0=s=>effective.length?S[s]&effective[0]?-1:1:1;
 const Q1=I0.map((_,i)=>{
  const s=i/4|0,b=i%4,x=I[b],a=p[b],k=x.map((v,j)=>v-a*u[s][j]),R=M(s);
  return W.flatMap((T,t)=>u[t].map((v,j)=>a*R[t]*v+(t===q?k[j]*(p[j]?d0(s)*d0(q):1):0)));
 });
 const nativeMat=h=>I0.map((_,i)=>{
  const s=i/4|0,j=i%4;return W.flatMap((A,k)=>k===s?A.E[h][j]:z(4));
 });
 const R=[Q1,nativeMat(2),nativeMat(4)],tag=[];
 for(let i=0;i<3;i++){
  if(R[i].some((v,j)=>ap(v,R[i]).some((y,k)=>y!==v[k])))throw Error('not idempotent');
  for(let j=0;j<i;j++)if(R[i].some((v,k)=>{const a=ap(v,R[j]),b=ap(R[j][k],R[i]);return a.some((x,m)=>x!==b[m]);}))throw Error('not commuting');
 }
 const compare=[],counter=[0,0],ident=[0,0],heads=[0,0];
 for(const dual of [false,true]){
  const ac=dual?"Q":"P",an=dual?"P":"Q",g=dual?1:0;
  const RR=dual?R.map(A=>tr(A).map((w,j)=>I0[j].map((a,k)=>a-w[k]))):R;
  function aa(a,x){return W.flatMap((_,j)=>a===j?x:z(4));}
  for(let i=0;i<3;i++){
   const h=H[i],Q=RR[i];
   for(let j=0;j<W.length;j++)for(const x of W[j][ac][h]){
    const v=aa(j,x);if(ap(v,Q).some((y,k)=>y!==v[k]))throw Error('not literally identity');ident[g]++;
   }
   for(const v of Q)for(let s=0;s<4;s++)for(const x of W[s][an][h]){
    if(dot(x,v.slice(4*s,4*s+4)))throw Error('not literal image');heads[g]++;
   }
   for(const l of L)if(!(l&h))for(let s=0;s<4;s++)for(const x of W[s][ac][l]){
    const u=ap(aa(s,x),Q);
    for(let t=0;t<4;t++)for(const y of W[t][an][l]){
     if(dot(y,u.slice(4*t,4*t+4)))throw Error('not genuine K carry');
     counter[g]++;
    }
   }
  }
  const C=W.map(T=>coords(T[ac][1]));
  for(const l of P){
   const M=W.flatMap((T,s)=>T[ac][l].map(x=>{const y=ap(aa(s,x),RR[0]);return C.flatMap((f,j)=>f(y.slice(4*j,4*j+4)));}));
   const rank=W.reduce((s,T)=>s+T[ac][1].length,0);
   if(M.length!==rank||M.some(v=>v.length!==rank))throw Error('wrong literal source/target ranks');const de=det0(M);
   if(de!==1n&&de!==-1n)throw Error('not exact unit comparison');
   compare.push([dual,l,rank,String(de)]);
  }
 }
 return {bad:false,full:q,eff:effective.length,counter,ident,heads,compare,R,W};
}
return {atlas,native};
}

function g1Head14PhysicalOrbits(graph){
 const L=Array.from({length:15},(_,j)=>j+1),V=[0,1,2,4,8],S=[0,2,4,6],gp=(A,l)=>A.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),
 E=new Map();for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)E.set(V[i]^V[j],[i,j]);
 const Y=[1,4,5],HH=[];
 for(const a of Y)for(const d of Y)if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
 const P=v=>v.length?v.flatMap((x,j)=>P(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const sy=P(V).map(v=>v.slice(1).map(x=>x^v[0])).filter(g=>gp(g,15)===15);
 const done=new Set(),C=new Map(),cnt={},out=[];
 function four(A){
  const W=S.map(s=>[A[0]^gp(A,s),...A.slice(1)]),T=graph.native(A),z=[0,...T.ps[1]],
    eff=[2,4].filter(i=>{const r=E.get(gp(A,i));return r&&new Set([0,...T.ps[i]].filter((_,j)=>z[j]!==z[r[0]])).size>1;});
  return {W,bad:W.some(g=>g[0]===15)&&eff.length===2};
 }
 for(const a of L)for(const b of L)if(a!==b)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
  const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];for(const d of L)if(!Z.includes(d)){
   const F=[a,b,c,d],k=F.join(",");if(done.has(k))continue;
   const frames=HH.map(h=>h.map(x=>gp(F,x)));frames.forEach(f=>done.add(f.join(",")));
   const seen=new Set(),Qs=[];
   for(const A of frames)if(!seen.has(A.join(","))){const f=four(A);for(const q of f.W)seen.add(q.join(","));Qs.push({A,bad:f.bad});}
   if(Qs.length!==6||seen.size!==24)throw Error('not actual six four-orbits');
   const nbad=Qs.filter(q=>q.bad).length;cnt[nbad]=(cnt[nbad]??0)+1;
   const cd=sy.flatMap(h=>frames.map(f=>f.map(a=>gp(h,a)).join(","))).sort()[0];
   if(!C.has(cd))C.set(cd,{rep:F,Qs,n:0,nbad});C.get(cd).n++;
  }
 }
 if(done.size!==20160)throw Error('wrong physical H support');
 return {total:done.size,cnt,classes:[...C.values()]};
}

function g1Head14DirectVerify(graph,docket,data) {
const I=(n)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
const Z=0n,O=1n,H=[1,2,4],P=[3,5,7],L=Array.from({length:15},(_,i)=>i+1),n=96,J=I(n);
const glue=(s,u)=>J[0].map((_,j)=>(j/4|0)===s?BigInt(u[j%4]):Z);
const tr=A=>Array.from({length:A[0].length},(_,i)=>A.map(v=>v[i]));
const dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],Z);
const apply=(u,A)=>{const a=Array(A.length).fill(Z);for(let i=0;i<u.length;i++)if(u[i])for(const[j,x]of A[i])a[j]+=u[i]*x;return a;};
const vec=(v,w)=>v.every((x,j)=>x===w[j]);
const assert=(x,s)=>{if(!x)throw Error(s);};
const sp=(A)=>A.map(v=>v.flatMap((x,j)=>x?[[j,x]]:[]));
const comp=(A)=>tr(A).map((u,i)=>u.map((x,j)=>J[i][j]-x));
const bdiag=A=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>(i/16|0)===(j/16|0)?BigInt(A[i/16|0][i%16][j%16]):Z));
function det0(A){
 if(A.length===0)return O;
 const all=A.length;assert(A.every(v=>v.length===all),'not square');
 let s=O,d=O;const M=A.map(v=>[...v]);for(let k=0;k<all-1;k++){
  let h=k;while(h<all&&!M[h][k])h++;
  if(h===all)return Z;
  if(h!==k){[M[k],M[h]]=[M[h],M[k]];s=-s;}
  const p=M[k][k];for(let i=k+1;i<all;i++)for(let j=k+1;j<all;j++){
   const x=p*M[i][j]-M[i][k]*M[k][j];assert(x%d===Z,'nonexact Bareiss');M[i][j]=x/d;
  }
  for(let i=k+1;i<all;i++)M[i][k]=Z;d=p;
 }
 return s*M[all-1][all-1];
}
function coordinates(B) {
 if(!B.length)return _=>[];
 const d=B.length,B0=B.map(v=>v.map(BigInt));
 function choose(k,t){return t===0?[[]]:Array.from({length:4-k},(_,i)=>i+k).flatMap(i=>choose(i+1,t-1).map(z=>[i,...z]));}
 for(const T of choose(0,d)){
  const C=tr(B0.map(v=>T.map(t=>v[t]))),de=det0(C);
  if(de===O||de===-O)return v=>{
   const w=Array.from({length:d},(_,j)=>det0(C.map((r,i)=>r.map((x,k)=>k===j?v[T[i]]:x)))/de);
   assert(v.every((x,i)=>x===w.reduce((s,z,k)=>s+z*B0[k][i],Z)),'not in actual target lattice');
   return w;
  };
 }
 throw Error('mark basis is not primitive');
}

function rankExact(A){
 if(!A.length)return 0;
 const R=A.map(v=>[...v]);let h=0;
 for(let j=0;j<A[0].length&&h<R.length;j++){
  let i=h;while(i<R.length&&!R[i][j])i++;if(i===R.length)continue;
  [R[i],R[h]]=[R[h],R[i]];
  for(let k=h+1;k<R.length;k++)if(R[k][j]){
   const u=R[k][j],v=R[h][j];for(let t=j;t<A[0].length;t++)R[k][t]=v*R[k][t]-u*R[h][t];
   let g=0n;for(let t=j+1;t<A[0].length;t++){let q=R[k][t];while(q)[g,q]=[q,g%q];}
   if(g<0n)g=-g;if(g>1n)for(let t=j+1;t<A[0].length;t++)R[k][t]/=g;
  }
  h++;
 }
 return h;
}

let count=0,carries=[0,0],idImages=[0,0],compares=0,idempot=0,comm=0;const covered=[],unseen=new Set(data.map(r=>r.rep.join(',')));
for(const D of docket.classes) {
 const k=D.rep.join(',');if(!unseen.delete(k))continue;
 const row=data.find(r=>r.rep.join(',')===k);assert(!D.nbad&&D.Qs.length===6,'cover intersects original exceptions');
 const V=D.Qs.map((F,j)=>graph.atlas(F.A,row.gauge?.[j]??{}));assert(V.every(z=>!z.bad),'incorrect clean classification');
 const F=V.flatMap(B=>B.W);
 const N=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>(i/4|0)===(j/4|0)?BigInt(F[i/4|0].E[4][i%4][j%4]):Z));
 const entries=new Set();
 for(const [i,j,x]of row.n4){
  const k=n*i+j;assert(i>=0&&i<n&&j>=0&&j<n&&x!==0&&Number.isSafeInteger(x)&&!entries.has(k),'malformed sparse witness');
  entries.add(k);N[i][j]+=BigInt(x);
 }
 
 const Q1=bdiag(V.map(v=>v.R[0])),Q2=bdiag(V.map(v=>v.R[1]));
 const N4=Array.from({length:n},()=>Array(n).fill(Z));
 for(const [i,j,x]of row.n4)N4[i][j]=BigInt(x);
 const X=sp(N4),Y=sp(Q1),F2=sp(Q2),R1=Q1.map((v,i)=>{
  const left=apply(N4[i],Y),right=apply(v,X);
  assert(apply(N4[i],X).every(x=>x===Z),'N4 is not square zero');
  assert(apply(left,X).every(x=>x===Z),'N4 Q1 N4 is not zero');
  assert(vec(apply(N4[i],F2),apply(Q2[i],X)),'N4 does not intertwine literal natural q2');
  return v.map((x,j)=>x+left[j]-right[j]);
 });
 const R=[R1,Q2,N],out={rep:D.rep,count:D.n,comp:[],q2Natural:[],q1ChangeRank:rankExact(R1.map((u,i)=>u.map((x,j)=>x-Q1[i][j]))),n4Rank:rankExact(N4)};

 for(const dual of [0,1]){
  const ac=dual?'Q':'P',an=dual?'P':'Q',A=dual?R.map(comp):R,Y=A.map(sp);
  const mark=l=>F.flatMap((t,i)=>t[ac][l].map(u=>glue(i,u)));
  for(let j=0;j<H.length;j++){
   const h=H[j],A0=A[j],Y0=Y[j];
   assert(A0.every(u=>vec(apply(u,Y0),u)),'not idempotent');idempot++;
   for(let k=0;k<j;k++){assert(A0.every((u,i)=>vec(apply(u,Y[k]),apply(A[k][i],Y0))),'not commuting');comm++;}
   const C=F.flatMap((t,i)=>t[an][h].map(u=>glue(i,u)));
   for(const u of A0)for(const v of C){assert(dot(u,v)===Z,'not actual image');idImages[dual]++;}
   for(const u of mark(h)){assert(vec(apply(u,Y0),u),'not actual identity on head');idImages[dual]++;}
   for(const l of L)if(!(l&h)){
    const C=F.flatMap((t,i)=>t[an][l].map(u=>glue(i,u)));
    for(const u of mark(l)){
     const a=apply(u,Y0);for(const v of C){assert(dot(a,v)===Z,'not carrying a literal K label');carries[dual]++;}
    }
   }
   
   if(h===2){
    const U=mark(3).map(u=>apply(u,Y0));
    out.q2Natural.push([dual,mark(3).length,mark(2).length,rankExact(U)]);
   }
   for(const p of h===1?P:h===4?[5]:[]){
    const C=F.map(t=>coordinates(t[ac][h])),B=mark(p);
    const M=B.map(u=>{const a=apply(u,Y0);return C.flatMap((f,i)=>f(a.slice(4*i,4*i+4)));});
    const r=mark(h).length;assert(M.length===r&&M.every(u=>u.length===r),'not square full raw comparison');
    const d=det0(M);assert(d===O||d===-O,'non-unit full raw comparison');compares++;out.comp.push([dual,h,p,r,String(d)]);
   }
  }
 }
 covered.push(out);count+=D.n;
}
assert(unseen.size===0,'unchecked sparse witness');
return {count,classes:covered.length,covered,carries,idImages,compares,idempot,comm};
}

const data=[{"rep":[1,2,12,5],"n4":[[4,48,1],[4,49,-1],[5,49,-1],[6,49,-1],[6,50,1],[7,49,-1],[7,50,1],[16,52,-1],[16,53,1],[17,53,1],[18,53,1],[18,54,-1],[19,52,-1],[19,55,2],[19,64,-1],[19,80,-1],[19,81,1],[23,64,1],[23,80,1],[23,81,-1],[24,76,1],[24,88,1],[24,89,-1],[26,76,1],[26,88,1],[26,89,-1],[28,72,-1],[28,92,-1],[28,93,1],[30,72,-1],[30,92,-1],[30,93,1],[32,48,-1],[32,52,-1],[32,53,1],[33,49,-1],[33,53,1],[34,50,-1],[34,53,1],[34,54,-1],[35,80,1],[35,81,-1],[35,84,-1],[35,85,1],[40,49,1],[40,51,-1],[40,60,-1],[40,63,1],[42,49,1],[42,51,-1],[42,62,-1],[42,63,1],[43,49,1],[43,51,-1],[44,2,-1],[44,3,1],[44,6,1],[44,7,-1],[44,56,-1],[44,57,1],[45,57,1],[46,2,-1],[46,3,1],[46,6,1],[46,7,-1],[46,57,1],[46,58,-1],[47,2,-1],[47,3,1],[47,6,1],[47,7,-1],[47,57,1],[47,59,-1],[69,49,-1],[69,57,-1],[70,48,-1],[70,50,1],[70,56,1],[70,58,-1],[71,49,-1],[71,50,1],[71,56,1],[71,59,-1],[80,61,1],[81,61,1],[82,60,-1],[82,61,1],[82,62,1],[83,60,-1],[83,61,1],[83,63,1]]},{"rep":[1,2,12,7],"n4":[[4,48,1],[4,49,-1],[5,49,-1],[6,49,-1],[6,50,1],[7,49,-1],[7,50,1],[16,48,-1],[16,52,-1],[16,53,1],[17,49,-1],[17,53,1],[18,50,-1],[18,53,1],[18,54,-1],[19,56,-1],[19,60,1],[19,61,-1],[19,64,-1],[19,80,-1],[19,81,1],[23,64,1],[23,80,1],[23,81,-1],[24,76,1],[24,88,1],[24,89,-1],[26,76,1],[26,88,1],[26,89,-1],[28,72,-1],[28,92,-1],[28,93,1],[30,72,-1],[30,92,-1],[30,93,1],[32,52,1],[32,53,-1],[33,53,-1],[34,53,-1],[34,54,1],[35,53,-1],[35,80,-1],[35,81,1],[35,84,1],[35,85,-1],[40,2,1],[40,3,-1],[40,6,1],[40,7,-1],[42,2,1],[42,3,-1],[42,6,1],[42,7,-1],[43,2,1],[43,3,-1],[43,6,1],[43,7,-1],[44,51,1],[44,52,-1],[44,54,2],[45,53,-1],[46,51,1],[46,54,1],[47,51,1],[47,52,-1],[47,54,1],[69,49,-1],[69,57,1],[70,48,1],[70,50,-1],[70,56,-1],[70,58,1],[71,49,1],[71,50,-1],[71,56,-1],[71,59,1],[80,61,1],[81,61,1],[82,60,-1],[82,61,1],[82,62,1],[83,60,-1],[83,61,1],[83,63,1]]},{"rep":[1,2,12,4],"n4":[[4,52,-1],[5,53,-1],[6,54,-1],[7,54,-1],[16,48,-1],[17,49,-1],[18,50,-1],[19,48,1],[19,51,-1],[19,64,-1],[19,80,-1],[19,81,1],[23,64,-1],[23,80,-1],[23,81,1],[24,76,-1],[24,88,-1],[24,89,1],[27,76,-1],[27,88,-1],[27,89,1],[28,72,-1],[28,92,-1],[28,93,1],[31,72,-1],[31,92,-1],[31,93,1],[32,48,-1],[33,49,-1],[34,50,-1],[35,2,-1],[35,3,1],[35,6,1],[35,7,-1],[35,48,-1],[36,52,-1],[37,53,-1],[38,54,-1],[39,52,-1],[40,48,1],[40,52,1],[40,53,-1],[40,56,-1],[40,64,1],[40,68,-1],[41,61,-1],[42,62,-1],[43,63,-1],[44,56,-1],[44,57,-1],[44,80,1],[44,81,-1],[44,84,-1],[44,85,1],[45,57,-1],[46,58,-1],[47,59,-1],[69,57,1],[70,58,1],[71,59,1],[80,61,1],[81,61,1],[82,62,1],[83,63,1]]},{"rep":[1,2,12,6],"n4":[[4,52,-1],[5,53,-1],[6,54,-1],[7,54,-1],[16,48,-1],[17,49,-1],[18,50,-1],[19,64,-1],[19,80,1],[19,81,-1],[23,64,-1],[23,80,1],[23,81,-1],[24,76,-1],[24,88,1],[24,89,-1],[27,76,-1],[27,88,1],[27,89,-1],[28,72,-1],[28,92,1],[28,93,-1],[31,72,-1],[31,92,1],[31,93,-1],[32,48,-1],[33,49,-1],[34,50,-1],[35,49,-1],[35,51,-1],[36,52,-1],[37,53,-1],[38,54,-1],[39,52,-1],[39,53,1],[40,48,1],[40,52,1],[40,53,-1],[40,56,-1],[40,80,1],[40,81,-1],[40,84,-1],[40,85,1],[41,61,-1],[42,62,-1],[43,63,-1],[44,2,1],[44,3,-1],[44,6,-1],[44,7,1],[44,56,-1],[44,57,-1],[45,57,-1],[46,58,-1],[47,59,-1],[69,57,1],[70,58,1],[71,59,1],[80,61,1],[81,61,1],[82,62,1],[83,63,1]]}];
const graph=degreeOneNaturalCompanionQuartets(), D=g1Head14PhysicalOrbits(graph), R=g1Head14DirectVerify(graph,D,data);
if(D.total!==20160||R.count!==96||R.classes!==4||R.compares!==32)throw Error('wrong literal conjugation scope');
console.log(JSON.stringify({total:D.total,...R},null,2));
