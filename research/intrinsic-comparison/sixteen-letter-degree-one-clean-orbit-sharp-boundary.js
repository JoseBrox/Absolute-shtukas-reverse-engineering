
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

function g1Head14Exact(){
const Z=0n,O=1n,L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4];
const v=(n,g)=>Array.from({length:n},(_,j)=>g(j)),z=n=>Array(n).fill(Z),I=n=>v(n,i=>v(n,j=>i===j?O:Z)),mat=(m,n)=>v(m,()=>z(n));
const big=A=>A.map(v=>v.map(BigInt));
const ab=x=>x<Z?-x:x;
function gcd(a,b){a=ab(a);b=ab(b);while(b)[a,b]=[b,a%b];return a;}
function plus(M,k,x){const a=(M.get(k)??Z)+x;if(a)M.set(k,a);else M.delete(k);}
function rref(rows,d){
 const P=new Map();
 function norm(v){
  let g=Z;for(const x of v.values())g=gcd(g,x);if(g>O)for(const[k,x]of v)v.set(k,x/g);
 }
 for(const v0 of rows){
  const w=new Map(v0);
  while(w.size){
   let i=d;for(const k of w.keys())if(k<i)i=k;if(i===d)throw Error('wrong row sparse alphabet');
   const a=w.get(i);
   if(P.has(i)){
    const U=P.get(i),b=U.get(i),g=gcd(a,b),u=b/g,t=a/g;
    if(u!==O)for(const[k,x]of w)w.set(k,x*u);
    for(const[k,x]of U)plus(w,k,-t*x);
    if(w.has(i))throw Error('wrong exact cancellation');
    norm(w);
   }else{
    norm(w);if(w.get(i)<Z)for(const[k,x]of w)w.set(k,-x);
    P.set(i,w);break;
   }
  }
 }
 const ds=[...P.keys()].sort((a,b)=>b-a),out=[];
 for(let j=0;j<d;j++)if(!P.has(j)){
  const w=new Map([[j,O]]);
  for(const i of ds){
   const a=P.get(i),p=a.get(i);let s=Z;for(const[k,x]of a)s+=x*(w.get(k)??Z);
   if(s){const c=p/gcd(p,s);if(c!==O)for(const[k,x]of w)w.set(k,c*x);w.set(i,-s*c/p);}
  }
  norm(w);out.push(w);
 }
 return {out,rank:P.size};
}
function rowsEq(A,B){
 const U=[],r=(p,q)=>4*p+q;
 const S=big(A.E[4]),T=big(B.E[4]),V=big(A.E[2]),W=big(B.E[2]);
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const a=new Map(),b=new Map(),c=new Map();
  for(let k=0;k<4;k++){
   plus(a,r(k,j),S[i][k]);plus(b,r(i,k),T[k][j]-(k===j?O:Z));
   plus(c,r(k,j),V[i][k]);plus(c,r(i,k),-W[k][j]);
  }
  U.push(a,b,c);
 }
 for(const l of L)if(!(l&4))for(const q of A.P[l])for(const w of B.Q[l]){
  const a=new Map();for(let i=0;i<4;i++)if(q[i])for(let j=0;j<4;j++)if(w[j])a.set(r(i,j),BigInt(q[i]*w[j]));
  U.push(a);
 }
 return rref(U,16).out;
}
function tr(A){return A.length?A[0].map((_,j)=>A.map(v=>v[j])):[];}
function ap(x,M){const u=z(M[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*M[i][j];return u;}
function sp(A){return A.map(v=>v.flatMap((x,k)=>x?[[k,x]]:[]));}
function unitCoords(W){
 if(W.length===0)return _=>[];
 if(W.length===4)return v=>v;
 if(W.length!==1)throw Error('wrong degree-one literal target rank');const j=W[0].findIndex(x=>Math.abs(x)===1);
 return v=>[v[j]*BigInt(W[0][j])];
}
function read(G){
 const Q=big(G.R[0]),R=sp(Q),C=sp(tr(Q)),W=G.W,d=4,n=16,
  P=W.map(T=>big(T.P[5])),B=W.map(T=>T.P[4]),ps=P.map((_,j)=>P.slice(0,j).reduce((a,v)=>a+v.length,0)),
  cs=B.map((_,j)=>B.slice(0,j).reduce((a,v)=>a+v.length,0)),a=P.reduce((s,v)=>s+v.length,0),b=B.reduce((s,v)=>s+v.length,0),
  H=B.map(unitCoords);
 const D=W.flatMap((T,i)=>P[i].map(u=>W.flatMap((V,j)=>H[j](i===j?ap(u,big(T.E[4])):z(4)))));
 return {Q,R,C,W,P,B,ps,cs,a,b,H,D,n,d,G};
}
function pair(A,B){
 const U=[],C=new Map();
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  for(const g of rowsEq(A.W[i],B.W[j])){
   const d=new Map(),M=new Map([...g].map(([k,x])=>[(i*4+(k/4|0))*16+j*4+k%4,x])),num=U.length;
   for(const[k,x]of M){
    const a=k/16|0,b=k%16;
    for(const[t,y]of A.C[a]){const k=t*16+b;if(!C.has(k))C.set(k,new Map());plus(C.get(k),num,x*y);}
    for(const[t,y]of B.R[b]){const k=a*16+t;if(!C.has(k))C.set(k,new Map());plus(C.get(k),num,-x*y);}
   }
   for(const [s,u]of A.P[i].entries()){
    const x=z(4);for(const[k,y]of g)x[k%4]+=u[k/4|0]*y;
    for(const [t,y]of B.H[j](x).entries())if(y)d.set((A.ps[i]+s)*B.b+B.cs[j]+t,y);
   }
   U.push({i,j,g,M,d});
  }
 }
 const sol=rref(C.values(),U.length).out.map(v=>{
  const m=new Map(),d=new Map();
  for(const[i,x]of v)for(const[k,y]of U[i].M)plus(m,k,x*y);
  for(const[i,x]of v)for(const[k,y]of U[i].d)plus(d,k,x*y);
  return {m,d,basis:[...v]};
 });
 return {U,sol};
}
function make(Q){
 const E=Q.map(read),m=E.reduce((z,x)=>z+x.a,0),n=E.reduce((z,x)=>z+x.b,0),os=E.map((_,j)=>E.slice(0,j).reduce((a,t)=>a+t.a,0)),ot=E.map((_,j)=>E.slice(0,j).reduce((a,t)=>a+t.b,0));
 const D=E.flatMap((A,i)=>A.D.map(v=>E.flatMap((B,j)=>i===j?v:z(B.b))));
 const U=[],details=[];
 for(const [i,A]of E.entries())for(const[j,B]of E.entries()){
   const P=pair(A,B);if(P.sol.length)details.push([i,j,P.U.length,P.sol.length]);
   for(const s of P.sol)if(s.d.size){
     const d=new Map([...s.d].map(([k,x])=>[(os[i]+(k/B.b|0))*n+ot[j]+k%B.b,x]));
     U.push({i,j,d,m:s.m});
   }
 }
 const base=primitiveStats(D).rank;
 return {m,n,base,D,U,details,E};
}
function primitiveStats(A){
 if(!A.length)return {rank:0,primitive:true,det:O};const n=A[0].length,B=A.map(v=>[...v]);let h=0,det=O;
 for(let j=0;j<n;j++){
  let col=-1,row=-1;
  for(let k=j;k<n&&col<0;k++)for(let i=h;i<B.length;i++)if(ab(B[i][k])===O){col=k;row=i;break;}
  if(col<0){const tail=B.slice(h).some(v=>v.slice(j).some(Boolean));return {rank:h,primitive:!tail,det:h===B.length&&h===n?det:null};}
  if(col!==j){for(const v of B)[v[j],v[col]]=[v[col],v[j]];det=-det;}
  if(row!==h){[B[h],B[row]]=[B[row],B[h]];det=-det;}
  const q=B[h][j];det*=q;
  for(let i=h+1;i<B.length;i++){const r=B[i][j];if(r)for(let k=j;k<n;k++)B[i][k]-=r*q*B[h][k];}
  h++;
 }
 return {rank:h,primitive:true,det:h===B.length&&h===n?det:null};
}
function stats(D,coef,typed){
 const A=D.map(v=>[...v]),n=A[0].length;
 for(const [k,x]of coef)if(x)for(const[j,y]of typed[k].d)A[j/n|0][j%n]+=BigInt(x)*y;
 return primitiveStats(A);
}
function greedy(C,rng,tries=30){
 const n=C.n,m=C.m,B=C.U;let high=C.base,record=[];
 if(C.base===n&&n===m)return {full:true,c:[],high};
 for(let a=0;a<tries;a++){
  const v=new Map();let q=C.base;
  for(let iter=0;iter<n;iter++){
   const j0=rng()%B.length,sgn=rng()%2?1:-1;let b=q,idx=null,coef=null;
   for(let j=0;j<B.length;j++){
    const i=(j0+j)%B.length;if(v.has(i))continue;
    for(const s of [sgn,-sgn]){
     v.set(i,s);const out=stats(C.D,v,B);v.delete(i);
     if(out.rank>b){b=out.rank;idx=i;coef=s;}
    }
    if(b>q&&b-q>=2)break;
   }
   if(idx===null)break;v.set(idx,coef);q=b;
   if(q>high){high=q;record=[...v];}
   if(q===n&&n===m)return {full:true,c:[...v],high:q,tries:a+1};
  }
 }
 return {full:false,c:record,high};
}
function rawQ4(C,c){
 const M=C.E.length*16,A=mat(M,M);
 for(const [i,R]of C.E.entries())for(const [j,T] of R.W.entries())for(let s=0;s<4;s++)for(let t=0;t<4;t++)A[16*i+4*j+s][16*i+4*j+t]=BigInt(T.E[4][s][t]);
 for(const[k,x0]of c){const x=BigInt(x0),B=C.U[k];for(const [a,y]of B.m)A[B.i*16+(a/16|0)][B.j*16+a%16]+=x*y;}
 return A;
}
return {read,pair,make,greedy,rawQ4,primitiveStats,ap,big,stats,rref};
}

function g1Head14DirectVerify(graph,docket,data,exact) {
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
    if(h===4&&row.corank){
     const x=exact.primitiveStats(M);
     assert(x.primitive&&x.rank===r-row.corank,'wrong sharp raw primitive comparison');
     out.comp.push([dual,h,p,r,x.rank]);
    }else{
     const d=det0(M);assert(d===O||d===-O,'non-unit full raw comparison');compares++;out.comp.push([dual,h,p,r,String(d)]);
    }
   }
  }
 }
 covered.push(out);count+=D.n;
}
assert(unseen.size===0,'unchecked sparse witness');
return {count,classes:covered.length,covered,carries,idImages,compares,idempot,comm};
}

const exact=g1Head14Exact(), graph=degreeOneNaturalCompanionQuartets(), D=g1Head14PhysicalOrbits(graph);
const negative=[{"rep":[1,2,12,4],"n":28,"raw":24,"sourceMax":16,"targetMax":24,"U":76,"c":[[16,-1],[54,-1],[73,-1],[20,1]]},{"rep":[1,2,12,5],"n":28,"raw":24,"sourceMax":26,"targetMax":28,"U":97,"c":[[47,-1],[88,1],[96,1],[84,-1],[14,-1],[9,1],[26,-1],[83,1],[89,1],[1,1],[6,1],[93,1]]},{"rep":[1,2,12,6],"n":28,"raw":24,"sourceMax":16,"targetMax":24,"U":76,"c":[[16,1],[54,1],[48,1],[20,1]]},{"rep":[1,2,12,7],"n":28,"raw":24,"sourceMax":26,"targetMax":28,"U":97,"c":[[17,1],[62,1],[93,1],[96,-1],[78,1],[23,1],[0,-1],[26,-1],[63,-1]]},{"rep":[1,3,12,5],"n":28,"raw":24,"sourceMax":24,"targetMax":28,"U":102,"c":[[93,1],[98,1],[60,-1],[27,-1],[100,1],[42,-1],[6,-1],[55,1],[29,1]]},{"rep":[1,6,8,2],"n":28,"raw":12,"sourceMax":26,"targetMax":28,"U":92,"c":[[28,1],[82,1],[0,1],[49,-1],[43,-1],[55,1],[9,1]]},{"rep":[1,6,8,3],"n":28,"raw":24,"sourceMax":27,"targetMax":28,"U":101,"c":[[79,1],[86,1],[0,1],[27,-1],[49,-1],[100,-1],[56,-1],[8,-1],[26,1]]},{"rep":[1,6,8,11],"n":28,"raw":12,"sourceMax":20,"targetMax":28,"U":88,"c":[[60,-1],[22,-1],[29,-1],[78,1],[84,-1]]}], positive=[{"rep":[1,2,4,9],"n4":[[50,6,1],[54,17,-1],[54,18,1],[56,68,-1],[59,68,-1],[60,80,-1],[60,81,1],[63,80,-1],[63,81,1]],"raw":24,"c":[[1,1],[45,1],[12,1],[34,-1]]}];
const rawToN=(E,C,c)=>E.rawQ4(C,c).flatMap((v,i)=>v.flatMap((x,j)=>{if((i/4|0)===(j/4|0))x-=BigInt(C.E[i/16|0].W[(i%16)/4|0].E[4][i%4][j%4]);return x?[[i,j,Number(x)]]:[]; }));
const rows=[];
for(const r of negative){
 const A=D.classes.find(a=>a.rep.join(',')===r.rep.join(','));
 if(A.nbad||A.n!==r.raw)throw Error('wrong raw scope of negative control');
 const C=exact.make(A.Qs.map(f=>graph.atlas(f.A)));
 const {m,n,D:D0,U}=C;
 if(m!==n||n!==r.n||U.length!==r.U)throw Error('incorrect Hom scope');
 const b=D0.flatMap((a,i)=>a.flatMap((x,j)=>x?[[i*n+j,x]]:[]));
 function lines(A,cols){
  const u=new Map();
  for(const [k,x]of A){const i=cols?k%n:k/n|0,j=cols?k/n|0:k%n;if(!u.has(i))u.set(i,new Map());u.get(i).set(j,x);}
  return [...u.values()];
 }
 const sr=exact.rref(lines(b,true).concat(U.flatMap(a=>lines(a.d,true))),m);
 const tr=exact.rref(lines(b,false).concat(U.flatMap(a=>lines(a.d,false))),n);
 if(sr.rank!==r.sourceMax||tr.rank!==r.targetMax||sr.out.length!==m-r.sourceMax)throw Error('incorrect marked common-kernel rank');
 const modes=[b,...U.map(a=>[...a.d])];
 for(const v of sr.out)for(const mode of modes){
  const img=Array(n).fill(0n);
  for(const [k,x]of mode)img[k%n]+=(v.get(k/n|0)??0n)*x;
  if(img.some(Boolean))throw Error('common input direction not killed');
 }
 const {rank,primitive}=exact.stats(D0,r.c,U);
 if(!primitive||rank!==sr.rank)throw Error('sharpness not achieved on literal restriction');
 rows.push({rep:r.rep,n4:rawToN(exact,C,r.c),corank:m-rank});
}
const V=g1Head14DirectVerify(graph,D,rows.concat(positive),exact);
if(rows.length!==8||negative.reduce((s,x)=>s+x.raw,0)!==168||V.compares!==56||V.count!==192)throw Error('wrong eight-class boundary/one class extension');
console.log(JSON.stringify({negative,positive:positive.map(({rep,raw})=>({rep,raw})),...V},null,2));
