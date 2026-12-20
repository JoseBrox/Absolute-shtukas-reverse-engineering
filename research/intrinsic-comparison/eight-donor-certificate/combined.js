// Usage: node combined.js exceptional.js clean.js joint.js sharp.js
// Published source files at main 1dacf6107d82ff78ff0ff94e17121302b24207fd.
function buildE(s){
 const stop=s.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas=");
 if(stop<0)throw Error('wrong E script');
 s=s.slice(0,stop).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 return new Function(s+`\nconst R=degreeOneNaturalCompanionQuartets();return complementaryCoordinatePacket(R,[3,5,9,14]);`)();
}
function buildD(s){
 const stop=s.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 if(stop<0)throw Error('wrong D script');
 return new Function(s.slice(0,stop)+`
 const graph=degreeOneNaturalCompanionQuartets(),atlas=g1Head14PhysicalOrbits(graph);
 const rep="3,5,9,2",x=atlas.classes.find(a=>a.rep.join()===rep),row=data.find(a=>a.rep.join()===rep);
 const V=x.Qs.map((F,j)=>graph.atlas(F.A,row.gauge?.[j]??{})),P=V.flatMap(w=>w.W);
 return {rep:x.rep,count:x.n,marks:P.map(t=>[t.P,t.Q]),frames:P.map(t=>t.A),e:P.map(t=>t.E),n4:row.n4,Q:V.map(v=>v.R)};`)();
}
const MODES=[
 [[[8,1],[9,1],[10,1],[11,1]],[[19,-1],[23,-1],[24,1],[26,1],[28,1],[30,1]]],
 [[[32,1],[33,1],[34,1],[35,1]],[[72,1],[73,1],[74,1],[75,1]]],
 [[[17,1]],[[80,-1],[82,-1],[83,-1],[84,-1],[86,-1],[87,-1],[88,-1],[90,-1],[92,-1],[94,-1]]],
 [[[41,1]],[[3,1],[7,1],[8,-1],[10,-1],[12,-1],[14,-1]]],
 [[[37,1]],[[64,-1],[66,-1],[67,-1],[68,-1],[70,-1],[71,-1],[72,-1],[74,-1],[76,-1],[78,-1]]],
 [[[0,1],[1,1],[2,1],[4,-1],[5,-1],[6,-1],[9,-1],[11,-1],[13,1],[15,1],[16,1],[17,1],[18,1],[19,1]],[[92,1],[93,1],[94,1],[95,1]]]
];

function rows(P,l,sign){
  const vs=P.ambient?P.ambient.map(t=>[t.d,t[sign?'Q':'P'][l]]):P.marks.map(t=>[4,t[sign][l]]);
  const dim=vs.reduce((s,r)=>s+r[0],0), out=[];
  let off=0;for(const [d,ls]of vs){for(const x of ls){const row=Array(dim).fill(0);for(let i=0;i<d;i++)row[off+i]=x[i];out.push(row)}off+=d}return out;
}
function rank(A){
 if(!A.length)return 0; const R=A.map(v=>v.map(BigInt));let h=0;
 for(let j=0;j<A[0].length&&h<R.length;j++){let i=h;while(i<R.length&&!R[i][j])i++;if(i===R.length)continue;
 [R[i],R[h]]=[R[h],R[i]];
 for(let k=h+1;k<R.length;k++)if(R[k][j]){const u=R[k][j],v=R[h][j];for(let t=j;t<A[0].length;t++)R[k][t]=v*R[k][t]-u*R[h][t];
 let g=0n;for(let t=j+1;t<A[0].length;t++){let q=R[k][t];while(q)[g,q]=[q,g%q];}
 if(g<0n)g=-g;if(g>1n)for(let t=j+1;t<A[0].length;t++)R[k][t]/=g;}h++;
 }return h;
}
function isdim(A,B){return A.length+B.length-rank(A.concat(B))};
function lapply(x,M){const out=Array(x.length).fill(0);for(let i=0;i<x.length;i++)if(x[i])for(let j=0;j<x.length;j++)out[j]+=x[i]*M[i][j];return out};
function getA(P,s){const R=P.R[2];return s?R.map((x,i)=>x.map((y,j)=>+(i===j)-R[j][i])):R}
function rankcharges(P,sign){
const M=Object.fromEntries(Array.from({length:15},(_,i)=>[i+1,rows(P,i+1,sign)]));
const K=[1,4,5,8,9,12,13];const AM2=M[2], AM3=M[3], E4=getA(P,sign);
return {delta:[AM3.length,AM2.length],x4:[isdim(AM3,M[4]),isdim(AM2,M[4])],x4raw:[rank(AM3.map(x=>lapply(x,E4))),rank(AM2.map(x=>lapply(x,E4)))],K:K.map(l=>[l,isdim(AM3,M[l]),isdim(AM2,M[l])])};
}

const Id=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)));
const sub=(A,B)=>A.map((v,i)=>v.map((x,j)=>x-B[i][j]));
const add=(A,B)=>A.map((v,i)=>v.map((x,j)=>x+B[i][j]));
const tr=A=>Array.from({length:A[0].length},(_,i)=>A.map(r=>r[i]));
function ap(a,B){const v=Array(B[0].length).fill(0);for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<v.length;j++)v[j]+=a[i]*B[i][j];return v;}
const mm=(A,B)=>A.map(a=>ap(a,B));const dot=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0);
const bdiag=As=>{const sz=As.map(M=>M.length),n=sz.reduce((x,y)=>x+y,0);let off=0;const out=[];for(const M of As){for(const row of M)out.push([...Array(off).fill(0),...row,...Array(n-off-M.length).fill(0)]);off+=M.length}return out};
const K=[1,4,5,8,9,12,13];
function getRaw(P,s){
 const R=P.R??[bdiag(P.Q.map(t=>t[0])),bdiag(P.Q.map(t=>t[1])),bdiag(P.e.map(t=>t[4]))];
 if(!P.R)for(const[i,j,x]of P.n4)R[2][i][j]+=x;
 const I=Id(R[0].length);
 const Q=s?R.map(r=>sub(I,tr(r))):R;
 const M=Object.fromEntries(Array.from({length:15},(_,i)=>[i+1,rows(P,i+1,s)]));
 const A=Object.fromEntries(Array.from({length:15},(_,i)=>[i+1,rows(P,i+1,1-s)]));
 return {Q,M,A,n:I.length,name:P.rep||'E44',s};
}
function buildRawCheck(E,D){
const assert=(x,m)=>{if(!x)throw Error(m)};
const A=getRaw(E,0),B=getRaw(D,1),n=A.n+B.n;
const S={Q:[0,1,2].map(j=>bdiag([A.Q[j],B.Q[j]])),M:{},A:{}};
for(let l=1;l<16;l++){S.M[l]=A.M[l].map(v=>[...v,...Array(B.n).fill(0)]).concat(B.M[l].map(v=>[...Array(A.n).fill(0),...v]));S.A[l]=A.A[l].map(v=>[...v,...Array(B.n).fill(0)]).concat(B.A[l].map(v=>[...Array(A.n).fill(0),...v]));}
const N=Id(n).map(v=>v.map(_=>0));
for(const [f,v] of MODES) for(const [i,x] of f)for(const[j,y]of v)N[i][A.n+j]+=x*y;
N[24][21]++;N[25][21]++;
const eq=(x,y)=>x.every((v,i)=>v.every((t,j)=>t===y[i][j]));
const zer=x=>x.every(v=>v.every(y=>!y));
const D2=add(S.Q[1],N);
assert(zer(mm(S.Q[1],N))&&eq(mm(N,S.Q[1]),N),'actual strict routing');
assert(eq(mm(N,S.Q[0]),mm(S.Q[0],N))&&eq(mm(N,S.Q[2]),mm(S.Q[2],N)),'fixed first and fourth commutators');
assert(eq(mm(D2,D2),D2)&&zer(mm(D2,tr(S.A[2])))&&eq(mm(S.M[2],D2),S.M[2]),'actual second head');
const cmp=(A)=>tr(A).map((v,i)=>v.map((x,j)=>+(i===j)-x));
const qNew=[S.Q[0],D2,S.Q[2]], heads=[1,2,4];
for(const sign of [0,1]){
 const U=sign?S.A:S.M,V=sign?S.M:S.A,Q=sign?qNew.map(cmp):qNew;
 for(const i of [0,1,2]){
  const h=heads[i],q=Q[i];
  assert(eq(mm(q,q),q)&&eq(mm(U[h],q),U[h])&&zer(mm(q,tr(V[h]))),'signed literal head');
  for(let j=0;j<i;j++)assert(eq(mm(q,Q[j]),mm(Q[j],q)),'signed commutator');
  for(let l=1;l<16;l++)if(!(l&h))assert(zer(mm(mm(U[l],q),tr(V[l]))),'signed literal carried mark');
 }
}
function unitRank(A){
 const M=A.map(v=>v.map(BigInt));let d=0;
 while(d<M.length){let ii=-1,jj=-1;for(let i=d;i<M.length&&ii<0;i++)for(let j=d;j<M[i].length;j++)if(M[i][j]===1n||M[i][j]===-1n){ii=i;jj=j;break;}
 if(ii<0)break;
 [M[ii],M[d]]=[M[d],M[ii]];for(const row of M)[row[jj],row[d]]=[row[d],row[jj]];
 const r=M[d][d];for(let i=d+1;i<M.length;i++){const f=M[i][d]*r;for(let j=d;j<M[i].length;j++)M[i][j]-=f*M[d][j];}d++;
 }
 return [d,rank(M.slice(d).map(v=>v.slice(d)))];
}
const data=[];
for(const s of [0,1]){
 const U=s?S.A:S.M,Q=s?qNew.map(cmp):qNew, old=s?cmp(S.Q[1]):S.Q[1],a=s?60:80;
 for(const [h,l,i] of [[1,3,0],[1,5,0],[1,7,0],[4,5,2]]){
  const u=unitRank(mm(U[l],Q[i]));
  assert(U[l].length===U[h].length&&u[0]===U[l].length&&u[1]===0,'fixed companion unit');
 }
 const before=unitRank(mm(U[3],old)),after=unitRank(mm(U[3],Q[1]));
 assert(U[3].length===a&&U[2].length===a&&before.join()=== (s?'47,0':'67,0')&&after.join()===(s?'54,0':'74,0'),'whole primitive partner Smith');
 data.push([s,a,before,after]);
}
const Wrows=[A,getRaw(E,1),getRaw(D,0),B].map(z=>{
  function cap(W){const Z=W.flatMap(l=>z.A[l]);return [z.n-rank(Z.concat(z.A[3])),z.n-rank(Z.concat(z.A[2]))];}
  return [z.name,z.s,[z.M[3].length,z.M[2].length],cap([4]),cap([4,9,12])];
});
assert(D.count===12,'actual original D supply');
assert(N.reduce((s,v)=>s+v.filter(Boolean).length,0)===120&&Math.max(...N.flat().map(Math.abs))===1,'sparse witness checks');
const plist=x=>x.length===0?[[]]:x.flatMap((a,i)=>plist(x.slice(0,i).concat(x.slice(i+1))).map(z=>[a,...z]));
const left=(p,frames)=>frames.map(f=>f.map(x=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0)));
const key=xs=>xs.map(f=>f.join()).sort().join(';');
const perms=plist([1,2,4,8]), seen=new Set(), placements=[];
for (const p of perms) if(!seen.has(key(left(p,D.frames)))){seen.add(key(left(p,D.frames)));placements.push(p);}
const Eused=new Set(placements.flatMap(p=>left(p,E.frames).map(f=>f.join())));
const Dused=new Set(placements.flatMap(p=>left(p,D.frames).map(f=>f.join())));
const overlap=[...Eused].filter(x=>Dused.has(x)).length;
assert(placements.length===12&&Eused.size===48&&Dused.size===288&&!overlap,'original transport allocation');
return {data,Wrows,Dcount:D.count,modes:MODES.length,Nentries:120, transport:[placements.length,Eused.size,Dused.size,overlap],placements};
}


const ETAIL=[
 [[2,4,8,1],[2,4,1,8]],[[2,8,4,1],[2,8,1,4]],[[4,1,8,2],[4,1,2,8]],[[4,2,8,1],[4,2,1,8]]
];
function frozenAllocation(Esource,Dsource){
 const stop=Esource.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas=");
 let code=Esource.slice(0,stop).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 const EG=new Function(code+`
const graph=degreeOneNaturalCompanionQuartets(), atlas=graphQuartetOrbitClasses(1,graph);
return atlas.allBad.map(rep=>[rep,complementaryCoordinatePacket(graph,rep)]);`)();
 const E=buildE(Esource),D=buildD(Dsource);
 const raw=buildRawCheck(E,D),P=raw.placements;
 const xorApp=(p,x)=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0);
 const left=(p,frames)=>frames.map(f=>f.map(x=>xorApp(p,x)));
 const key=xs=>xs.map(f=>f.join()).sort().join(';');
 const assert=(x,m)=>{if(!x)throw Error(m)};
 const usedE=new Set(),usedD=new Set();
 const out=[], sameTransport=[];
 const B=getRaw(D,1),N=Array.from({length:44},()=>Array(96).fill(0));
 for(const[f,v]of MODES)for(const[i,x]of f)for(const[j,y]of v)N[i][j]+=x*y;
 for(const p of P){
  const pair=ETAIL.find(a=>a[0].join()===p.join()),e=pair?pair[1]:p;
  const frames=left(e,E.frames), hit=EG.find(([_,x])=>key(x.frames)===key(frames));
  assert(hit,'missing frozen accepted E orbit');const [rep,F]=hit;
  const seq=[1,2,4,8];
  const J=frames.flatMap(f=>seq.map(j=>4*F.frames.findIndex(w=>w.join()===f.join())+seq.indexOf(xorApp(e,j))));
  for(let i=16;i<44;i++)J.push(i);
  assert(new Set(J).size===44&&Math.min(...J)===0&&Math.max(...J)===43,'not chart coordinate iso');
  for(let l=1;l<16;l++)for(const s of [0,1]){
   const A=rows(E,l,s),B=rows(F,l,s),nulls=rows(F,l,1-s),perm=A.map(r=>{
    const v=Array(44).fill(0);for(let i=0;i<44;i++)v[J[i]]=r[i];return v;
   });
   assert(A.length===B.length&&perm.every(a=>nulls.every(b=>dot(a,b)===0)),'actual chart marks changed');
  }
  const R=F.R.map(M=>J.map(i=>J.map(j=>M[i][j])));
  const rawG=buildRawCheck({...E,R},D);
  assert(rawG.data.join()===raw.data.join(),'bad primitive comparison in frozen placement');
  for(const f of F.frames.map(x=>x.join())){assert(!usedE.has(f),'E reuse');usedE.add(f);}
  for(const f of left(p,D.frames).map(x=>x.join())){assert(!usedD.has(f),'D reuse');usedD.add(f);}
  
  const simFrames=left(p,E.frames),sim=EG.find(([_,x])=>key(x.frames)===key(simFrames))[1];
  const Ksim=simFrames.flatMap(f=>seq.map(j=>4*sim.frames.findIndex(w=>w.join()===f.join())+seq.indexOf(xorApp(p,j))));
  for(let i=16;i<44;i++)Ksim.push(i);
  const equal=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j]));
  sameTransport.push([p, ...[0,2].map(j=>equal(mm(Ksim.map(i=>Ksim.map(k=>sim.R[j][i][k])),N),mm(N,B.Q[j])))]);
  out.push([p,e,rep,rawG.data]);
 }
 assert(usedE.size===48&&usedD.size===288&&[...usedE].every(f=>!usedD.has(f)),'not disjoint old charts');
 assert(sameTransport.filter(row=>row[1]&&row[2]).length===8,'same-transport scope check');
 return {out,sameTransport,census:[out.length,usedE.size,usedD.size,0]};
}

function null2(M,n){
 const b=Array(n).fill(0n);
 for(const r of M){let v=0n;for(let i=0;i<n;i++)if(r[i]&1)v|=1n<<BigInt(i);
  while(v){const c=v&-v,i=c.toString(2).length-1;if(!b[i]){b[i]=v;break;}v^=b[i];}
 }
 const out=[];
 for(let i=0;i<n;i++)if(!b[i]){
  let v=1n<<BigInt(i);
  for(let j=i-1;j>=0;j--)if(b[j]){let u=v&b[j],p=0;while(u){p^=1;u&=u-1n;}if(p)v|=1n<<BigInt(j);}
  out.push(Array.from({length:n},(_,k)=>Number(v>>BigInt(k)&1n)));
 }
 return out;
}
function opts(T,M,f2){
 if(!f2)throw Error('this certificate solves the complete residual binary system');
 const ker=null2;
 const split=(C,s,a,b)=>{
   const V=(s===0?C.Q[1]:tr(sub(C.Q[1],Id(C.n)))).concat((s===0?sub(C.Q[0],Id(C.n).map(v=>v.map(x=>x*a))):tr(sub(C.Q[0],Id(C.n).map(v=>v.map(x=>x*a))))),
 (s===0?sub(C.Q[2],Id(C.n).map(v=>v.map(x=>x*b))):tr(sub(C.Q[2],Id(C.n).map(v=>v.map(x=>x*b))))));return ker(V,C.n);
 };
 const nv=[];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)nv.push([split(T,0,a,b),split(M,1,a,b)]);
 const dim=nv.map(([F,V])=>F.length*V.length),n=dim.reduce((a,b)=>a+b,0);
 const raw=[],mk=[];
 for(const l of K){
  let count=0; const Fp=T.M[l].map(row=>nv.map(([F,V])=>F.map(f=>dot(f,row)))), 
    Vp=M.A[l].map(row=>nv.map(([F,V])=>V.map(v=>dot(v,row))));
  for(const fs of Fp)for(const vs of Vp){let row=[];
   for(let k=0;k<4;k++)for(const a of fs[k])for(const b of vs[k])row.push(a*b);
   if(row.some(Boolean)){raw.push(row);count++;}
  }
  mk.push(count);
 }
 const B=ker(raw,n);
 return {nv,n,dim,mk,raw,B};
}

function fullBinaryCertificate(E,D){
 const T=[getRaw(E,0),getRaw(D,1)],offset=[0,T[0].n],P=T.flatMap((z,i)=>z.M[3].map(v=>({v,i})));
 const lb=[0,T[0].M[3].length],h=P.length,n=T.reduce((a,b)=>a+b.n,0);
 const rb=(v,k)=>v.reduce((r,x,j)=>x&1?r|(1n<<BigInt(j+k)):r,0n);
 const base=P.map(({v,i})=>rb(ap(v,T[i].Q[1]),offset[i]));
 const H=[];
 const vars=[];
 for(let i=0;i<2;i++)for(let j=0;j<2;j++){
  const X=opts(T[i],T[j],true);const modes=[];
  for(const [F,V]of X.nv)for(const f of F)for(const v of V){
   const b=rb(v,offset[j]), r=T[i].M[3].map(x=>dot(x,f)&1?b:0n);
   modes.push(r);
  }
  for(const B of X.B){
   const out=Array(h).fill(0n);
   for(let c=0;c<modes.length;c++)if(B[c]&1)for(let l=0;l<modes[c].length;l++)out[lb[i]+l]^=modes[c][l];
   if(out.some(Boolean))H.push(out);
  }
  vars.push([i,j,X.dim,X.mk,X.n,X.B.length]);
 }
 if(vars.map(x=>[x[4],x[5]].join()).join(';')!=='76,30;608,150;56,32;448,0')
  throw Error('incomplete or wrong marked Hom basis');
 const N=Id(n).map(v=>v.map(_=>0));
 for(const[f,v]of MODES)for(const[i,x]of f)for(const[j,y]of v)N[i][44+j]+=x*y;
 N[24][21]++;N[25][21]++;
 const Praw=P.map(({v,i})=>i?[...Array(44).fill(0),...v]:[...v,...Array(96).fill(0)]);
 const B=base.map((v,i)=>v^rb(ap(Praw[i],N),0));
 const bit=x=>(x&-x).toString(2).length-1;
 const A=Array(n).fill(0n),J=Array(n).fill(0n),K0=[];
 for(let i=0;i<h;i++){
  let b=B[i],x=1n<<BigInt(i);
  while(b){const k=bit(b);if(!A[k]){A[k]=b;J[k]=x;break;}b^=A[k];x^=J[k];}
  if(!b)K0.push(x);
 }
 if(K0.length!==6)throw Error('representative rank is not 74');
 function ap2(u,M){let r=0n;while(u){const j=bit(u);r^=M[j];u^=1n<<BigInt(j);}return r;}
 function into(P,b){while(b){const k=bit(b);if(!P[k]){P[k]=b;return b;}b^=P[k];}return 0n;}
 function reduce(P,b){while(b){const k=bit(b);if(!P[k])return b;b^=P[k];}return 0n;}
 function pre(b){let u=0n;while(b){const j=bit(b);if(!A[j])return null;b^=A[j];u^=J[j];}return u;}
 const W=Array(n).fill(0n),U=K0.slice(),progress=[];let d=0;
 for(;d<U.length;){
  const count=U.length;
  for(;d<count;d++){
   const u=U[d];
   for(const Hmode of H){
    const v=into(W,ap2(u,Hmode));
    if(v){const x=pre(v);if(x===null)throw Error('invariant not contained in representative image');U.push(x);}
   }
  }
  progress.push([U.length,W.filter(Boolean).length]);
 }
 if(U.length!==44||W.filter(Boolean).length!==38||H.length!==182)throw Error('wrong invariant dimensions');
 const UB=Array(h).fill(0n);for(const u of U)if(!into(UB,u))throw Error('dependent domain basis');
 for(const u of U){
  if(reduce(W,ap2(u,B)))throw Error('representative does not preserve invariant');
  for(const Hmode of H)if(reduce(W,ap2(u,Hmode)))throw Error('marked variation does not preserve invariant');
 }
 function supp(x){const R=[]; while(x){let j=bit(x);R.push(j);x^=1n<<BigInt(j);}return R;}
 return {vars,comparisonRows:h,representativeRank:h-K0.length,
          nonzeroComparisonModes:H.length,progress,dim:[U.length,W.filter(Boolean).length],
          U:U.map(supp),W:W.filter(Boolean).map(supp)};
}

function normalizeAll(Esource,Dsource){
 const stop=Esource.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas=");
 let code=Esource.slice(0,stop).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 const EA=new Function(code+`
const graph=degreeOneNaturalCompanionQuartets(), atlas=graphQuartetOrbitClasses(1,graph);
return atlas.allBad.map(rep=>[rep,complementaryCoordinatePacket(graph,rep)]);`)();
 const E=buildE(Esource), seq=[1,2,4,8];
 function perms(v){return v.length?v.flatMap((x,j)=>perms(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];}
 const xorApp=(p,x)=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0);
 const left=(p,frames)=>frames.map(f=>f.map(x=>xorApp(p,x)));
 const key=xs=>xs.map(f=>f.join()).sort().join(';');
 const Eclasses=new Map(), Edata=[];
 for(const p of perms(seq)){
  const frames=left(p,E.frames), hit=EA.find(([_,x])=>key(x.frames)===key(frames));
  if(!hit)throw Error('missing original E frame');
  const [rep,F]=hit;
  const J=frames.flatMap(f=>seq.map(j=>4*F.frames.findIndex(w=>w.join()===f.join())+seq.indexOf(xorApp(p,j))));
  for(let i=16;i<44;i++)J.push(i);
  if(new Set(J).size!==44||Math.min(...J)!==0||Math.max(...J)!==43)throw Error('wrong E perm');
  for(let l=1;l<16;l++)for(const q of [0,1]){
   const A=rows(E,l,q),B=rows(F,l,q),V=rows(F,l,1-q),P=A.map(r=>{
    const v=Array(44).fill(0);for(let i=0;i<44;i++)v[J[i]]=r[i];return v;
   });
   if(A.length!==B.length||P.some(a=>V.some(b=>dot(a,b)!==0)))throw Error('actual labels mismatch');
  }
  const R=F.R.map(M=>J.map(i=>J.map(j=>M[i][j])));
  const k=R.flat().map(v=>v.map(t=>t&1).join('')).join('');
  if(!Eclasses.has(k)){Eclasses.set(k,{R,ps:[],reps:[]});}
  Eclasses.get(k).ps.push(p);Eclasses.get(k).reps.push(rep);Edata.push({R,p,rep});
 }
 const D=typ=>{
  const stop=Dsource.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
  return new Function(Dsource.slice(0,stop)+`
  const graph=degreeOneNaturalCompanionQuartets(),atlas=g1Head14PhysicalOrbits(graph);
  const rep="${typ.join()}",x=atlas.classes.find(a=>a.rep.join()===rep),row=data.find(a=>a.rep.join()===rep);
  const V=x.Qs.map((F,j)=>graph.atlas(F.A,row.gauge?.[j]??{})),P=V.flatMap(w=>w.W);
  return {rep:x.rep,count:x.n,marks:P.map(t=>[t.P,t.Q]),frames:P.map(t=>t.A),e:P.map(t=>t.E),n4:row.n4,Q:V.map(v=>v.R)};`)();
 };
 return {E,Eclasses:[...Eclasses.values()],Edata,D:[[1,7,2,8],[1,6,10,14],[3,15,5,1]].map(D)};
}

function compactMode(S,T){
 const n=S.n,m=T.n;
 const conv=v=>v.reduce((r,x,j)=>x&1?r|(1n<<BigInt(j)):r,0n);
 const bit=x=>(x&-x).toString(2).length-1;
 function insert(B,b){while(b){const k=bit(b);if(!B[k]){B[k]=b;return 1;}b^=B[k];}return 0;}
 function lin(M,n){
  const B=Array(n).fill(0n),C=Array(n).fill(0n);
  for(let i=0;i<M.length;i++){let b=conv(M[i]),y=1n<<BigInt(i);
   while(b){const j=bit(b);if(!B[j]){B[j]=b;C[j]=y;break;}b^=B[j];y^=C[j];}
   if(!b)throw Error('dependent literal target mark');
  }
  return (v)=>{let b=conv(v),y=0n;while(b){const j=bit(b);if(!B[j])throw Error('target escaped an honest X2');b^=B[j];y^=C[j];}return y;};
 }
 const cp=lin(T.M[2],m), P=S.M[3], tgt=T.M[2].length;
 const split=(C,s,a,b)=>{
   const V=(s===0?C.Q[1]:tr(sub(C.Q[1],Id(C.n)))).concat((s===0?sub(C.Q[0],Id(C.n).map(v=>v.map(x=>x*a))):tr(sub(C.Q[0],Id(C.n).map(v=>v.map(x=>x*a))))),
 (s===0?sub(C.Q[2],Id(C.n).map(v=>v.map(x=>x*b))):tr(sub(C.Q[2],Id(C.n).map(v=>v.map(x=>x*b))))));return null2(V,C.n);
 };
 const nv=[];
 for(let a=0;a<2;a++)for(let b=0;b<2;b++)nv.push([split(S,0,a,b),split(T,1,a,b)]);
 const dims=nv.map(([F,V])=>F.length*V.length),nd=dims.reduce((a,b)=>a+b,0);
 const bases=Array(nd).fill(0n);
 const offs=[0,dims[0],dims[0]+dims[1],dims[0]+dims[1]+dims[2]];
 const widths=nv.map(([F,V])=>V.length);
 let nr=0;
 for(const l of K){
  const Fp=S.M[l].map(row=>nv.map(([F,V])=>conv(F.map(f=>dot(f,row))))), 
    Vp=T.A[l].map(row=>nv.map(([F,V])=>conv(V.map(v=>dot(v,row)))));
  for(const fs of Fp)for(const vs of Vp){let row=0n;
   for(let k=0;k<4;k++)if(vs[k]){
    let z=fs[k];
    while(z){const b=bit(z);row|=vs[k]<<BigInt(offs[k]+b*widths[k]);z^=1n<<BigInt(b);}
   }
   if(row)nr+=insert(bases,row);
   if(nr===nd)break;
  }
  if(nr===nd)break;
 }
 // Restrict each free-solution basis mode to literal P3 and X2 coordinates.
 const vars=[];
 for(const [F,V]of nv)for(const f of F)for(const v of V){
  const w=cp(v);
  vars.push(P.reduce((r,x,j)=>dot(x,f)&1?r|(w<<BigInt(j*tgt)):r,0n));
 }
 const N=P.length*tgt, col=Array(N).fill(0n),hom=[];
 const nsol=nd-nr;
 for(let i=0;i<nd;i++)if(!bases[i]){
  let x=1n<<BigInt(i);
  for(let j=i-1;j>=0;j--)if(bases[j]){let z=x&bases[j],v=0;while(z){v^=1;z&=z-1n;}if(v)x|=1n<<BigInt(j);}
  let w=0n;
  for(let z=x;z;){const b=bit(z);w^=vars[b];z^=1n<<BigInt(b);}
  if(insert(col,w))hom.push(w.toString(16));
 }
 const base=S===T?P.map(v=>cp(ap(v,S.Q[1])).toString(16)):[];
 return {dims,nd,nr,nsol,hom,p:P.length,x:tgt,base};
}
function completeSeven(data){
 const T=data.Eclasses.flatMap((G,i)=>[0,1].map(s=>getRaw({...data.E,R:G.R},s))).concat(data.D.flatMap(d=>[0,1].map(s=>getRaw(d,s))));
 const C=T.map((S,i)=>T.map((B,j)=>compactMode(S,B)));
 return {T:C.map((r,i)=>[r[i].p,r[i].x]),C,weights:[16,16,8,8,4,4,2,2,1,1]};
}

function inventoryAssembly(Z){
 const M=Z.C.map(r=>r.map(z=>z.hom.map(x=>BigInt('0x'+x))));
 const nodes=[];
 let p=0,x=0;
 for(const [a,w]of Z.weights.entries())for(let j=0;j<w;j++){
  const [pi,xi]=Z.T[a];nodes.push({a,in:p,out:x,p:pi,x:xi});p+=pi;x+=xi;
 }
 const A0=Array(p).fill(0n);
 for(const I of nodes){
  const u=Z.C[I.a][I.a].base;
  if(u.length!==I.p)throw Error('wrong natural mark map');
  for(let k=0;k<I.p;k++)A0[I.in+k]=BigInt('0x'+u[k])<<BigInt(I.out);
 }
 return {M,nodes,A0,p,x};
}
function randomSeven(Z,nrun,seed=300309){
 const {M,nodes,A0,p,x}=inventoryAssembly(Z);
 const bit=v=>(v&-v).toString(2).length-1;
 function matrix(seed){
  const A=A0.slice();
  for(const I of nodes)for(const J of nodes){
   const H=M[I.a][J.a];if(!H.length)continue;
   let b=0n;
   for(const v of H){seed=(((Math.imul(seed,1664525)>>>0)+1013904223)>>>0);if((seed>>>25)&1)b^=v;}
   const mask=(1n<<BigInt(J.x))-1n;
   for(let j=0;j<I.p&&b;j++,b>>=BigInt(J.x))A[I.in+j]^=(b&mask)<<BigInt(J.out);
  }
  return {A,seed};
 }
 const hist={}, wins=[];let best=0;
 for(let j=0;j<nrun;j++){
  const {A,seed:z}=matrix(seed);const P=Array(x).fill(0n);let r=0;
  for(let b of A)while(b){const k=bit(b);if(!P[k]){P[k]=b;r++;break;}b^=P[k];}
  hist[r]=(hist[r]??0)+1;
  if(r>best){best=r;wins.length=0;}if(r===best&&wins.length<10)wins.push(seed);
  if(r===p)break;
  seed=z;
 }
 return {best,hist,wins,p,x};
}

function fullSevenClosure(Z,seed){
 const {M,nodes,A0,p,x}=inventoryAssembly(Z);
 const bit=v=>(v&-v).toString(2).length-1;
 const bits=v=>{const out=[];while(v){const j=bit(v);out.push(j);v^=1n<<BigInt(j);}return out;};
 const mask=n=>(1n<<BigInt(n))-1n;
 const A=A0.slice();
 for(const I of nodes)for(const J of nodes){
  const H=M[I.a][J.a];if(!H.length)continue;
  let b=0n;
  for(const v of H){seed=(((Math.imul(seed,1664525)>>>0)+1013904223)>>>0);if((seed>>>25)&1)b^=v;}
  for(let j=0;j<I.p&&b;j++,b>>=BigInt(J.x))A[I.in+j]^=(b&mask(J.x))<<BigInt(J.out);
 }
 function ins(P,v){while(v){const j=bit(v);if(!P[j]){P[j]=v;return v;}v^=P[j];}return 0n;}
 function reduce(P,v){while(v){const j=bit(v);if(!P[j])return v;v^=P[j];}return 0n;}
 const P=Array(x).fill(0n),J=Array(x).fill(0n),U=[];
 for(let i=0;i<p;i++){
  let b=A[i],w=1n<<BigInt(i);
  while(b){const k=bit(b);if(!P[k]){P[k]=b;J[k]=w;break;}b^=P[k];w^=J[k];}
  if(!b)U.push(w);
 }
 const baserank=p-U.length;
 function pre(v){let w=0n;while(v){const k=bit(v);if(!P[k])return null;v^=P[k];w^=J[k];}return w;}
 function row(u,A){let w=0n;for(const k of bits(u))w^=A[k];return w;}
 const number=Z.weights.length, V=Z.T.map(([p,x])=>Array(p).fill(0n)), W=Z.T.map(([p,x])=>Array(x).fill(0n));
 const bytype=Array.from({length:number},(_,i)=>nodes.filter(N=>N.a===i));
 let h=0, wd=0;const progress=[], count=[];
 for(;h<U.length;){
  const upto=U.length;let nV=0,nW=0;
  for(;h<upto;h++){
   const u=U[h];
   for(const I of nodes){
    const l=ins(V[I.a],(u>>BigInt(I.in))&mask(I.p));if(!l)continue;
    nV++;const index=bits(l);
    for(let j=0;j<number;j++){
     const x=Z.T[j][1];if(!x)continue;
     const shifts=index.map(i=>BigInt(i*x)), lm=mask(x);
     for(const mode of M[I.a][j]){
      let m=0n;for(const t of shifts)m^=(mode>>t)&lm;
      const w=ins(W[j],m);if(!w)continue;
      nW++;
      for(const J of bytype[j]){
       let b=pre(w<<BigInt(J.out));if(b===null)return {fails:true,base:baserank,h,U:U.length,wd,progress,type:[I.a,j]};
       U.push(b);wd++;
      }
     }
    }
   }
  }
  progress.push([U.length,wd]);count.push([nV,nW]);
 }
 // Independently verify the explicit U projections and every Hom basis closure.
 const rV=Z.T.map(([p,x])=>Array(p).fill(0n));
 for(const u of U)for(const I of nodes){
  const v=(u>>BigInt(I.in))&mask(I.p);
  if(reduce(V[I.a],v))throw Error('wrong source projection');
  ins(rV[I.a],v);
  const a=row(u,A);for(const K of nodes)if(reduce(W[K.a],(a>>BigInt(K.out))&mask(K.x)))throw Error('base A does not preserve W');
 }
 const ht=V.map(r=>r.filter(Boolean).length),wt=W.map(r=>r.filter(Boolean).length);
 if(rV.map(r=>r.filter(Boolean).length).join()!==ht.join())throw Error('source projection not exact');
 for(let i=0;i<number;i++)for(let j=0;j<number;j++)for(const u of V[i].filter(Boolean)){
  const J=bits(u).map(k=>BigInt(k*Z.T[j][1])), maskJ=mask(Z.T[j][1]);
  for(const mode of M[i][j]){
   let m=0n;for(const k of J)m^=(mode>>k)&maskJ;
   if(reduce(W[j],m))throw Error('found incomplete invariant');
  }
 }
 const ud=ht.reduce((y,v,i)=>y+v*Z.weights[i],0),dimW=wt.reduce((y,v,i)=>y+v*Z.weights[i],0);
 if(dimW!==wd)throw Error('wrong target invariant count');
 return {fails:false,base:baserank,progress,count,ht,wt,split:ud===U.length,splitRank:ud,dim:[U.length,wd],V:V.map(a=>a.filter(Boolean).map(bits)),W:W.map(a=>a.filter(Boolean).map(bits))};
}

function inventorySeven(A){
 const seq=[1,2,4,8], Y=[1,4,5],HH=[];
 for(const a of Y)for(const d of Y)if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
 function perms(v){return v.length?v.flatMap((x,j)=>perms(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];}
 const xorApp=(p,x)=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0);
 const left=(p,frames)=>frames.map(f=>f.map(x=>xorApp(p,x)));
 const key=xs=>xs.map(f=>f.join()).sort().join(';');
 const picks=[[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],[[1,6,10,14],[1,10,6,14]],[[3,15,5,1]]];
 const Eset=new Set();
 for(const e of A.Edata)for(const f of left(e.p,A.E.frames).map(f=>f.join())){
  if(Eset.has(f))throw Error('repeated literal E frame');Eset.add(f);
 }
 const Dset=new Set(),out=[];
 for(const [i,v]of picks.entries())for(const f of v){
  const frames=HH.map(h=>h.map(x=>xorApp(f,x))),tar=key(frames),D=A.D[i];
  const p=perms(seq).find(p=>key(left(p,D.frames))===tar);
  if(!p)throw Error('no published template transport for physical coset');
  for(const g of frames.map(f=>f.join())){
   if(Dset.has(g)||Eset.has(g))throw Error('non-disjoint literal original graph frame');Dset.add(g);
  }
  out.push([i,f,p]);
 }
 if(Eset.size!==96||Dset.size!==168)throw Error('bad physical support count');
 return {out,size:[Eset.size,Dset.size]};
}
function verifySevenSplit(Z,C){
 const H=Z.C.map(r=>r.map(z=>z.hom.map(x=>BigInt('0x'+x))));
 const n=Z.weights.length;
 const bit=v=>(v&-v).toString(2).length-1;
 const bb=x=>x.reduce((y,j)=>y|(1n<<BigInt(j)),0n);
 const row=(u,A)=>u.reduce((v,j)=>v^A[j],0n);
 const insert=(B,v)=>{while(v){const j=bit(v);if(!B[j]){B[j]=v;return 1;}v^=B[j];}return 0;};
 const reduce=(B,v)=>{while(v){const j=bit(v);if(!B[j])return v;v^=B[j];}return 0n;};
 const W=Z.T.map(([p,x],i)=>{const a=Array(x).fill(0n);for(const w of C.W[i])if(!insert(a,bb(w)))throw Error('dependent W');return a;});
 const U=Z.T.map(([p,x],i)=>{const a=Array(p).fill(0n);for(const u of C.V[i])if(!insert(a,bb(u)))throw Error('dependent U');return a;});
 for(let i=0;i<n;i++){
  const B=Z.C[i][i].base.map(x=>BigInt('0x'+x));
  for(const u of C.V[i])if(reduce(W[i],row(u,B)))throw Error('natural fails split invariant');
  for(let j=0;j<n;j++){
   const x=Z.T[j][1],mask=(1n<<BigInt(x))-1n;
   for(const u of C.V[i])for(const h of H[i][j]){
    let v=0n;for(const k of u)v^=(h>>BigInt(k*x))&mask;
    if(reduce(W[j],v))throw Error('full homogeneous basis fails split invariant');
   }
  }
 }
 const dU=U.map(B=>B.filter(Boolean).length),dW=W.map(B=>B.filter(Boolean).length);
 const d=Z.weights.reduce((r,w,i)=>r+w*(dU[i]-dW[i]),0);
 if(d!==24)throw Error('wrong relative invariant');
 return {dU,dW,diff:d};
}

function remainingMenu(data, donor, menus, screen){
 const Es=data.Eclasses.flatMap((G,i)=>[0,1].map(s=>getRaw({...data.E,R:G.R},s)));
 const DT=donor.flatMap(d=>[0,1].map(q=>getRaw(d,q)));
 const T=Es.concat(DT), cache=new Map();
 function get(i,j){const k=[i,j].join();if(!cache.has(k))cache.set(k,compactMode(T[i],T[j]));return cache.get(k);}
 const candidates=[];
 for(let k=0;k<menus.length;k++)if(screen[k]<=0){
  const L=menus[k].map(a=>a.join()), chosen=[...new Set(L)];
  const S=[0,1,2,3], weights=[16,16,8,8];
  for(const a of chosen){
   const z=donor.findIndex(x=>x.rep.join()===a);if(z<0)throw Error('wrong counts');
   S.push(4+2*z,5+2*z);const w=L.filter(x=>x===a).length;weights.push(w,w);
  }
  const C=S.map(i=>S.map(j=>get(i,j))), Z={T:C.map((r,i)=>[r[i].p,r[i].x]),C,weights};
  const all=randomSeven(Z,3), cl=fullSevenClosure(Z,all.wins[0]);
  candidates.push({idx:k,menu:chosen,weights:S.map((_,i)=>weights[i]),Z,all,cl});
 }
 return candidates;
}

function extendTypes(data,oldC,newD){
 const oldT=data.Eclasses.flatMap((G,i)=>[0,1].map(s=>getRaw({...data.E,R:G.R},s))).concat(data.D.flatMap(d=>[0,1].map(s=>getRaw(d,s))));
 const T=oldT.concat(newD.flatMap(d=>[0,1].map(s=>getRaw(d,s))));
 const n0=oldT.length, old=oldC.C??oldC, V=old.V.map(v=>v.slice()),W=old.W.map(v=>v.slice()), sizes=T.map(z=>[z.M[3].length,z.M[2].length]);
 if(V.length!==n0||W.length!==n0)throw Error('wrong old invariant type range');
 const bit=v=>(v&-v).toString(2).length-1;
 const bits=v=>{const out=[];while(v){const j=bit(v);out.push(j);v^=1n<<BigInt(j);}return out;};
 const bb=x=>x.reduce((y,j)=>y|(1n<<BigInt(j)),0n);
 const red=(B,v)=>{while(v){const j=bit(v);if(!B[j])return v;v^=B[j];}return 0n;};
 const ins=(B,v)=>{while(v){const j=bit(v);if(!B[j]){B[j]=v;return v;}v^=B[j];}return 0n;};
 const M=new Map(), get=(i,j)=>{
  const k=[i,j].join();if(!M.has(k)){const A=compactMode(T[i],T[j]);M.set(k,{basis:A.hom.map(x=>BigInt('0x'+x)),base:A.base.map(x=>BigInt('0x'+x))});}return M.get(k);};
 const image=(H,u,x)=>{const mk=(1n<<BigInt(x))-1n;let v=0n;for(const k of u)v^=(H>>BigInt(k*x))&mk;return v;};
 const WP=sizes.map(([p,x],i)=>{const a=Array(x).fill(0n);for(const w of W[i]??[])ins(a,bb(w));return a;});
 // Minimal target extension forced by the prescribed old source spaces.
 for(let j=n0;j<T.length;j++)for(let i=0;i<n0;i++)for(const u of V[i])for(const H of get(i,j).basis)ins(WP[j],image(H,u,sizes[j][1]));
 // All vectors in the new source whose possible images belong to the now-prescribed targets.
 for(let i=n0;i<T.length;i++){
  const p=sizes[i][0],RB=Array(p).fill(0n);
  for(let j=0;j<T.length;j++){
   const x=sizes[j][1],WPj=WP[j],B=get(i,j);if(!x)continue;
   for(const H of B.basis){const row=Array(x).fill(0n);
    for(let k=0;k<p;k++){const w=red(WPj,(H>>BigInt(k*x))&((1n<<BigInt(x))-1n));
     for(const z of bits(w))row[z]|=1n<<BigInt(k);}
    for(const r of row)ins(RB,r);
   }
   if(i===j){const row=Array(x).fill(0n);
    for(let k=0;k<p;k++){const w=red(WPj,B.base[k]);for(const z of bits(w))row[z]|=1n<<BigInt(k);}
    for(const r of row)ins(RB,r);}
  }
  const Us=[];
  for(let k=0;k<p;k++)if(!RB[k]){
   let v=1n<<BigInt(k);
   for(let q=k-1;q>=0;q--)if(RB[q]){let z=v&RB[q],par=0;while(z){par^=1;z&=z-1n;}if(par)v|=1n<<BigInt(q);}
   Us.push(bits(v));
  }
  V.push(Us);
 }
 // Verify final invariant on every type involving the new gauge, independent of how it was found.
 for(let i=0;i<T.length;i++)for(let j=0;j<T.length;j++)if(i>=n0||j>=n0){
  const B=get(i,j),Wj=WP[j],x=sizes[j][1];
  for(const u of V[i]){
   if(i===j){let w=0n;for(const k of u)w^=B.base[k];if(red(Wj,w))throw Error('new natural fails');}
   for(const H of B.basis)if(red(Wj,image(H,u,x)))throw Error('new homogeneous type fails');
  }
 }
 return {sizes,V,W:WP.map(a=>a.filter(Boolean).map(bits)),charges:V.map((u,i)=>u.length-WP[i].filter(Boolean).length),levels:V.map((u,i)=>[u.length,WP[i].filter(Boolean).length])};
}

function rankScreen(Esrc,Csrc,Jsrc,Sharp){
const assert=(v,s)=>{if(!v)throw Error(s);};
const catalog=s=>JSON.parse(s.split(/\r?\n/).find(x=>x.startsWith("const data=")).slice(11).replace(/;\s*$/,""));
const frame=[1,2,4,8], K=[1,4,5,8,9,12,13], bits=Array.from({length:128},(_,i)=>K.filter((_,k)=>(i>>k)&1)); 
const es=Esrc.split("const R=degreeOneNaturalCompanionQuartets(),atlas=")[0]
 .replace("return {frames:base.frames,masks:scalarDonors.map","return {W,Q,frames:base.frames,masks:scalarDonors.map");
const E=new Function(es+`
 const g=degreeOneNaturalCompanionQuartets(), a=graphQuartetOrbitClasses(1,g);
 return a.allBad.map(f=>{let b=complementaryCoordinatePacket(g,f);return {rep:f,W:b.W,q4:b.Q[2]};});
`)();
assert(E.length===24&&E.every(x=>x.q4.length===44),"exceptional inventory");
const cs=Csrc.split("function g1Head14DirectVerify(")[0];
const sharpLine=Sharp.split(/\r?\n/).find(x=>x.includes('positive=[{"rep":[1,2,4,9]'));
if(!sharpLine)throw Error('no published positive gauge');
const sharp=JSON.parse(sharpLine.slice(sharpLine.indexOf('positive=')+9,-1))[0];
assert(sharp.n4.length===9,"wrong approved 42nd gauge");
const T=[...catalog(Csrc),sharp,...catalog(Jsrc)];
const H=new Function("T",cs+`
const g=degreeOneNaturalCompanionQuartets(), D=g1Head14PhysicalOrbits(g);
return T.map(t=>{
 const d=D.classes.find(d=>d.rep.join()===t.rep.join());
 if(!d||d.nbad||d.Qs.length!==6)throw Error("non-clean data");
 const W=d.Qs.flatMap((f,j)=>g.atlas(f.A,t.gauge?.[j]??{}).W);
 for(const w of W)w.d=4;
 const q4=Array.from({length:96},(_,i)=>Array.from({length:96},(_,j)=>(i>>2)===(j>>2)?W[i>>2].E[4][i%4][j%4]:0));
 for(const [i,j,x] of (t.n4??[]))q4[i][j]+=x;
 return {rep:d.rep,W,q4,count:d.n,actualQ4:t.n4!==undefined};});
`)(T);
assert(H.length===46&&H.reduce((s,x)=>s+x.count,0)===660,"approved clean inventory");
assert(new Set(H.map(x=>x.rep.join())).size===46,"duplicate decoration");
const rs=B=>bits.map(S=>[0,1].flatMap(d=>[3,2].map(a=>B.W.reduce((r,w)=>r+rank2(w,
 [a,...S],d),0))));
function rank2(w,L,d){
 let v=0;for(let x=0;x<(1<<w.d);x++)if(L.every(l=>w[d?"P":"Q"][l].every(u=>
 u.reduce((s,a,j)=>s+a*((x>>j)&1),0)%2===0)))v++;
 return Math.log2(v);
}
const minus=([a,b,c,d])=>a-b+c-d;
const EC=E.map(rs),D=[EC[0],...H.map(rs)].map(x=>x.map(minus));
assert(EC.every(x=>JSON.stringify(x)===JSON.stringify(EC[0])),"all 24 E raw ranks");
const cut=(r,u,v)=>r[u]+r[v]-r[u|v], C=(u,v)=>D.map(r=>cut(r,u,v));
const col=H.map((b,i)=>({rep:b.rep,count:b.count,A4:D[i+1][2],W:D[i+1][50],
 simpleSum:cut(D[i+1],51,54),certificate:-11*D[i+1][2]+18*cut(D[i+1],54,115)}));
const ecert=-11*D[0][2]+18*cut(D[0],54,115);
assert(ecert===32&&col.every(x=>x.certificate>=-168),"linear lower bound");
const ix=f=>{const j=H.findIndex(o=>o.rep.join()===f.join());assert(j>=0,"class missing");return j;};
const a=ix([1,7,2,8]), b=ix([1,15,2,4]), b2=ix([1,15,2,7]);
let weakN=0,weakMax=-Infinity,weakEq=0;
for(let u=0;u<128;u++)for(let v=u;v<128;v++){
 const t=C(u,v), z=24*t[0]+4*t[a+1]+t[b+1];weakN++;weakMax=Math.max(weakMax,z);weakEq+=+(z===0);
}
assert(weakN===8256&&weakMax===0&&weakEq===192&&24*D[0][2]+4*D[a+1][2]+D[b+1][2]===0,"five-donor pure certificate");
assert(D[0].every((x,i)=>12*x+D[a+1][i]<=0),"12+1 pure cuts");
assert(12*cut(D[0],51,54)+cut(D[a+1],51,54)===12,"12+1 mixed witness");
const elig=col.map((x,i)=>i).filter(i=>col[i].certificate+168<=72);
const feasible=[]; let first=0;
function seek(k,L,y,s){
 if(L.length===5){if(y!==-48)return;first++;
  for(let u=0;u<128;u++)for(let v=u;v<128;v++)
   if(L.reduce((q,i)=>q+cut(D[i+1],u,v),24*cut(D[0],u,v))>0)return;
  feasible.push(L);return;
 }
 for(let p=k;p<elig.length;p++){
  const i=elig[p], c=col[i];
  if(s+c.certificate+168<=72&&L.filter(j=>i===j).length<c.count)
   seek(p,[...L,i],y+c.A4,s+c.certificate+168);
 }
}
seek(0,[],0,0);
const sorted=L=>[...L].sort((a,b)=>a-b).join();
assert(first===10&&feasible.length===2&&feasible.some(L=>sorted(L)===sorted([a,a,a,a,b]))&&
 feasible.some(L=>sorted(L)===sorted([a,a,a,a,b2])),"all five-donor possibilities");
const Qcut=([S,T],B,kind="image")=>[0,1].flatMap(dual=>[3,2].map(l=>{
 const N=B.q4.length;if(!B.q4)throw Error("no q4");
 const q=B.q4.map((v,i)=>v.reduce((z,x,j)=>((dual?(+(i===j)-B.q4[j][i]):x)&1)?z^(1n<<BigInt(j)):z,0n));
 const selected=[];let off=0;
 for(const w of B.W){for(const L of [S,T])for(let x=1;x<(1<<w.d);x++){
  if(![l,...L].every(k=>w[dual?"P":"Q"][k].every(u=>u.reduce((s,a,j)=>s+a*((x>>j)&1),0)%2===0)))continue;
  const raw=Array.from({length:w.d},(_,j)=>j).reduce((z,j)=>((x>>j)&1)?z^(1n<<BigInt(off+j)):z,0n);
  const image=Array.from({length:w.d},(_,j)=>j).reduce((z,j)=>((x>>j)&1)?z^q[off+j]:z,0n);
  if(kind==="image")selected.push(image);else if(kind==="kernel"&&!image)selected.push(raw);
 }off+=w.d;}
 return binaryRank(selected,N);
}));
function binaryRank(rows,N){
 const p=Array(N).fill(0n);let count=0;
 for(let v of rows)for(let j=N-1;j>=0;j--)if((v>>BigInt(j))&1n){
  if(p[j])v^=p[j];else{p[j]=v;count++;break;}
 }return count;
}
assert([a,b,b2].every(i=>H[i].actualQ4),"actual frozen map not loaded");
const WQ=[[1,12],[4,5,12]], Eproj=E.map(B=>Qcut(WQ,B)), ABproj=[H[a],H[b],H[b2]].map(B=>Qcut(WQ,B));
assert(Eproj.every(v=>v.join()==="9,4,10,13")&&ABproj.map(x=>x.join()).join(";")==="0,0,24,48;0,0,52,0;0,0,52,0","frozen q4 obstruction");
assert(ABproj.slice(1).every(x=>24*minus(Eproj[0])+4*minus(ABproj[0])+minus(x)===4),"five-donor failure");

// Seven-donor lower bound: extend the same exhaustive tests to six.
let sixFirst=0; const sixCut=[];
function seek6(k,L,y,s){
 const n=6-L.length;
 if(y-24*n>-48||y+48*n< -48)return;
 if(!n){if(y!==-48)return;sixFirst++;
  for(let u=0;u<128;u++)for(let v=u;v<128;v++)
   if(L.reduce((q,i)=>q+cut(D[i+1],u,v),24*cut(D[0],u,v))>0)return;
  sixCut.push(L);return;
 }
 for(let i=k;i<H.length;i++){
  const c=col[i];
  if(s+c.certificate+168<=240&&L.filter(j=>i===j).length<c.count)
   seek6(i,[...L,i],y+c.A4,s+c.certificate+168);
 }
}
seek6(0,[],0,0);
assert(sixFirst===91&&sixCut.length===11,"all six-donor unprojected tests");
const witnesses=[[[1,12],[4,5,12]],[[1,9,12],[4,5,9,12]],[[1,4],[12]]];
const wsIndex=[[33,38],[49,54],[3,32]];
const PE=witnesses.map(W=>E.map(B=>minus(Qcut(W,B))));
assert(PE.every((v,i)=>v.every(n=>n===[2,3,0][i])),"all original E q4 witness ranks");
const q1s=new Map();
for(const i of new Set(sixCut.flat())){
 assert(H[i].actualQ4,"unknown q4 in six-donor survivor");
 q1s.set(i,witnesses.map(W=>minus(Qcut(W,H[i]))));
}
const sixPost=sixCut.filter(L=>[0,1].every(j=>L.reduce((s,i)=>s+q1s.get(i)[j],24*PE[j][0])<=0));
assert(sixPost.length===4,"two projected cuts leave four six-donor candidates");
let sixKernel=sixPost.map(L=>{
 const [u,v]=wsIndex[2], val=(r,z)=>cut(r,u,v)-z;
 return L.reduce((s,i)=>s+val(D[i+1],q1s.get(i)[2]),24*val(D[0],PE[2][0]));
});
assert(sixKernel.every(x=>x===24),"all remaining six-donor menus fail actual kernel cut");

// Seven attains the stronger stated rank relaxation at residue 2.
// Canonical binary bases, then memoize span ranks of each pair of cut images.

function mod2Basis(R,N){const p=Array(N).fill(0n);for(let v of R)for(let j=N-1;j>=0;j--)if((v>>BigInt(j))&1n){if(p[j])v^=p[j];else{p[j]=v;break;}}for(let j=0;j<N;j++)if(p[j])for(let i=j+1;i<N;i++)if(p[i]&&((p[i]>>BigInt(j))&1n))p[i]^=p[j];return p.filter(v=>v);}
function makeCache(B,cs,comp=0){
 const N=B.q4.length;
 return [0,1].flatMap(d=>[3,2].map(a=>{
 const q=B.q4.map((v,i)=>v.reduce((z,x,j)=>((comp?(+(i===j)-(d?(+(i===j)-B.q4[j][i]):x)):(d?(+(i===j)-B.q4[j][i]):x))&1)?z^(1n<<BigInt(j)):z,0n));
 return cs.map(S=>{
 const out=[];let off=0;
 for(const w of B.W){for(let xx=1;xx<(1<<w.d);xx++){
 if(![a,...S].every(k=>w[d?"P":"Q"][k].every(u=>u.reduce((s,v,j)=>s+v*((xx>>j)&1),0)%2===0)))continue;
 let v=0n;for(let j=0;j<w.d;j++)if((xx>>j)&1)v^=q[off+j];if(v)out.push(v);}
 off+=w.d;}
 return mod2Basis(out,N);
 });
 }));
}
function ixRank(R,S,N){return mod2Basis([...R,...S],N).length;}
function pairStats(B,cs,ts,comp){const K=makeCache(B,cs,comp); const pp=K.map(k=>{const M=new Map();const X=k.map(v=>{const s=v.join(",");if(!M.has(s))M.set(s,{v,i:M.size});return M.get(s);});return {X,N:B.q4.length,m:new Map()};});
 return ts.map(({ij:[i,j]})=>pp.map(({X,N,m})=>{const x=X[i],y=X[j],u=Math.min(x.i,y.i)*128+Math.max(x.i,y.i);if(!m.has(u))m.set(u,ixRank(x.v,y.v,N));return m.get(u);}));}

const Y=ix([1,6,10,14]), Z=ix([3,15,5,1]);
const exactTerms=[];
for(let i=0;i<128;i++)for(let j=i;j<128;j++)exactTerms.push({ij:[i,j]});
const wholeProfiles=E.map(B=>[0,1].map(comp=>pairStats(B,bits,exactTerms,comp)));
const sig=JSON.stringify(wholeProfiles[0]);
assert(wholeProfiles.every(A=>JSON.stringify(A)===sig),"all 24 E projected rank profiles");
const trial=[a,a,a,a,Y,Y,Z];
const projected=new Map([a,Y,Z].map(i=>{
 assert(H[i].actualQ4,"nonliteral q4 in seven-donor example");
 return [i,[0,1].map(comp=>pairStats(H[i],bits,exactTerms,comp))];
}));
let sevenMax=[-Infinity,-Infinity,-Infinity,-Infinity,-Infinity],sevenEq=[0,0,0,0,0];
for(let i=0;i<exactTerms.length;i++){
 const [u,v]=exactTerms[i].ij;
 const w=trial.reduce((s,j)=>s+cut(D[j+1],u,v),24*cut(D[0],u,v));
 const pp=[0,1].map(k=>trial.reduce((s,j)=>s+minus(projected.get(j)[k][i]),24*minus(wholeProfiles[0][k][i])));
 const n=[w,pp[0],w-pp[0],pp[1],w-pp[1]];
 sevenMax=sevenMax.map((x,j)=>Math.max(x,n[j]));sevenEq=sevenEq.map((x,j)=>x+(n[j]===0));
}
assert(sevenMax.every(x=>x===0)&&trial.reduce((s,j)=>s+D[j+1][2],24*D[0][2])===0,"seven donor stronger rank certificate");

let total7=0; const pure7=[];
function sk7(k,L,y,s){
 const n=7-L.length;if(y-24*n>-48||y+48*n< -48)return;
 if(!n){if(y!==-48)return;total7++;
  for(let u=0;u<128;u++)for(let v=u;v<128;v++)if(L.reduce((q,i)=>q+cut(D[i+1],u,v),24*cut(D[0],u,v))>0)return;
  pure7.push(L);return;
 }
 for(let i=k;i<H.length;i++){
 const c=col[i];
 if(s+c.certificate+168<=408&&L.filter(j=>i===j).length<c.count)
  sk7(i,[...L,i],y+c.A4,s+c.certificate+168);
 }
}
sk7(0,[],0,0);
const unknown=[...new Set(pure7.flat())].filter(k=>!H[k].actualQ4);
for(const i of new Set(pure7.flat()))if(H[i].actualQ4&&!projected.has(i))projected.set(i,[0,1].map(comp=>pairStats(H[i],bits,exactTerms,comp)));
const definite=pure7.filter(L=>L.every(i=>H[i].actualQ4)),yes=definite.filter(L=>{
 for(let i=0;i<exactTerms.length;i++){
 const [u,v]=exactTerms[i].ij;
 const w=L.reduce((s,j)=>s+cut(D[j+1],u,v),24*cut(D[0],u,v));
 const pp=[0,1].map(k=>L.reduce((s,j)=>s+minus(projected.get(j)[k][i]),24*minus(wholeProfiles[0][k][i])));
 if(pp.some(t=>t>0||w-t>0))return false;
 }
 return true;
});
return {total7,pure:pure7.length,classes:[...new Set(pure7.flat())].map(i=>H[i].rep),unknown:unknown.map(i=>H[i].rep),unknownMenus:pure7.filter(L=>L.some(i=>unknown.includes(i))).map(L=>L.map(i=>H[i].rep)),yes:yes.map(L=>L.map(i=>H[i].rep))};
}

function readAdditionalClean(Dsource,reps){
 const stop=Dsource.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 return new Function("reps",Dsource.slice(0,stop)+`
 const graph=degreeOneNaturalCompanionQuartets(),atlas=g1Head14PhysicalOrbits(graph);
 return reps.map(rep=>{
 const x=atlas.classes.find(a=>a.rep.join()===rep.join()),row=data.find(a=>a.rep.join()===rep.join());
 if(!row||!x||x.nbad)throw Error("wrong approved donor gauge");
 const V=x.Qs.map((F,j)=>graph.atlas(F.A,row.gauge?.[j]??{})),P=V.flatMap(w=>w.W);
 return {rep:x.rep,count:x.n,marks:P.map(t=>[t.P,t.Q]),frames:P.map(t=>t.A),e:P.map(t=>t.E),n4:row.n4,Q:V.map(v=>v.R)};});`)(reps);
}
function exhaustSeven(Esource,Dsource,Jsource,Sharp){
 const screen=rankScreen(Esource,Dsource,Jsource,Sharp);
 if(screen.total7!==2505||screen.pure!==316||screen.unknown.length||screen.yes.length!==11)throw Error('incomplete seven-donor census');
 const raw=normalizeAll(Esource,Dsource), Z=completeSeven(raw), C=fullSevenClosure(Z,300309);
 if(C.fails||C.base!==1704||C.dim.join()!=='812,788'||!C.split)throw Error('bad original full Hom certificate');
 const used=[...new Set(screen.yes.flat().map(x=>x.join()))],old=raw.D.map(x=>x.rep.join()),oldSet=new Set(old);
 const extra=readAdditionalClean(Dsource,used.filter(x=>!oldSet.has(x)).map(x=>x.split(',').map(Number)));
 const verifyBase=verifySevenSplit(Z,C), extended=extendTypes(raw,C,extra),types=raw.D.concat(extra);
 const charges=Object.fromEntries(types.map((x,i)=>[x.rep.join(),extended.charges[4+2*i]+extended.charges[5+2*i]]));
 const sums=screen.yes.map(js=>96+js.reduce((s,x)=>s+charges[x.join()],0));
 if(sums.join()!=='-24,24,24,20,20,-24,-20,16,16,-28,-24')throw Error('wrong common split charges');
 const detailed=remainingMenu(raw,types,screen.yes,sums);
 const want=[[0,1704,842,818],[5,1706,840,818],[6,1706,812,790],[9,1706,834,812],[10,1706,806,784]];
 const got=detailed.map(o=>[o.idx,o.cl.base,...o.cl.dim]);
 if(JSON.stringify(got)!==JSON.stringify(want)||detailed.some(o=>o.cl.fails||!o.cl.split||o.cl.base!==o.all.best))throw Error('remaining menu certificate failure');
 return {rankScreen:screen,inventory:inventorySeven(raw),base:{verifyBase,types:Z.T,V:C.V,W:C.W},types:types.map(x=>x.rep),charges,sums,extended,
  detailed:detailed.map(o=>({idx:o.idx,menu:o.menu,weights:o.weights,all:o.all,
   comparison:o.Z.T,matrices:o.Z.C.map(r=>r.map(z=>[z.nd,z.nsol,z.hom.length])),invariant:o.cl}))};
}

const fs=require('fs');
const files=process.argv.slice(2);
if(files.length!==4)throw Error('expected published exceptional, clean, joint conjugation, and sharp-boundary JavaScript sources, in this order');
console.log(JSON.stringify(exhaustSeven(...files.map(f=>fs.readFileSync(f,'utf8'))),null,2));
