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

function exactCoordFactory(M,n){
 const R=M.map((v,i)=>[...v.map(BigInt),...Array.from({length:M.length},(_,j)=>BigInt(i===j))]),pivot=[];
 for(let h=0;h<M.length;h++){
  let slot=null;
  for(let i=h;i<M.length&&!slot;i++)for(let j=0;j<n;j++)if(!pivot.includes(j)&&(R[i][j]===1n||R[i][j]===-1n)){slot=[i,j];break;}
  if(!slot)throw Error('literal target head basis has no next unit pivot');
  const [i,j]=slot;pivot.push(j);[R[i],R[h]]=[R[h],R[i]];
  if(R[h][j]===-1n)R[h]=R[h].map(x=>-x);
  for(let k=0;k<M.length;k++)if(k!==h&&R[k][j]){const r=R[k][j];R[k]=R[k].map((x,z)=>x-r*R[h][z]);}
 }
 return row=>{
  const r=row.map(BigInt),out=Array(M.length).fill(0n);
  for(let h=0;h<M.length;h++){const x=r[pivot[h]];if(x){for(let j=0;j<n;j++)r[j]-=x*R[h][j];for(let j=0;j<M.length;j++)out[j]+=x*R[h][n+j];}}
  if(r.some(Boolean))throw Error('exact comparison escaped target X2');
  return out;
 };
}
function integralWitness(Esource,Dsource,opt='summary',quarter=false){
 const Y=intTypes(Esource,Dsource),M=integerRaw(Y.T),T=Y.T;
 const systems=T.map((A,i)=>T.map((B,j)=>M.system(i,j)));
 const C=systems.map(r=>r.map(S=>intMode(T,S))), N=T.length, weights=quarter?[4,4,2,2,1,1,1,1]:[16,16,8,8,4,4,4,4], dim=quarter?456:1824;
 const factory=T.map(A=>exactCoordFactory(A.M[2],A.n));
 const P=T.map(A=>A.M[3].map(v=>v.map(BigInt)));
 const compare=systems.map((r,i)=>r.map((S,j)=>{
   const VAR=[];
   for(const [F,V]of S.J)for(const f of F)for(const v of V){
    const f0=f.map(BigInt),pr=P[i].flatMap((a,k)=>{const z=a.reduce((q,u,k)=>q+u*f0[k],0n);return z?[[k,z]]:[];}),
     w=factory[j](v),trg=w.flatMap((x,k)=>x?[[k,x]]:[]);
    VAR.push([pr,trg]);
   }
   if(VAR.length!==S.nd)throw Error('wrong strict variable parameters');
   return VAR;
 }));
 const ns=[];let p=0,x=0;
 for(const [a,w]of weights.entries())for(let j=0;j<w;j++){
  const pi=T[a].M[3].length,xi=T[a].M[2].length;ns.push({a,in:p,out:x,p:pi,x:xi});p+=pi;x+=xi;
 }
 if(p!==dim||x!==dim)throw Error('wrong full integral comparison');
 const rows=Array.from({length:p},()=>Array(x).fill(0n));
 for(const I of ns)for(let k=0;k<I.p;k++){
  const v=factory[I.a](ap(T[I.a].M[3][k],T[I.a].Q[1]));
  for(let j=0;j<I.x;j++)rows[I.in+k][I.out+j]+=v[j];
 }
 const seed0=quarter?2195225099:1566377675;let seed=seed0,live=0,carries=0,maxCoeff=0n;
 const selection=[];
 for(const [ii,I]of ns.entries())for(const [jj,J]of ns.entries()){
  const data=C[I.a][J.a],L=data.lifts,S=systems[I.a][J.a],vars=compare[I.a][J.a];
  if(!L.length)continue;
  const z=Array(S.nd).fill(0n);
  for(const a of L){
   seed=(((Math.imul(seed,1664525)>>>0)+1013904223)>>>0);
   if((seed>>>25)&1)for(const [k,v]of a)z[k]+=BigInt(v);
  }
  if(!z.some(Boolean))continue;live++;
  for(const row of S.rows){let v=0n;for(const [k,r]of row)v+=BigInt(r)*z[k];if(v!==0n)throw Error('selected raw integral block violates carried mark');carries++;}
  for(const [k,c]of z.entries())if(c){
   if((c<0n?-c:c)>maxCoeff)maxCoeff=c<0n?-c:c;
   const [P,X]=vars[k];
   for(const [h,a]of P)for(const [l,b]of X)rows[I.in+h][J.out+l]+=c*a*b;
  }
  if(opt==='coefficients')selection.push([ii,jj,z.flatMap((v,k)=>v?[[k,String(v)]]:[])]);
 }
 const B=Array(x).fill(0n);let rank=0,maxEntry=0n,nz=0;
 for(const r of rows){
  rank+=pins(B,pbits(r));
  for(const v of r)if(v){nz++;if((v<0n?-v:v)>maxEntry)maxEntry=v<0n?-v:v;}
 }
 if(rank!==dim)throw Error('actual reconstructed integral comparison has even determinant');
 const base={seed:seed0,types:T.map(a=>[a.M[3].length,a.M[2].length]),weights,
     size:[p,x],rankMod2:rank,nonzeroBlocks:live,actualIntegralMarkedRowChecks:carries,
     maxCoeff:String(maxCoeff),maxComparisonEntry:String(maxEntry),nonzeroComparisonEntries:nz};
 if(opt==='matrix')return {...base,matrix:rows.map(r=>r.map(Number))};
 if(opt==='coefficients')return {...base,selection};
 return base;
}


const big=A=>A.map(r=>r.map(BigInt));
const bId=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j)).map(BigInt));
const bmm=(A,B)=>A.map(a=>{const r=Array(B[0]?.length??0).fill(0n);for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<r.length;j++)r[j]+=a[i]*B[i][j];return r;});
const minus=(a,b,k)=>a.map((v,j)=>v-k*b[j]);
function hermiteRows(A,n,track=true){
 const R=A.map(r=>[...r]),n0=A.length,U=track?bId(n0):null,piv=[];let d=0;
 const swap=(i,j)=>{[R[i],R[j]]=[R[j],R[i]];if(U)[U[i],U[j]]=[U[j],U[i]];};
 const ax=(i,j,k)=>{if(!k)return;R[i]=minus(R[i],R[j],k);if(U)U[i]=minus(U[i],U[j],k);};
 for(let j=0;j<n&&d<n0;j++){
  const p=R.findIndex((r,i)=>i>=d&&r[j]!==0n);if(p<0)continue;swap(p,d);
  for(let i=d+1;i<n0;i++)while(R[i][j]){ax(d,i,R[d][j]/R[i][j]);swap(i,d);}
  if(R[d][j]<0n){R[d]=R[d].map(x=>-x);if(U)U[d]=U[d].map(x=>-x);}
  piv.push(j);d++;
 }
 if(!R.slice(d).every(r=>r.every(v=>v===0n)))throw Error("integer row Hermite residual");
 return {R,U,piv,d};
}
function icoords(V,n) {
 const H=hermiteRows(V,n,true);
 if(H.d!==V.length)throw Error("dependent source coordinates");
 return (u)=>{
  let w=[...u],r=Array(H.U.length).fill(0n);
  for(let i=0;i<H.d;i++){
   const j=H.piv[i],v=w[j],k=H.R[i][j];
   if(v%k)throw Error("nonintegral coordinates");
   const q=v/k;w=minus(w,H.R[i],q);r=minus(r,H.U[i],-q);
  }
  if(w.some(Boolean))throw Error("outside actual marked span");return r;
 };
}
function qdata(B,h){
 const I=Id(B.n),Q= h?B.Q[2]:sub(I,B.Q[2]),P0=big(B.M[3]),X0=big(B.M[2]);
 const Pcoords=icoords(P0,B.n),Xcoords=icoords(X0,B.n);
 const H1=hermiteRows(bmm(P0,big(Q)),B.n,false),H2=hermiteRows(bmm(X0,big(Q)),B.n,false),
   P=H1.R.slice(0,H1.d),X=H2.R.slice(0,H2.d),e=big(sub(I,B.Q[1]));
 const PToOld=P.map(Pcoords), XToOld=X.map(Xcoords);
 const K=hermiteRows(bmm(P,e),B.n,true),Pfixed=K.U.slice(K.d);
 const Ifixed=bmm(Pfixed,P),XToA=icoords(X,B.n),Xfixed=Ifixed.map(XToA);
 function quotient(d,M){
  const n=M.length,trans=n?tr(M):Array.from({length:d},()=>[]);
  const H=hermiteRows(trans,n,true),F=n===d?Array.from({length:d},()=>[]):n?tr(H.U.slice(H.d)):bId(d);
  if(H.d!==n)throw Error("dependent common block");
  const proj=d-n,U=hermiteRows(F,proj,true);
  // U.R[0:proj,0:proj] is upper triangular, with diagonal one.
  if(U.d!==proj||U.piv.some((j,i)=>j!==i||U.R[i][j]!==1n))throw Error("nonprimitive common block");
  // Select integral preimages of the standard quotient basis.
  const pre=bId(proj).map(w=>{
   let z=Array(d).fill(0n);
   for(let i=0;i<proj;i++){const c=w[i];z=minus(z,U.U[i],-c);w=minus(w,U.R[i],c);}
   if(w.some(Boolean))throw Error("bad quotient lift");return z;
  });
  const chk=bmm(pre,F);
  if(chk.some((r,i)=>r.some((v,j)=>v!==BigInt(+(i===j)))))throw Error("quotient section loses units");
  return {F,pre};
 }
 const a=quotient(P.length,Pfixed),bq=quotient(X.length,Xfixed);
 // Compress a map given in natural marked P3 and X2 bases:
 // oldIn consists of rows selecting a lift of each primitive quotient source;
 // oldOut maps each old X2 vector, after q4 sector projection, to its quotient coordinates.
 const oldIn=bmm(a.pre,PToOld),
  oldOut=bmm(bmm(X0,big(Q)).map(XToA),bq.F);
 return {oldIn,oldOut,rank:[P.length,X.length,Pfixed.length],oldP:oldIn.map(x=>bmm([x],P0)[0])};
}
function signedDetAdj(A) {
 const n=A.length, R=A.map((a,i)=>a.concat(bId(n)[i]));let prev=1n,sgn=1n;
 for(let k=0;k<n;k++){
  const i=R.findIndex((r,i)=>i>=k&&r[k]!==0n);if(i<0)throw Error("zero determinant");
  if(i!==k){[R[i],R[k]]=[R[k],R[i]];sgn=-sgn;}
  const dk=R[k][k];
  for(let i=0;i<n;i++)if(i!==k){
   const b=R[i][k];
   for(let j=0;j<2*n;j++)if(j!==k){
    const c=dk*R[i][j]-b*R[k][j];
    if(c%prev)throw Error("nonexact fraction-free inverse");R[i][j]=c/prev;
   }R[i][k]=0n;
  }
  prev=dk;
 }
 const det=sgn*prev,adj=R.map(r=>r.slice(n).map(x=>x*sgn));
 if(bmm(A,adj).some((r,i)=>r.some((v,j)=>v!==(i===j?det:0n))))throw Error("bad exact adjugate");
 return {det,adj};
}

function directRawQuarter(Esource,Dsource){
 const witness=integralWitness(Esource,Dsource,"coefficients",true),Y=intTypes(Esource,Dsource),T=Y.T;
 const sys=integerRaw(T),weights=witness.weights,nodes=[];
 let pn=0,xn=0;
 for(const [a,w] of weights.entries())for(let j=0;j<w;j++){const r=T[a].M[3].length,h=T[a].M[2].length;nodes.push({a,pn,xn,r,h});pn+=r;xn+=h;}
 const eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j])), zz=A=>A.every(r=>r.every(v=>v===0n));
 const mx=(A,n)=>A.map(v=>v.map(BigInt));
 const prod=(A,B)=>bmm(A,B), basis=T.map(S=>icoords(big(S.M[2]),S.n));
 const P=T.map(z=>big(z.M[3])), Gr=T.map(z=>z.Q.map(big));
 const Z=Array.from({length:pn},()=>Array(xn).fill(0n));
 for(const I of nodes){
  const u=prod(P[I.a],Gr[I.a][1]).map(basis[I.a]);
  for(let k=0;k<I.r;k++)for(let l=0;l<I.h;l++)Z[I.pn+k][I.xn+l]=u[k][l];
 }
 const vars=T.map((A,i)=>T.map((B,j)=>sys.system(i,j).J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)])))));
 let carry=0,raw=0;
 for(const [i,j,co]of witness.selection){
  const I=nodes[i],J=nodes[j],S=T[I.a],U=T[J.a],D=Array.from({length:S.n},()=>Array(U.n).fill(0n)),
        BA=Gr[I.a],BB=Gr[J.a];
  for(const [k,v]of co){
   const b=BigInt(v), [f,u]=vars[I.a][J.a][k];
   for(let p=0;p<S.n;p++)if(f[p])for(let q=0;q<U.n;q++)if(u[q])D[p][q]+=f[p]*u[q]*b;
  }
  if(!zz(prod(BA[1],D))||!eq(prod(D,BB[1]),D)||![0,2].every(k=>eq(prod(BA[k],D),prod(D,BB[k]))))
      throw Error("noncommuting or nonstrict actual raw integer arrow");
  raw++;
  for(const l of [1,4,5,8,9,12,13]) {
   if(!U.A[l].length)continue;
   const C=prod(big(S.M[l]),D), W=big(tr(U.A[l]));
   if(!zz(prod(C,W)))throw Error("actual raw carry fails");carry+=C.length*U.A[l].length;
  }
  const u=prod(P[I.a],D).map(basis[J.a]);
  for(let k=0;k<I.r;k++)for(let l=0;l<J.h;l++)Z[I.pn+k][J.xn+l]+=u[k][l];
 }
 const piv=new Map();for(const r of Z){let x=0n;for(let j=0;j<r.length;j++)if(r[j]&1n)x|=1n<<BigInt(j);
   while(x){const k=x.toString(2).length-1;if(!piv.has(k)){piv.set(k,x);break;}x^=piv.get(k);}
 }
 if(piv.size!==456||raw!==210)throw Error("bad independently reconstructed rank or recount");
 function Qblocks(h){
  const a=T.map(x=>qdata(x,h));
  const map=nodes.map(I=>a[I.a]);let d=0,f=0;
  const off=map.map(U=>{const r=[d,f];d+=U.oldIn.length;f+=U.oldOut[0]?.length??0;return r;});
  if(d!==90||f!==90)throw Error("wrong integral Schur dimension");
  const M=Array.from({length:d},()=>Array(f).fill(0n));
  for(const [i,I]of nodes.entries())for(const [j,J]of nodes.entries()){
    if(!map[i].oldIn.length||!map[j].oldOut[0]?.length)continue;
    const sub=Z.slice(I.pn,I.pn+I.r).map(r=>r.slice(J.xn,J.xn+J.h));
    const B=bmm(bmm(map[i].oldIn,sub),map[j].oldOut),[R,C]=[off[i][0],off[j][1]];
    for(let k=0;k<B.length;k++)for(let l=0;l<B[k].length;l++)M[R+k][C+l]=B[k][l];
  }
  const {det,adj}=signedDetAdj(M);
  return {h,M,map,off,det,adj};
 }
 return {seed:witness.seed,pn,xn,raw,carry,rank:piv.size,Z,T,nodes,sectors:[0,1].map(Qblocks)};
}

const announced=[1,4,5,8,9,12,13];
const abs=a=>a<0n?-a:a;
const vd=(a,b)=>a.reduce((z,x,j)=>z+x*b[j],0n);
function eg(a,b){
 let s=1n,t=0n,u=0n,v=1n;
 while(b){const q=a/b;[a,b]=[b,a-q*b];[s,u]=[u,s-q*u];[t,v]=[v,t-q*v];}
 return a<0n?[-a,-s,-t]:[a,s,t];
}
function pencils(Q){
 const T=Q.T,nodes=Q.nodes;
 const L=T.map(Z=>icoords(big(Z.M[2]),Z.n));
 const Gr=T.map(Z=>Z.Q.map(big)), Id0=T.map(Z=>big(Id(Z.n))), 
 q=(t,k,b)=>b?Gr[t][k]:Id0[t].map((r,i)=>minus(r,Gr[t][k][i],1n));
 const project=(t,e,a,h)=>bmm(bmm(q(t,1,e),q(t,0,a)),q(t,2,h));
 const prepare=(t,x)=>{const a=project(t,1,x[0],x[1]),H=hermiteRows(a,T[t].n,false);return H.R.slice(0,H.d);};
 const out=[];
 for(const rawsector of Q.sectors){
  const h=rawsector.h, d=BigInt(rawsector.det), adj=rawsector.adj.map(r=>r.map(BigInt));
  const map=rawsector.map, off=rawsector.off, Xmap=map.map(u=>u.oldOut.map(r=>r.map(BigInt))),Pmap=map.map(u=>u.oldP.map(r=>r.map(BigInt)));
  const cache=new Map(),cnt={},sample=[],opts=[];let best=null;
  function admissible(j,a,mask){
   const key=[nodes[j].a,a,mask].join('/'); const M=Xmap[j]; if(!M[0]?.length)return [];
   if(!cache.has(key)){
    const t=nodes[j].a,B=T[t], V=prepare(t,[a,h]);let Z=V;
    const ann=announced.flatMap((l,i)=>mask>>i&1?B.A[l]:[]);
    if(ann.length&&V.length){
      const U=hermiteRows(bmm(V,big(tr(ann))),ann.length,true);
      Z=bmm(U.U.slice(U.d),V);
    }
    const p=Z.map(v=>({v,w:bmm([L[t](v)],M)[0]})).filter(d=>d.w.some(Boolean));
    cache.set(key,p);
   }
   return cache.get(key);
  }
  for(const [i,I]of nodes.entries()) {
   const t=I.a,S=T[t],P=Pmap[i];if(!P.length)continue;
   for(const a of [0,1]){
    let used=new Set();
    for(let f of tr(project(t,0,a,h))){
     const scalar=f.reduce((k,v)=>eg(k,v)[0],0n);if(!scalar)continue;f=f.map(v=>v/scalar);
     if(f.find(Boolean)<0n)f=f.map(v=>-v);
     const u=P.map(x=>vd(x,f));if(!u.some(Boolean))continue;
     const mask=announced.reduce((m,l,j)=>m|(S.M[l].some(x=>vd(x.map(BigInt),f)!==0n)?1<<j:0),0);
     const id=[mask,...u.map(String)].join(',');if(used.has(id))continue;used.add(id);
     const y=adj.map(r=>u.reduce((v,w,k)=>v+w*r[off[i][0]+k],0n));
     let g=0n,c=[];
     for(const [j,J]of nodes.entries())for(const {v,w} of admissible(j,a,mask)){
       const z=w.reduce((x,k,p)=>x+k*y[off[j][1]+p],0n);if(!z||g&&z%g===0n)continue;
       const [ng,s,t0]=eg(g,z);c=c.map(o=>({...o,k:o.k*s}));
       c.push({j,k:t0,v,w,z});g=ng;
     }
     cnt[g.toString()]=(cnt[g.toString()]??0)+1;
     const option={i,a,mask,g,vector:f,c,y:y,w:Array(90).fill(0n)};for(const z of c)z.w.forEach((v,p)=>option.w[off[z.j][1]+p]+=v*z.k);if(g)opts.push(option);
     if(g&&(!best||g<best.g))best=option;
     if(g&&[1n,-1n].some(z=>(z-d)%g===0n))sample.push(option);
    }
   }
  }
  
  const solutions=sample.slice(0,4), split=[];
  for(const a of opts)for(const b of opts)if(a.g<b.g&&a.g*b.g===abs(d)){
    const c=vd(a.w,b.y),e=vd(b.w,a.y);
    if(c*e===0n)split.push({a,b,c,e});
  }
  out.push({h,d,cnt,best,solutions,split:split.slice(0,3),splitCount:split.length,memo:cache.size});
 }
 return out;
}

function finishQuarter(Q,pens){
 const T=Q.T,nodes=Q.nodes, Z=Q.Z.map(r=>r.map(BigInt));
 const rows=[],rawCorrections=new Map(),cid=(i,j)=>i+"/"+j,bm=B=>B.map(r=>r.map(BigInt)), dim=456;
 const plus=(A,B)=>A.map((r,i)=>r.map((v,j)=>v+B[i][j]));
 const coord=T.map(x=>icoords(bm(x.M[2]),x.n));
 const dot2=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0n);
 const zero=A=>A.every(r=>r.every(v=>v===0n)), eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j]));
 const corrections=[];
 for(const a of pens){
  const pair=a.split[0]; if(!pair)throw Error("actual two-pencil pair unavailable");
  const det=BigInt(a.d),h=a.h;
  if(BigInt(pair.a.g)*BigInt(pair.b.g)!==abs(det)||BigInt(pair.c)*BigInt(pair.e)!==0n)throw Error("wrong block determinant splitting");
  for(const z of [pair.a,pair.b]){
   const g=BigInt(z.g),t=(g-det)/g,I=nodes[z.i],f=z.vector.map(BigInt);
   if((g-det)%g||z.c.reduce((a,r)=>a+BigInt(r.k)*BigInt(r.z),0n)!==g)throw Error("nonintegral or wrong Bézout coefficient");
   for(const c of z.c) {
    const J=nodes[c.j],v=c.v.map(BigInt),co=t*BigInt(c.k);
    if(!co)continue;
    const k=cid(z.i,c.j),part=f.map(s=>v.map(w=>co*s*w));
    if(!rawCorrections.has(k))rawCorrections.set(k,{i:z.i,j:c.j,part});else{
      const R=rawCorrections.get(k);R.part=plus(R.part,part);
    }
   }
   corrections.push({sector:h,source:z.i,commonEigenFirst:z.a,g:String(g),multiply:String(t),
      sourceFunctional:z.vector.flatMap((x,k)=>x!=="0"?[[k,x]]:[]),
      target:z.c.filter(c=>c.k!=="0").map(c=>[c.j,c.k,c.v.flatMap((x,k)=>x!=="0"?[[k,x]]:[])])});
  }
 }
 let checked=0;
 for(const {i,j,part:D} of rawCorrections.values()){
   const I=nodes[i],J=nodes[j],S=T[I.a],V=T[J.a],q=S.Q.map(bm),r=V.Q.map(bm);
   if(!zero(bmm(q[1],D))||!eq(bmm(D,r[1]),D)||![0,2].every(k=>eq(bmm(q[k],D),bmm(D,r[k]))))
     throw Error("added raw arrow fails strict integer commutation");
   for(const l of announced){
    const W=bmm(bm(S.M[l]),D);
    for(const a of W)for(const y of V.A[l]){if(dot2(a,y.map(BigInt))!==0n)throw Error("added raw arrow fails literal carry");checked++;}
   }
   const W=bmm(bm(S.M[3]),D).map(coord[J.a]);
   for(let p=0;p<I.r;p++)for(let q=0;q<J.h;q++)Z[I.pn+p][J.xn+q]+=W[p][q];
 }
 const ds=[];
 for(const s of Q.sectors){
   const map=s.map,off=s.off,M=Array.from({length:90},()=>Array(90).fill(0n));
   for(const [i,I]of nodes.entries())for(const [j,J]of nodes.entries()){
    if(!map[i].oldIn.length||!map[j].oldOut[0]?.length)continue;
    const z=Z.slice(I.pn,I.pn+I.r).map(r=>r.slice(J.xn,J.xn+J.h));
    const B=bmm(bmm(bm(map[i].oldIn),z),bm(map[j].oldOut)),[R,C]=[off[i][0],off[j][1]];
    for(let k=0;k<B.length;k++)for(let l=0;l<B[k].length;l++)M[R+k][C+l]=B[k][l];
   }
   const {det}=signedDetAdj(M);
   if(det!==(s.h===0?1n:-1n))throw Error("direct final block determinant is not the claimed unit");
   ds.push(String(det));
 }
 return {seed:Q.seed,initialMarkChecks:Q.carry,initialArrows:Q.raw,initialOddRank:Q.rank,
         initialSchur:Q.sectors.map(x=>x.det),finalSchur:ds,compatibilityChecks:checked,addedBlockCount:rawCorrections.size,
         quarterDimensions:[dim,dim],allMultiplicities:Q.nodes.map(n=>n.a),corrections};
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

const fs=require("node:fs"),Esource=fs.readFileSync(process.argv[2]??"research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js","utf8"),
Dsource=fs.readFileSync(process.argv[3]??"research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js","utf8");
const Q=JSON.parse(JSON.stringify(directRawQuarter(Esource,Dsource),(_,v)=>typeof v==="bigint"?String(v):v));
const P=JSON.parse(JSON.stringify(pencils(Q),(_,v)=>typeof v==="bigint"?String(v):v));
const final=finishQuarter(Q,P),allocation=fourfoldPhysical(Esource,Dsource);
const expected=[["1","-1"],904430,210,19232,5,456];
if(JSON.stringify([final.finalSchur,final.initialMarkChecks,final.initialArrows,final.compatibilityChecks,final.addedBlockCount,final.initialOddRank])!==JSON.stringify(expected))throw Error("unexpected raw replay counts");
console.log(JSON.stringify({final,allocation},null,2));
