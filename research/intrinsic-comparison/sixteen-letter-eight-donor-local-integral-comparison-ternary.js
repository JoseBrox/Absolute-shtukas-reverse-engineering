/* Node independent signed graph audit and exact F3 affine feasibility.
Use original E/G source files at Absolute-shtukas-reverse-engineering main 1dacf6107d82ff78ff0ff94e17121302b24207fd. */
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


const zz=[0n,0n], pos=(r,k)=>Number(r[0]>>BigInt(k)&1n)+2*Number(r[1]>>BigInt(k)&1n), mod=a=>(a%3+3)%3;
const bs=(a)=>a.reduce(([u,v],x,i)=>mod(x)===1?[u|(1n<<BigInt(i)),v]:mod(x)===2?[u,v|(1n<<BigInt(i))]:[u,v],zz);
const emp=v=>!(v[0]|v[1]), hi=a=>a.toString(2).length-1, low=a=>hi(a&-a);
const sign=(v,k)=>k===1?v:[v[1],v[0]], sh=(v,i)=>[v[0]<<BigInt(i),v[1]<<BigInt(i)];
const sm=(A,B)=>{const [a,b]=A,[c,d]=B,z=~(a|b),w=~(c|d);return [(z&c)|(a&w)|(b&d),(z&d)|(a&c)|(b&w)];};
const pure=j=>[1n<<BigInt(j),0n];
function sup(z,fn){for(let k=0;k<2;k++)for(let v=z[k];v;v&=v-1n)fn(low(v),k+1);}
const act=(z,rows)=>{let r=zz;sup(z,(i,j)=>{r=sm(r,sign(rows[i],j));});return r;};
const par=u=>{let n=0;for(;u;u&=u-1n)n++;return n;};
const pdot=(a,b)=>mod(par(a[0]&b[0])+par(a[1]&b[1])+2*(par(a[0]&b[1])+par(a[1]&b[0])));
function gauss(n) {
  const B=Array(n).fill(null),J=Array(n).fill(null);let dim=0;
  function put(x,tag=zz){
    while(!emp(x)){
     const i=hi(x[0]|x[1]),v=pos(x,i);
     if(!B[i]){B[i]=sign(x,v);J[i]=sign(tag,v);dim++;return true;}
     x=sm(x,sign(B[i],3-v));tag=sm(tag,sign(J[i],3-v));
    }
    return false;
  }
  function coord(x){let tag=zz;while(!emp(x)){const i=hi(x[0]|x[1]),v=pos(x,i);if(!B[i])throw Error("outside actual target");x=sm(x,sign(B[i],3-v));tag=sm(tag,sign(J[i],v));}return tag;}
  function ker(){
   const out=[];
   for(let j=0;j<n;j++)if(!B[j]){
    let z=pure(j);
    for(let i=0;i<n;i++)if(B[i]){const v=pdot(B[i],z);if(v)z=sm(z,sign(pure(i),3-v));}
    out.push(z);
   }
   return out;
  }
  return {put,coord,ker,B,get dim(){return dim;}};
}
function teigen(C,k,a,c,src) {
 const Q=(src?C.Qt:C.Q), V=gauss(C.n);
 for(let i=0;i<C.n;i++){
  let z=pure(i);
  for(const [j,l] of [[1,k],[0,a],[2,c]])z=l===1?act(z,Q[j]):sm(z,sign(act(z,Q[j]),2));
  V.put(z);
 }
 return V.B.filter(Boolean);
}
function tType(T) {
 const Q=T.Q.map(q=>q.map(bs)), Qt=T.Q.map(q=>tr(q).map(bs)),L=Array.from({length:15},(_,j)=>j+1);
 const C={Q,Qt,n:T.n,M:Object.fromEntries(L.map(l=>[l,T.M[l].map(bs)])),A:Object.fromEntries(L.map(l=>[l,T.A[l].map(bs)]))};
 for(const l of L)for(const s of [0,1]){const V=gauss(C.n);const R=s?C.A[l]:C.M[l];R.forEach(v=>V.put(v));if(V.dim!==R.length||C.M[l].length+C.A[l].length!==C.n||C.M[l].some(x=>C.A[l].some(y=>pdot(x,y))))throw Error("lost literal mark");}
 const F=[],V=[];
 for(const a of [0,1])for(const c of [0,1]){F.push(teigen(C,0,a,c,true));V.push(teigen(C,1,a,c,false));}
 const X=gauss(C.n);C.M[2].forEach((v,j)=>X.put(v,pure(j)));
 const K=[1,4,5,8,9,12,13], row=(xs,P)=>xs.map(y=>P.map(T=>bs(T.map(t=>pdot(y,t)))));
 return {...C,F,V,P:C.M[3],head:C.M[2].length, toX:X.coord, PFn:row(C.M[3],F),
   cols:Object.fromEntries(K.map(l=>[l,row(C.M[l],F)])),
   rows:Object.fromEntries(K.map(l=>[l,row(C.A[l],V)]))};
}
function tPair(S,T) {
 const ws=T.V.map(a=>a.length),ds=S.F.map((a,i)=>a.length*ws[i]),
  off=[0,ds[0],ds[0]+ds[1],ds[0]+ds[1]+ds[2]], w=ds.reduce((a,b)=>a+b,0),
  G=gauss(w), k=[1,4,5,8,9,12,13],h=T.head,p=S.P.length;
 for(const l of k)for(const x of S.cols[l])for(const y of T.rows[l]){
  let u=0n,v=0n;
  for(let j=0;j<4;j++)if(!emp(y[j]))sup(x[j],(i,k)=>{const a=sign(sh(y[j],off[j]+i*ws[j]),k);u|=a[0];v|=a[1];});
  G.put([u,v]);
 }
 const vars=[];for(let j=0;j<4;j++)for(let f=0;f<S.F[j].length;f++)for(const g of T.V[j]){
  const y=T.toX(g);let u=0n,v=0n;
  for(let i=0;i<p;i++){const a=pos(S.PFn[i][j],f);if(a){const b=sign(sh(y,i*h),a);u|=b[0];v|=b[1];}}
  vars.push([u,v]);
 }
 const H=gauss(p*h);for(const x of G.ker()){const y=act(x,vars);H.put(y);}
 return {hom:H.B.filter(Boolean), widths:[w,w-G.dim,H.dim]};
}
function ternaryTrial(raw,seed,nrun){
 const T=raw.map(tType), C=T.map(a=>T.map(b=>tPair(a,b)));
 const w=[16,16,8,8,4,4,4,4],nodes=[];let p=0,x=0;
 for(let a=0;a<8;a++)for(let k=0;k<w[a];k++){
  const t=T[a],r=t.P.length,h=t.head;
  nodes.push({a,p,x,r,h,m:(1n<<BigInt(h))-1n});
  p+=r;x+=h;
 }
 if(p!==1824||x!==1824)throw Error("wrong eight-donor mark sizes");
 const pp=nodes.map(u=>T[u.a].P.map(r=>sh(T[u.a].toX(act(r,T[u.a].Q[1])),u.x)));
 const ranks=[];
 for(let run=0;run<nrun;run++){
  const rng=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;seed>>>=0;return seed%3;};
  const rows=[];for(const [i,I] of nodes.entries()){
   const rr=pp[i].slice();
   for(const J of nodes){
    let z=zz;
    for(const mode of C[I.a][J.a].hom){const j=rng();if(j)z=sm(z,sign(mode,j));}
    for(let k=0;k<I.r&&!emp(z);k++){
     const v=[z[0]&J.m,z[1]&J.m];rr[k]=sm(rr[k],sh(v,J.x));z=[z[0]>>BigInt(J.h),z[1]>>BigInt(J.h)];
    }
   }
   rows.push(...rr);
  }
  const G=gauss(x);rows.forEach(v=>G.put(v));ranks.push(G.dim);if(G.dim===p)break;
 }
 return {ranks,widths:C.map(r=>r.map(z=>z.widths)),p,x,rawTypes:T.map(t=>[t.P.length,t.head])};
}
function inputs(Esource,Dsource){
 const raw=normalizeAll(Esource,Dsource),bases=readAdditionalClean(Dsource,[[1,7,2,8],[3,4,9,5]]);
 return raw.Eclasses.flatMap((G,i)=>[0,1].map(s=>getRaw({...raw.E,R:G.R},s))).concat(bases.flatMap(d=>[0,1].map(s=>getRaw(d,s))));
}

function gaugeSigns(Esource,Dsource) {
 const raw=normalizeAll(Esource,Dsource), classes=raw.Eclasses;
 const ix=i=>i<16?i>>2:i-12; // common sign on each rank-four chart; one sign per scalar coordinate
 const sameAbs=(A,B)=>A.every((M,k)=>M.every((r,i)=>r.every((x,j)=>Math.abs(x)===Math.abs(B[k][i][j]))));
 const near=(A,B)=>JSON.stringify(A)===JSON.stringify(B);
 const out=[];
 for(const rawG of raw.Edata){
  const k=classes.findIndex(c=>c.R.every((q,i)=>q.every((r,j)=>r.every((x,l)=>(x&1)===(rawG.R[i][j][l]&1)))));
  if(k<0)throw Error("missing mod-2 gauge representative");
  const M=rawG.R,E=classes[k].R,adj=Array.from({length:32},()=>[]);
  if(!sameAbs(M,E))throw Error("absolute values not equal");
  for(let f=0;f<3;f++)for(let i=0;i<44;i++)for(let j=0;j<44;j++)if(M[f][i][j]){
   const h=M[f][i][j]===E[f][i][j]?1:-1;adj[ix(i)].push([ix(j),h]);adj[ix(j)].push([ix(i),h]);
  }
  const sg=Array(32).fill(0);
  for(let i=0;i<32;i++)if(!sg[i]){
   sg[i]=1;const Q=[i];for(let q=0;q<Q.length;q++)for(const [a,b] of adj[Q[q]]){
    const t=sg[Q[q]]*b;if(!sg[a]){sg[a]=t;Q.push(a);}else if(sg[a]!==t)throw Error("inconsistent signed chart cycle");
   }
  }
  const D=Array.from({length:44},(_,i)=>sg[ix(i)]);
  const R=M.map(B=>B.map((r,i)=>r.map((v,j)=>v*D[i]*D[j])));
  if(!near(R,E))throw Error("frozen companions not exactly conjugate");
  for(const s of [0,1])for(let l=1;l<16;l++)for(const x of rows(raw.E,l,s)){
   const y=x.map((v,i)=>v*D[i]); if(rows(raw.E,l,1-s).some(v=>dot(v,y)))throw Error("conjugation changed literal mark");
  }
  out.push({k,p:rawG.p,rep:rawG.rep,chart:sg.slice(0,4),other:sg.slice(4).map((a,i)=>a===-1?i+16:null).filter(a=>a!==null)});
 }
 const ten=new Set(raw.Edata.map(o=>JSON.stringify(o.R))).size;
 if(ten!==10||out.filter(t=>t.k===0).length!==16||out.filter(t=>t.k===1).length!==8)throw Error("gauge count mismatch");
 return {actualMat:ten,groups:[16,8],out};
}

function schurRanks(Esource,Dsource){
 const C=inputs(Esource,Dsource), w=[16,16,8,8,4,4,4,4];
 const raw=C.map(B=>[0,1].map(h=>{
 const Q=h?B.Q[2]:sub(Id(B.n),B.Q[2]),P=mm(B.M[3],Q),X=mm(B.M[2],Q),p=rank(P),x=rank(X),n=p+x-rank(P.concat(X)),r=rank(mm(P,B.Q[1]));
 return [p,x,n,r];}));
 return {raw,aggregate:[0,1].map(a=>[0,1,2,3].map(b=>raw.reduce((s,t,i)=>s+t[a][b]*w[i],0)))};
}

const fs=require("node:fs"),Esource=fs.readFileSync(process.argv[2]??"research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js","utf8"),
Dsource=fs.readFileSync(process.argv[3]??"research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js","utf8");
const gauges=gaugeSigns(Esource,Dsource),local=ternaryTrial(inputs(Esource,Dsource),3744618773,8),schur=schurRanks(Esource,Dsource);
if(local.ranks.join()!=='1822,1822,1822,1822,1823,1822,1824'||JSON.stringify(schur.aggregate)!=='[[720,720,360,480],[1104,1104,744,864]]')throw Error('wrong counts');
console.log(JSON.stringify({gauges,local,schur},null,2));
