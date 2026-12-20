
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
 const wasBad=q>=0&&effective.length===2;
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
  for(let j=0;j<i;j++)if(!(wasBad&&i===2&&j===0)&&R[i].some((v,k)=>{const a=ap(v,R[j]),b=ap(R[j][k],R[i]);return a.some((x,m)=>x!==b[m]);}))throw Error('not commuting');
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
 return {bad:wasBad,full:q,eff:effective.length,counter,ident,heads,compare,R,W};
}
return {atlas,native};
const seen=new Set(),histo={},carries=[0,0],ids=[0,0],ims=[0,0],scope={},reps=[];
let total=0,bad=0;
for(const a of L)for(const b of L)if(b!==a)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
 const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];
 for(const d of L)if(!Z.includes(d)){
  const A=[a,b,c,d],k=A.join(",");if(seen.has(k))continue;
  for(const u of S)seen.add([a^gp(A,u),b,c,d].join(","));
  total++;
  const got=atlas(A);
  if(got.bad){bad++;if(reps.length<5)reps.push(A);continue;}
  const ty=(got.full>=0?"full":"none")+":"+got.eff;scope[ty]=(scope[ty]??0)+1;
  for(let i=0;i<2;i++){carries[i]+=got.counter[i];ids[i]+=got.ident[i];ims[i]+=got.heads[i];}
  for(const [dual,l,rank,de]of got.compare){
   const k=[dual,l,rank,de].join(":");histo[k]=(histo[k]??0)+1;
  }
 }
}
if(seen.size!==20160||total!==5040)throw Error('wrong regular raw calibrated atlas');
return {total,bad,good:total-bad,scope,carries,ids,ims,reps,histo};
}


function graphQuartetOrbitClasses(grade,GG){
 const L=Array.from({length:15},(_,j)=>j+1),V=[0,1,2,4,8],S=[0,2,4,6],G1=[15],G2=[13,14,15],Fl=grade===1?G1:G2,
   gp=(A,l)=>A.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;},
   perm=v=>v.length?v.flatMap((x,j)=>perm(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const G=perm(V).map(v=>v.slice(1).map(x=>x^v[0])).filter(g=>Fl.every(l=>Fl.includes(gp(g,l))));
 const canon=f=>S.flatMap(s=>G.map(g=>[f[0]^gp(f,s),...f.slice(1)].map(a=>gp(g,a)).join(","))).sort()[0];
 const E=new Map();for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)E.set(V[i]^V[j],[i,j]);
 const seen=new Set(),bad=new Map(),good=new Map();
 for(const a of L)for(const b of L)if(a!==b)for(const c of L)if(c!==a&&c!==b&&c!==(a^b)){
  const Z=[0,a,b,a^b,c,c^a,c^b,a^b^c];for(const d of L)if(!Z.includes(d)){
   const f=[a,b,c,d],k=f.join(",");if(seen.has(k))continue;for(const s of S)seen.add([a^gp(f,s),b,c,d].join(","));
   const cx=GG.native(f),p=[0,...cx.ps[1]],z=S.map(s=>gp(f,1^s)),HH=z.map(v=>Fl.includes(v)),HF=z.map(v=>E.has(v)||Fl.includes(v)),
    eff=[2,4].filter(h=>{const r=E.get(gp(f,h));if(!r)return false;return new Set([0,...cx.ps[h]].filter((_,j)=>p[j]!==p[r[0]])).size>1;});
   function bal(A){return Number(A[0])+Number(A[3])===Number(A[1])+Number(A[2]);}
   const failure=grade===1?eff.length===2&&HH.some(Boolean):eff.length===2&&(!bal(HF)||!bal(HH)),c0=canon(f),M=failure?bad:good;
   (M.get(c0)??M.set(c0,[]).get(c0)).push(f);
  }
 }
 if(seen.size!==20160)throw Error('wrong raw atlas');
 return {grade,G:G.length,good:[...good].map(([k,v])=>[k,v[0],v.length]),bad:[...bad].map(([k,v])=>[k,v[0],v.length]),allBad:[...bad.values()].flat()};
}

function exceptionalGraphCoordinatePacket(graph,a0=[3,5,9,14]){
 const L=Array.from({length:15},(_,j)=>j+1),P=[3,5,7],H=[1,2,4],n=20;
 const z=n=>Array(n).fill(0),v=(n,f)=>Array.from({length:n},(_,j)=>f(j)),id=n=>v(n,i=>v(n,j=>+(i===j))),I=id(n);
 const dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],0);
 function ap(x,A){const u=z(A[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*A[i][j];return u;}
 const tr=A=>A[0].map((_,j)=>A.map(v=>v[j])),sub=(A,B)=>A.map((v,j)=>v.map((x,k)=>x-B[j][k]));
 const chart=graph.atlas(a0);if(!chart.bad)throw Error('wrong literal graph exception');
 const W=chart.W.map(T=>({d:4,P:T.P,Q:T.Q,A:T.A}));
 const labels=[1,3,5,7],C=labels.map(i=>({d:1,A:[i,14],P:Object.fromEntries(L.map(j=>[j,j===i||j===14?[[1]]:[]])),Q:Object.fromEntries(L.map(j=>[j,j===i||j===14?[]:[[1]]]))}));
 const W0=W.concat(C),offs=W0.map((_,j)=>W0.slice(0,j).reduce((a,v)=>a+v.d,0));
 const old1=chart.R[0],old2=chart.R[1],old4=chart.R[2],third=[0,1,2,3].find(j=>j!==chart.full&&j!==(chart.full^1)),roles=[chart.full,chart.full^1,third,third];
 function root(s){const r=W[s].P[4];if(r.length!==1)throw Error('helper q4 not literal active');return W.flatMap((_,j)=>s===j?r[0]:z(4));}
 const g0=root(chart.full),c0=g0.findIndex(x=>Math.abs(x)===1);
 const G=roles.map(s=>{
  const a=root(s),b=ap(a,old1),c=b[c0]*g0[c0];
  if(Math.abs(c)!==1||b.some((x,j)=>x!==c*g0[j]))throw Error('literal return not one transported active root');
  return a.map(x=>x*c);
 });
 if(G[0].some((x,j)=>x!==g0[j]))throw Error('wrong full-head normalization');
 const F=old1.map((v,i)=>{
  const a=ap(v,old4),b=ap(old4[i],old1),c=(b[c0]-a[c0])*g0[c0];
  if(b.some((x,j)=>x-a[j]!==c*g0[j]))throw Error('residual is not supported on one literal graph active line');
  return [c,0,0,0];
 });
 const q1=old1.map((w,j)=>w.concat(F[j])).concat(v(4,()=>z(16).concat([1,0,0,0]))),
   q2=old2.map(w=>w.concat(z(4))).concat(v(4,()=>z(20))),
   q4=old4.map(w=>w.concat(z(4))).concat(G.map(w=>w.concat(z(4)))),
   e4=old4.map(w=>w.concat(z(4))).concat(v(4,()=>z(20)));
 const Q=[q1,q2,q4],coordsCache=new Map();
 function coords(B,d){
  if(!B.length)return x=>[];
  const A=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
  for(let j=0;j<d;j++){let i=h;while(i<A.length&&Math.abs(A[i][j])!==1)i++;
   if(i===A.length){if(A.slice(h).some(a=>a[j]))throw Error('not primitive coordinate block');continue;}
   [A[h],A[i]]=[A[i],A[h]];if(A[h][j]===-1)A[h]=A[h].map(x=>-x);
   for(let z=0;z<A.length;z++)if(z!==h&&A[z][j]){const n=A[z][j];A[z]=A[z].map((x,k)=>x-n*A[h][k]);}
   h++;ps.push(j);
  }
  if(h!==B.length)throw Error('bad target coordinate dimension');
  const U=A.map(v=>v.slice(d));return x=>ap(ps.map(j=>x[j]),U);
 }
 function rank(R){
  const A=R.map(v=>v.map(BigInt));let h=0,primitive=true;if(!A.length)return {rank:0,primitive:true};
  const abs=x=>x<0n?-x:x;
  for(let j=0;j<A[0].length;j++){
   let i=h;while(i<A.length&&abs(A[i][j])!==1n)i++;
   if(i===A.length){i=h;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;primitive=false;}
   [A[h],A[i]]=[A[i],A[h]];const q=A[h][j];
   for(let z=h+1;z<A.length;z++){const c=A[z][j];if(c)for(let k=j;k<A[0].length;k++)A[z][k]=q*A[z][k]-c*A[h][k];}
   h++;
  }
  return {rank:h,primitive};
 }
 function det0(A){
  const n=A.length;if(A.some(v=>v.length!==n))throw Error('not square exact compare');
  const C=A.map(v=>v.map(BigInt));let d=1n,s=1n;
  for(let k=0;k<n-1;k++){
   let j=k;while(j<n&&!C[j][k])j++;
   if(j===n)return 0n;if(j!==k){[C[k],C[j]]=[C[j],C[k]];s=-s;}
   const q=C[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    const B=q*C[i][j]-C[i][k]*C[k][j];if(B%d)throw Error('not exact');C[i][j]=B/d;
   }for(let i=k+1;i<n;i++)C[i][k]=0n;d=q;
  }
  return s*C[n-1][n-1];
 }
 const aa=(i,v)=>W0.flatMap((_,j)=>i===j?v:z(W0[j].d));
 const s0=(v,i)=>v.slice(offs[i],offs[i]+W0[i].d);
 const comp=[],count=[],comp4=[];
 for(const dual of [false,true]){
  const ac=dual?"Q":"P",an=dual?"P":"Q",RR=dual?Q.map(A=>sub(I,tr(A))):Q;
  let marks=0,images=0,ids=0;
  for(let i=0;i<3;i++){
   const h=H[i],R=RR[i];
   for(const v of R)if(ap(v,R).some((y,k)=>y!==v[k]))throw Error('not idempotent');
   for(let j=0;j<i;j++)for(const [k,v]of R.entries())if(ap(v,RR[j]).some((y,l)=>y!==ap(RR[j][k],R)[l]))throw Error('not commuting');
   for(const v of R)for(const[j,B]of W0.entries())for(const w of B[an][h]){
    if(dot(s0(v,j),w))throw Error('not literal image');images++;}
   for(const [j,B]of W0.entries())for(const v of B[ac][h]){
    const x=aa(j,v);if(ap(x,R).some((y,k)=>y!==x[k]))throw Error('not fixed literal head');ids++;}
   for(const l of L)if(!(l&h))for(const[j,B]of W0.entries())for(const v of B[ac][l]){
    const z=ap(aa(j,v),R);for(const[k,C]of W0.entries())for(const w of C[an][l]){
     if(dot(s0(z,k),w))throw Error('not native real K carry');marks++;}}
   const co=W0.map(B=>coords(B[ac][h],B.d));
   const test=i===0?P:i===1?[3]:[5];
   for(const l of test){
    const U=W0.flatMap((B,j)=>B[ac][l].map(v=>{const y=ap(aa(j,v),R);return co.flatMap((c,k)=>c(s0(y,k)));}));
    const b=U[0].length,t=rank(U);if(!t.primitive)throw Error('nonprimitive actual image');
    if(i===0){const dd=det0(U);if(dd!==1n&&dd!==-1n)throw Error('not a complete exact partner unit');comp.push([dual,l,U.length,b,String(dd)]);}
    else comp4.push([dual,h,l,U.length,b,t.rank,t.primitive]);
   }
  }
  count.push([dual,marks,images,ids]);
 }
 const delta=rank(sub(q4,e4));
 if(delta.rank!==3||!delta.primitive)throw Error('wrong q4 change rank');
 return {W0,Q,offs,e4,frames:W.map(T=>T.A),masks:C.map(T=>T.A),F:F.flatMap((v,i)=>v[0]?[[i,v[0]]]:[]),G:G.map(v=>v.flatMap((x,j)=>x?[[j,x]]:[])),count,comp,comp4,delta};
}

function complementaryCoordinatePacket(graph,a=[3,5,9,14]){
 const base=exceptionalGraphCoordinatePacket(graph,a),L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],P=[3,5,7];
 const z=n=>Array(n).fill(0),v=(n,f)=>Array.from({length:n},(_,j)=>f(j)),id=n=>v(n,i=>v(n,j=>+(i===j))),I4=id(4),S=[1,3,5,7],V=[0,1,2,4,8];
 function ap(x,A){const u=z(A[0].length);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<u.length;j++)u[j]+=x[i]*A[i][j];return u;}
 const tr=A=>A[0].map((_,j)=>A.map(v=>v[j])),sub=(A,B)=>A.map((v,j)=>v.map((x,k)=>x-B[j][k])),dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],0);
 function scalar(b,dense){
  const W=S.map(t=>{
   const m=L.filter(j=>(j===t||j===b)!==dense);
   return {d:1,A:m,P:Object.fromEntries(L.map(j=>[j,m.includes(j)?[[1]]:[]])),Q:Object.fromEntries(L.map(j=>[j,m.includes(j)?[]:[[1]]]))};
  });
  const a=W.map(w=>+(w.P[1].length!==0)),k=a.reduce((s,x)=>s+x,0),own=a.flatMap((x,j)=>x?[j]:[]),rest=a.flatMap((x,j)=>x?[]:[j]);
  const Q=[W.map((_,j)=>W.map((_,i)=>a[j]?+(i===j):k===1||k===3?a[i]:k===2?+(i===own[rest.indexOf(j)]):0)),
   W.map((w,j)=>v(4,i=>i===j?w.P[2].length:0)),W.map((w,j)=>v(4,i=>i===j?w.P[4].length:0))];
  return {W,Q};
 }
 const scalarDonors=[scalar(14,true),scalar(2,true),scalar(2,true),scalar(4,false),scalar(6,false),scalar(12,false)];
 const pack=[{W:base.W0,Q:base.Q},...scalarDonors],W=pack.flatMap(B=>B.W),
  offs=W.map((_,j)=>W.slice(0,j).reduce((a,v)=>a+v.d,0)),n=W.reduce((s,B)=>s+B.d,0),I=id(n);
 if(n!==44)throw Error('wrong literal mixed complement rank');
 const sizes=pack.map(B=>B.Q[0].length),packOff=pack.map((_,j)=>sizes.slice(0,j).reduce((s,a)=>s+a,0));
 const Q=H.map((_,i)=>pack.flatMap((B,j)=>B.Q[i].map(v=>pack.flatMap((_,k)=>j===k?v:z(sizes[k])))));
 const e4=Q[2].map(v=>[...v]),e4natural=e4.map((v,i)=>v.map((x,j)=>i<20&&j<20?base.e4[i][j]:x)); // e4 keeps original rank-three graph/coordinate change
 const headFull=base.W0.slice(0,4).findIndex(B=>B.P[1].length===4),
  partnerFull=base.W0.slice(0,4).findIndex(B=>B.P[5].length===4);
 if(headFull<0||partnerFull<0||partnerFull!==(headFull^2))throw Error('not the actual exceptional head/partner full slots');
 const plusRoot=base.W0[headFull].P[2][0],plusC=plusRoot.findIndex(x=>Math.abs(x)===1);
 const bRoot=base.W0[partnerFull].P[1][0],bC=bRoot.findIndex(x=>Math.abs(x)===1);
 const hs=graph.native(base.W0[partnerFull].A),phi=[0,...hs.ps[4]],fib=[0,1].map(r=>V.flatMap((_,j)=>phi[j]===r?[j]:[])),
   small=fib.find(v=>v.length===2),l4=base.W0[partnerFull].A[2],edge4=[];
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)if((V[i]^V[j])===l4)edge4.push(i,j);
 const spur=small.find(i=>!edge4.includes(i));if(edge4.length!==2||spur===undefined)throw Error('wrong literal small K4 fiber');
 const psi_a=v(4,j=>+(j+1===spur)-(+(spur===0)));
 const Fp=v(20,i=>ap(ap(id(20)[i],base.Q[1]),base.Q[0])[4*headFull+plusC]*plusRoot[plusC]);
 const Fb=v(20,i=>base.Q[0][i][4*partnerFull+bC]*bRoot[bC]);
 const Fa=v(20,i=>(i/4|0)===partnerFull?psi_a[i%4]:0),Fc=v(20,i=>+(i===18));
 const negVec=[1,-1,-1,-1],uDst=j=>v(4,k=>+(j===k)-(+(k===0)));
 function write(y,f,t){for(let i=0;i<f.length;i++)if(f[i])for(let j=0;j<y.length;j++)Q[2][i][packOff[t]+j]+=f[i]*y[j];}
 write(I4[2],Fp,1);write(I4[2],Fb,2);write(negVec,Fa,3);write(uDst(1),Fc,4);
 Q[2][packOff[5]+2][packOff[4]+3]++;Q[2][packOff[5]+2][packOff[4]]--;
 Q[2][packOff[6]+2][packOff[4]+2]++;Q[2][packOff[6]+2][packOff[4]]--;
 function coords(B,d){
  if(!B.length)return x=>[];
  const A=B.map((v,j)=>v.concat(B.map((_,k)=>+(j===k))));let h=0,ps=[];
  for(let j=0;j<d;j++){let i=h;while(i<A.length&&Math.abs(A[i][j])!==1)i++;
   if(i===A.length){if(A.slice(h).some(a=>a[j]))throw Error('not primitive coordinate block');continue;}
   [A[h],A[i]]=[A[i],A[h]];if(A[h][j]===-1)A[h]=A[h].map(x=>-x);
   for(let z=0;z<A.length;z++)if(z!==h&&A[z][j]){const n=A[z][j];A[z]=A[z].map((x,k)=>x-n*A[h][k]);}
   h++;ps.push(j);
  }
  if(h!==B.length)throw Error('bad target coordinate dimension');
  const U=A.map(v=>v.slice(d));return x=>ap(ps.map(j=>x[j]),U);
 }
 function rank(R){
  const A=R.map(v=>v.map(BigInt));let h=0,primitive=true;if(!A.length)return {rank:0,primitive:true};
  const abs=x=>x<0n?-x:x;
  for(let j=0;j<A[0].length;j++){
   let i=h;while(i<A.length&&abs(A[i][j])!==1n)i++;
   if(i===A.length){i=h;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;primitive=false;}
   [A[h],A[i]]=[A[i],A[h]];const q=A[h][j];
   for(let z=h+1;z<A.length;z++){const c=A[z][j];if(c)for(let k=j;k<A[0].length;k++)A[z][k]=q*A[z][k]-c*A[h][k];}
   h++;
  }
  return {rank:h,primitive};
 }
 function det0(A){
  const n=A.length;if(A.some(v=>v.length!==n))throw Error('not square exact compare');
  const C=A.map(v=>v.map(BigInt));let d=1n,s=1n;
  for(let k=0;k<n-1;k++){
   let j=k;while(j<n&&!C[j][k])j++;
   if(j===n)return 0n;if(j!==k){[C[k],C[j]]=[C[j],C[k]];s=-s;}
   const q=C[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
    const B=q*C[i][j]-C[i][k]*C[k][j];if(B%d)throw Error('not exact');C[i][j]=B/d;
   }for(let i=k+1;i<n;i++)C[i][k]=0n;d=q;
  }
  return s*C[n-1][n-1];
 }
 const aa=(i,v)=>W.flatMap((B,j)=>i===j?v:z(B.d)),s0=(v,i)=>v.slice(offs[i],offs[i]+W[i].d);
 const comp=[],count=[],comp2=[];
 for(const dual of [false,true]){
  const ac=dual?"Q":"P",an=dual?"P":"Q",RR=dual?Q.map(A=>sub(I,tr(A))):Q;
  let marks=0,images=0,ids=0;
  for(let i=0;i<3;i++){
   const h=H[i],R=RR[i];
   for(const v of R)if(ap(v,R).some((y,k)=>y!==v[k]))throw Error('not idempotent');
   for(let j=0;j<i;j++)for(const [k,v]of R.entries())if(ap(v,RR[j]).some((y,l)=>y!==ap(RR[j][k],R)[l]))throw Error('not commuting');
   for(const v of R)for(const[j,B]of W.entries())for(const w of B[an][h]){
    if(dot(s0(v,j),w))throw Error('not literal image');images++;}
   for(const [j,B]of W.entries())for(const v of B[ac][h]){
    const x=aa(j,v);if(ap(x,R).some((y,k)=>y!==x[k]))throw Error('not fixed literal head');ids++;}
   for(const l of L)if(!(l&h))for(const[j,B]of W.entries())for(const v of B[ac][l]){
    const z=ap(aa(j,v),R);for(const[k,C]of W.entries())for(const w of C[an][l]){
     if(dot(s0(z,k),w))throw Error('not native real K carry: '+[dual,h,l,j,k]);marks++;}}
   const co=W.map(B=>coords(B[ac][h],B.d));
   const test=i===0?P:i===1?[3]:[5];
   for(const l of test){
    const U=W.flatMap((B,j)=>B[ac][l].map(v=>{const y=ap(aa(j,v),R);return co.flatMap((c,k)=>c(s0(y,k)));}));
    const b=U[0].length,t=rank(U);if(!t.primitive)throw Error('nonprimitive actual image');
    if(i===0||i===2){const dd=det0(U);if(dd!==1n&&dd!==-1n)throw Error('not a complete exact partner unit for physical head '+h);comp.push([dual,h,l,U.length,b,String(dd)]);}
    else comp2.push([dual,h,l,U.length,b,t.rank,t.primitive]);
   }
  }
  count.push([dual,marks,images,ids]);
 }
 return {W,Q,frames:base.frames,masks:scalarDonors.map(B=>B.W.map(w=>w.A)),comp,comp2,count,deltaAfterPrimary:rank(sub(Q[2],e4)),deltaTotal:rank(sub(Q[2],e4natural)),fp:Fp,fb:Fb,fa:Fa,fc:Fc,partnerFull,headFull};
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

function g1ResidualScalarPorts(rootRaw,exact){
const Z=0n,O=1n,L=Array.from({length:15},(_,j)=>j+1),H4=L.filter(l=>!(l&4)),T=[0,2,4,6];
const v=(n,f)=>Array.from({length:n},(_,j)=>f(j)),z=n=>Array(n).fill(Z),I=n=>v(n,i=>v(n,j=>BigInt(i===j))),tr=M=>M[0].map((_,j)=>M.map(v=>v[j]));
const dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],Z);
const ap=(u,A)=>u.flatMap((x,j)=>x?[[j,x]]:[]).reduce((a,[j,x])=>a.map((y,k)=>y+x*A[j][k]),z(A[0].length));
const sp=u=>new Map(u.flatMap((x,i)=>x?[[i,x]]:[]));
const comp=A=>tr(A).map((u,i)=>u.map((x,j)=>BigInt(i===j)-x));
const off=(A,k)=>A.map((_,j)=>A.slice(0,j).reduce((a,x)=>a+x[k],0));
function plus(M,k,x){const a=(M.get(k)??Z)+x;a?M.set(k,a):M.delete(k);}
function mask(V){return V.reduce((u,l)=>u|(1<<(l-1)),0);}
const yes=(m,l)=>!!(m&(1<<(l-1)));
const switch1=(l,t)=>l&1?l^t:l;
const shear=(m,t)=>mask(L.filter(l=>yes(m,switch1(l,t))));
const catalog=new Set([0,32767]);
for(const i of L)for(const j of L)if(i<j){
 const m=mask([i,j]);catalog.add(m);catalog.add(m^32767);
 const s=mask([i,j,i^j]);catalog.add(s);catalog.add(s^32767);
}
const all=[];
for(const m of [...catalog].sort((a,b)=>a-b)){
 const M0=[...new Set(T.map(t=>shear(m,t)))];if(M0[0]!==Math.min(...M0))continue;const ys=m=>L.filter(l=>yes(m,l)); const Ms=M0.sort((a,b)=>{const A=ys(a),B=ys(b);for(let j=0;j<A.length&&j<B.length;j++)if(A[j]!==B[j])return A[j]-B[j];return A.length-B.length;});
 const occ=Ms.map(m=>yes(m,1)),a=occ.flatMap((z,i)=>z?[i]:[]),b=occ.flatMap((z,i)=>z?[]:[i]);
 const q1=Ms.map((m,i)=>Ms.map((u,j)=>BigInt(occ[i]?i===j: a.length===1||a.length===3?occ[j]:a.length===2?j===a[b.indexOf(i)]:false)));
 all.push({Ms,q1});
}
function target(B,dual){
 const n=B.W.reduce((s,F)=>s+F.d,0),R=B.Q.map(M=>M.map(a=>a.map(BigInt))).map(M=>dual?comp(M):M),offset=off(B.W,"d"),ac=dual?"Q":"P",an=dual?"P":"Q",e=[R[0],R[1],R[2]],f=R[0].map(u=>[...sp(u)]),W=B.W;
 return {n,W,offset,ac,an,e,f};
}
function allowed(m,F,T,j){
 const d=F.d,a=T.offset[j],c=T.ac,b=T.an;
 if(yes(m,4))return [];
 const x4=F[c][4].map(v=>v.map(BigInt));if(!x4.length)return [];
 const e2=T.e[1].slice(a,a+d).map(u=>u.slice(a,a+d)),s2=BigInt(yes(m,2));
 const rows=[];
 for(const l of H4)if(yes(m,l))for(const y of F[b][l])rows.push(x4.map(x=>dot(x,y.map(BigInt))));
 for(let k=0;k<d;k++)rows.push(x4.map(x=>ap(x,e2)[k]-s2*x[k]));
 return exact.rref(rows.map(sp),x4.length).out.map(t=>[...t].reduce((v,[i,x])=>v.map((y,j)=>y+x*x4[i][j]),z(d)));
}
function incoming(S,T){
 const m=S.Ms.length,n=T.n,B=[],A=new Map();
 const c=tr(S.q1).map(u=>[...sp(u)]);
 for(let i=0;i<m;i++)for(let j=0;j<T.W.length;j++)for(const u of allowed(S.Ms[i],T.W[j],T,j)){
  const s=B.length,M=sp(u),w=new Map([...M].map(([k,x])=>[i*n+T.offset[j]+k,x]));
  for(const [k,x]of M){
   const b=T.offset[j]+k;
   for(const [a,y]of c[i]){const k=a*n+b;if(!A.has(k))A.set(k,new Map());plus(A.get(k),s,x*y);}
   for(const [a,y]of T.f[b]){const k=i*n+a;if(!A.has(k))A.set(k,new Map());plus(A.get(k),s,-x*y);}
  }
  B.push(w);
 }
 const ker=exact.rref(A.values(),B.length).out;
 return ker.map(u=>{const a=new Map();for(const[i,x]of u)for(const[k,y]of B[i])plus(a,k,x*y);return a;});
}
function Isect(F,i,j,c,b){
 const P=F[c][i].map(u=>u.map(BigInt)),Q=F[b][j].map(u=>u.map(BigInt));
 return exact.rref(Q.map(v=>sp(P.map(u=>dot(u,v)))),P.length).out.map(m=>[...m].reduce((u,[i,x])=>u.map((y,k)=>y+x*P[i][k]),z(F.d)));
}
function old(T,l){
 return T.W.flatMap((F,j)=>Isect(F,5,l,T.ac,T.an).map(u=>ap(T.e[2][0].map((_,k)=>k>=T.offset[j]&&k<T.offset[j]+F.d?u[k-T.offset[j]]:Z),T.e[2])));
}
function images(S,T,P,l){
 return P.flatMap(M=>S.Ms.flatMap((m,i)=>{
  if(!(yes(m,5)&&yes(m,l)))return [];
  const u=new Map([...M].filter(([k,x])=>(k/T.n|0)===i).map(([k,x])=>[k%T.n,x]));
  return u.size?[{i,m,u}]:[];
 }));
}
return {all,target,incoming,old,images,sp,mask,yes,Isect};
}

function contaminatedHData(R) {
 const L=Array.from({length:15},(_,j)=>j+1),H=[],S=[0,2,4,6],g=(A,l)=>A.reduce((z,x,j)=>z^((l&(1<<j))?x:0),0),a=[3,5,9,14],seen=new Set(),rows=[];
 for(const u of [1,4,5])for(const v of [1,4,5])if(u!==v)for(const e of [0,2])for(const f of [0,2])H.push([u^e,2,v^f,8]);
 const A=H.map(k=>k.map(j=>g(a,j))).sort((a,b)=>{for(let i=0;i<4;i++)if(a[i]!==b[i])return a[i]-b[i];return 0;});
 for(const b of A){if(seen.has(b.join()))continue;const q=R.atlas(b),F=S.map(t=>[b[0]^g(b,t),...b.slice(1)]);F.forEach(f=>seen.add(f.join()));rows.push({b,bad:q.bad,q});}
 if(rows.length!==6||rows.filter(q=>q.bad).length!==2)throw Error('wrong genuine contaminated raw packet');
 const blocks=rows.map(({b,bad,q})=>{if(bad){const x=complementaryCoordinatePacket(R,b);return {W:x.W,Q:x.Q};}return{W:q.W.map(w=>({...w,d:4})),Q:q.R};});
 const mask=A=>A.reduce((z,x)=>z|(1<<(x-1)),0),bit=(m,x)=>!!(m&(1<<(x-1))),labels=m=>L.filter(l=>bit(m,l));
 const solo=new Map();for(const [a,dual]of [[14,0],[14,1],[2,1],[2,1],[4,0],[6,0],[12,0]])for(const x of [1,3,5,7]){
  const m=mask([a,x])^(dual?32767:0);solo.set(m,(solo.get(m)??0)+1);
 }
 const shell=new Map();for(const [m,w]of solo)for(const t of H){
  const n=mask(labels(m).map(x=>g(t,x)));shell.set(n,Math.max(shell.get(n)??0,w));
 }
 if(shell.size!==66||[...shell.values()].reduce((s,x)=>s+x,0)!==72)throw Error('wrong same-sign scalar shell');
 const added=new Map([...shell].map(([m,w])=>[m,2*(w-(solo.get(m)??0))]).filter(([m,w])=>w>0)),handled=new Set();
 const scalar=[];
 for(const [m,c]of added){if(handled.has(m))continue;const orb=[...new Set(S.map(t=>mask(labels(m).map(x=>x&1?x^t:x))))].sort((a,b)=>a-b);
  if(orb.some(n=>added.get(n)!==c))throw Error('new scalar orbit weight not uniform');
  orb.forEach(n=>handled.add(n));
  const W=orb.map(m=>({d:1,P:Object.fromEntries(L.map(l=>[l,bit(m,l)?[[1]]:[]])),Q:Object.fromEntries(L.map(l=>[l,bit(m,l)?[]:[[1]]]))}));
  const V=orb.map(m=>bit(m,1)),a=V.flatMap((v,j)=>v?[j]:[]),b=V.flatMap((v,j)=>v?[]:[j]);
  const Q=[orb.map((m,i)=>orb.map((_,j)=>Number(V[i]?i===j:a.length===1||a.length===3?V[j]:a.length===2?j===a[b.indexOf(i)]:false))),
           ...[2,4].map(h=>orb.map((m,i)=>orb.map((_,j)=>Number(i===j&&bit(m,h)))))];
  for(let i=0;i<c;i++)scalar.push({W,Q});
 }
 blocks.push(...scalar);
 const n=blocks.reduce((s,G)=>s+G.Q[0].length,0),W=blocks.flatMap(g=>g.W),os=blocks.map((_,j)=>blocks.slice(0,j).reduce((s,x)=>s+x.Q[0].length,0)),idx=Array(n);for(const[G,j]of blocks.map((g,j)=>[g,j]))for(let k=0;k<G.Q[0].length;k++)idx[os[j]+k]=j;
 if(n!==240||blocks.slice(6).reduce((s,b)=>s+b.W.length,0)!==88)throw Error('wrong genuine same-sign local completion size');
 const Q=[0,1,2].map(h=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>idx[i]===idx[j]?BigInt(blocks[idx[i]].Q[h][i-os[idx[i]]][j-os[idx[j]]]):0n)));
 return {n,W,Q,blocks,os,rows:rows.map(x=>[x.b,x.bad]),masks:[...shell],rawScalar:scalar.length};
}
const finalModes=[[-1,[[239,118,1],[238,118,1]]],[1,[[227,30,1]]],[-1,[[159,26,1],[158,26,1],[157,26,1],[156,26,1]]],[-1,[[211,207,1]]],[-1,[[214,22,1]]],[1,[[213,114,1]]],[-1,[[72,203,1],[71,203,-1],[70,203,-1],[64,203,-1],[63,203,1],[62,203,1]]],[-1,[[226,122,1]]],[-1,[[210,194,1]]],[-1,[[208,189,1]]],[-1,[[212,185,1]]],[-1,[[153,173,1]]],[1,[[139,169,1],[138,169,1],[137,169,1],[136,169,1]]],[-1,[[209,22,1]]],[-1,[[214,198,1]]],[-1,[[233,33,1],[232,32,1]]],[-1,[[42,76,1]]],[-1,[[235,125,1],[234,124,1]]],[-1,[[134,80,1]]],[-1,[[237,32,1],[236,33,1]]],[-1,[[18,84,1]]],[-1,[[163,118,1],[162,118,1],[161,118,1],[160,118,1]]],[-1,[[239,124,1],[238,125,1]]],[-1,[[110,88,1]]]];

const finalQ2=[[-1,[[75,21,1],[73,21,1],[71,21,1],[69,21,1],[66,21,1],[64,21,1],[65,21,1],[62,21,1],[60,21,1],[61,21,1]]],[1,[[117,113,1],[116,113,1]]],[1,[[109,187,1],[109,186,-1],[109,185,-1],[109,184,-1],[102,212,1],[101,212,1],[100,212,1],[103,187,-1],[101,187,-1],[103,186,1],[101,186,1],[103,185,1],[102,185,1],[100,185,1],[101,185,2],[103,184,1],[101,184,1]]],[-1,[[235,200,1],[234,200,1],[163,200,-1],[162,200,-1],[161,200,-1],[160,200,-1],[127,200,-1],[126,200,-1],[125,200,-1],[124,200,-1],[118,200,1],[116,200,1],[98,200,-1],[96,200,-1],[97,200,-1]]],[-1,[[119,204,1],[116,204,1]]],[-1,[[237,190,1],[236,190,1],[233,190,1],[232,190,1],[35,190,-1],[34,190,-1],[33,190,-1],[32,190,-1]]],[1,[[239,193,1],[238,193,1],[235,193,1],[234,193,1],[127,193,-1],[126,193,-1],[125,193,-1],[124,193,-1]]],[-1,[[17,199,1],[17,198,1],[17,197,1],[17,196,-1],[11,214,-1],[10,214,-1],[8,214,-1],[11,209,1],[10,209,1],[8,209,1],[11,199,-1],[9,199,-1],[11,198,-2],[10,198,-1],[9,198,-1],[8,198,-1],[11,197,-1],[9,197,-1],[11,196,1],[9,196,1]]]];
const R=degreeOneNaturalCompanionQuartets(),E=g1Head14Exact(),D=contaminatedHData(R), n=D.n,L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],Z=0n,O=1n;
const I=(n)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
const J=I(n), tr=M=>M[0].map((_,j)=>M.map(v=>v[j])), z=n=>Array(n).fill(Z),sp=u=>u.flatMap((x,j)=>x?[[j,x]]:[]);
const off=D.W.map((_,j)=>D.W.slice(0,j).reduce((a,v)=>a+v.d,0));
const ar=(o,u)=>J[0].map((_,j)=>j>=o&&j<o+u.length?BigInt(u[j-o]):Z);
const ops=(u,As)=>{const a=z(As.length);for(let i=0;i<u.length;i++)if(u[i])for(const[j,x]of As[i])a[j]+=u[i]*x;return a;};
const subtract=(U,V)=>U.map((v,i)=>v.map((x,j)=>x-V[i][j]));
const dualise=(Q)=>Q.map(M=>subtract(J,tr(M)));
const assert=(x,s)=>{if(!x)throw Error(s);};
const Q=D.Q.map(B=>B.map(u=>[...u]));
const a4=[[168,77,1],[168,76,-1],[172,91,1],[172,88,-1]];
const b4=[[96,168,1],[97,168,1],[98,168,1],[99,168,1],[4,172,1],[5,172,1],[6,172,1],[7,172,1],[99,78,1],[99,77,-1],[98,78,1],[98,76,-1],[6,90,1],[6,88,-1],[5,91,-1],[5,90,1]];
for(const[i,j,x]of a4)Q[0][i][j]+=BigInt(x);
for(const[i,j,x]of b4)Q[2][i][j]+=BigInt(x);
for(const [a,M]of finalModes)for(const[i,j,x]of M)Q[2][i][j]+=BigInt(a*x);
for(const [a,M]of finalQ2)for(const[i,j,x]of M)Q[1][i][j]+=BigInt(a*x);
/* Actual simultaneous upper-unitriangular conjugation: row maps T=1+F. */
const newRelay=[[7,85,1],[6,85,1],[5,85,1],[4,85,1],[6,86,-1],[6,84,1],[5,87,-1],[5,84,1],[73,118,1],[69,118,1],[65,118,1],[61,118,1],[233,125,1],[232,124,1],[110,168,1],[110,77,-1],[235,87,1],[235,84,-1],[234,87,1],[234,86,-1],[134,88,1],[167,78,1],[167,77,-1],[166,77,-1],[166,76,1],[165,79,-1],[164,168,-1],[99,83,1],[98,83,1],[97,83,1],[96,83,1],[99,81,-1],[99,80,1],[98,82,-1],[98,80,1],[163,91,1],[163,90,-1],[162,91,1],[162,88,-1],[161,89,1],[160,172,1]];
const F=Array.from({length:n},()=>z(n));
for(const [i,j,x]of newRelay)F[i][j]+=BigInt(x);
const old2=Q[1],old4=Q[2],SM=[...Q,F].map(M=>M.map(sp)), equal=(a,b)=>a.every((x,j)=>x===b[j]), isZero=a=>a.every(x=>!x);
for(let i=0;i<n;i++){
 assert(isZero(ops(F[i],SM[3])),'relay not square zero');
 assert(equal(ops(F[i],SM[2]),F[i])&&isZero(ops(old4[i],SM[3])),'relay not own-strict fourth head');
 assert(equal(ops(F[i],SM[0]),ops(Q[0][i],SM[3])),'relay fails fixed first-head commutation');
 assert(isZero(ops(ops(F[i],SM[1]),SM[3])),'nonzero conjugation quadratic');
}
let q2Changes=0;
Q[1]=old2.map((u,i)=>{const a=ops(F[i],SM[1]),b=ops(u,SM[3]);return u.map((x,j)=>{if(a[j]!==b[j])q2Changes++;return x+a[j]-b[j];});});
Q[2]=old4.map((u,i)=>u.map((x,j)=>x+F[i][j]));
const relayCarry=l=>{
 const ann=D.W.flatMap((w,j)=>w.Q[l].map(v=>sp(ar(off[j],v))));
 return D.W.every((w,j)=>w.P[l].every(v=>{
  const y=ops(ar(off[j],v),SM[3]);return ann.every(a=>a.reduce((s,[k,x])=>s+x*y[k],Z)===Z);
 }));
};
for(const l of [...L.filter(l=>!(l&4)),4])assert(relayCarry(l),'relay misses actual carried K4 or X4');
assert(relayCarry(3)&&relayCarry(2)&&!relayCarry(5),'wrong intended transport: preserves P3/X2, not P5');

function det(A){
 const n=A.length;if(!n)return O;if(A.some(v=>v.length!==n))throw Error('not square');
 let s=O,d=O;const M=A.map(v=>[...v]);for(let k=0;k<n-1;k++){
  let h=k;while(h<n&&!M[h][k])h++;
  if(h===n)return Z;
  if(h!==k){[M[k],M[h]]=[M[h],M[k]];s=-s;}
  const p=M[k][k];for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const x=p*M[i][j]-M[i][k]*M[k][j];assert(x%d===Z,'nonexact Bareiss');M[i][j]=x/d;
  }
  for(let i=k+1;i<n;i++)M[i][k]=Z;d=p;
 }
 return s*M[n-1][n-1];
}
function coordinates(B,d) {
 if(!B.length)return _=>[];
 const r=B.length,B0=B.map(v=>v.map(BigInt));
 function choose(k,t){return t===0?[[]]:Array.from({length:d-k},(_,i)=>i+k).flatMap(i=>choose(i+1,t-1).map(z=>[i,...z]));}
 for(const T of choose(0,r)){
  const C=tr(B0.map(v=>T.map(t=>v[t]))),de=det(C);
  if(de===O||de===-O)return v=>{
   const w=Array.from({length:r},(_,j)=>det(C.map((r,i)=>r.map((x,k)=>k===j?v[T[i]]:x)))/de);
   assert(v.every((x,i)=>x===w.reduce((s,z,k)=>s+z*B0[k][i],Z)),'not in actual target lattice');
   return w;
  };
 }
 throw Error('mark basis is not primitive');
}
const report=[];
for(const [dual,A]of [[0,Q],[1,dualise(Q)]]){
 const ac=dual?"Q":"P",an=dual?"P":"Q",S=A.map(M=>M.map(sp)), Aold=dual?dualise(D.Q):D.Q;
 const mark=l=>D.W.flatMap((v,j)=>v[ac][l].map(x=>ar(off[j],x))),ann=l=>D.W.flatMap((v,j)=>v[an][l].map(x=>ar(off[j],x))).map(sp);
 let carries=0;const units=[],ranks=[];
 for(let h0=0;h0<3;h0++){
  const h=H[h0],M=A[h0],Q=S[h0],C=ann(h);
  for(const u of M){
   assert(ops(u,Q).every((x,j)=>x===u[j]),'not idempotent');
   for(const v of C)assert(v.reduce((z,[k,x])=>z+x*u[k],Z)===Z,'not actual image');
  }
  for(const u of mark(h))assert(ops(u,Q).every((x,j)=>x===u[j]),'not actual identity');
  for(let j=0;j<h0;j++)for(const [k,u]of M.entries())assert(ops(u,S[j]).every((x,v)=>x===ops(A[j][k],Q)[v]),'not actual commutation');
  for(const l of L)if(!(l&h)){
   const F=ann(l);
   for(const u of mark(l)){
    const y=ops(u,Q);for(const v of F){assert(v.reduce((z,[k,x])=>z+x*y[k],Z)===Z,'not actual carry');carries++;}
   }
  }
  for(const p of h===1?[3,5,7]:h===2?[3]:[5]){
   const H=D.W.map(w=>coordinates(w[ac][h],w.d)), old=Aold[h0].map(sp), source=mark(p);
   const comp=({v,w})=>source.map(u=>{const y=ops(u,v);return H.flatMap((C,j)=>C(y.slice(off[j],off[j]+D.W[j].d)));});
   const R=comp({v:Q}),R0=comp({v:old}),r=mark(h).length;
   if(h===1){const d=det(R);assert(d===O||d===-O,'lost actual full q1 unit');units.push([h,p,r,String(d)]);}
   else{
    const x=E.primitiveStats(R),y=E.primitiveStats(R0);
    if(h===2){assert(R.length===(dual?128:112)&&r===(dual?168:72)&&x.rank===(dual?128:72)&&x.primitive&&y.rank===(dual?120:64),'wrong full primitive rectangular second-head image');}
    if(h===4){assert(R.length===r&&r===(dual?128:112)&&x.rank===(dual?122:106)&&x.primitive&&y.rank===(dual?102:86),'wrong exact primitive fourth-head growth');}
    ranks.push([h,p,R.length,r,y.rank,x.rank,x.primitive]);
   }
  }
 }
 report.push({dual,carries,units,ranks});
}
// Exactly twelve distinct native H cosets; all 24 old exceptional quartets occur once.
const V=[1,2,4,8],S=[0,2,4,6],p=v=>v.length?v.flatMap((x,j)=>p(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
const obs=p(V),gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),left=(f,A)=>A.map(x=>gp(f,x));
const key=A=>A.map(u=>u.join(",")).sort().join("|"),four=A=>S.map(s=>[A[0]^gp(A,s),...A.slice(1)]);
const good=D.rows.flatMap(([b,bad])=>four(b)),bad=D.rows.filter(([,b])=>b).map(([a])=>four(a));
const cosets=new Set(),covered=new Set(),usedRaw=new Set(),old=graphQuartetOrbitClasses(1,R).allBad.map(b=>key(four(b)));
for(const f of obs){
 const A=good.map(r=>left(f,r)),u=key(A);
 if(cosets.has(u))continue;cosets.add(u);A.forEach(r=>usedRaw.add(r.join(",")));
 for(const b of bad){const k=key(b.map(x=>left(f,x)));if(covered.has(k)||!old.includes(k))throw Error('wrong authentic old exceptional coset allocation');covered.add(k);}
}
assert(cosets.size===12&&covered.size===24&&usedRaw.size===288,'wrong literal H packing');
const sc=new Map(D.masks);const scalar=D.masks.reduce((s,[_m,x])=>s+x,0),pc=Array.from(sc.keys()).map(x=>[x,(sc.get(x)??0)+(sc.get(x^32767)??0)]);
assert(scalar===72&&pc.every(([x,v])=>v*28541<=58200),'wrong original assembled signed mask budget');
console.log(JSON.stringify({rank:n,relaySupport:newRelay.length,q2Changes,report,rawHCosets:cosets.size,rawGraph:usedRaw.size,scalarPerSignInLambda:scalar},null,2));
