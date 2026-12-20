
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
const shift4=[[4,48,1],[4,49,-1],[5,49,-1],[6,49,-1],[6,50,1],[7,49,-1],[7,50,1],[16,52,-1],[16,53,1],[17,53,1],[18,53,1],[18,54,-1],[19,52,-1],[19,55,2],[19,64,-1],[19,80,-1],[19,81,1],[23,64,1],[23,80,1],[23,81,-1],[24,76,1],[24,88,1],[24,89,-1],[26,76,1],[26,88,1],[26,89,-1],[28,72,-1],[28,92,-1],[28,93,1],[30,72,-1],[30,92,-1],[30,93,1],[32,48,-1],[32,52,-1],[32,53,1],[33,49,-1],[33,53,1],[34,50,-1],[34,53,1],[34,54,-1],[35,80,1],[35,81,-1],[35,84,-1],[35,85,1],[40,49,1],[40,51,-1],[40,60,-1],[40,63,1],[42,49,1],[42,51,-1],[42,62,-1],[42,63,1],[43,49,1],[43,51,-1],[44,2,-1],[44,3,1],[44,6,1],[44,7,-1],[44,56,-1],[44,57,1],[45,57,1],[46,2,-1],[46,3,1],[46,6,1],[46,7,-1],[46,57,1],[46,58,-1],[47,2,-1],[47,3,1],[47,6,1],[47,7,-1],[47,57,1],[47,59,-1],[69,49,-1],[69,57,-1],[70,48,-1],[70,50,1],[70,56,1],[70,58,-1],[71,49,-1],[71,50,1],[71,56,1],[71,59,-1],[80,61,1],[81,61,1],[82,60,-1],[82,61,1],[82,62,1],[83,60,-1],[83,61,1],[83,63,1]], shift2=[{"a":-1,"i":0,"j":1,"entries":[[37,41,1]]},{"a":1,"i":1,"j":0,"entries":[[78,21,1],[76,21,1],[74,21,1],[72,21,1],[70,21,1],[68,21,1],[67,21,1],[66,21,1],[64,21,1],[54,21,1],[52,21,1],[50,21,-1],[48,21,-1],[30,21,-1],[28,21,-1],[26,21,1],[24,21,1],[23,21,1],[19,21,-2],[18,21,-1],[16,21,-1],[7,21,-1],[6,21,-1],[4,21,-1]]},{"a":1,"i":0,"j":1,"entries":[[17,13,1],[17,1,-1]]}];
const proofs=[{"r":[1,3,12,4],"f":[1,3,15,4],"p":[[2,7,1],[2,6,1],[2,5,1],[2,4,1],[0,7,-1],[0,6,-2],[0,5,-1],[0,4,-1],[1,6,1],[1,5,1]],"n4":[[35,2,-1],[35,3,1],[35,81,1],[36,17,1],[36,20,1],[37,16,1],[37,21,1],[38,18,1],[38,22,1],[39,17,1],[39,21,1],[39,23,1],[39,81,1],[40,81,-1],[41,81,-1],[44,85,-1],[45,85,-1],[48,21,1],[49,20,1],[50,22,1],[51,6,-1],[51,7,1],[51,20,1],[51,64,1],[52,17,1],[53,16,1],[54,18,1],[55,17,1],[55,19,-1],[55,64,1],[56,68,-1],[57,68,-1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,-1],[92,17,1],[92,24,-1],[92,25,1],[94,26,1],[95,17,1],[95,18,-1],[95,24,-1],[95,27,1]]},{"r":[1,3,12,7],"f":[1,3,15,7],"p":[[2,7,1],[2,6,1],[2,5,1],[2,4,1],[1,7,-1],[1,4,-1],[0,6,-1]],"n4":[[35,6,1],[35,7,-1],[35,81,1],[36,17,-1],[37,16,-1],[38,18,-1],[39,16,-1],[39,19,-1],[39,81,-1],[40,81,-1],[41,81,-1],[44,85,1],[45,85,1],[48,21,1],[49,20,1],[50,22,1],[51,2,-1],[51,3,1],[51,21,1],[51,64,-1],[55,23,-1],[55,64,1],[56,68,1],[57,68,1],[60,64,-1],[61,64,-1],[77,20,-1],[77,21,1],[77,28,-1],[77,29,1],[78,22,-1],[78,30,-1],[79,20,-1],[79,22,1],[79,29,1],[79,31,-1],[92,16,1],[92,17,-1],[92,24,1],[92,25,-1],[94,18,-1],[94,26,-1],[95,17,-1],[95,18,1],[95,24,1],[95,27,-1]]}];
const R=degreeOneNaturalCompanionQuartets(), D=g1Head14PhysicalOrbits(R), E=g1Head14Exact(), P=g1ResidualScalarPorts(null,E);
function run(donorRep,returnRaw,port,savedN4) {
const core=[3,5,9,14];
const cls=D.classes.find(x=>x.rep.join()===donorRep.join()), i0=cls.Qs.findIndex(q=>q.A.join()===returnRaw.join());
if(!cls||cls.nbad||cls.n!==12||i0!==1)throw Error('wrong genuine original donor class');
const B=complementaryCoordinatePacket(R,core), blocks=cls.Qs.map(q=>R.atlas(q.A));
const donor=blocks.flatMap(b=>b.W.map(v=>({...v,d:4}))), WW=B.W.concat(donor);
const n=140,d0=44,d1=96,L=Array.from({length:15},(_,j)=>j+1),H=[1,2,4],Z=0n,O=1n;
const I=(n)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>BigInt(i===j)));
const J=I(n), tr=M=>M[0].map((_,j)=>M.map(v=>v[j])), z=n=>Array(n).fill(Z),sp=u=>u.flatMap((x,j)=>x?[[j,x]]:[]);
const off=WW.map((_,j)=>WW.slice(0,j).reduce((a,v)=>a+v.d,0));
const ar=(o,u)=>J[0].map((_,j)=>j>=o&&j<o+u.length?BigInt(u[j-o]):Z);
const dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],Z);
const ap=(u,A)=>{const a=z(A[0].length);for(let i=0;i<u.length;i++)if(u[i])for(let j=0;j<a.length;j++)a[j]+=u[i]*A[i][j];return a;};
const ops=(u,As)=>{const a=z(As.length);for(let i=0;i<u.length;i++)if(u[i])for(const[j,x]of As[i])a[j]+=u[i]*x;return a;};
const subtract=(U,V)=>U.map((v,i)=>v.map((x,j)=>x-V[i][j]));
const dualise=(Q)=>Q.map(M=>subtract(J,tr(M)));
const assert=(x,s)=>{if(!x)throw Error(s);};
const m0=H.map((_,h)=>J.map((_,i)=>J.map((_,j)=>{
 if(i<d0||j<d0)return i<d0&&j<d0?BigInt(B.Q[h][i][j]):Z;
 const a=i-d0,b=j-d0;
 return (a/16|0)===(b/16|0)?BigInt(blocks[a/16|0].R[h][a%16][b%16]):Z;
})));
for(const[i,j,x]of savedN4)m0[2][d0+i][d0+j]+=BigInt(x);
const dx=dualise(m0);
for(const[i,j,x]of port)dx[2][d0+16*i0+i][j]+=BigInt(x);
const prim=dualise(dx);
function determinant(A){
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
  const C=tr(B0.map(v=>T.map(t=>v[t]))),de=determinant(C);
  if(de===O||de===-O)return v=>{
   const w=Array.from({length:r},(_,j)=>determinant(C.map((r,i)=>r.map((x,k)=>k===j?v[T[i]]:x)))/de);
   assert(v.every((x,i)=>x===w.reduce((s,z,k)=>s+z*B0[k][i],Z)),'not in actual target lattice');
   return w;
  };
 }
 throw Error('mark basis is not primitive');
}

const extra=D.classes.find(a=>a.rep.join()==="1,2,12,5");
if(extra.n!==24||extra.nbad)throw Error('wrong new aligned native G1 class');
const G=extra.Qs.map(f=>R.atlas(f.A)), Wx=G.flatMap(B=>B.W.map(F=>({...F,d:4})));
const initial=[0,1,2].map(h=>Array.from({length:96},(_,i)=>Array.from({length:96},(_,j)=>(i/16|0)===(j/16|0)?BigInt(G[i/16|0].R[h][i%16][j%16]):0n)));
const N=Array.from({length:96},()=>z(96));for(const[i,j,x]of shift4)N[i][j]=BigInt(x);
const I1=I(96),t=I1.map((v,i)=>v.map((x,j)=>x-N[i][j])),ti=I1.map((v,i)=>v.map((x,j)=>x+N[i][j]));
const mult=(A,B)=>A.map(u=>ap(u,B));
const extraRep=[mult(mult(ti,initial[0]),t),initial[1],mult(mult(ti,initial[2]),t)];
const all=WW.concat(Wx),nn=236,J0=I(nn),oo=all.map((_,j)=>all.slice(0,j).reduce((a,v)=>a+v.d,0));
const Qnew=H.map((_,h)=>J0.map((_,i)=>J0.map((_,j)=>i<140&&j<140?prim[h][i][j]:i>=140&&j>=140?extraRep[h][i-140][j-140]:Z)));
const B0=Qnew[1].map(u=>[...u]);
for(const {a,i,j,entries} of shift2)for(const[k,v,x]of entries)Qnew[1][140*i+k][140*j+v]+=BigInt(a*x);
const trueDual=Qnew.map(M=>subtract(J0,tr(M)));
const aa=(o,u)=>J0[0].map((_,j)=>j>=o&&j<o+u.length?BigInt(u[j-o]):Z);
const att=[];
for(const [dual,L0]of [[0,Qnew],[1,trueDual]]){
 const ac=dual?"Q":"P",an=dual?"P":"Q",S=L0.map(A=>A.map(sp));
 const mark=l=>all.flatMap((v,j)=>v[ac][l].map(x=>aa(oo[j],x))),ann=l=>all.flatMap((v,j)=>v[an][l].map(x=>aa(oo[j],x))).map(sp);
 let carries=0;const units=[];
 for(let h0=0;h0<3;h0++){
  const h=H[h0],M=L0[h0],Q=S[h0],C=ann(h);
  for(const u of M){
   assert(ops(u,Q).every((x,j)=>x===u[j]),'not idempotent');
   for(const v of C)assert(v.reduce((z,[k,x])=>z+x*u[k],Z)===Z,'not actual image');
  }
  for(const u of mark(h))assert(ops(u,Q).every((x,j)=>x===u[j]),'not actual identity');
  for(let j=0;j<h0;j++)for(const [k,u]of M.entries())assert(ops(u,S[j]).every((x,v)=>x===ops(L0[j][k],Q)[v]),'not actual commutation');
  for(const l of L)if(!(l&h)){
   const F=ann(l);
   for(const u of mark(l)){
    const y=ops(u,Q);for(const v of F){assert(v.reduce((z,[k,x])=>z+x*y[k],Z)===Z,'not actual carry');carries++;}
   }
  }
  for(const p of h===1?[3,5,7]:h===4?[5]:[]){
   const H=all.map(w=>coordinates(w[ac][h],w.d)),M=mark(p).map(u=>{const y=ops(u,Q);return H.flatMap((C,j)=>C(y.slice(oo[j],oo[j]+all[j].d)));});
   const r=dual?160:76;
   assert(M.length===r&&M.every(v=>v.length===r),'wrong whole comparison size');
   const d=determinant(M);assert(d===O||d===-O,'not literal complete unit');units.push([h,p,r,String(d)]);
  }
 }
 const d2=dual?subtract(J0,tr(B0)):B0,m3=mark(3),m2=mark(2);
 const a0=m3.map(u=>ops(u,d2.map(sp))),a1=m3.map(u=>ops(u,S[1]));
 const r0=E.primitiveStats(a0),r1=E.primitiveStats(a1);
 const r=dual?146:42,b=dual?143:39;
 assert(r0.rank===b&&r1.rank===r&&r1.primitive,'wrong whole primitive second-head progress');
 function evaluate(l){
   const q=all.flatMap((F,j)=>P.Isect(F,3,l,ac,an).map(u=>aa(oo[j],u)));
   const w=all.flatMap((F,j)=>P.Isect(F,2,l,ac,an).map(u=>aa(oo[j],u)));
   const D=q.map(u=>ops(u,S[1])),A=q.map(u=>ops(u,d2.map(sp)));
   const z=U=>E.rref(U.map(P.sp),nn).rank;
   return [l,q.length,w.length,z(A),z(D),z(A.map(v=>v.slice(0,140))),z(D.map(v=>v.slice(0,140)))];
 }
 const lanes=L.filter(l=>!(l&2)).map(evaluate);
 att.push({dual,carries,units,q2:[m3.length,m2.length,b,r],lanes});
}
return {donorRep,extra:extra.rep,att};
}

const anchor=[3,5,9,14],axis=[1,2,4,8],S=[0,2,4,6],p=v=>v.length?v.flatMap((x,j)=>p(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
const obs=p(axis),gp=(f,x)=>f.reduce((s,a,j)=>s^((x&(1<<j))?a:0),0),left=(f,A)=>A.map(x=>gp(f,x));
const key=A=>A.map(u=>u.join(",")).sort().join("|");
const four=A=>S.map(s=>[A[0]^gp(A,s),...A.slice(1)]);
const K=r=>r.Qs.flatMap(F=>R.atlas(F.A).W.map(w=>w.A));
const fourDomains=graphQuartetOrbitClasses(1,R).allBad.map(f=>key(four(f)));
const Dcls=proofs.map(w=>D.classes.find(a=>a.rep.join()===w.r.join()));
if(Dcls.some(c=>!c||c.nbad||c.n!==12))throw Error("wrong native donor class");
const targets=new Set(),ds=[new Set(),new Set()],reserved=new Set();
for(const f of obs){
 const g=left(f,anchor),t=key(four(g));
 if(targets.has(t)||!fourDomains.includes(t))throw Error("not the exact original 24 exception domain");
 targets.add(t);
 for(const a of four(g))reserved.add(a.join(","));
}
if(reserved.size!==96||targets.size!==24||fourDomains.length!==24)throw Error("wrong exception partition");
const extra=D.classes.find(a=>a.rep.join()==='1,2,12,5'), pair=[], third=new Set();
for(const f of obs){
 const j=Number(f[0]>f[1]),g=left(f,anchor),cls=Dcls[j],raw=K(cls).map(a=>left(f,a)),k=key(raw);
 if(ds[j].has(k))throw Error("same original raw donor packet reused");ds[j].add(k);
 for(const a of raw){
  const k=a.join(",");if(reserved.has(k))throw Error("same original graph chart consumed twice");reserved.add(k);
 }
 const newG=K(extra).map(a=>left(f,a)), nk=key(newG);if(third.has(nk))throw Error('new donor reused');third.add(nk);for(const a of newG){const k=a.join(',');if(reserved.has(k))throw Error('new actual raw chart double-spent');reserved.add(k);}pair.push([f,g,j,raw[0],newG[0]]);
}
if(ds.some(a=>a.size!==12)||reserved.size!==96+24*24*2||third.size!==24)throw Error("wrong actual packing");
for(let j=0;j<proofs.length;j++){
 const id=key(K(Dcls[j])),st=obs.filter(f=>key(K(Dcls[j]).map(a=>left(f,a)))===id);
 if(st.map(f=>f.join(",")).join("|")!=="1,2,4,8|2,1,4,8")throw Error("wrong actual donor stabilizer");
}

const L=Array.from({length:15},(_,j)=>j+1),U=[1,2,3,4,5,6,7];
const H=[];for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])H.push([a^p,2,d^q,8]);
const G=[];for(const a of U)for(const b of U)if(a!==b)for(const c of U)if(![a,b,a^b].includes(c))G.push([a,b,c,8]);
if(H.length!==24||G.length!==168)throw Error('wrong physical closure groups');
const S0=[...reserved].map(t=>t.split(',').map(Number)),allNative=Array.from(reserved),activeSets={};
const scalar=new Map();
const mask=A=>A.reduce((z,x)=>z|(1<<(x-1)),0),labels=m=>L.filter(l=>m&(1<<(l-1)));
for(const f of [14,14,2,2,4,6,12])for(const a of [1,3,5,7]){
 const m=mask([a,f]);for(const x of [m,m^32767])scalar.set(x,(scalar.get(x)??0)+1);
}
const stats=[];
for(const [name,K]of [["head1+4",H],["head1+2+4",G]]){
 const closure=new Set(S0.flatMap(r=>K.map(k=>k.map(x=>gp(r,x)).join(','))));
 const newGraph=[...closure].filter(t=>!reserved.has(t)),exact=[];
 const more=new Map(scalar);
 for(const[m0,u]of scalar)for(const g0 of K){
  const m=mask(labels(m0).map(l=>gp(g0,l)));
  more.set(m,Math.max(more.get(m)??0,u));
 }
 const census=Array.from(more.values()).reduce((a,x)=>(a[x]=(a[x]??0)+1,a),{});
 const before=Array.from(scalar.values()).reduce((s,x)=>s+x,0),after=Array.from(more.values()).reduce((s,x)=>s+x,0);
 const max=Math.max(...more.values());if(max*28541>58200)throw Error('calibrated signed mask exhausted');
 for(const k of K)for(const [m,w]of more)if(more.get(mask(labels(m).map(l=>gp(k,l))))!==w)throw Error('not actually invariant under physical action');
 const trans=(a,b)=>{const F=[1,2,4,8];F[F.indexOf(a)]=a^b;return F;};
 for(const [a,b]of (K.length===24?[[1,2],[1,4],[4,1]]:[[1,2],[1,4],[4,1],[2,1]])){
  const s=trans(a,b);for(const t of closure){
   const f=t.split(",").map(Number);if(!closure.has(s.map(u=>gp(f,u)).join(",")))throw Error('graph closure not stable under required real shear');
  }
 }
 const remainingOldGoodQuartets=new Set(newGraph.map(t=>key(four(t.split(",").map(Number)))));
 if([...remainingOldGoodQuartets].some(k=>fourDomains.includes(k)))throw Error('already used an old exceptional quartet');
 const tailHist={};for(const t of closure){const d=t.split(",")[3];tailHist[d]=(tailHist[d]??0)+1;}
 stats.push({name,graphBefore:S0.length,graphAfter:closure.size,nativeCosets:closure.size/K.length,graphNew:newGraph.length,oldGoodQuartetAdditions:remainingOldGoodQuartets.size,scalarBefore:scalar.size,scalarAfter:more.size,weights:[before,after],census,max,tailHist});
 activeSets[name]={newGraph: newGraph.map(t=>t.split(',').map(Number)),slots:[...more]};
}
if(stats[0].graphAfter!==1440||stats[0].oldGoodQuartetAdditions!==48)throw Error('wrong unused contaminated H remainder');
console.log(JSON.stringify({stats,activeSets},null,2));
