/* Independent physical shear and exact frozen-companion census.
Usage: node check.js [original exceptional graph JS] [original clean graph JS].
The two input sources are pinned at 1dacf6107d82ff78ff0ff94e17121302b24207fd. */
/* Exact completed quarter marked integral unit.
Original source files: Absolute-shtukas-reverse-engineering 1dacf6107d82ff78ff0ff94e17121302b24207fd.
Usage: node check.js [original exceptional graph JS] [original clean graph JS].
The existing odd integral witness is reconstructed, then checked in full raw coordinates.
BigInt arithmetic checks the final actual 90+90 quotient determinants and fourfold transport. */
// Usage: node replay.js [raw-E source .js] [raw-D source .js]
// Published source files at main 1dacf6107d82ff78ff0ff94e17121302b24207fd.
function buildE(s){
 const stop=s.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas=");
 if(stop<0)throw Error('wrong E script');
 s=s.slice(0,stop).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 return new Function(s+`\nconst R=degreeOneNaturalCompanionQuartets();return complementaryCoordinatePacket(R,[3,5,9,14]);`)();
}
function rows(P,l,sign){
  const vs=P.ambient?P.ambient.map(t=>[t.d,t[sign?'Q':'P'][l]]):P.marks.map(t=>[4,t[sign][l]]);
  const dim=vs.reduce((s,r)=>s+r[0],0), out=[];
  let off=0;for(const [d,ls]of vs){for(const x of ls){const row=Array(dim).fill(0);for(let i=0;i<d;i++)row[off+i]=x[i];out.push(row)}off+=d}return out;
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

function markDiag(R,S){
 const n=R[0].length,p=Array.from({length:n},(_,i)=>i),y=Array(n).fill(0);
 function root(i){let z=0;while(p[i]!==i){z^=y[i];i=p[i];}return [i,z];}
 const merge=(a,b,d)=>{let [i,u]=root(a),[j,v]=root(b);if(i===j)return (u^v)===d;p[i]=j;y[i]=u^v^d;return true;};
 for(let a=0;a<16;a+=4)for(let k=1;k<4;k++)merge(a,a+k,0);
 for(let k=0;k<3;k++)for(let i=0;i<n;i++)for(let j=0;j<n;j++){
  const a=R[k][i][j],b=S[k][i][j];if(Math.abs(a)!==Math.abs(b))return null;if(a&&!merge(i,j,+(a!==b)))return null;
 }
 return Array.from({length:n},(_,i)=>root(i)[1]?-1:1);
}
const pbit=v=>(v&-v).toString(2).length-1;
function pins(B,v,aux=null){
 while(v){const j=pbit(v);if(!B[j]){B[j]=v;return 1;}v^=B[j];}
 return 0;
}
const pbits=v=>v.reduce((r,x,j)=>((typeof x==='bigint'?Number(x&1n):x&1)?r|(1n<<BigInt(j)):r),0n);
function pbb(L){return L.reduce((r,j)=>r|(1n<<BigInt(j)),0n);}
function pcoordFactory(M,n){
 const B=Array(n).fill(0n),C=Array(n).fill(0n);
 for(let i=0;i<M.length;i++){let b=pbits(M[i]),y=1n<<BigInt(i);
  while(b){const j=pbit(b);if(!B[j]){B[j]=b;C[j]=y;break;}b^=B[j];y^=C[j];}
  if(!b)throw Error('dependent literal target mark');
 }
 return (v)=>{let b=pbits(v),y=0n;while(b){const j=pbit(b);if(!B[j])throw Error('target escaped an honest X2');b^=B[j];y^=C[j];}return y;};
}
function intTypes(Esource,Dsource){
 const raw=normalizeAll(Esource,Dsource),bases=readAdditionalClean(Dsource,[[1,7,2,8],[3,4,9,5]]),
  es=raw.Eclasses.map(h=>h.R);
 // Equality by primitive integral coordinate maps, not a fingerprint-only assertion.
 const normalization=raw.Edata.map(e=>{
  const i=es.findIndex(R=>markDiag(R,e.R)!==null);if(i<0)throw Error("actual E gauge is outside the proposed integral types");
  return [i,e.rep,e.p,markDiag(es[i],e.R)];
 });
 if(normalization.filter(x=>x[0]===0).length!==16||normalization.filter(x=>x[0]===1).length!==8)
  throw Error('wrong checked integral gauge multiplicities');
 const T=es.flatMap((G,i)=>[0,1].map(s=>getRaw({...raw.E,R:G},s))).concat(bases.flatMap(d=>[0,1].map(s=>getRaw(d,s))));
 return {raw,bases,T,normalization};
}
function integerRaw(T){
 const C=T.map(z=>{
  function projBasis(m){
   const B=Array(z.n).fill(0n);return m.filter(r=>pins(B,pbits(r)));
  }
  const X=[];
  for(let a=0;a<2;a++)for(let b=0;b<2;b++){
   const j1=a?z.Q[0]:sub(Id(z.n),z.Q[0]),j4=b?z.Q[2]:sub(Id(z.n),z.Q[2]),J=mm(j1,j4);
   const pMinus=mm(sub(Id(z.n),z.Q[1]),J),pPlus=mm(z.Q[1],J);
   X.push([projBasis(tr(pMinus)),projBasis(pPlus)]);
  }
  return X;
 });
 function system(i,j){
  const S=T[i],R=T[j],J=C[i].map(([F,_],k)=>[F,C[j][k][1]]);
  const dims=J.map(([F,V])=>F.length*V.length),nd=dims.reduce((a,b)=>a+b,0),
   offsets=[0,dims[0],dims[0]+dims[1],dims[0]+dims[1]+dims[2]], eq=new Map();
  for(const l of K){
   const f=S.M[l].map(row=>J.map(([F,_])=>F.flatMap((a,k)=>{const u=dot(a,row);return u?[[k,u]]:[]})));
   const v=R.A[l].map(row=>J.map(([_,V])=>V.flatMap((a,k)=>{const u=dot(a,row);return u?[[k,u]]:[]})));
   for(const a of f)for(const b of v){
    let out=[];
    for(let k=0;k<4;k++)for(const [x,u]of a[k])for(const[y,w]of b[k])out.push([offsets[k]+x*J[k][1].length+y,u*w]);
    if(out.length){
     if(out[0][1]<0)out=out.map(([j,x])=>[j,-x]);const key=out.flat().join();
     if(!eq.has(key))eq.set(key,out);
    }
   }
  }
  return {i,j,nd,dims,rows:[...eq.values()],J};
 }
 return {C,system};
}
function components(S){
 const p=Array.from({length:S.nd},(_,i)=>i);
 function root(i){while(i!==p[i])i=p[i];return i;}
 for(const r of S.rows){const h=root(r[0][0]);for(const [i,_] of r.slice(1))p[root(i)]=h;}
 const M=new Map();for(let i=0;i<S.nd;i++){const j=root(i);if(!M.has(j))M.set(j,{keys:[],rows:[]});M.get(j).keys.push(i);}
 for(const a of S.rows)M.get(root(a[0][0])).rows.push(a);
 return [...M.values()].sort((a,b)=>b.keys.length-a.keys.length);
}

function bgcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a;}
function normalizeBig(v){
 let g=0n;for(const x of v){g=bgcd(g,x);if(g===1n)break;}
 if(g>1n)v=v.map(x=>x/g);
 const x=v.find(y=>y!==0n);if(x<0n)v=v.map(y=>-y);
 return v;
}
function exactKernelPart(part){
 const keys=part.keys,n=keys.length,ix=new Map(keys.map((x,i)=>[x,i])),P=Array(n).fill(null),split=part.rows.map(row=>{
  const r=Array(n).fill(0n);for(const [i,x]of row)r[ix.get(i)]=BigInt(x);return r;
 });
 for(let r of split){
  for(let j=0;j<n;j++)if(r[j]){
   if(!P[j]){P[j]=normalizeBig(r);break;}
   const b=P[j],g=bgcd(r[j],b[j]),u=b[j]/g,v=r[j]/g,z=Array(n).fill(0n);
   for(let q=j+1;q<n;q++)z[q]=u*r[q]-v*b[q];
   r=normalizeBig(z);
  }
 }
 const B=[];
 for(let i=0;i<n;i++)if(!P[i]){
  let v=Array(n).fill(0n);v[i]=1n;
  for(let j=i-1;j>=0;j--)if(P[j]){
   let z=0n;for(let k=j+1;k<n;k++)z+=P[j][k]*v[k];
   if(z){const q=bgcd(P[j][j],z),u=P[j][j]/q;v=v.map(x=>x*u);v[j]=-z/q;}
  }
  B.push(normalizeBig(v));
 }
 let sats=0;
 for(;;){
  const A=Array(n).fill(0n),J=Array(n).fill(0n);
  let c=0n;
  for(let i=0;i<B.length;i++){
   let x=pbits(B[i]),b=1n<<BigInt(i);
   while(x){const j=pbit(x);if(!A[j]){A[j]=x;J[j]=b;break;}x^=A[j];b^=J[j];}
   if(!x){c=b;break;}
  }
  if(!c)break;
  const j=pbit(c),v=Array(n).fill(0n);
  while(c){const k=pbit(c);for(let t=0;t<n;t++)v[t]+=B[k][t];c^=1n<<BigInt(k);}
  if(v.some(x=>x%2n))throw Error('wrong 2-saturation relation');
  B[j]=normalizeBig(v.map(x=>x/2n));sats++;
 }
 for(const v of B)for(const r of part.rows)if(r.reduce((z,[i,x])=>z+BigInt(x)*v[ix.get(i)],0n))
  throw Error('integer nullspace lift violated full carry');
 return {B:B.map(v=>v.flatMap((x,k)=>x?[[keys[k],x]]:[])),sats};
}
function intMode(T,S){
 const A=T[S.i],B=T[S.j],x=B.M[2].length,p=A.M[3].length, to=pcoordFactory(B.M[2],B.n), sm=[];
 for(const [F,V]of S.J)for(const f of F)for(const v of V){
  const y=to(v);
  sm.push(A.M[3].reduce((r,l,h)=>dot(l,f)&1?r|(y<<BigInt(h*x)):r,0n));
 }
 const I=Array(x*p).fill(0n),hom=[],lifts=[];let d=0,sats=0,max=0n;
 for(const part of components(S)){
  const R=exactKernelPart(part);sats+=R.sats;
  for(const lifted of R.B){
   let w=0n;d++;for(const[k,z]of lifted){if((z>0n?z:-z)>max)max=z>0n?z:-z;if(z&1n)w^=sm[k];}
   if(pins(I,w)){hom.push(w.toString(16));lifts.push(lifted.map(([k,z])=>[k,String(z)]));}
  }
 }
 const base=S.i===S.j?A.M[3].map(v=>to(ap(v,A.Q[1])).toString(16)):[];
 return {p,x,nd:S.nd,d,sats,max:String(max),hom,lifts,base};
}
function fullEightIntegralModes(Esource,Dsource){
 const Y=intTypes(Esource,Dsource),M=integerRaw(Y.T);
 const C=Y.T.map((A,i)=>Y.T.map((B,j)=>intMode(Y.T,M.system(i,j))));
 return {T:C.map((q,i)=>[q[i].p,q[i].x]),C,weights:[16,16,8,8,4,4,4,4],normalization:Y.normalization};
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

function fourfoldPhysical(Esource,Dsource){
 const old=intTypes(Esource,Dsource),gauges=gaugeSigns(Esource,Dsource), raw=old.raw, seq=[1,2,4,8], Y=[1,4,5],HH=[];
 for(const a of Y)for(const d of Y)if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
 const composition=(p,x)=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0);
 const left=(p,frames)=>frames.map(f=>f.map(x=>composition(p,x)));
 const key=xs=>xs.map(f=>f.join()).sort().join(';');
 const perm=v=>v.length?v.flatMap((x,j)=>perm(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const picks=[[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],[[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]]],
  Eused=new Set(),Cused=new Set(),clean=[[],[]],E0=gauges.out.filter(r=>r.k===0),E1=gauges.out.filter(r=>r.k===1);
 for(const x of gauges.out)for(const f of left(x.p,raw.E.frames)){
  const k=f.join();if(Eused.has(k))throw Error("repeated exceptional graph chart");Eused.add(k);
 }
 const stop=Dsource.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 const native=new Function(Dsource.slice(0,stop)+"\nreturn degreeOneNaturalCompanionQuartets().native;")();
 for(let i=0;i<2;i++)for(const r of picks[i]){
  const F=left(r,HH), B=old.bases[i],p=perm(seq).find(p=>key(left(p,B.frames))===key(F));
  if(!p)throw Error("no integral clean chart transport");
  const X=left(p,B.frames),j=p.map(x=>seq.indexOf(x)), push=x=>{const y=Array(4).fill(0);x.forEach((v,i)=>y[j[i]]=v);return y;};
  for(let f=0;f<24;f++){
   const k=X[f].join(), t=native(X[f]);
   if(Eused.has(k)||Cused.has(k))throw Error("used original graph chart twice");
   Cused.add(k);
   for(let l=1;l<16;l++)for(const s of [0,1]){
    const A=B.marks[f][s][l].map(push),C=(s?t.Q:t.P)[l],D=(s?t.P:t.Q)[l];
    if(A.length!==C.length||A.some(x=>D.some(y=>dot(x,y))))throw Error("transport changed clean old literal mark");
   }
   for(const h of [1,2,4])if(B.e[f][h].some((x,i)=>push(x).some((v,r)=>v!==t.E[h][j[i]][r])))throw Error("transport changed clean natural head");
  }
  clean[i].push({r,p});
 }
 if(Eused.size!==96||Cused.size!==192)throw Error("wrong old atlas inventory");
 return {chartsPerSign:[96,192],quarters:Array.from({length:4},(_,i)=>({
   E0:E0.slice(4*i,4*(i+1)),E1:E1.slice(2*i,2*(i+1)),A:clean[0][i],J:clean[1][i]}))};
}


function companions(Esource,Dsource,cap){
 const norm=intTypes(Esource,Dsource),raw=norm.raw,V=[1,2,4,8],Y=[1,4,5],HH=[];
 for(const a of Y)for(const d of Y)if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
 const gp=(f,x)=>f.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0),left=(p,F)=>F.map(f=>f.map(x=>gp(p,x)));
 const key=f=>f.join(),sigma=[1,3,4,8],sh=f=>sigma.map(x=>gp(f,x)), setkey=F=>F.map(key).sort().join(';');
 const per=v=>v.length?v.flatMap((x,j)=>per(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const permutations=per(V), ref=Dsource.slice(0,Dsource.indexOf('const graph=degreeOneNaturalCompanionQuartets(), D='));
 const d=new Function(ref+"\nconst g=degreeOneNaturalCompanionQuartets(),A=g1Head14PhysicalOrbits(g); return data.map(t=>{const r=A.classes.find(o=>o.rep.join()===t.rep.join()), Z=r.Qs.map((F,j)=>g.atlas(F.A,t.gauge?.[j]??{})),P=Z.flatMap(w=>w.W);return {rep:r.rep,marks:P.map(x=>[x.P,x.Q]), frames:P.map(x=>x.A),e:P.map(x=>x.E),n4:t.n4,Q:Z.map(x=>x.R)};});")();
 const tr=new Map();for(const B of d){const Q=getRaw(B,0).Q;for(const p of permutations){
  const F=left(p,B.frames),id=setkey(F);if(!tr.has(id))tr.set(id,[]);tr.get(id).push({B,p,F,Q});
 }}
 const S=new Map(),src=[], type=['A','J'];
 for(const [w,row]of cap.quarters.entries()){
  for(const [b,k]of [row.E0,row.E1].entries())for(const [l,e]of k.entries()){
    const s=raw.Edata.find(x=>key(x.rep)===key(e.rep));if(!s)throw Error('missing E transport');
    const F=left(s.p,raw.E.frames); F.forEach(f=>S.set(key(f),'E'));
    src.push({id:s.rep,F,p:s.p,a:'E',Q:s.R,n:44,w,slot:4*b*2+l,b});
  }
  for(const [i,t] of type.entries()) {
   const B=norm.bases[i],d=row[t],F=left(d.p,B.frames);F.forEach(f=>S.set(key(f),t));
   src.push({id:d.r,F,p:d.p,a:t,Q:getRaw(B,0).Q,n:96,w,slot:12+2*i,b:i+2});
  }
 }
 const owner=new Map(),mt=new Map(),rawcounts={};
 for(const U of src)for(const f of U.F){
  const F=sh(f),k=key(F);let id=owner.get(k);
  if(!id){const V=left(F,HH);id=setkey(V);V.forEach(t=>owner.set(key(t),id));}
  if(!mt.has(id))mt.set(id,new Set());mt.get(id).add(k);
  const a=U.a+'→'+(S.get(k)??(tr.has(id)?'approved':'other'));rawcounts[a]=(rawcounts[a]??0)+1;
 }
 const stats={},accepted=[],scanned=[],key0=(t,k)=>t+':'+k;
 const incr=(t,k,z=1)=>{const a=key0(t,k);stats[a]=(stats[a]??0)+z;};
 for(const U of src){
  const sites=U.F.map((_,i)=>[4*i,4*i+1,4*i+2,4*i+3]).concat(Array.from({length:U.n-4*U.F.length},(_,i)=>[4*U.F.length+i]));
  const P=sites.map((_,i)=>i),root=i=>i===P[i]?i:(P[i]=root(P[i]));
  const group=i=>i<4*U.F.length?(i>>2):U.F.length+i-4*U.F.length;
  for(let f of [0,2])for(let i=0;i<U.n;i++)for(let j=0;j<U.n;j++)if(U.Q[f][i][j])P[root(group(i))]=root(group(j));
  const M=new Map();for(let i=0;i<sites.length;i++){const j=root(i);if(!M.has(j))M.set(j,[]);M.get(j).push(i);}
  const cf=U.F.map(sh);
  if(U.a==='E'){
   if(cf.filter(f=>S.has(key(f))).length!==1||cf.filter(f=>S.get(key(f))==='E').length!==1)
    throw Error('exceptional shear overlap not one per original source packet');
   const graphComponents=[...M.values()].filter(b=>b.some(i=>i<U.F.length));
   if(graphComponents.length!==1||graphComponents[0].filter(i=>i<U.F.length).length!==4||!graphComponents[0].some(i=>i>=U.F.length))
    throw Error('exceptional graph-component attaches to different raw support');
  }
  for(const block of M.values()){
   const n=block.filter(i=>i<U.F.length).length;if(!n)continue;
   incr(U.a,'graph components');incr(U.a,'graph charts',n);
   if(block.some(i=>i>=U.F.length)){incr(U.a,'attached scalar');continue;}
   if(block.some(i=>S.has(key(cf[i])))){incr(U.a,'overlap');continue;}
   const ownerIds=new Set(block.map(i=>owner.get(key(cf[i]))));
   if(ownerIds.has(undefined))throw Error('missing target owner');
   if(ownerIds.size!==1){incr(U.a,'splits across frozen orbits');continue;}
   const id=[...ownerIds][0], opt=tr.get(id)??[];
   if(!opt.length){incr(U.a,'unapproved');continue;}
   const A0=block.flatMap(i=>sites[i]);let good=0,q1good=0,q4good=0,isolated=0;
   for(const g of opt){
    const tpair=block.flatMap(i=>{
      const j=g.F.findIndex(f=>key(f)===key(cf[i]));
      if(j<0)throw Error('not complete target orbit');
      return U.p.map(v=>4*j+g.p.indexOf(v));
    });
    const mset=new Set(tpair);
    const diag=k=>tpair.every(i=>g.Q[k][i].every((v,j)=>mset.has(j)||(!v&&!g.Q[k][j][i])));
    const cmp=k=>diag(k)&&A0.every((i,a)=>A0.every((j,b)=>U.Q[k][i][j]===g.Q[k][tpair[a]][tpair[b]]));
    const a=cmp(0),b=cmp(2);if(a)q1good++;if(b)q4good++;if(diag(0)&&diag(2))isolated++;
    if(a&&b){good++;accepted.push({a:U.a,r:U.id,block,source:U.F.filter((_,i)=>block.includes(i)),target:cf.filter((_,i)=>block.includes(i)),targetCoset:id,sourcePermutation:U.p,targetPermutation:g.p,tpair,w:U.w,slot:U.slot,b:U.b});}
   }
   if(!isolated)incr(U.a,'not reducing target');else if(!good)incr(U.a,'different frozen matrices');else incr(U.a,'compatible');
   scanned.push({a:U.a,r:U.id,block,id,opts:opt.length,isolated,q1good,q4good,good});
  }
 }
 return{stats,accepted,scanned,rawcounts,ownerCount:mt.size,full:([...mt.values()].filter(x=>x.size===24)).length};
}
const fs=require("node:fs"),Esource=fs.readFileSync(process.argv[2]??"research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js","utf8"),
Dsource=fs.readFileSync(process.argv[3]??"research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js","utf8");
const cap=fourfoldPhysical(Esource,Dsource),r=companions(Esource,Dsource,cap);
if(JSON.stringify(r.rawcounts)!=='{"E→approved":72,"E→E":24,"A→approved":96,"J→approved":96}'||r.ownerCount!==76||r.full||r.accepted.length||
  r.stats["E:attached scalar"]!==24||r.stats["J:splits across frozen orbits"]!==24||r.stats["A:not reducing target"]!==96||
  r.scanned.length!==96||r.scanned.some(o=>o.opts!==2||o.isolated||o.q1good||o.q4good!==2||o.good))
 throw Error("wrong exact physical or frozen companion census");
console.log(JSON.stringify(r,null,2));
