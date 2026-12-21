"use strict";
// Node.js replay. Argument: directory containing the eight pinned native intrinsic-comparison files.
const fs=require("node:fs"),path=require("node:path"),{createHash}=require("node:crypto");
const dir=process.argv[2]||".",file=path.join(dir,"sixteen-letter-max11-k-prime-seven-four-copy-repair.js");
const buf=fs.readFileSync(file);
if(createHash("sha1").update("blob "+buf.length+"\0").update(buf).digest("hex")!=="984bad3db25c0fa9158bcd861f72a9f73ff74a09")throw Error("wrong native packed-pencil source");
let stock=buf.toString("utf8");
function replace(x,y){
 if(stock.split(x).length!==2)throw Error("wrong native report anchor");
 stock=stock.replace(x,y);
}
// Same report-only instrumentation as AP-007.12b. The original source itself checks all seven dependent Git blobs.
replace("return receipts;","return JSON.parse(JSON.stringify({ D:stable.map(s=>s.D),old:stableForm,fix:Hfix,raw:rawA,obs:obs,z2:z2 },(k,v)=>typeof v==='bigint'?String(v):v));");
replace("JSON.stringify(got,null,2)","JSON.stringify(got.markedProfiles)");
const records=[];
new Function("require","process","console",stock)(require,{argv:["node",file,dir]},{log:s=>records.push(s)});
if(records.length!==1)throw Error("wrong native report stream");
const data=JSON.parse(records[0]);

function rational43(){
 const abs=x=>x<0n?-x:x;
 const gcd=(a,b)=>{a=abs(a);b=abs(b);for(;b;)[a,b]=[b,a%b];return a;};
 const q=(n,d=1n)=>{if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
 const sub=(a,b)=>q(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
 const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]), div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
 const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0n);
 const solve=(M,U)=>{
  const n=M.length, E=M.map((r,j)=>r.concat(U[j]).map(x=>q(x)));
  for(let j=0;j<n;j++){
    const p=E.findIndex((r,k)=>k>=j&&r[j][0]);if(p<0)throw Error('singular metric');
    [E[p],E[j]]=[E[j],E[p]];const x=E[j][j];E[j]=E[j].map(z=>div(z,x));
    for(let i=0;i<n;i++)if(i!==j&&E[i][j][0]){const a=E[i][j];E[i]=E[i].map((x,k)=>sub(x,mul(a,E[j][k])));}
  }
  return E.map(r=>r.slice(n));
 };
 const inDot=(a,b)=>a.reduce((z,x,i)=>add(z,mul(x,b[i])),[0n,1n]);
 return {q,add,sub,mul,div,dot,solve,inDot};
}



function pencilCross45(data,p){
 const seq=n=>Array.from({length:n},(_,i)=>i), M=t=>Number((BigInt(t)%BigInt(p)+BigInt(p))%BigInt(p)), mod=x=>(x%p+p)%p;
 const mp=A=>A.map(r=>r.map(M)), tr=A=>seq(A[0].length).map(i=>A.map(r=>r[i]));
 const dot=(r,s)=>mod(r.reduce((v,x,i)=>v+x*s[i],0));
 const mul=(A,B)=>{const C=tr(B);return A.map(r=>C.map(s=>dot(r,s)));};
 const neg=A=>A.map(r=>r.map(t=>mod(-t))),sub=(A,B)=>A.map((r,i)=>r.map((v,j)=>mod(v-B[i][j])));
 const sym=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
 const ck=(ok,s)=>{if(!ok)throw Error(s);};
 const inv=x=>{for(let n=1;n<p;n++)if(mod(n*x)===1)return n;throw Error("zero divisor observed over p="+p);};
 const E=n=>seq(n).map(i=>seq(n).map(j=>Number(i===j)));
 function rowPick(A){
  const basis=[],pivot=[],indexes=[];
  for(const [i,r]of A.entries()){
   const u=r.slice();for(const [k,v]of basis.entries()){const c=u[pivot[k]];if(c)for(let l=pivot[k];l<u.length;l++)u[l]=mod(u[l]-c*v[l]);}
   const j=u.findIndex(Boolean);
   if(j===-1)continue;
   const c=inv(u[j]);u.forEach((v,l)=>u[l]=mod(v*c));basis.push(u);pivot.push(j);indexes.push(i);
  }
  return {basis,pivot,indexes};
 }
 function rref(A,left){
  A=A.map(a=>a.slice());let h=0,det=1;const pivot=[];
  for(let i=0;i<left&&h<A.length;i++){
   const j=A.findIndex((a,k)=>k>=h&&a[i]);if(j<0)continue;
   if(j!==h){[A[j],A[h]]=[A[h],A[j]];det=mod(-det);}
   const z=A[h][i],w=inv(z);det=mod(det*z);A[h]=A[h].map(x=>mod(x*w));
   for(let j=0;j<A.length;j++)if(j!==h&&A[j][i]){const v=A[j][i];A[j]=A[j].map((x,k)=>mod(x-v*A[h][k]));}
   h++;pivot.push(i);
  }
  return {A,pivot,det:h===left?det:0};
 }
 const inverse=A=>{const n=A.length,D=rref(A.map((r,i)=>r.concat(E(n)[i])),n);ck(D.pivot.length===n,'required invertible matrix');return D.A.map(r=>r.slice(n));};
 function nulls(A) {
  const {A:B,pivot}=rref(A,A[0].length), free=seq(A[0].length).filter(i=>!pivot.includes(i));
  const result=free.map(k=>{
   const r=seq(A[0].length).map(j=>+(j===k));pivot.forEach((j,i)=>{r[j]=mod(-B[i][k]);});return r;
  });
  return {basis:tr(result),free,pivot};
 }
 function pf(A){
  A=A.map(r=>r.slice());let v=1;
  for(let i=0;i<A.length;i+=2){
   const j=A[i].findIndex((a,k)=>k>i&&a);if(j<0)return 0;
   if(j!==i+1){[A[j],A[i+1]]=[A[i+1],A[j]];for(const r of A)[r[j],r[i+1]]=[r[i+1],r[j]];
    v=mod(-v);}
   const q=A[i][i+1];v=mod(v*q);const u=inv(q);
   for(let a=i+2;a<A.length;a++)for(let b=i+2;b<A.length;b++)
    A[a][b]=mod(A[a][b]+u*(A[i+1][a]*A[i][b]-A[i][a]*A[i+1][b]));
  }
  return v;
 }
 const A=mp(data.old),B=mp(data.fix),C=sub(B,A),oldAndNew=A.concat(B);
 const {indexes:EI}=rowPick(oldAndNew),Y=EI.map(i=>oldAndNew[i]);
 ck(EI.length===18,'support rank !=18');
 const col=rref(Y,181).pivot, V=inverse(Y.map(r=>col.map(j=>r[j]))), 
 project=H=>mul(mul(tr(V),col.map(i=>col.map(j=>H[i][j]))),V);
 const a=project(A),b=project(B),c=sub(b,a);
 for(const [j,T] of [a,b].entries())
  ck(sym(mul(mul(tr(Y),T),Y),j?B:A),'18-coordinate actual compression failed');
 const kernels=[a,b,c].map(nulls);
 ck(kernels.map(k=>k.free.length).join()==="2,2,14",'wrong branch ranks');
 const P=seq(18).map(i=>kernels.flatMap(k=>k.basis[i]));
 const W=H=>mul(mul(tr(P),H),P),ww=[W(a),W(b),W(c)];
 const group=i=>i<2?0:i<4?1:2;
 ck(ww.every(H=>H.every((r,i)=>r.every((x,j)=>!x||group(i)===group(j)))),'non-pairing branch');
 const g=H=>ww[H][0][1], k0=ww[2][0][1],k1=ww[2][2][3],T=ww[0].slice(4).map(r=>r.slice(4)),ki=pf(T);
 ck(k0&&k1&&ki&&rref(P,18).pivot.length===18,'degenerate component');
 const [d0,d1,d2]=data.D.map(mp);
 const gg=[mul(d0,tr(d0)),mul(d1,tr(d1)),[[2,0],[0,2]]].map(inverse);
 const cuts=[...seq(3).map(i=>[25*i,25,0]),...seq(6).map(i=>[75+16*i,16,1]),...seq(5).map(i=>[171+2*i,2,2])];
 const ye=Y.map(r=>r.map(()=>0));
 for(const [o,n,k]of cuts){
   const s=mul(Y.map(r=>r.slice(o,o+n)),gg[k]);
   s.forEach((r,i)=>r.forEach((x,j)=>ye[i][o+j]=x));
 }
 const Ge=mul(ye,tr(Y)), U=mul(mul(tr(P),inverse(Ge)),P), G=inverse(U), detG=rref(G,18).det;
 
 const ts=Array.from({length:3},()=>[]);
 ts[0].push([0,1,mod(-k1*ki)]);ts[1].push([2,3,mod(k0*ki)]);
 const Ti=inverse(T), common=mod(-k0*k1*ki);
 for(let i=0;i<14;i++)for(let j=i+1;j<14;j++){const v=mod(common*Ti[i][j]);if(v)ts[2].push([i+4,j+4,v]);}
 const mix=(A,i,j)=>mod(ts[i].reduce((r,[u,v,x])=>r+ts[j].reduce((s,[z,w,y])=>s+x*y*mod(A[u][z]*A[v][w]-A[u][w]*A[v][z]),0),0));
 const nat=[[0,0,"22012530966304819016876084858598044","12460838291015625"],
  [1,1,"26373623048262805938817719764871942643467071173","49457067177041015625"],
  [0,1,"104127923320775794471363443048708044","4153612763671875"]];
 for(const [i,j,x,y]of nat)ck(mod(detG*mix(U,i,j))===mod(M(x)*inv(M(y))),'pencil Hodge pairing fails actual known control '+i+j);
 const es=seq(18).flatMap(i=>seq(18).flatMap(j=>i<j&&group(i)!==group(j)?[[i,j]]:[]));
 function gradient(i,j,k,l){
  return mod(ts[k].reduce((r,[a,b,x])=>r+ts[l].reduce((s,[c,d,y])=>{
   const I=(a,b)=>+((a===i&&b===j)||(a===j&&b===i));
   return s+x*y*(I(a,c)*U[b][d]+U[a][c]*I(b,d)-I(a,d)*U[b][c]-U[a][d]*I(b,c));
  },0),0));
 }
 const pairs=[[0,1],[0,2],[1,2]], detU=inv(detG);
 const jac=es.map(([i,j])=>pairs.map(([k,l])=>gradient(i,j,k,l)).concat(mod(2*detU*G[i][j])));
 const m=rref(tr(jac),es.length);ck(m.pivot.length===4,'cross/determinant Jacobian rank failure');
 const which=m.pivot.map(i=>es[i]), J=m.pivot.map(i=>jac[i]), jdet=rref(J,4).det;ck(jdet!==0,'invalid minor');
 for(const [ii,[i,j]] of which.entries()){
  const lift=k=>U.map((r,l)=>r.map((v,m)=>mod(v+(((l===i&&m===j)||(l===j&&m===i))?k:0))));
  const A=lift(1),B=lift(-1),d2=inv(2);
  const witness=pairs.map(([k,l])=>mod((mix(A,k,l)-mix(B,k,l))*d2));
  witness.push(mod((rref(A,18).det-rref(B,18).det)*d2));
  ck(witness.join()===J[ii].join(),'polynomial exact differentiation does not agree');
 }
 return {p,EI,col,branch:kernels.map(k=>k.free),pf:[k0,k1,ki],detU,
  metricG: G,mixed: pairs.map(([i,j])=>mod(detG*mix(U,i,j))),known: nat.map(([i,j,x,y])=>mod(M(x)*inv(M(y)))),
  which,J,jdet};
}


function pencilRational45(data, cert, rho){
 const {q,add,sub,mul,div,dot,inDot,solve}=rho();
 const z=q(0n),one=q(1n),sgn=(a,b)=>a[0]===b[0]&&a[1]===b[1], seq=n=>Array.from({length:n},(_,i)=>i);
 const Q=A=>A.map(r=>r.map(x=>q(BigInt(x)))), tr=A=>seq(A[0].length).map(i=>A.map(r=>r[i]));
 const m=(A,B)=>{const C=tr(B);return A.map(r=>C.map(s=>inDot(r,s)));};
 const nt=(A,B)=>A.map((r,i)=>r.map((v,j)=>sub(v,B[i][j])));
 const sym=(A,B)=>A.every((r,i)=>r.every((x,j)=>sgn(x,B[i][j])));
 const neg=a=>q(-a[0],a[1]),times=(a,b)=>mul(a,q(b)), 
 ck=(ok,s)=>{if(!ok)throw Error(s);};
 const I=n=>seq(n).map(i=>seq(n).map(j=>BigInt(i===j)));
 function GElim(A,cols){
  const B=A.map(r=>r.slice());let h=0,det=one;
  for(const i of cols){
   const j=B.findIndex((r,k)=>k>=h&&r[i][0]!==0n);if(j<0)throw Error("zero rational pivot in prescribed subbasis");
   if(j!==h){[B[h],B[j]]=[B[j],B[h]];det=neg(det);}
   const x=B[h][i];det=mul(det,x);B[h]=B[h].map(v=>div(v,x));
   for(let j=0;j<B.length;j++)if(j!==h&&B[j][i][0]){const c=B[j][i];B[j]=B[j].map((v,k)=>sub(v,mul(c,B[h][k])));}
   h++;
  }
  return {B,det};
 }
 const inverse=A=>GElim(A.map((r,i)=>r.concat(I(A.length)[i].map(x=>q(x)))),seq(A.length)).B.map(r=>r.slice(A.length));
 function nullBasis(A,F){
  const n=A.length, pos=seq(n).filter(i=>!F.includes(i)),{B}=GElim(A,pos);
  ck(B.slice(pos.length).every(r=>r.every(v=>!v[0])),'larger rational rank than predicted by native pencil!');
  return tr(F.map(k=>{
   const r=seq(n).map(i=>i===k?one:z);
   pos.forEach((v,i)=>r[v]=neg(B[i][k]));
   return r;
  }));
 }
 function pf(A){
  A=A.map(r=>r.slice());let x=one;
  for(let i=0;i<A.length;i+=2){
    const j=A[i].findIndex((a,k)=>k>i&&a[0]);if(j<0)return z;
    if(j!==i+1){[A[j],A[i+1]]=[A[i+1],A[j]];for(const r of A)[r[j],r[i+1]]=[r[i+1],r[j]];
      x=neg(x);}
    const v=A[i][i+1];x=mul(x,v);
    for(let a=i+2;a<A.length;a++)for(let b=i+2;b<A.length;b++)
       A[a][b]=add(A[a][b],div(sub(mul(A[i+1][a],A[i][b]),mul(A[i][a],A[i+1][b])),v));
  }
  return x;
 }
 const A=data.old.map(r=>r.map(BigInt)),B=data.fix.map(r=>r.map(BigInt)),AB=A.concat(B),Y=cert.EI.map(i=>AB[i]),cols=cert.col;
 const Yi=inverse(Q(Y.map(r=>cols.map(j=>r[j])))), compress=Z=>m(m(tr(Yi),Q(cols.map(i=>cols.map(j=>Z[i][j])))),Yi);
 const [a,b]=[A,B].map(compress),c=nt(b,a);
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;for(;b;)[a,b]=[b,a%b];return a;};
 const lcm=(a,b)=>a/gcd(a,b)*b;
 const mm=(A,B)=>{const C=tr(B);return A.map(r=>C.map(s=>dot(r,s)));};
 for(const [w,H]of [[a,A],[b,B]]){
  const den=w.flat().reduce((s,[x,y])=>lcm(s,y),1n), u=w.map(r=>r.map(([x,y])=>x*(den/y)));
  const back=mm(mm(tr(Y),u),Y);
  ck(back.every((r,i)=>r.every((v,j)=>v===den*H[i][j])),'full exact rational compression failed');
 }
 const K=[a,b,c].map((H,i)=>nullBasis(H,cert.branch[i])), P=seq(18).map(i=>K.flatMap(x=>x[i]));
 const O=H=>m(m(tr(P),H),P), d=O(a), e=O(c);
 const T=d.slice(4).map(r=>r.slice(4)), alpha0=e[0][1],alpha1=e[2][3],alphaI=pf(T);
 const gg=data.D.slice(0,2).map(A=>{const B=A.map(r=>r.map(BigInt));return inverse(Q(mm(B,tr(B))));});
 gg.push([[q(1n,2n),z],[z,q(1n,2n)]]);
 const cuts=[...seq(3).map(i=>[25*i,25,0]),...seq(6).map(i=>[75+16*i,16,1]),...seq(5).map(i=>[171+2*i,2,2])];
 const Ye=Q(Y), H=Ye.map(r=>r.map(()=>z));
 for(const [o,n,k] of cuts){
  const block=m(Ye.map(r=>r.slice(o,o+n)),gg[k]);
  block.forEach((r,i)=>r.forEach((v,j)=>H[i][o+j]=v));
 }
 const Ge=m(H,tr(Ye)),N=m(m(tr(P),inverse(Ge)),P),G=inverse(N),detN=GElim(N,seq(18)).det,detG=div(one,detN);
 const ti=inverse(T),theta=[[[0,1,neg(mul(alpha1,alphaI))]],[[2,3,mul(alpha0,alphaI)]],[]];
 const sc=neg(mul(mul(alpha0,alpha1),alphaI));
 for(let i=0;i<14;i++)for(let j=i+1;j<14;j++){const v=mul(ti[i][j],sc);if(v[0])theta[2].push([i+4,j+4,v]);}
 function mix(i,j,A=N){
  let r=z;
  for(const [a,b,x]of theta[i])for(const [c,d,y]of theta[j]){
   const h=sub(mul(A[a][c],A[b][d]),mul(A[a][d],A[b][c]));
   r=add(r,mul(mul(x,y),h));
  }
  return r;
 }
 const expected=[[0,0,"22012530966304819016876084858598044","12460838291015625"],
  [1,1,"26373623048262805938817719764871942643467071173","49457067177041015625"],
  [0,1,"104127923320775794471363443048708044","4153612763671875"]];
 for(const [i,j,x,y]of expected)ck(sgn(mul(detG,mix(i,j)),q(BigInt(x),BigInt(y))),'exact native Gram pair disagrees');
 const pairs=[[0,1],[0,2],[1,2]];
 function grad(i,j,k,l){
  const ind=(a,b)=>((i===a&&j===b)||(j===a&&i===b))?1n:0n;
  let r=z;for(const [a,b,x]of theta[k])for(const [c,d,y]of theta[l]){
    const h=sub(add(times(N[b][d],ind(a,c)),times(N[a][c],ind(b,d))),
                add(times(N[b][c],ind(a,d)),times(N[a][d],ind(b,c))));
    r=add(r,mul(mul(x,y),h));
  }
  return r;
 }
 const J=cert.which.map(([i,j])=>pairs.map(([k,l])=>grad(i,j,k,l)).concat([times(mul(detN,G[i][j]),2n)]));
 const exact=GElim(J,seq(4)).det;
 const mod=(a,p)=>(a%p+p)%p,p=BigInt(cert.p), inv=x=>{for(let k=1n;k<p;k++)if(mod(k*x,p)===1n)return k;throw Error("bad reducing denominator");};
 const reduce=([a,b])=>Number(mod(mod(a,p)*inv(mod(b,p)),p));
 ck(exact[0]!==0n&&reduce(exact)===cert.jdet&&J.every((r,i)=>r.every((x,j)=>reduce(x)===cert.J[i][j])),
   'rational minor failed exact independent modular agreement');

 const pattern=[["*","0","0","*"],["0","0","0","*"],["0","*","0","*"],["0","0","*","*"]];
 ck(J.every((r,i)=>r.every((a,j)=>Boolean(a[0])===(pattern[i][j]==="*"))),'native determinant-only coordinate pattern failed');
 const eps=q(1n,10n**80n), bracket=q(1n,10n**40n);
 const del=[div(eps,J[0][0]),z,div(eps,J[2][1]),div(eps,J[3][2])];
 function move(v) {
  const B=N.map(r=>r.slice());
  cert.which.forEach(([i,j],k)=>B[i][j]=B[j][i]=add(B[i][j],k===1?v:del[k]));
  return B;
 }
 function posDet(A) {
  A=A.map(r=>r.slice());let det=one;
  for(let k=0;k<A.length;k++){
   const d=A[k][k];ck(d[0]>0n,'nonpositive rational pivot on witness bracket');
   det=mul(det,d);
   for(let i=k+1;i<A.length;i++)for(let j=k+1;j<A.length;j++)A[i][j]=sub(A[i][j],div(mul(A[i][k],A[k][j]),d));
  }
  return det;
 }
 const chartLo=move(neg(bracket)),chartHi=move(bracket);
 for(const H of [chartLo,chartHi])for(const [i,j] of pairs)
  ck(sgn(sub(mix(i,j,H),mix(i,j)),eps),'bracket moved wrong mixed inner product');
 const above=sub(posDet(chartHi),detN),below=sub(posDet(chartLo),detN);
 ck(above[0]<0n&&below[0]>0n,'rational determinant bracket did not enclose target');
 const witness={epsilon:eps.map(String),absoluteBracket:bracket.map(String),detMinusTargetSigns:[1,-1],
   shiftedEndpointDot:mul(detG,eps).map(String),SPDChecks:[18,18]};
 return {positions:cert.which,witness,minor:exact.map(String),minorBits:exact.map(v=>v.toString(2).length),reduce:reduce(exact), 
  matrix:J.map(r=>r.map(a=>a.map(String))),metricPairings:[...expected.map(([i,j])=>mul(detG,mix(i,j)).map(String)),
    ...[1,2].map(j=>mul(detG,mix(j-1,2)).map(String))]};
}


function finite45(data){
 const ck=(ok,s)=>{if(!ok)throw Error(s);};
 const big=A=>A.map(r=>r.map(BigInt));
 const [d0,d1,d2]=data.D.map(big),[old,fix,raw,obs,Z]=[data.old,data.fix,data.raw,data.obs,data.z2].map(big);
 const C=fix.map((r,i)=>r.map((v,j)=>v-old[i][j]));
 const dot=(r,s)=>r.reduce((n,x,i)=>n+x*s[i],0n);
 ck([d0.length,d1.length,d2.length,old.length,raw.length].join()==="25,16,2,181,113","wrong pinned native data size");
 ck(d2.every((r,i)=>r.every((x,j)=>x===BigInt(j===[83,67][i]))),"wrong actual rooted reader words");
 ck(raw.every(r=>d1.every(v=>!dot(r,v)))&&raw.every(r=>Z.every(z=>dot(r,z)%2n===0n))&&
    obs.every((r,i)=>Z.every((z,j)=>dot(r,z)===-BigInt(i===j))),"wrong actual unsaturated equations or dyadic probes");
 function rank(R,p){
  const mod=x=>(x%p+p)%p,A=R.map(r=>r.map(v=>Number((v%BigInt(p)+BigInt(p))%BigInt(p))));let h=0;
  for(let i=0;i<A[0].length&&h<A.length;i++){
   const j=A.findIndex((r,k)=>k>=h&&r[i]);if(j<0)continue;
   [A[h],A[j]]=[A[j],A[h]];
   let u=1;while(mod(u*A[h][i])!==1)u++;
   A[h]=A[h].map(x=>mod(x*u));
   for(let j=h+1;j<A.length;j++)if(A[j][i]){const v=A[j][i];A[j]=A[j].map((x,k)=>mod(x-v*A[h][k]));}
   h++;
  }
  return h;
 }
 const [two,seven]=[2,7].map(p=>[old,fix,C,raw].map(F=>rank(F,p)));
 ck(two.join()==="16,16,0,46"&&seven.join()==="14,16,4,48","native prime-two/seven depth-one distinction failed");
 return {order:["old","fix","correction","raw"],two,seven,probePairing:"-I2",rawRows:raw.length};
}
const finite=finite45(data),mods=[101,103,109].map(p=>pencilCross45(data,p));
if(mods.map(z=>z.jdet).join()!=="43,15,81"||mods.some(z=>JSON.stringify(z.which)!=="[[0,2],[0,4],[0,11],[2,4]]"))
 throw Error("wrong modular witnesses for independent Jacobian");
const rational=pencilRational45(data,mods[0],rational43);
const rec=mods.map(({p,EI,col,branch,which,J,jdet,known,mixed})=>({p,EI,col,branch,which,J,jdet,known,mixed}));
console.log(JSON.stringify({finite,mods:rec,rational},null,2));
