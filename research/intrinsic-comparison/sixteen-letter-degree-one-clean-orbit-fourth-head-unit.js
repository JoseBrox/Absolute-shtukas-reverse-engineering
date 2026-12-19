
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
 const R=[bdiag(V.map(v=>v.R[0])),bdiag(V.map(v=>v.R[1])),N],out={rep:D.rep,count:D.n,comp:[]};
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

const data=[{"rep":[1,2,4,8],"n4":[[50,68,-1],[54,80,-1],[54,81,1],[56,6,-1],[60,17,1],[60,18,-1]]},{"rep":[1,2,4,10],"n4":[[50,68,-1],[54,6,-1],[56,17,1],[56,18,-1],[60,80,-1],[60,81,1]]},{"rep":[1,2,4,11],"n4":[[50,6,1],[54,17,-1],[54,18,1],[56,68,1],[59,68,1],[60,80,1],[60,81,-1],[63,80,1],[63,81,-1]]},{"rep":[1,2,4,13],"n4":[[50,80,1],[50,81,-1],[51,80,1],[51,81,-1],[54,6,1],[55,6,1],[56,68,1],[59,68,1],[60,17,1],[60,18,-1],[63,17,1],[63,18,-1]]},{"rep":[1,2,4,15],"n4":[[50,6,1],[51,6,1],[54,68,-1],[55,68,-1],[56,80,-1],[56,81,1],[59,80,-1],[59,81,1],[60,17,1],[60,18,-1],[63,17,1],[63,18,-1]]},{"rep":[1,3,4,8],"n4":[[18,93,-1],[22,76,1],[24,36,-1],[24,38,1],[25,36,-1],[25,38,1],[26,36,-1],[26,38,1],[28,49,-1],[28,50,1],[29,49,-1],[29,50,1],[30,49,-1],[30,50,1]]},{"rep":[1,3,4,9],"n4":[[18,36,-1],[18,38,1],[22,49,-1],[22,50,1],[24,76,-1],[25,76,-1],[26,76,-1],[27,76,-1],[28,93,1],[29,93,1],[30,93,1],[31,93,1]]},{"rep":[1,3,4,11],"n4":[[18,76,1],[22,36,-1],[22,38,1],[24,93,1],[25,93,1],[26,93,1],[28,49,-1],[28,50,1],[29,49,-1],[29,50,1],[30,49,-1],[30,50,1]]},{"rep":[1,3,4,12],"n4":[[18,76,-1],[19,76,-1],[22,49,1],[22,50,-1],[23,49,1],[23,50,-1],[24,93,1],[25,93,1],[26,93,1],[27,93,1],[28,36,1],[28,38,-1],[29,36,1],[29,38,-1],[30,36,1],[30,38,-1],[31,36,1],[31,38,-1]]},{"rep":[1,3,4,13],"n4":[[18,49,1],[18,50,-1],[19,49,1],[19,50,-1],[22,36,-1],[22,38,1],[23,36,-1],[23,38,1],[24,93,1],[25,93,1],[26,93,1],[28,76,-1],[29,76,-1],[30,76,-1]]},{"rep":[1,3,4,15],"n4":[[18,76,-1],[19,76,-1],[22,36,-1],[22,38,1],[23,36,-1],[23,38,1],[24,93,-1],[25,93,-1],[26,93,-1],[27,93,-1],[28,49,1],[28,50,-1],[29,49,1],[29,50,-1],[30,49,1],[30,50,-1],[31,49,1],[31,50,-1]]},{"rep":[1,3,12,4],"n4":[[35,2,-1],[35,3,1],[35,81,1],[36,17,1],[36,20,1],[37,16,1],[37,21,1],[38,18,1],[38,22,1],[39,17,1],[39,21,1],[39,23,1],[39,81,1],[40,81,-1],[41,81,-1],[44,85,-1],[45,85,-1],[48,21,1],[49,20,1],[50,22,1],[51,6,-1],[51,7,1],[51,20,1],[51,64,1],[52,17,1],[53,16,1],[54,18,1],[55,17,1],[55,19,-1],[55,64,1],[56,68,-1],[57,68,-1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,-1],[92,17,1],[92,24,-1],[92,25,1],[94,26,1],[95,17,1],[95,18,-1],[95,24,-1],[95,27,1]]},{"rep":[1,3,12,7],"n4":[[35,6,1],[35,7,-1],[35,81,1],[36,17,-1],[37,16,-1],[38,18,-1],[39,16,-1],[39,19,-1],[39,81,-1],[40,81,-1],[41,81,-1],[44,85,1],[45,85,1],[48,21,1],[49,20,1],[50,22,1],[51,2,-1],[51,3,1],[51,21,1],[51,64,-1],[55,23,-1],[55,64,1],[56,68,1],[57,68,1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,22,-1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,1],[92,17,-1],[92,24,1],[92,25,-1],[94,18,-1],[94,26,-1],[95,17,-1],[95,18,1],[95,24,1],[95,27,-1]]},{"rep":[1,6,10,2],"n4":[[35,5,-1],[35,7,1],[39,64,-1],[40,1,-1],[40,3,1],[51,22,-1],[51,23,1],[55,68,-1],[56,18,1],[56,19,-1],[88,13,-1],[88,15,1],[91,13,-1],[91,15,1],[92,30,-1],[92,31,1],[95,30,-1],[95,31,1]]},{"rep":[1,6,10,3],"n4":[[35,18,-1],[35,19,1],[39,1,1],[39,3,-1],[40,64,-1],[41,64,-1],[42,64,-1],[43,64,-1],[51,5,-1],[51,7,1],[55,13,-1],[55,15,1],[56,68,1],[57,68,1],[58,68,1],[59,68,1],[88,22,1],[88,23,-1],[89,22,1],[89,23,-1],[90,22,1],[90,23,-1],[92,30,-1],[92,31,1],[93,30,-1],[93,31,1],[94,30,-1],[94,31,1]]},{"rep":[1,6,10,8],"n4":[[33,1,1],[33,3,-1],[34,1,1],[34,3,-1],[37,5,1],[37,7,-1],[38,5,1],[38,7,-1],[40,64,-1],[49,18,-1],[49,19,1],[50,18,-1],[50,19,1],[53,22,-1],[53,23,1],[54,22,-1],[54,23,1],[56,13,-1],[56,15,1],[88,30,-1],[88,31,1],[89,30,-1],[89,31,1],[90,30,-1],[90,31,1],[92,68,-1],[93,68,-1],[94,68,-1]]},{"rep":[1,6,10,9],"n4":[[33,1,-1],[33,3,1],[34,1,-1],[34,3,1],[37,64,-1],[38,64,-1],[40,13,-1],[40,15,1],[41,13,-1],[41,15,1],[42,13,-1],[42,15,1],[43,13,-1],[43,15,1],[49,18,1],[49,19,-1],[50,18,1],[50,19,-1],[53,68,1],[54,68,1],[56,5,1],[56,7,-1],[57,5,1],[57,7,-1],[58,5,1],[58,7,-1],[59,5,1],[59,7,-1],[88,22,-1],[88,23,1],[91,22,-1],[91,23,1],[92,30,1],[92,31,-1],[95,30,1],[95,31,-1]]},{"rep":[1,6,10,14],"n4":[[33,1,-1],[33,3,1],[34,1,-1],[34,3,1],[37,5,-1],[37,7,1],[38,5,-1],[38,7,1],[40,30,1],[40,31,-1],[49,18,-1],[49,19,1],[50,18,-1],[50,19,1],[53,22,-1],[53,23,1],[54,22,-1],[54,23,1],[56,13,1],[56,15,-1],[88,68,1],[89,68,1],[90,68,1],[92,64,-1],[93,64,-1],[94,64,-1]]},{"rep":[1,6,10,15],"n4":[[33,22,-1],[33,23,1],[34,22,-1],[34,23,1],[37,1,-1],[37,3,1],[38,1,-1],[38,3,1],[40,68,1],[41,68,1],[42,68,1],[43,68,1],[49,5,-1],[49,7,1],[50,5,-1],[50,7,1],[53,18,-1],[53,19,1],[54,18,-1],[54,19,1],[56,64,-1],[57,64,-1],[58,64,-1],[59,64,-1],[88,13,1],[88,15,-1],[91,13,1],[91,15,-1],[92,30,-1],[92,31,1],[95,30,-1],[95,31,1]]},{"rep":[1,7,2,8],"n4":[]},{"rep":[1,7,2,9],"n4":[]},{"rep":[1,7,2,11],"n4":[]},{"rep":[1,7,2,15],"n4":[]},{"rep":[1,7,8,2],"n4":[[36,20,-1],[37,21,-1],[38,22,-1],[39,20,-1],[48,16,1],[49,17,1],[50,18,1],[51,7,-1],[51,16,1],[51,64,1],[51,81,1],[51,82,-1],[55,19,-1],[55,64,1],[55,81,1],[55,82,-1],[56,68,-1],[56,85,-1],[56,86,1],[58,68,-1],[58,85,-1],[58,86,1],[60,64,-1],[60,81,-1],[60,82,1],[62,64,-1],[62,81,-1],[62,82,1],[74,16,-1],[74,18,1],[74,20,1],[74,22,-1],[74,28,-1],[74,30,1],[75,16,-1],[75,21,1],[75,22,-1],[75,28,-1],[75,31,1],[77,29,1],[78,24,-1],[78,26,1],[79,24,-1],[79,27,1],[88,16,-1],[88,17,-1],[88,18,1],[88,20,1],[88,22,-1],[88,24,-1],[88,26,1],[89,17,-1],[90,17,-1],[91,16,-1],[91,22,-1],[91,26,1],[91,27,-1],[92,25,1],[92,28,-1],[92,30,1],[93,25,1],[94,25,1],[95,25,1],[95,30,1],[95,31,-1]]},{"rep":[1,7,10,3],"n4":[[19,1,1],[19,3,-1],[24,76,-1],[25,76,-1],[28,93,1],[28,94,-1],[29,93,1],[29,94,-1],[35,85,1],[35,86,-1],[40,50,1],[40,51,-1],[41,50,1],[41,51,-1],[43,50,1],[43,51,-1],[44,64,-1],[45,64,-1],[47,64,-1]]},{"rep":[1,7,10,8],"n4":[[17,1,-1],[17,3,1],[18,1,-1],[18,3,1],[24,64,1],[25,64,1],[28,76,1],[29,76,1],[33,85,1],[33,86,-1],[34,85,1],[34,86,-1],[40,93,1],[40,94,-1],[42,93,1],[42,94,-1],[44,50,1],[44,51,-1],[46,50,1],[46,51,-1]]},{"rep":[1,7,10,9],"n4":[[17,1,-1],[17,3,1],[18,1,-1],[18,3,1],[24,64,1],[26,64,1],[27,64,1],[28,93,-1],[28,94,1],[30,93,-1],[30,94,1],[31,93,-1],[31,94,1],[33,50,-1],[33,51,1],[34,50,-1],[34,51,1],[40,76,1],[41,76,1],[43,76,1],[44,85,-1],[44,86,1],[45,85,-1],[45,86,1],[47,85,-1],[47,86,1]]},{"rep":[1,7,10,14],"n4":[[17,50,-1],[17,51,1],[18,50,-1],[18,51,1],[24,64,-1],[26,64,-1],[27,64,-1],[28,76,1],[30,76,1],[31,76,1],[33,1,1],[33,3,-1],[34,1,1],[34,3,-1],[40,85,1],[40,86,-1],[41,85,1],[41,86,-1],[43,85,1],[43,86,-1],[44,93,-1],[44,94,1],[45,93,-1],[45,94,1],[47,93,-1],[47,94,1]]},{"rep":[1,7,10,15],"n4":[[17,64,1],[18,64,1],[24,1,1],[24,3,-1],[25,1,1],[25,3,-1],[28,50,1],[28,51,-1],[29,50,1],[29,51,-1],[33,85,1],[33,86,-1],[34,85,1],[34,86,-1],[40,93,1],[40,94,-1],[42,93,1],[42,94,-1],[44,76,-1],[46,76,-1]]},{"rep":[1,15,2,4],"n4":[[17,13,-1],[19,13,-1],[21,62,1],[21,63,-1],[23,62,1],[23,63,-1],[24,44,1],[24,45,-1],[25,44,1],[25,45,-1],[80,50,1],[80,51,-1],[83,50,1],[83,51,-1],[84,76,1],[87,76,1],[88,36,-1],[88,37,1],[89,36,-1],[89,37,1]]},{"rep":[1,15,2,5],"n4":[[17,44,1],[17,45,-1],[19,44,1],[19,45,-1],[21,36,1],[21,37,-1],[23,36,1],[23,37,-1],[24,50,1],[24,51,-1],[25,50,1],[25,51,-1],[26,50,1],[26,51,-1],[27,50,1],[27,51,-1],[80,13,-1],[82,13,-1],[84,62,1],[84,63,-1],[86,62,1],[86,63,-1],[88,76,-1],[89,76,-1],[90,76,-1],[91,76,-1]]},{"rep":[1,15,2,7],"n4":[[17,50,-1],[17,51,1],[18,50,-1],[18,51,1],[21,62,1],[21,63,-1],[22,62,1],[22,63,-1],[24,44,1],[24,45,-1],[25,44,1],[25,45,-1],[80,13,1],[82,13,1],[84,76,1],[86,76,1],[88,36,-1],[88,37,1],[89,36,-1],[89,37,1]]},{"rep":[3,4,9,1],"n4":[[23,45,1],[23,47,-1],[25,76,1],[25,77,-1],[27,76,1],[27,77,-1],[55,68,-1],[55,69,1],[57,4,1],[57,7,-1],[85,37,1],[85,39,-1],[89,12,-1],[89,15,1],[91,12,-1],[91,15,1]]},{"rep":[3,4,9,5],"n4":[[23,68,-1],[23,69,1],[25,76,-1],[25,77,1],[27,76,-1],[27,77,1],[55,37,-1],[55,39,1],[57,45,-1],[57,47,1],[85,4,1],[85,7,-1],[89,12,1],[89,15,-1],[91,12,1],[91,15,-1]]},{"rep":[3,4,9,11],"n4":[[20,68,1],[20,69,-1],[21,68,1],[21,69,-1],[25,45,-1],[25,47,1],[27,45,-1],[27,47,1],[52,4,-1],[52,7,1],[53,4,-1],[53,7,1],[56,37,-1],[56,39,1],[59,37,-1],[59,39,1],[84,76,-1],[84,77,1],[87,76,-1],[87,77,1],[89,12,1],[89,15,-1],[91,12,1],[91,15,-1]]},{"rep":[3,4,9,15],"n4":[[20,12,-1],[20,15,1],[21,12,-1],[21,15,1],[25,68,-1],[25,69,1],[27,68,-1],[27,69,1],[52,76,1],[52,77,-1],[53,76,1],[53,77,-1],[56,37,-1],[56,39,1],[59,37,-1],[59,39,1],[84,4,-1],[84,7,1],[87,4,-1],[87,7,1],[89,45,1],[89,47,-1],[91,45,1],[91,47,-1]]},{"rep":[3,5,9,1],"n4":[[4,56,-1],[5,59,-1],[6,58,-1],[7,56,-1],[16,48,-1],[17,49,-1],[18,50,-1],[19,50,-1],[68,52,1],[69,52,1],[70,54,1],[71,53,1],[80,60,-1],[81,62,-1],[82,62,-1],[83,63,-1]]},{"rep":[3,5,9,2],"n4":[[4,50,-1],[5,49,-1],[6,48,-1],[7,50,-1],[16,54,1],[17,53,1],[18,52,1],[19,52,1],[68,57,-1],[69,57,-1],[70,56,1],[70,57,-1],[70,58,-1],[71,56,1],[71,57,-1],[71,59,-1],[80,60,-1],[80,61,1],[80,62,1],[81,61,1],[82,61,1],[83,61,1],[83,62,1],[83,63,-1]]},{"rep":[3,5,9,7],"n4":[[4,50,1],[5,49,1],[6,48,1],[7,50,1],[16,54,1],[17,53,1],[18,52,1],[19,52,1],[68,57,1],[69,57,1],[70,56,-1],[70,57,1],[70,58,1],[71,56,-1],[71,57,1],[71,59,1],[80,60,1],[80,61,1],[80,62,-1],[81,61,1],[82,61,1],[83,61,1],[83,62,-1],[83,63,1]]},{"rep":[3,15,5,1],"n4":[]},{"rep":[3,15,5,7],"n4":[]}];
const graph=degreeOneNaturalCompanionQuartets(), D=g1Head14PhysicalOrbits(graph), R=g1Head14DirectVerify(graph,D,data);
if(D.total!==20160||D.classes.length!==55||D.cnt[0]!==828||D.cnt[2]!==12||R.count!==540||R.classes!==41||R.compares!==328||R.carries.some(x=>x!==1166192))throw Error('wrong scope or incomplete raw replay');
console.log(JSON.stringify({total:D.total,raw24Orbits:D.cnt,decoratedClasses:D.classes.length,...R},null,2));
