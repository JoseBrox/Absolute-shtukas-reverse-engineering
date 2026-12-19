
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


const R=degreeOneNaturalCompanionQuartets(), atlas=graphQuartetOrbitClasses(1,R),
out=atlas.allBad.map(a=>[a,complementaryCoordinatePacket(R,a)]);
if(out.length!==24)throw Error('wrong original exception count');
const carried=[1,2,3,8,9,10,11], paired=[1,8,9], target=[[[8,11],[4,4],[8,11],[9,12],[10,12],[9,12],[9,12]],[[12,15],[20,20],[12,15],[21,24],[19,21],[21,24],[18,21]]];
const sectorTable=[[[[2,6],[3,8]],[[3,6],[4,8]],[[3,7],[4,8]]],[[[10,2],[12,3]],[[18,3],[20,4]],[[16,3],[17,4]]]];
function rk(A,p){
 if(!A.length)return 0;
 const mod=p?(t=>((t%p)+p)%p):(t=>t);let U=A.map(a=>a.map(x=>mod(BigInt(x)))),i=0,n=A[0].length;
 for(let j=0;j<n;j++){let s=U.findIndex((a,k)=>k>=i&&a[j]);if(s<0)continue;[U[i],U[s]]=[U[s],U[i]];
  let q=U[i][j];for(let z=i+1;z<U.length;z++){let k=U[z][j];if(k)U[z]=U[z].map((x,t)=>mod(q*x-k*U[i][t]));}i++;
 }
 return i;
}
const sample=[];
for(const [f,B]of out)for(const p of [0n,2n,3n,5n,7n])for(const dual of [0,1]){
 const data=[],sectors=[],ac=dual?'Q':'P';
 for(const l of carried){
  let s=0,t=0;
  for(const C of B.W){const A=C[ac],P=A[5],X=A[4],L=A[l];
   s+=rk(P,p)+rk(L,p)-rk([...P,...L],p);
   t+=rk(X,p)+rk(L,p)-rk([...X,...L],p);
  }
  data.push([s,t]);
 }
 // Compare A2 independently from rows to catch an omitted K4 mark.
 if(JSON.stringify(data)!==JSON.stringify(target[dual]))throw Error('wrong original marked intersection dimensions '+[f,p,dual,JSON.stringify(data)]);
 for(const l of paired){
  let s=[0,0],t=[0,0],o=0;
  for(const C of B.W){const A=C[ac],d=C.d;const E=Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>dual?+(i===j)-B.Q[1][o+j][o+i]:B.Q[1][o+i][o+j]));
   for(let i=0;i<d;i++)for(let j=0;j<B.Q[1][0].length;j++)if((j<o||j>=o+d)&&B.Q[1][o+i][j])throw Error('q2 is not literally chartwise');
   o+=d;
   for(const sign of [0,1]){
    const F=sign?E.map((v,i)=>v.map((x,j)=>+(i===j)-x)):E,proj=v=>F[0].map((_,j)=>v.reduce((z,x,i)=>z+x*F[i][j],0));
    const P=A[5].map(proj),X=A[4].map(proj),L=A[l].map(proj);
    s[sign]+=rk(P,p)+rk(L,p)-rk([...P,...L],p);t[sign]+=rk(X,p)+rk(L,p)-rk([...X,...L],p);
   }
  }
  sectors.push([s,t]);
 }
 if(JSON.stringify(sectors)!==JSON.stringify(sectorTable[dual]))throw Error('wrong original exact q2 sector ranks '+[f,p,dual,JSON.stringify(sectors)]);
 if(p===0n&&f.join(',')===out[0][0].join(','))sample.push({dual,carried:data,sectors});
}
console.log(JSON.stringify({n:24,fields:['Q','F2','F3','F5','F7'],carried,paired,sample},null,2));
