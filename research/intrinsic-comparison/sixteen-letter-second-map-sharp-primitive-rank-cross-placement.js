// Usage: node replay.js [raw-E source .js] [raw-D source .js]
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
  out.push([p,e,rep,rawG.data,R]);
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

function frozenGlobalBound(Esource,Dsource){
 const E=buildE(Esource),D=buildD(Dsource),AL=frozenAllocation(Esource,Dsource);
 const F=AL.out.map(x=>getRaw({...E,R:x[4]},0)), G=getRaw(D,1), R=F.concat(G);
 const C=fullBinaryCertificate(E,D), n=[44,96];
 const to=(A,n)=>A.map(a=>Array.from({length:n},(_,i)=>+a.includes(i)));
 const U= [to(C.U.map(v=>v.filter(x=>x<20)),20),to(C.U.map(v=>v.filter(x=>x>=20).map(x=>x-20)),60)];
 const W= [to(C.W.filter(v=>v.every(x=>x<44)),44),to(C.W.filter(v=>v.every(x=>x>=44)).map(v=>v.map(x=>x-44)),96)];
 const ranks=[U[0],U[1],W[0],W[1]].map((M,i)=>M[0].length-null2(M,M[0].length).length);
 if(ranks.join()!=='16,28,6,32')throw Error('wrong split invariant ranks');
 const RAW=R.map((T,i)=>mm(U[i===12?1:0],T.M[3]));
 const WA=W.map((W,i)=>null2(W,n[i]));
 const label=R.map((_,i)=>i===12?'D':AL.out[i][2]);
 const hist={},fail=[];
 for(let i=0;i<R.length;i++)for(let j=0;j<R.length;j++){
  const S=R[i],T=R[j],X=opts(S,T,true);
  const x=RAW[i],y=WA[j===12?1:0];
  const unit=Math.max(...x.map(u=>y.every(v=>!(dot(ap(u,S.Q[1]),v)&1))?0:1));
  if(i===j&&unit)fail.push({i,j,type:'natural'});
  const dir=[i===12?'D':'E',j===12?'D':'E'].join(''),key=[dir,X.n,X.B.length].join();
  hist[key]=(hist[key]??0)+1;
  let unsupported=0;
  const Fp=x.map(row=>X.nv.map(([F,V])=>F.map(f=>dot(f,row)&1))), 
    Vp=y.map(row=>X.nv.map(([F,V])=>V.map(v=>dot(v,row)&1)));
  function bb(v){let r=0n;for(let i=0;i<v.length;i++)if(v[i]&1)r|=1n<<BigInt(i);return r;}
  const M=X.B.map(bb);
  for(const fs of Fp)for(const vs of Vp){let row=[];
   for(let k=0;k<4;k++)for(const a of fs[k])for(const b of vs[k])row.push(a*b);
   let bs=bb(row);if(!bs)continue;
   if(M.some(a=>{let k=a&bs,v=0;while(k){v^=1;k&=k-1n;}return v;}))unsupported++;
  }
  if(unsupported)fail.push({i,j,type:'homogeneous',unsupported});
 }
 if(fail.length)throw Error('a frozen-gauge Hom failed the common split invariant');
 return {ranks,hist,labels:label,fail};
}

const fs=require('fs');
const Esource=fs.readFileSync(process.argv[2]??"research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js",'utf8'),Dsource=fs.readFileSync(process.argv[3]??"research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js",'utf8');
console.log(JSON.stringify(frozenGlobalBound(Esource,Dsource),null,2));
