/* Exact verification of 12 primitive outgoing blind directions on the max9 diagonal.
Usage: node check.js [original E JS] [original clean JS] [small-pencil correction JSON].
Original graph source pin: 1dacf6107d82ff78ff0ff94e17121302b24207fd.
No modular computation establishes the final primitive result. */
/* Exact natural-scalar outgoing audit for the small-coefficient frozen quarter.
Usage: node check.js [original E JS] [original clean JS] [small pencils JSON].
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


function auditSmall(Esource,Dsource,small) {
 const W=integralWitness(Esource,Dsource,"coefficients",true),T=intTypes(Esource,Dsource).T;
 const sys=integerRaw(T),nodes=[];let p=0,x=0;
 for(const [a,w]of W.weights.entries())for(let j=0;j<w;j++){
  const r=T[a].M[3].length,h=T[a].M[2].length;nodes.push({a,p,x,r,h});p+=r;x+=h;
 }
 const ks=[1,4,5,8,9,12,13],G=T.map(o=>o.Q.map(big)), P=T.map(o=>big(o.M[3])), C=T.map(o=>icoords(big(o.M[2]),o.n));
 const co=(i,j)=>i+"/"+j, seen=new Set(),take=(m,n)=>Array.from({length:m},()=>Array(n).fill(0n)),
       eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j])), zz=A=>A.every(r=>r.every(v=>v===0n)),
       plus=(A,B)=>A.map((r,i)=>r.map((v,j)=>v+B[i][j]));
 const zabs=x=>x<0n?-x:x,peak=M=>M.reduce((a,r)=>r.reduce((b,v)=>zabs(v)>b?zabs(v):b,a),0n);
 const ADD=new Map();let literal=0;
 for(const z of small.corrections){
  const i=z.source,I=nodes[i],S=T[I.a],F=Array(S.n).fill(0n);
  for(const [k,v]of z.sourceFunctional)F[k]+=BigInt(v);
  for(const [j,c,u]of z.target){
   const J=nodes[j],U=T[J.a],V=Array(U.n).fill(0n),C=BigInt(c)*BigInt(z.multiply);
   for(const [k,v]of u)V[k]+=BigInt(v);
   const R=F.map(v=>V.map(w=>v*w*C)),k=co(i,j);
   if(!ADD.has(k))ADD.set(k,{i,j,M:R});else ADD.get(k).M=plus(ADD.get(k).M,R);
  }
 }
 function direct(i,j,M){
  const I=nodes[i],J=nodes[j],A=G[I.a],B=G[J.a],S=T[I.a],V=T[J.a];
  if(!zz(bmm(A[1],M))||!eq(bmm(M,B[1]),M)||![0,2].every(k=>eq(bmm(A[k],M),bmm(M,B[k]))))
    throw Error("not raw strict, commuting");
  let c=0;
  for(const l of ks)if(V.A[l].length){
   const Z=bmm(big(S.M[l]),M);
   if(!zz(bmm(Z,big(tr(V.A[l])))))throw Error("actual raw carried mark failure");
   c+=Z.length*V.A[l].length;
  }
  return c;
 }
 let g0=0n,g1=0n,gm=0n,ga=0n,raw=0; const Z=take(p,x);
 for(const {i,j,M}of ADD.values()){literal+=direct(i,j,M);const o=peak(M);if(o>ga)ga=o;}
 for(const [i,I]of nodes.entries()){
  const U=bmm(P[I.a],G[I.a][1]).map(C[I.a]);
  for(let k=0;k<I.r;k++)for(let l=0;l<I.h;l++)Z[I.p+k][I.x+l]=U[k][l];
  const d=peak(G[I.a][1]);if(d>gm)gm=d;
 }
 const todo=W.selection.concat([...ADD].filter(([k,o])=>!W.selection.some(([i,j])=>co(i,j)===k)).map(([_,o])=>[o.i,o.j,[]]));
 const vars=new Map();
 for(const [i,j,coefs]of todo){
   const I=nodes[i],J=nodes[j],S=T[I.a],V=T[J.a],k=co(i,j),t=co(I.a,J.a),N=take(S.n,V.n);
   if(seen.has(k))throw Error("duplicate block");seen.add(k);
   if(!vars.has(t))vars.set(t,sys.system(I.a,J.a).J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)]))));
   for(const [k,c]of coefs){
    const [F,V]=vars.get(t)[k],a=BigInt(c);
    for(let i=0;i<F.length;i++)if(F[i])for(let j=0;j<V.length;j++)if(V[j])N[i][j]+=a*F[i]*V[j];
   }
   if(coefs.length)raw+=direct(i,j,N);
   let v=peak(N);if(v>g0)g0=v;
   const D=ADD.has(k)?plus(N,ADD.get(k).M):N;
   v=peak(D);if(v>g1)g1=v;
   v=peak(i===j?plus(G[I.a][1],D):D);if(v>gm)gm=v;
   const U=bmm(P[I.a],D).map(C[J.a]);
   for(let k=0;k<I.r;k++)for(let l=0;l<J.h;l++)Z[I.p+k][J.x+l]+=U[k][l];
 }
 const ds=[],parts=[];
 for(const a of [0,1]){
  const L=T.map(t=>qdata(t,a)),R=[],S=[];let u=0,v=0;
  for(const I of nodes){R.push(u);S.push(v);u+=L[I.a].oldIn.length;v+=L[I.a].oldOut[0]?.length??0;}
  if(u!==90||v!==90)throw Error("not literal Schur shape");const B=take(u,v);
  for(const [i,I]of nodes.entries())for(const [j,J]of nodes.entries()){
   const U=L[I.a].oldIn,V=L[J.a].oldOut;if(!U.length||!V[0]?.length)continue;
   const M=bmm(bmm(U,Z.slice(I.p,I.p+I.r).map(r=>r.slice(J.x,J.x+J.h))),V);
   for(let k=0;k<M.length;k++)for(let l=0;l<M[k].length;l++)B[R[i]+k][S[j]+l]=M[k][l];
  }
  const {det,adj}=signedDetAdj(B);ds.push(String(det));parts.push({L,R,S,inv:adj.map(r=>r.map(x=>x/det))});
 }
 if(ds.join()!=="1,-1"||p!==456||x!==456||gm!==9n||g0!==9n||g1!==9n||ga!==4n||literal!==41618||raw!==904430)
  throw Error("wrong final small coefficient audit receipts "+[ds,p,x,gm,g0,g1,ga,literal,raw]);
 return {Z,T,nodes,parts,shape:[p,x],schur:ds,seed:W.seed,rawPeak:[String(g0),String(ga),String(g1),String(gm)],rawSeedCarry:raw,addedCarry:literal,addedBlocks:ADD.size};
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



function outgoingNaturalScalars(Q,labels){
 const all=Array.from({length:15},(_,j)=>j+1),B=(l)=>1<<(l-1), classes=[[],all];
 for(let i=1;i<=15;i++)for(let j=i+1;j<=15;j++){
   const k=[i,j];classes.push(k,all.filter(x=>!k.includes(x)));
 }
 for(let i=1;i<=15;i++)for(let j=i+1;j<=15;j++)if((i^j)>j){
   const k=[i,j,i^j];classes.push(k,all.filter(x=>!k.includes(x)));
 }
 const masks=classes.map(c=>c.reduce((x,k)=>x|B(k),0)).filter(m=>(m&B(2))&&labels.some(l=>!(m&B(l))));
 if(new Set(masks).size!==masks.length)throw Error('duplicate scalar marks');
 const P=Q.T.map(t=>big(t.M[3])),X=Q.T.map(t=>big(t.M[2])),Gr=Q.T.map(t=>t.Q.map(big)),N=Q.T.map(t=>t.n);
 const id=Q.T.map(t=>big(Id(t.n)));
 const comp=(t,j,a)=>a?Gr[t][j]:id[t].map((r,i)=>minus(r,Gr[t][j][i],1n));
 const asRows=(M,n)=>{const H=hermiteRows(M,n,false);return H.R.slice(0,H.d);};
 const kerRows=(M,n)=>{const H=hermiteRows(M,n,true);return H.U.slice(H.d);};
 const mDef=Q.T.map((t,i)=>{
   const A=big(tr(labels.flatMap(l=>t.A[l]))),U=kerRows(bmm(X[i],A),A[0].length);
   const v=X[i].length,V=U.length?tr(U):Array.from({length:v},()=>[]);
   return {dim:U.length,U,ann:kerRows(V,U.length)};
 });
 const po=456,xo=456, pad=(o,v,n)=>Array(o).fill(0n).concat(v,Array(n-o-v.length).fill(0n));
 const outA=[];
 for(const I of Q.nodes)for(const a of mDef[I.a].ann){
   const padded=pad(I.x,a,xo);
   outA.push(Q.Z.map(r=>r.reduce((s,v,j)=>s+v*padded[j],0n)));
 }
 const modq=(x,p)=>Number((x%BigInt(p)+BigInt(p))%BigInt(p)),
 fmod=(x,p)=>(x%p+p)%p;
 function Rank(n,p){
  const A=Array(n).fill(null), inv=Array.from({length:p},(_,x)=>x?Array.from({length:p},(_,j)=>j).find(y=>x*y%p===1):0);let r=0;
  function ins(u){const v=u.map(x=>modq(x,p));for(let i=0;i<n;i++)if(v[i]){
    if(!A[i]){const k=inv[v[i]];for(let j=i;j<n;j++)v[j]=v[j]*k%p;A[i]=v;r++;return;}
    const b=v[i];for(let j=i;j<n;j++)v[j]=fmod(v[j]-b*A[i][j],p);
   }}
  return {ins,get r(){return r;}};
 }
 const representatives=[],cache=new Map();
 for(const [j,I]of Q.nodes.entries())for(const mask of masks) {
  const t=I.a,first=+(!!(mask&B(1))),fourth=+(!!(mask&B(4))), k=[t,first,fourth,mask].join('_');
  if(!cache.has(k)){
   const F=asRows(tr(bmm(bmm(comp(t,1,0),comp(t,0,first)),comp(t,2,fourth))),N[t]);
   const rows=[1,4,5,8,9,12,13].flatMap(l=>mask&B(l)?[]:Q.T[t].M[l]);
   const H=rows.length&&F.length?bmm(kerRows(bmm(F,big(tr(rows))),rows.length),F):F;
   const C=H.map(f=>P[t].map(r=>r.reduce((z,w,k)=>z+w*f[k],0n))).filter(v=>v.some(Boolean));
   cache.set(k,C);
  }
  for(const z of cache.get(k))representatives.push({target:mask,i:j,v:pad(I.p,z,po)});
 }
 
 const L=[];
 const Px=Q.T.map((t,i)=>icoords(P[i],N[i])), Ltarget=Q.nodes.flatMap(I=>mDef[I.a].U.map(u=>pad(I.x,u,xo)));
 const modRows=Ltarget.map(y=>{
   const x=Array(456).fill(0n);
   for(const H of Q.parts){
    const y90=Q.nodes.flatMap(I=>bmm([y.slice(I.x,I.x+I.h)],H.L[I.a].oldOut)[0]);
    if(y90.length!==90)throw Error('wrong actual target quotient length');
    const k=bmm([y90],H.inv)[0];
    for(const [j,I]of Q.nodes.entries()){
     const M=H.L[I.a].oldIn;
     if(!M.length)continue;
     const r=bmm([k.slice(H.R[j],H.R[j]+M.length)],M)[0];
     for(let i=0;i<I.r;i++)x[I.p+i]+=r[i];
    }
   }
   const z=minus(y,bmm([x],Q.Z)[0],1n);
   for(const I of Q.nodes){
    const w=Px[I.a](I.h?bmm([z.slice(I.x,I.x+I.h)],X[I.a])[0]:Array(N[I.a]).fill(0n));
    for(let i=0;i<I.r;i++)x[I.p+i]+=w[i];
   }
   const w=bmm([x],Q.Z)[0];if(w.some((v,i)=>v!==y[i]))throw Error('bad exact preimage of X^M');
   return x;
 });
 const local=representatives.map(f=>{const sv=f.v.flatMap((v,i)=>v?[[i,v]]:[]);return modRows.map(x=>sv.reduce((s,[i,v])=>s+x[i]*v,0n));});
 const HH=hermiteRows(local,modRows.length,false),F=HH.R.slice(0,HH.d);const exact=HH.d;if(exact!==26)throw Error('wrong scalar span');
 const facts=[2,3,101].map(p=>{
   const R=Rank(po,p);outA.forEach(R.ins);const a=R.r;
   const chosen=[];for(const f of representatives){const old=R.r;R.ins(f.v);if(old!==R.r)chosen.push([f.i,f.target]);}
   return {p,a,r:R.r-a,chosen};
 });
 return {labels,masks:masks.length,Xrelative:Q.nodes.reduce((s,I)=>s+mDef[I.a].dim,0),base:outA.length,prs:representatives.length,exact,F,modRows,mDef,facts};
}

function quotient_lattice(d,A){
 if(A.length>d)throw Error('wrong primitive quotient');
 if(!d)return {drop:[],pre:[]};
 if(!A.length)return {drop:bId(d),pre:bId(d)};
 const R=hermiteRows(tr(A),A.length,true);
 if(R.d!==A.length)throw Error('dependent primitive quotient source');
 const n=d-A.length;
 if(!n)return {drop:Array.from({length:d},()=>[]),pre:[]};
 const F=tr(R.U.slice(R.d)), H=hermiteRows(F,n,true);
 if(H.d!==n||H.piv.some((j,i)=>j!==i||H.R[i][j]!==1n))throw Error('nonprimitive quotient');
 const pre=bId(n).map(u=>{let v=Array(d).fill(0n);for(let i=0;i<n;i++){const k=u[i];v=minus(v,H.U[i],-k);u=minus(u,H.R[i],k);}if(u.some(Boolean))throw Error('wrong primitive lifts');return v;});
 return {drop:F,pre};
}

const flagK=[1,4,5,8,9,12,13], uMark=[1,5,13], flagMask=flagK.reduce((m,l,j)=>uMark.includes(l)?(m|1<<j):m,0);
const bmax=a=>a<0n?-a:a, rawdot=(a,b)=>a.reduce((s,v,j)=>s+v*b[j],0n);
function eg0(a,b){let s=1n,t=0n,u=0n,v=1n;while(b){const q=a/b;[a,b]=[b,a-q*b];[s,u]=[u,s-q*u];[t,v]=[v,t-q*v];}return a<0n?[-a,-s,-t]:[a,s,t];}
const gcd0=a=>a.reduce((g,v)=>eg0(g,v)[0],0n);
const plus0=(a,b,c=1n)=>a.map((v,i)=>v+c*b[i]);
const gm=(R,A)=>R.map(r=>r.map(BigInt));
const bsub=(A,B)=>A.map((v,i)=>minus(v,B[i],1n));
const cat=(p,r,n)=>Array(p).fill(0n).concat(r,Array(n-p-r.length).fill(0n));
function hermBasis(A,n){const H=hermiteRows(A,n,false);return H.R.slice(0,H.d);}
function leftKernel(A,n){const H=hermiteRows(A,n,true);return H.U.slice(H.d);}
function squeeze(A,data){
 if(!A.length||!data.length)return A;
 return bmm(leftKernel(bmm(A,big(tr(data))),data.length),A);
}
function getLineContext(T,name){
 const L=new Map(), eigen=new Map(), E=big(Id(T.n)), Q=T.Q.map(big), P=big(T.M[3]), X=big(T.M[2]);
 const bar=(j,a)=>a?Q[j]:bsub(E,Q[j]);
 function get(src,a,b,Lmask){
  const key=[src,a,b,Lmask].join('/');if(L.has(key))return L.get(key);
  const ek=[src,a,b].join('/');
  if(!eigen.has(ek)){let u=bmm(bmm(bar(1,src?0:1),bar(0,a)),bar(2,b));if(src)u=tr(u);eigen.set(ek,hermBasis(u,T.n));}
  const F=eigen.get(ek);
  const tests=flagK.flatMap((l,i)=>src?((Lmask>>i)&1?[]:T.M[l]):((Lmask>>i)&1?T.A[l]:[]));
  const R=squeeze(F,tests);L.set(key,R);return R;
 }
 return {...T,name,get,Q,P,X,pc:icoords(P,T.n),xc:icoords(X,T.n)};
}
function donorQuot(C){
 const tests=uMark.flatMap(l=>C.A[l]);
 const cut=(B)=>leftKernel(B.length&&tests.length?bmm(B,big(tr(tests))):Array.from({length:B.length},()=>[]),tests.length);
 const PX=cut(C.P), XX=cut(C.X), q=quotient_lattice(C.X.length,XX);
 return {y:bmm(PX,C.P),XP:bmm(XX,C.X),drop:q.drop,relative:[PX.length,XX.length]};
}

function prepOutgoing(Esource,Dsource,small,mark) {
 const Q=auditSmall(Esource,Dsource,small);mark('actual max9 anchor and both exact 90 determinants');
 const old=outgoingNaturalScalars(Q,[1,5,13]);mark('exact preimages and actual 26 scalar rows');
 const F=old.F;
 const lu=old.mDef.map((r,i)=>icoords(r.U,Q.T[i].M[2].length));
 const P=Q.T.map(t=>big(t.M[3]));
 const ker=(A,n)=>{const H=hermiteRows(A,n,true);return H.U.slice(H.d);};
 const pu=Q.T.map((t,i)=>{
  const Ann=[1,5,13].flatMap(l=>t.A[l]),M=big(tr(Ann));
  return ker(bmm(P[i],M),Ann.length);
 });
 function pad(n,i,x){return Array(i).fill(0n).concat(x,Array(n-i-x.length).fill(0n));}
 const PU=[];
 for(const I of Q.nodes)for(const r of pu[I.a]){
  const y=bmm([pad(456,I.p,r)],Q.Z)[0];
  PU.push(Q.nodes.flatMap(J=>lu[J.a](y.slice(J.x,J.x+J.h))));
 }
 if(PU.length!==90)throw Error('wrong source relative rank');
 const LA=Q.nodes.map(I=>bmm(old.modRows.map(r=>r.slice(I.p,I.p+I.r)),P[I.a]));
 const [raw]=readAdditionalClean(Dsource,[[1,7,8,2]]), donor=getRaw(raw,1), T0=Q.T.concat(donor),
  sys=integerRaw(T0),C=getLineContext(donor,'Kminus'),Y=donorQuot(C);
 const hom=Q.T.map((S,i)=>{
  const k=sys.system(i,8), vars=k.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f.map(BigInt),v.map(BigInt)]))),
        bar=vars.map(([f,v])=>({f,v,quot:bmm([C.xc(v)],Y.drop)[0]})),
        ms=components(k).flatMap(p=>exactKernelPart(p).B);
  return {bar,ms};
 });
 mark({hom:hom.map(r=>r.ms.length),target:Y.relative});
 return {F,PU,LA,hom,Y,donor,T:Q.T,nodes:Q.nodes,rawSHA:2195225099};
}

const mod=(a,p)=> Number((BigInt(a)%BigInt(p)+BigInt(p))%BigInt(p)),
 fmod=(a,p)=> (a%p+p)%p;
function rBasis(n,p){
  const A=Array(n).fill(null),inv=Array.from({length:p},(_,x)=>x?Array.from({length:p},(_,j)=>j).find(y=>x*y%p===1):0);let r=0;
  function ins(u){const v=Array.from(u,x=>typeof x==='bigint'||typeof x==='string'?mod(x,p):fmod(x,p));for(let i=0;i<n;i++)if(v[i]){
    if(!A[i]){const k=inv[v[i]];for(let j=i;j<n;j++)v[j]=v[j]*k%p;A[i]=v;r++;return true;}
    const b=v[i];for(let j=i;j<n;j++)v[j]=fmod(v[j]-b*A[i][j],p);
   }return false;}
  function ker(){
   const out=[];for(let j=0;j<n;j++)if(!A[j]){
    const v=Array(n).fill(0);v[j]=1;
    for(let i=n-1;i>=0;i--)if(A[i])v[i]=fmod(-A[i].reduce((z,x,c)=>z+(i<c?x*v[c]:0),0),p);
    out.push(v);
   }return out;
  }
  return {ins,ker,get r(){return r;}};
}
function mulP(A,B,p){
 return A.map(a=>{const r=Array(B[0]?.length??0).fill(0);for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<r.length;j++)r[j]+=a[i]*B[i][j];return r.map(x=>x%p);});
}
function modesPrime(g,p) {
 const F=rBasis(128,p);g.F.forEach(F.ins);if(F.r!==26)throw Error('wrong scalar constraint rank');
 const bases=F.ker(),BB=rBasis(128,p);g.PU.forEach(BB.ins);if(BB.r!==90)throw Error('wrong primitive relative P_U rank');
 const K=[];for(const x of bases)if(BB.ins(x))K.push(x);
 if(K.length!==12)throw Error('wrong blind residue dimension');
 const source=g.LA.map(A=>mulP(K,A.map(r=>r.map(v=>mod(v,p))),p)),
     N=g.Y.drop[0]?.length??0, mtypes=g.hom.map(({bar})=>bar.map(t=>t.quot.map(v=>mod(v,p))));
 const flat=[];
 for(const [j,J]of g.nodes.entries()){
  const U=g.hom[J.a],Vs=mtypes[J.a],
        Fs=U.bar.map(t=>mulP(source[j],t.f.map(v=>[mod(v,p)]),p).map(r=>r[0]));
  for(const z of U.ms){
    const R=new Uint8Array(N*12);
    for(const [i,t]of z){
     const x=mod(t,p);if(!x)continue;
     const v=Vs[i],u=Fs[i];
     for(let l=0;l<v.length;l++)if(v[l])for(let k=0;k<u.length;k++)if(u[k]){
      const j=l*12+k;R[j]=(R[j]+x*v[l]*u[k])%p;
     }
    }
    flat.push(R);
  }
 }
 const rr=rBasis(12,p);
 for(const R of flat)for(let l=0;l<N;l++)rr.ins(R.subarray(l*12,l*12+12));
 return {flat,span:rr.r,p,N};
}
function chooseCoeffs(seed,n){
 let s=seed>>>0;
 const a=Array.from({length:n},()=>{s=(((Math.imul(s,1664525)>>>0)+1013904223)>>>0);return ((s>>>8)%3)-1;});
 return {a,seed:s};
}
function matMod(o,v){
 const z=new Uint8Array(o.N*12),p=o.p,q=o.flat;
 for(let j=0;j<v.length;j++)if(v[j]){const a=q[j],s=v[j]<0?p-1:v[j];for(let k=0;k<z.length;k++)if(a[k])z[k]=(z[k]+a[k]*s)%p;}
 return z;
}
function rStack(o,maps){
 const b=rBasis(12,o.p);
 for(const z of maps)for(let j=0;j<o.N;j++)b.ins(z.subarray(12*j,12*(j+1)));
 return b.r;
}
function searchMod(g,reps=64) {
 const O=[2,3,101].map(p=>modesPrime(g,p)), n=O[0].flat.length,rec=[],win=[];
 const spans=O.map(o=>[o.p,o.span]);
 if(spans.some(([,s])=>s<12))return {spans,n,rec,win};
 let seed=3391299077;
 for(let k=1;k<=6;k++){
  for(let j=0;j<reps;j++){
   const ss=[],vs=[];
   for(let a=0;a<k;a++){const z=chooseCoeffs(seed,n);ss.push(seed);vs.push(z.a);seed=z.seed;}
   const r=O.map(o=>rStack(o,vs.map(v=>matMod(o,v))));
   if(j<5)rec.push([ss,r]);
   if(r.every(v=>v===12)){win.push(ss);if(win.length>=4)break;}
  }
  if(win.length)break;
 }
 return {spans,n,rec,win};
}

function smithIntegral(rows,n,trackInverse=false){
 const A=rows.map(r=>r.map(BigInt)),m=A.length, W=trackInverse?bId(n):null, piv=[];
 const ab=x=>x<0n?-x:x;
 function swapR(i,j){[A[i],A[j]]=[A[j],A[i]];}
 function swapC(i,j){
   if(i===j)return;for(const r of A)[r[i],r[j]]=[r[j],r[i]];
   if(W)[W[i],W[j]]=[W[j],W[i]];
 }
 function rowSub(i,j,q,k){if(q)for(let l=k;l<n;l++)A[i][l]-=q*A[j][l];}
 function colSub(i,j,q,k){if(q){for(let l=k;l<m;l++)A[l][i]-=q*A[l][j];if(W)for(let l=0;l<n;l++)W[j][l]+=q*W[i][l];}}
 for(let k=0;k<Math.min(m,n);k++){
  let b0=-1,b1=-1,w=0n;
  for(let i=k;i<m&&w!==1n;i++)for(let j=k;j<n&&w!==1n;j++)if(A[i][j]){
    const x=ab(A[i][j]);if(!w||x<w){b0=i;b1=j;w=x;}
  }
  if(!w)break;swapR(k,b0);swapC(k,b1);
  while(true){
   let changed=false;
   for(let i=k+1;i<m;i++)if(A[i][k]){
     rowSub(i,k,A[i][k]/A[k][k],k);
     if(A[i][k]){swapR(i,k);changed=true;break;}
   }
   if(changed)continue;
   for(let j=k+1;j<n;j++)if(A[k][j]){
     colSub(j,k,A[k][j]/A[k][k],k);
     if(A[k][j]){swapC(j,k);changed=true;break;}
   }
   if(changed)continue;
   if(ab(A[k][k])!==1n){
    let out=-1;
    outer:for(let i=k+1;i<m;i++)for(let j=k+1;j<n;j++)if(A[i][j]%A[k][k]){out=i;break outer;}
    if(out>=0){rowSub(k,out,-1n,k);continue;}
   }
   break;
  }
  if(A[k][k]<0n)A[k][k]=-A[k][k];piv.push(A[k][k]);
 }
 if(A.some((r,i)=>r.some((v,j)=>v!==(i===j&&i<piv.length?piv[i]:0n))))throw Error("Smith diagonal residue");
 return {piv,W};
}
function fromSeed(g,seed) {
 let n=g.nodes.reduce((a,j)=>a+g.hom[j.a].ms.length,0);
 const z=chooseCoeffs(seed,n), nout=g.Y.drop[0]?.length??0,mat=Array.from({length:nout},()=>Array(128).fill(0n)),
       blocks=[];let h=0;
 for(const [j,J]of g.nodes.entries()){
  const U=g.hom[J.a], n0=g.T[J.a].n,vec=Array(U.bar.length).fill(0n);
  for(const zc of U.ms){const c=BigInt(z.a[h++]);if(c)for(const[k,v]of zc)vec[k]+=c*BigInt(v);}
  const A=Array.from({length:n0},()=>Array(g.donor.n).fill(0n)), LA=g.LA[j].map(r=>r.map(BigInt));
  for(const [i,t]of vec.entries())if(t){
   const f=U.bar[i].f.map(BigInt),v=U.bar[i].v.map(BigInt),q=U.bar[i].quot.map(BigInt);
   const vL=LA.map(r=>rawdot(r,f));
   for(let l=0;l<nout;l++)if(q[l])for(let u=0;u<128;u++)mat[l][u]+=t*q[l]*vL[u];
   for(let k=0;k<f.length;k++)if(f[k])for(let l=0;l<v.length;l++)if(v[l])A[k][l]+=t*f[k]*v[l];
  }
  if(A.some(r=>r.some(Boolean)))blocks.push({slot:j,A});
 }
 if(h!==n)throw Error('wrong mode coefficient count');
 return {blocks,mat,seed};
}
function chooseExact(g,wins,progress){
 const u=smithIntegral(g.F,128,true);if(u.piv.length!==26)throw Error('wrong exact scalar span rank');
 const saturated=u.W.slice(0,26), results=[];
 const chosen=wins.slice();
 if(chosen.length>1&&chosen.every(z=>z.length===1))for(let k=2;k<=Math.min(4,chosen.length);k++)chosen.push(chosen.slice(0,k).map(z=>z[0]));
 for(const seeds of chosen){
  const A=seeds.map(s=>fromSeed(g,s));
  const R=smithIntegral(saturated.concat(A.flatMap(r=>r.mat)),128,false);
  const rec={seeds,invariants:R.piv.map(String)};results.push(rec);progress(rec);
  if(R.piv.length===38&&R.piv.every(v=>v===1n))return{seeds,saturated,scalarIndex:u.piv.map(String),results,A};
 }
 return {scalarIndex:u.piv.map(String),results};
}
function verifyM(S,T,N){
 const eq=(x,y)=>x.every((r,i)=>r.every((v,j)=>v===y[i][j])), zz=A=>A.every(r=>r.every(v=>v===0n));
 if(!zz(bmm(S.Q[1],N))||!eq(bmm(N,T.Q[1]),N)||![0,2].every(k=>eq(bmm(S.Q[k],N),bmm(N,T.Q[k]))))throw Error('coupled raw arrow fails strict or companion');
 let n=0;for(const l of flagK)if(T.A[l].length){
  const R=bmm(big(S.M[l]),N);if(!zz(bmm(R,big(tr(T.A[l])))))throw Error('coupled raw arrow fails literal carry');n+=R.length*T.A[l].length;
 }
 return n;
}


function checkChosen(g,win){
 const T=g.T.map((t,i)=>getLineContext(t,'S'+i)),K=getLineContext(g.donor,'Kminus');
 const rep=[];for(const z of win.A){
  let checks=0,peak=0n;
  for(const {slot,A} of z.blocks){
    checks+=verifyM(T[g.nodes[slot].a],K,A);
    for(const r of A)for(const v of r)if(bmax(v)>peak)peak=bmax(v);
  }
  rep.push({seed:z.seed,blocks:z.blocks.map(u=>u.slot),checks,peak:String(peak)});
 }
 return rep;
}

function chooseKCosets(Esource,Dsource,k) {
 const cap=fourfoldPhysical(Esource,Dsource), Z=intTypes(Esource,Dsource),raw=Z.raw,P=[1,2,4,8],S=new Set();
 const key=x=>x.join(),gp=(p,x)=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0),left=(p,F)=>F.map(f=>f.map(x=>gp(p,x)));
 const per=v=>v.length?v.flatMap((x,j)=>per(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];
 const G=new Function(Dsource.slice(0,Dsource.indexOf('const graph=degreeOneNaturalCompanionQuartets(), D='))+"\nreturn degreeOneNaturalCompanionQuartets().native;")();
 for(const Q of cap.quarters){
  for(const z of Q.E0.concat(Q.E1))for(const f of left(z.p,raw.E.frames))S.add(key(f));
  for(const [j,T] of [Q.A,Q.J].entries())for(const f of left(T.p,Z.bases[j].frames))S.add(key(f));
 }
 if(S.size!==288)throw Error('wrong solved source inventory');
 const [T]=readAdditionalClean(Dsource,[[1,7,8,2]]),forms=new Map(),occupied=new Set(S);
 for(const p of per(P)){
   const F=left(p,T.frames),f=F.map(key).sort().join(';');
   if(!forms.has(f))forms.set(f,{p,F,rep:T.rep.map(a=>gp(p,a))});
 }
 const free=[...forms.values()].filter(z=>z.F.every(f=>!S.has(key(f))));
 if(forms.size!==24||free.length!==24||4*k>24)throw Error('wrong unused K type inventory');
 const use=free.slice(0,4*k);
 for(const z of use){
   const idx=z.p.map(a=>P.indexOf(a)), push=x=>{const t=Array(4).fill(0);x.forEach((v,i)=>t[idx[i]]=v);return t;};
   for(const [j,f]of z.F.entries()){
     if(occupied.has(key(f)))throw Error('repeated actual return chart');
     occupied.add(key(f));const U=G(f);
     for(let l=1;l<16;l++)for(const s of [0,1]){
      const A=T.marks[j][s][l].map(push),B=(s?U.Q:U.P)[l],N=(s?U.P:U.Q)[l];
      if(A.length!==B.length||A.some(x=>N.some(y=>dot(x,y))))throw Error('actual unused return table changes a mark');
     }
     for(const h of [1,2,4])if(T.e[j][h].some((x,i)=>push(x).some((v,r)=>v!==U.E[h][idx[i]][r])))throw Error('actual return table changes a natural head');
   }
 }
 return {solved:S.size,complement:occupied.size-S.size,available:free.length,quarters:Array.from({length:4},(_,j)=>use.slice(k*j,k*(j+1)).map(({p,rep})=>({p,rep})))};
}

const fs=require("node:fs"),
Esource=fs.readFileSync(process.argv[2]??"research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js","utf8"),
Dsource=fs.readFileSync(process.argv[3]??"research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js","utf8"),
small=JSON.parse(fs.readFileSync(process.argv[4]??"ultra62-native-g1-paired-eight-donor-small-integral-unit-pencils.json","utf8"));
const g=prepOutgoing(Esource,Dsource,small,()=>{}), seeds=[1040770205,634154587,4223375785,3080044039,3260963085],
w=chooseExact(g,[seeds],()=>{});
if(!w.A||w.scalarIndex.length!==26||w.scalarIndex.some(x=>x!=="1"))throw Error("actual original five-K block failed");
const raw=checkChosen(g,w),allocation=chooseKCosets(Esource,Dsource,5);
if(raw.length!==5||raw.some(x=>x.checks!==63936)||allocation.complement!==480)throw Error("wrong raw census");
console.log(JSON.stringify({rank:12,unitSmith:w.results[0].invariants,raw,allocation},null,2));
