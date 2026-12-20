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

function directUnit(Esource,Dsource,pencils,retMatrix=false){
 const raw=integralWitness(Esource,Dsource,'matrix',true), matrix=raw.matrix.map(r=>r.map(BigInt));
 const Y=intTypes(Esource,Dsource),T=Y.T;
 const reps=pencils.allMultiplicities, expected=[0,0,0,0,1,1,1,1,2,2,3,3,4,5,6,7];
 if(reps.join()!==expected.join())throw Error('wrong physical quarter order');
 let src=0,tgt=0,carries=0;const slots=reps.map(t=>{const a={t,src,tgt};src+=T[t].M[3].length;tgt+=T[t].M[2].length;return a;});
 const to=T.map(a=>exactCoordFactory(a.M[2],a.n));
 const dotZ=(a,b)=>a.reduce((z,x,j)=>z+BigInt(x)*BigInt(b[j]),0n),
  appZ=(a,B)=>Array.from({length:B[0].length},(_,i)=>a.reduce((z,x,j)=>z+BigInt(x)*BigInt(B[j][i]),0n));
 const vec=(sp,n)=>{const a=Array(n).fill(0n);for(const[i,x]of sp)a[i]=BigInt(x);return a;};
 const eigen=(a,b,e)=>a.every((x,j)=>x===BigInt(e)*b[j]),zero=a=>a.every(x=>x===0n);
 for(const p of pencils.corrections){
  const A=slots[p.source],R=T[A.t],f=vec(p.sourceFunctional,R.n);
  if(!zero(appZ(f,tr(R.Q[1])))||!eigen(appZ(f,tr(R.Q[0])),f,p.commonEigenFirst)||!eigen(appZ(f,tr(R.Q[2])),f,p.sector))
   throw Error('source pencil not strict in actual fixed companion sectors');
  const F=R.M[3].map(r=>dotZ(r,f));
  for(const [j,z,w]of p.target){
   const B=slots[j],S=T[B.t],v=vec(w,S.n);
   if(!eigen(appZ(v,S.Q[1]),v,1)||!eigen(appZ(v,S.Q[0]),v,p.commonEigenFirst)||!eigen(appZ(v,S.Q[2]),v,p.sector))
    throw Error('target pencil not strict in actual fixed companion sectors');
   for(const l of K)for(const r of R.M[l])for(const a of S.A[l]){
    if(dotZ(r,f)*dotZ(v,a))throw Error('actual raw carry pencil failed');
    carries++;
   }
   const X=to[B.t](v),c=BigInt(z)*BigInt(p.multiply);
   for(let h=0;h<F.length;h++)if(F[h])for(let t=0;t<X.length;t++)if(X[t])matrix[A.src+h][B.tgt+t]+=c*F[h]*X[t];
  }
 }
 if(retMatrix)return matrix;
 const n=matrix.length; let den=1n,sgn=1n,swaps=0;
 for(let h=0;h<n-1;h++){
  let i=h;while(i<n&&!matrix[i][h])i++;if(i===n)throw Error('corrected direct matrix singular');
  if(i!==h){[matrix[i],matrix[h]]=[matrix[h],matrix[i]];sgn=-sgn;swaps++;}
  const a=matrix[h][h],p=matrix[h];
  for(let i=h+1;i<n;i++){
   const r=matrix[i],c=r[h];
   for(let j=h+1;j<n;j++){
    const u=a*r[j]-c*p[j];
    if(j===h+1&&u%den)throw Error('nonexact Bareiss division');
    r[j]=u/den;
   }
   r[h]=0n;
  }
  den=a;
 }
 const d=sgn*matrix[n-1][n-1];
 if(d!==1n&&d!==-1n)throw Error('the corrected actual determinant is not a unit');
 return {checkedPencilCarryPairs:carries,det:String(d),n,swaps};
}

function fullTransport(Esource,Dsource){
 const Y=intTypes(Esource,Dsource),bas=Y.bases,types=Y.T;
 const seq=[1,2,4,8], Y0=[1,4,5],HH=[];
 for(const a of Y0)for(const d of Y0)if(a!==d)for(const p of [0,2])for(const q of [0,2])HH.push([a^p,2,d^q,8]);
 function perms(v){return v.length?v.flatMap((x,j)=>perms(v.slice(0,j).concat(v.slice(j+1))).map(w=>[x,...w])):[[]];}
 const xorApp=(p,x)=>p.reduce((r,a,j)=>r^((x&(1<<j))?a:0),0);
 const left=(p,frames)=>frames.map(f=>f.map(x=>xorApp(p,x)));
 const key=xs=>xs.map(f=>f.join()).sort().join(';');
 const picks=[[[1,7,2,8],[1,11,2,4],[1,13,4,2],[2,14,4,1]],[[3,4,9,5],[3,4,9,6],[3,4,9,12],[3,8,5,9]]];
 const G=new Function(Dsource.slice(0,Dsource.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D="))+"\nreturn degreeOneNaturalCompanionQuartets();")();
 const used=new Set(), charts=[];
 function insert(fs,typ){const k=fs.map(x=>x.join());if(new Set(k).size!==k.length||k.some(x=>used.has(x)))throw Error('repeated original graph frame');for(const x of k)used.add(x);charts.push([typ,k.length]);}
 function transportedClean(i,j){
  const rep=picks[i][j],Z=bas[i],phy=HH.map(h=>h.map(x=>xorApp(rep,x))),p=perms(seq).find(p=>key(left(p,Z.frames))===key(phy));
  if(!p)throw Error('no pointwise-marker class transport');
  const perm=seq.map(x=>seq.indexOf(xorApp(p,x)));
  function move(a){const b=[0,0,0,0];for(let z=0;z<4;z++)b[perm[z]]=a[z];return b;}
  const physical=left(p,Z.frames);
  for(const [k,f]of physical.entries()){
   const N=G.native(f);
   for(let l=1;l<16;l++)for(const d of [0,1]){
    const src=Z.marks[k][d][l].map(move), tar=(d?N.Q:N.P)[l],ann=(d?N.P:N.Q)[l];
    if(src.length!==tar.length||src.some(u=>ann.some(v=>dot(u,v)!==0)))throw Error('transport does not identify literal native mark');
   }
   for(let a=0;a<4;a++)for(let b=0;b<4;b++)
    if(Z.e[k][2][a][b]!==N.E[2][perm[a]][perm[b]])throw Error('natural second head not transported literally');
  }
  insert(physical,i===0?'A':'J');return {rep,p};
 }
 const E0=Y.normalization.filter(a=>a[0]===0),E1=Y.normalization.filter(a=>a[0]===1);
 const groups=[];
 for(let g=0;g<4;g++){
  const e0=E0.slice(4*g,4*g+4),e1=E1.slice(2*g,2*g+2);
  if(e0.length!==4||e1.length!==2)throw Error('wrong integral-class split');
  for(const e of e0.concat(e1))insert(left(e[2],Y.raw.E.frames),'E');
  groups.push({e0:e0.map(x=>x[1]),e1:e1.map(x=>x[1]),A:transportedClean(0,g),J:transportedClean(1,g)});
 }
 const rank=types.map(a=>{
  const to=exactCoordFactory(a.M[2],a.n),x=a.M[3].map(v=>to(ap(v,a.Q[1]))),m=x.map(v=>v.slice());
  let k=0;
  for(let j=0;j<a.M[2].length&&k<m.length;j++){
   let i=k;while(i<m.length&&m[i][j]!==1n&&m[i][j]!==-1n)i++;
   if(i===m.length){if(m.slice(k).some(r=>r[j]))throw Error('nonunit natural residual coefficient');continue;}
   [m[k],m[i]]=[m[i],m[k]];if(m[k][j]===-1n)m[k]=m[k].map(a=>-a);
   for(let t=k+1;t<m.length;t++)if(m[t][j]){const c=m[t][j];for(let h=j;h<m[t].length;h++)m[t][h]-=c*m[k][h];}
   k++;
  }
  return k;
 });
 const weights=[4,4,2,2,1,1,1,1],old=rank.reduce((s,a,i)=>s+a*weights[i],0), census=['E','A','J'].map(t=>charts.filter(z=>z[0]===t).reduce((s,z)=>s+z[1],0));
 if(census.join()!=='96,96,96'||old!==336)throw Error('wrong physical transport census or natural Smith rank');
 return {groups,census,primitiveNaturalRanks:rank,quarterPrimitiveNaturalRank:old};
}

function incomingCut(Esource,Dsource){
 const Y=intTypes(Esource,Dsource), n=[16,16,8,8,4,4,4,4], E=Y.raw.E.ambient.map(t=>[t.d,[t.P,t.Q]]);
 const A=Y.bases[0].marks.map(t=>[4,t]),J=Y.bases[1].marks.map(t=>[4,t]);
 function dim(B,s,ls){let r=0;for(const [d,mp]of B){
  let cnt=0;for(let x=0;x<1<<d;x++)if(ls.every(l=>mp[1-s][l].every(y=>!(y.reduce((v,t,k)=>v+(((x>>k)&1)*t),0)&1))))cnt++;
  r+=Math.log2(cnt);
 }return r;}
 const P=[E,E,E,E,A,A,J,J];
 function read(S){
  const rows=P.map((t,i)=>[dim(t,i%2,[3,...S]),dim(t,i%2,[2,...S])]);
  const total=[0,1].map(k=>rows.reduce((z,x,i)=>z+n[i]*x[k],0));
  return {labels:S,rows,total,excessTarget:total[1]-total[0]};
 }
 const U=read([1,5,13]),W=read([4,9,12]);
 if(U.total.join()!=='360,512'||W.total.join()!=='648,672')throw Error('wrong literal incoming-cut dimensions');
 return {U,W};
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


function approvedClean(Csrc,Jsrc,Sharp){
 const stop=Csrc.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 const data=s=>JSON.parse(s.split(/\r?\n/).find(x=>x.startsWith("const data=")).slice(11).replace(/;\s*$/,""));
 const ln=Sharp.split(/\r?\n/).find(s=>s.includes('positive=[{"rep":[1,2,4,9]'));
 const rows=data(Csrc).concat(JSON.parse(ln.slice(ln.indexOf('positive=')+9,-1)),
   data(Jsrc).map(x=>({...x,joint:true})));
 return new Function("rows",Csrc.slice(0,stop)+["",
 "const graph=degreeOneNaturalCompanionQuartets(), atlas=g1Head14PhysicalOrbits(graph);",
 "return rows.map(t=>{",
 " const d=atlas.classes.find(o=>o.rep.join()===t.rep.join()), G=d.Qs.map((F,j)=>graph.atlas(F.A,t.gauge?.[j]??{}));",
 " const P=G.flatMap(B=>B.W),z=n=>Array(n).fill(0);",
 " if(d.nbad||G.length!==6||G.some(v=>v.bad))throw Error('not approved clean source packet');",
 " const bdiag=(As)=>As.flatMap((A,t)=>A.map(r=>[...z(A.length*t),...r,...z(A.length*(As.length-t-1))]));",
 " const q1=bdiag(G.map(q=>q.R[0])),q2=bdiag(G.map(q=>q.R[1])),q4=bdiag(P.map(q=>q.E[4])), K=q4.map(r=>r.map(_=>0));",
 " for(const [i,j,x]of t.n4){q4[i][j]+=x;K[i][j]+=x;}",
 " const mult=(A,B)=>A.map(v=>{const r=z(B.length);for(let i=0;i<v.length;i++)if(v[i])for(let j=0;j<r.length;j++)r[j]+=v[i]*B[i][j];return r;});",
 " let Q1=q1;",
 " if(t.joint){",
 "  const L=mult(K,q1),R=mult(q1,K),N=mult(L,K);",
 "  if(mult(K,K).some(r=>r.some(Boolean))||N.some(r=>r.some(Boolean)))throw Error('bad published joint conjugation');",
 "  Q1=q1.map((r,i)=>r.map((v,j)=>v+L[i][j]-R[i][j]));",
 " }",
 " return {R:[Q1,q2,q4],rep:t.rep,count:d.n,marks:P.map(q=>[q.P,q.Q]),frames:P.map(q=>q.A),joint:!!t.joint};",
 "});"].join("\n"))(rows);
}
function relativeRaw(packet,sign,labels){
 const arr=packet.ambient?packet.ambient.map(t=>[t.d,t.P,t.Q]):packet.marks.map(t=>[4,t[0],t[1]]);
 const n=arr.reduce((z,a)=>z+a[0],0),out=[];
 let off=0;
 for(const [d,P,Q]of arr){
  const marks=labels.map(l=>P[l]);let rows=[];
  if(!sign){
   if(marks.every(x=>x.length===d))rows=Id(d);
   else if(marks.every(x=>x.length)){
    const lines=marks.filter(x=>x.length!==d);
    if(lines.some(x=>x.length!==1))throw Error('not a literal edge mark');
    const base=lines[0][0];
    if(lines.every(x=>x[0].join()===base.join()||x[0].map(y=>-y).join()===base.join()))rows=[base];
   }
  }else if(!marks.some(x=>x.length===d)){
   if(marks.some(x=>x.length>1))throw Error('not a dual of literal edge');
   const p=Array.from({length:d+1},(_,i)=>i);
   function root(x){while(x!==p[x])x=p[x];return x;}
   for(const a of marks.flat()){
    const k=a.flatMap((x,i)=>x?[i+1]:[]);
    if(k.length===1)p[root(k[0])]=root(0);
    else if(k.length===2)p[root(k[0])]=root(k[1]);
    else throw Error('zero graph root');
   }
   const roots=[...new Set(Array.from({length:d},(_,i)=>root(i+1)))].filter(i=>i!==root(0));
   rows=roots.map(r=>Array.from({length:d},(_,i)=>+(root(i+1)===r)));
  }
  for(const a of rows)out.push([...Array(off).fill(0),...a,...Array(n-off-d).fill(0)]);
  off+=d;
 }
 return out;
}
function relativeQuarter(E,D,Pencils,word){
 const Y=intTypes(E,D),A=directUnit(E,D,Pencils,true);
 const packets=Y.raw.Eclasses.flatMap(g=>[0,1].map(s=>[{...Y.raw.E,R:g.R},s]))
   .concat(Y.bases.flatMap(g=>[0,1].map(s=>[g,s])));
 const R=packets.map(([a,s],i)=>{
  const raw=Y.T[i],pb=relativeRaw(a,s,[3,...word]),xb=relativeRaw(a,s,[2,...word]), 
   pco=exactCoordFactory(raw.M[3],raw.n),xco=exactCoordFactory(raw.M[2],raw.n), PX=pb.map(pco), XX=xb.map(xco);
  return {raw,pb,xb,PX,XX,xrel:exactCoordFactory(XX,raw.M[2].length),xrel2:pcoordFactory(XX,raw.M[2].length)};
 });
 let ip=0,ix=0,iu=0;
 const slots=Pencils.allMultiplicities.map(t=>{
  const z=R[t],a={t,ip,ix,iu,p:z.raw.M[3].length,x:z.raw.M[2].length,rel:z.XX.length};
  ip+=a.p;ix+=a.x;iu+=a.rel;return a;
 });
 const L=[];
 for(const a of slots)for(const u of R[a.t].PX){
  const v=Array(ix).fill(0n);
  for(const [k,x]of u.entries())if(x)for(let j=0;j<ix;j++)v[j]+=x*A[a.ip+k][j];
  const row=slots.flatMap(b=>R[b.t].xrel(v.slice(b.ix,b.ix+b.x)));L.push(row);
 }
 const B=Array(iu).fill(0n);for(const r of L)if(!pins(B,pbits(r)))throw Error('solved U image is not injective');
 if(word.join()==='1,5,13'&&(L.length!==90||iu!==128))throw Error('wrong literal U quotient');
 return {Y,R,slots,L,dim:iu,relativeRank:L.length};
}
function incomingBinary(E,D,J,Sh,Pencils,options={}){
 const label=options.word??[1,5,13], check=relativeQuarter(E,D,Pencils,label),
    Q=Array(check.dim).fill(0n), don=approvedClean(D,J,Sh);
 for(const r of check.L)pins(Q,pbits(r));
 const log=[],total=[];
 const todo=options.first?options.first.map(p=>don.find(t=>t.rep.join()===p.join())):don;
 for(const packet of todo){
  if(packet.rep.join()==='1,7,2,8'&&!options.allowA)continue;
  const r0=Q.filter(Boolean).length, bins=[];
  for(const sign of [0,1]){
   const T=getRaw(packet,sign), pb=relativeRaw(packet,sign,[3,...label]);
   const S={...T,M:{...T.M,3:pb}}, local=[];
   for(let j=0;j<check.R.length;j++){
    const D=check.R[j],target=D.raw, a=D.XX.length, x=target.M[2].length,co=D.xrel2;
    if(!pb.length||!x||!a){local.push([]);continue;}
    const X=compactMode(S,target), Y=Array(a).fill(0n),mask=(1n<<BigInt(x))-1n;
    for(const h of X.hom){
     let z=BigInt('0x'+h);
     for(let q=0;q<X.p&&z;q++,z>>=BigInt(x)){
      const v=z&mask;if(!v)continue;
      const row=Array.from({length:x},(_,i)=>Number(v>>BigInt(i)&1n));
      const vrel=co(row);pins(Y,vrel);
     }
    }
    const rows=Y.filter(Boolean);
    for(const v of rows)for(const slot of check.slots.filter(q=>q.t===j))pins(Q,v<<BigInt(slot.iu));
    local.push(rows.map(x=>x.toString(16)));
   }
   bins.push({relativeSource:pb.length,rankByTarget:local.map(r=>r.length),rows:local});
  }
  const rank=Q.filter(Boolean).length;
  log.push([packet.rep,r0,rank,bins.map(a=>[a.relativeSource,a.rankByTarget])]);
  total.push([packet.rep,bins]);
  if(rank===check.dim&&options.stopFull)break;
 }
 return {targetDim:check.dim,originalImage:check.relativeRank,achieved:Q.filter(Boolean).length,log,total};
}


function naturalORIndependent(F) {
 const H=[1,2,4,8],L=Array.from({length:15},(_,j)=>j+1),B=Id(8),B64=Id(64);
 const bt=(a,b)=>{let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;};
 const beta=(f,l)=>f.reduce((z,v,k)=>z^((l>>k&1)?v:0),0);
 const op=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
 const tensor=(A,B)=>A.flatMap(a=>B.map(b=>op(a,b)));
 const q=t=>B[0].map((x,i)=>i===0?1:-bt(t,i));
 function mk(l){
  const x=beta(F,l);
  if(x>=8)return {mark:[q(x&7)],ann:B.slice(1).map((u,j)=>u.map((v,k)=>v+(k===0?bt(x&7,j+1):0)))};
  return {mark:B.filter((u,y)=>bt(x,y)),ann:B.filter((u,y)=>!bt(x,y))};
 }
 function naturalBase(h){
  const l=beta(F,h),k=L.find(m=>L.every(x=>bt(m,beta(F,x))===(+(!!(x&h))))),a=k&7,
        sign=k&8?1:-1,M=B.map(r=>r.map(_=>0));
  if(l&8){
   if(a===0||(k&8))M[0]=q(l&7);
   if(a)M[a]=q(l&7).map(x=>x*sign);
  }else{
   if(k&8)M[0]=B[0].map((_,y)=>y&&bt(l,y)?1:0);
   for(let y=1;y<8;y++)M[y]=bt(l,y)?B[y]:B[y^a].map(x=>x*sign);
  }
  return M;
 }
 const M={},A={},P={};
 for(const l of L){
  const d=mk(l);M[l]=tensor(d.mark,B).concat(tensor(B,d.mark));A[l]=tensor(d.ann,d.ann);
 }
 for(const h of H){const R=naturalBase(h),N=sub(B,R);P[h]=sub(B64,tensor(N,N));}
 return {M,A,P,naturalBase,mk,tensor,q,beta,bt};
}
function verifyNaturalOR(Esource,Dsource,Or,scalarForms,Sponsor){
 const F=Or[7][3][0].witness.F;
 if(F.join()!=='1,2,8,12')throw Error('wrong physical normal');
 const R=naturalORIndependent(F),Y=intTypes(Esource,Dsource),n=64;
 const eq=(A,B)=>A.every((r,i)=>r.length===B[i].length&&r.every((x,j)=>x===B[i][j]));
 const zer=M=>M.every(v=>v.every(x=>x===0));
 const N0=Or[7][3][0].witness.raw.map(a=>{
   const row=Array(44).fill(0);for(const[i,x]of a)row[i]=Number(x);return row;
 });
 const raw2=Or[7][3][1].witness.raw.map(a=>{
   const row=Array(44).fill(0);for(const[i,x]of a)row[i]=Number(x);return row;
 });
 if(!eq(N0,raw2)||N0.reduce((n,r)=>n+r.filter(Boolean).length,0)!==18)throw Error('shape of raw OR arrow');
 const relative=Or[7][3][0].witness.source.map(a=>{
   const row=Array(64).fill(0);for(const[i,x]of a)row[i]=Number(x);return row;
 });
 for(const u of relative)for(const l of [3,1,5,13])for(const a of R.A[l])if(dot(u,a)!==0)
  throw Error('OR witness source is not an actual P3∩U element');
 for(const h of [1,2,4]){
   const P=R.P[h];
   if(!eq(mm(P,P),P))throw Error('OR natural head not idempotent');
   if(!eq(mm(R.M[h],P),R.M[h]))throw Error('OR natural head does not fix literal X');
   if(P.some(r=>R.A[h].some(a=>dot(r,a)!==0)))throw Error('OR natural image outside literal X');
   for(let l=1;l<16;l++)if(!(l&h)&&mm(R.M[l],P).some(r=>R.A[l].some(a=>dot(r,a)!==0)))
     throw Error('OR natural head does not carry an actual K label');
   for(const k of [1,2,4].filter(k=>k<h))if(!eq(mm(P,R.P[k]),mm(R.P[k],P)))
     throw Error('natural OR sources failed their companion commutator');
 }
 const proofs=[];
 for(const T of [Y.T[1],Y.T[3]]){
  if(!zer(mm(R.P[2],N0))||!eq(mm(N0,T.Q[1]),N0))throw Error('not strict second head');
  if(!eq(mm(R.P[1],N0),mm(N0,T.Q[0]))||!eq(mm(R.P[4],N0),mm(N0,T.Q[2])))
   throw Error('not actual fixed first/fourth commuting');
  let carries=0;
  for(const l of K){
   const rows=mm(R.M[l],N0),ann=T.A[l];
   for(const u of rows)for(const a of ann){if(dot(u,a)!==0)throw Error('literal OR→E− marked carry failed');carries++;}
  }
  const out=relative.map(u=>ap(u,N0));
  if(out.map(v=>v[33]).join()!=='0,1')throw Error('not a primitive raw33 on actual U source');
  for(const v of out)for(const l of [2,1,5,13])for(const a of T.A[l])if(dot(v,a)!==0)throw Error('OR arrow escapes literal X2∩U');
  proofs.push({carries,rawOutputs:out.map(v=>v.flatMap((x,k)=>x?[[k,x]]:[]))});
 }
 const data=[];
 for(let a=1;a<8;a++)for(let b=1;b<8;b++)if(a!==b)for(let c=1;c<8;c++)if(c!==a&&c!==b&&c!==(a^b))for(let t=0;t<8;t++){
  const g=[a,b,c,8^t],Fg=F.map(v=>R.beta(g,v)),N=naturalORIndependent(Fg);
  const rows=[R.q(t)];
  for(let x=1;x<8;x++){
   const y=Array.from({length:7},(_,i)=>i+1).find(y=>Array.from({length:8},(_,z)=>z).every(z=>R.bt(z,x)===R.bt(R.beta(g,z),y)));
   if(!y)throw Error('noninvertible template dual row');
   rows.push(Id(8)[y].map(v=>R.bt(t,y)?-v:v));
  }
  if(rows[0][0]!==1||rows.slice(1).some(v=>v[0]!==0||v.filter(Boolean).length!==1)||
     new Set(rows.slice(1).map(v=>v.findIndex(x=>x))).size!==7)throw Error('not a literal unimodular template map');
  for(const h of [1,2,4])if(!eq(mm(R.naturalBase(h),rows),mm(rows,N.naturalBase(h))))throw Error('template map does not exactly carry a natural companion');
  for(let l=1;l<16;l++){
   const S0=R.mk(l),S1=N.mk(l);const V=mm(S0.mark,rows);
   if(V.length!==S1.mark.length||V.some(v=>S1.ann.some(x=>dot(v,x)!==0)))
    throw Error('template map fails literal integral base mark');
  }
  data.push(Fg.join());
 }
 if(data.length!==1344||new Set(data).size!==1344||data.some(x=>{const f=x.split(',').map(Number);return f.map(v=>+(v>=8)).join()!=='0,0,1,1';}))
  throw Error('wrong exact supply of same normal type regular frames');
 const byBlock=Array.from({length:24},(_,i)=>data.slice(56*i,56*(i+1)));
 if(byBlock.some(v=>v.length!==56)||56n*19520n<=998935n)throw Error('not enough equal eligible original weight');
 const nz=scalarForms.coordsBySlot.flatMap((rows,i)=>rows.flatMap((xs,r)=>xs.flatMap((x,j)=>BigInt(x)?[[i,r,j,String(x)]]:[])));
 if(nz.map(y=>y.filter((_,k)=>k!==2).join()).join(';')!=='4,3,1;5,3,1;6,3,1;7,3,1;10,3,1;11,3,1'||new Set(nz.map(y=>y[2])).size!==6)
  throw Error('wrong primitive quotient forms of scalar panel');
 return {F,proofs,firstTerms:byBlock.map(v=>v[0]),lastTerms:byBlock.map(v=>v.at(-1)),normalStock:data.length,
  usedPerGroup:56,groups:24,grossNumerator:56*19520,grossDenominator:998935,
  scalarResidual:nz,fillDetPolarity:'unit-permuted six by six identity'};
}


function unitRankAny(A,n){
 const R=A.map(v=>v.map(BigInt));let d=0;
 while(d<R.length&&d<n){
  let x=-1,y=-1;for(let i=d;i<R.length&&x<0;i++)for(let j=d;j<n;j++)
   if(R[i][j]===1n||R[i][j]===-1n){x=i;y=j;break;}
  if(x<0)break;
  [R[d],R[x]]=[R[x],R[d]];
  for(const a of R)[a[d],a[y]]=[a[y],a[d]];
  const u=R[d][d];
  for(let i=d+1;i<R.length;i++)if(R[i][d]){
   const c=R[i][d]*u;for(let j=d;j<n;j++)R[i][j]-=c*R[d][j];
  }
  d++;
 }
 return [d,R.slice(d).some(r=>r.slice(d).some(Boolean))];
}


function typeResidualForms(check,forms){
 // forms are the six integral functionals on the full relative target,
 // as ordered sparse (index, integer) entries. Pull back each one locally.
 const R=check.R, W=R.map(()=>new Map()),{slots}=check;
 for(const j of slots){
  const n=R[j.t].raw.n,base=R[j.t].xb;
  for(const a of forms){
   const f=Array(n).fill(0n);
   for(const [k,v]of a)if(k>=j.iu&&k<j.iu+j.rel){
    const row=base[k-j.iu];
    const t=row.findIndex(x=>Math.abs(x)===1);
    if(t<0||base.some((r,i)=>i!==k-j.iu&&r[t]!==0))throw Error('relative basis has no integral coordinate selector');
    f[t]+=BigInt(v)*BigInt(row[t]);
   }
   if(f.some(Boolean)){const u=normalizeBig(f);W[j.t].set(u.toString(),u);}
  }
 }
 return W.map(a=>[...a.values()]);
}
function echelonRowsNoDiv(module){
 const M=Array(module.nd).fill(null), rank=Array.from({length:module.nd},()=>0);
 function rowReduce(v,set=false){
  let r=v.slice();
  for(let j=0;j<r.length;j++)if(r[j]){
   if(!M[j]){if(set){M[j]=normalizeBig(r);rank[j]=1;}return r;}
   const b=M[j],g=bgcd(r[j],b[j]),u=b[j]/g,v=r[j]/g,z=Array(r.length).fill(0n);
   for(let q=j+1;q<r.length;q++)z[q]=u*r[q]-v*b[q];
   r=normalizeBig(z);
  }
  return r;
 }
 for(const r of module.rows){
  const v=Array(module.nd).fill(0n);
  for(const[k,x]of r)v[k]=BigInt(x);
  rowReduce(v,true);
 }
 return {M,rank:rank.reduce((s,x)=>s+x,0),reduce:(v)=>rowReduce(v,false)};
}
function residualCleanRows(E,D,J,Sh,Pencils,forms,optic={}){
 const label=[1,5,13], check=relativeQuarter(E,D,Pencils,label),all=approvedClean(D,J,Sh),
   targets=typeResidualForms(check,forms), out=[];
 const todo=optic.first?optic.first.map(x=>all.find(p=>p.rep.join()===x.join())):all;
 for(const d of todo){
  const ss=[0,1].map(s=>{const z=getRaw(d,s);return {...z,M:{...z.M,3:relativeRaw(d,s,[3,...label])}};});
  const ints=integerRaw(ss.concat(check.R.map(t=>t.raw)));
  let yes=0,no=0,modeData=[],obstructions=[];
  for(const [i,t]of ss.entries())if(t.M[3].length)for(const [j,Y]of targets.entries())if(Y.length){
   const M=ints.system(i,j+2), rows=echelonRowsNoDiv(M);
   modeData.push([i,j,M.nd,rows.rank,t.M[3].length,Y.length]);
   for(const [u,x]of t.M[3].entries())for(const [k,a]of Y.entries()){
    const raw=[];
    for(const [F,V]of M.J)for(const f of F)for(const v of V)
     raw.push(BigInt(dot(f,x))*v.reduce((z,x,j)=>z+BigInt(x)*a[j],0n));
    if(raw.length!==M.nd)throw Error('wrong full sector sum size');
    if(rows.reduce(raw).some(Boolean)){
     no++;
     if(obstructions.length<5)obstructions.push({sign:i,tag:j,u,form:k,raw:raw.flatMap((x,i)=>x?[[i,String(x)]]:[])});
    }else yes++;
   }
  }
  const log={rep:d.rep,N:yes+no,no,modeData,obstructions};
  out.push(log);tick(log);
 }
 return {out,localForms:targets.map(r=>r.map(a=>a.flatMap((x,i)=>x?[[i,String(x)]]:[])))};
}

function actualORReturn(E,D,U){
 const Y=intTypes(E,D),word=[1,5,13],R=naturalORIndependent([1,2,8,12]), axis={M:R.M,A:R.A,n:64,Q:[R.P[1],R.P[2],R.P[4]]};
 const ps=U[7][3][0].witness.source.map(row=>{
  const x=Array(64).fill(0);for(const[i,y]of row)x[i]=Number(y);return x;
 });
 const X=mm(ps,R.P[2]),dimcheck=unitRankAny([2,...word].flatMap(l=>R.A[l]),64),
  srcCheck=unitRankAny([3,...word].flatMap(l=>R.A[l]),64),
  sourceMinor=ps[0][8]*ps[1][1]-ps[0][1]*ps[1][8];
 if(srcCheck.join()!=='62,false'||Math.abs(sourceMinor)!==1||
    ps.some(x=>[3,...word].some(l=>R.A[l].some(a=>dot(x,a)!==0))))throw Error('wrong full primitive OR12 U source basis');
 const OR3=naturalORIndependent([8,9,2,4]);
 if([2,3].some(l=>unitRankAny([l,...word].flatMap(k=>OR3.A[k]),64).join()!=='64,false'))
  throw Error('normal3 contributes an unexpected relative U source or target');
 const proposedMask=Array.from({length:15},(_,j)=>j+1).filter(l=>![2,4].includes(l));
 if(Y.raw.E.ambient.filter(x=>x.d===1).some(a=>[a.P,a.Q].some(t=>
  t&&Array.from({length:15},(_,i)=>i+1).filter(l=>t[l].length).join()===proposedMask.join())))
    throw Error('proposed U-only scalar line was already allocated to E');

 if(dimcheck.join()!=='62,false'||X[0][24]!==-1||X[0][3]!==0||X[1][24]!==0||X[1][3]!==-1)
   throw Error('natural OR12 U diagonal not expected primitive unit');
 const packets=Y.raw.Eclasses.flatMap(g=>[0,1].map(s=>[{...Y.raw.E,R:g.R},s]))
   .concat(Y.bases.flatMap(g=>[0,1].map(s=>[g,s])));
 const T=packets.map(([a,s],i)=>{const u=Y.T[i];return {...u,M:{...u.M,3:relativeRaw(a,s,[3,...word])}};});
 const I=integerRaw(T.concat([axis]));
 const graph=T.map((u,i)=>{
  if(!u.M[3].length)return {i,p:0,width:0,rank:0,nonzero:[]};
  const M=I.system(i,8),R=echelonRowsNoDiv(M),bad=[],other=[];
  for(const [k,x]of u.M[3].entries()){
   const r=[];for(const[F,V]of M.J)for(const f of F)for(const v of V)r.push(BigInt(dot(x,f)*v[3]));
   if(R.reduce(r).some(Boolean))bad.push(k);
   const t=[];for(const[F,V]of M.J)for(const f of F)for(const v of V)t.push(BigInt(dot(f,x)*v[24]));
   if(R.reduce(t).some(Boolean))other.push(k);
  }
  return {i,p:u.M[3].length,width:M.nd,rank:R.rank,raw3:bad,raw24:other};
 });
 const scalar=[...([4,6,7,8,9,10,11,12,14,15].map(b=>[2,b])),[2,4,6],[2,8,10],[2,9,11],[2,12,14]].map(ex=>{
  const cut=l=>!ex.includes(l), eig=ex.includes(4)?0:1, row=[];
  for(const h of [1,4])for(let i=0;i<64;i++){
   const k=h===1?1:eig,a=X.map(x=>ap(x,R.P[h])[i]-k*x[i]);if(a.some(Boolean))row.push(a);
  }
  for(const l of K)if(cut(l))for(const a of R.A[l]){
   const w=X.map(x=>dot(x,a));if(w.some(Boolean))row.push(w);
  }
  const piv=exactKernelPart({keys:[0,1],rows:row.map(r=>r.flatMap((x,k)=>x?[[k,x]]:[]))});
  return {omit:ex,pencils:piv.B.map(r=>r.map(([k,x])=>[k,String(x)])),raw3Possible:piv.B.some(r=>r.some(([k,x])=>k===1&&x!==0n))};
 });

 const os={...axis,M:{...axis.M,3:ps}}, sys=integerRaw([os,axis]).system(0,1),erp=echelonRowsNoDiv(sys);
 const raw=[];
 for(const a of ps)for(const p of [24,3]){
  const D=[];for(const[F,V]of sys.J)for(const f of F)for(const v of V)D.push(-BigInt(dot(a,f)*v[p]));
  raw.push(D);
 }
 const basis=new Map();
 for(const part of components(sys))for(const b of exactKernelPart(part).B){
  const r=raw.map(x=>b.reduce((a,[k,v])=>a+v*x[k],0n));
  if(r.some(Boolean)&&!basis.has(r.join()))basis.set(r.join(),r.map(String));
 }
 const relativeD={width:sys.nd,rank:erp.rank,patterns:[...basis.values()],
                  coordinateNonzero:raw.map(r=>erp.reduce(r).some(Boolean))};
 return {baseRelative:X.map(a=>a.flatMap((x,i)=>x?[[i,x]]:[])),sourceRank:64-srcCheck[0],sourceMinor,graph,scalar,relativeD,proposedScalarStock:{excluded:[2,4],usedGlobalInB:8,weightNumeratorInB:1396800,weightDenominatorInB:28541}};

}



function returnTargets(){
 const R=naturalORIndependent([1,2,8,12]),T={n:64,M:R.M,A:R.A,Q:[R.P[1],R.P[2],R.P[4]]};
 return T;
}
function properRelative(S,l,w){
 const A=[l,...w].flatMap(k=>S.A[k]);
 const s=unitRankAny(A,S.n);
 if(s[1])throw Error('non-unit pivot in marked source');
 return S.n-s[0];
}
function sourcePrimitiveRows(S,l,w){
 const A=[l,...w].flatMap(k=>S.A[k]),D=exactKernelPart({keys:Array.from({length:S.n},(_,i)=>i),rows:A.map(r=>r.flatMap((x,i)=>x?[[i,x]]:[]))});
 return D.B.map(r=>{const a=Array(S.n).fill(0);for(const[i,x]of r)a[i]=Number(x);return a;});
}
function rawMat(S,T,C){
 const modes=S.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>[f,v]))),M=Array.from({length:T[0]},_=>Array(T[1]).fill(0));
 for(const[i,x]of C){const[f,v]=modes[i],a=Number(x);for(let j=0;j<T[0];j++)if(f[j])for(let k=0;k<T[1];k++)if(v[k])M[j][k]+=a*f[j]*v[k];}
 return M;
}
function graphReturnNative(G2){
 const start=G2.indexOf("function coords");if(start<0)throw Error('wrong exact graph source pin');
 return new Function(G2.slice(0,start)+"return native;} return degreeTwoNaturalCompanionQuartets();")();
}
function graphReturnSource(F,sign,Native){
 const ns=Native(F),Q=[1,2,4].map(h=>ns.E6[h]),s=sign?Q.map(q=>sub(Id(6),tr(q))):Q;
 return {Q:s,M:sign?ns.Q:ns.P,A:sign?ns.P:ns.Q,n:6};
}
function rawRetCert(G2,known,opt={}){
 const native=graphReturnNative(G2),T=returnTargets(),legs=[[1,5,13],[4,9,12],[1,4,5,9,12,13]],
 vt=Array(64).fill(0);Object.assign(vt,{3:-1,11:1,27:1,43:1,59:1});
 const rawVec=x=>x.flatMap((v,i)=>v?[[i,v]]:[]);
 const eq=(P,Q)=>P.every((a,i)=>a.every((x,j)=>x===Q[i][j]));
 const zer=P=>P.every(r=>r.every(x=>!x));
 const idem=S=>S.Q.every(v=>eq(mm(v,v),v));
 const comm=S=>S.Q.every((P,i)=>S.Q.slice(0,i).every(Q=>eq(mm(P,Q),mm(Q,P))));
 const legal=S=>[1,2,4].every((h,i)=>eq(mm(S.M[h],S.Q[i]),S.M[h])&&S.Q[i].every(v=>S.A[h].every(a=>!dot(v,a)))&&
  Array.from({length:15},(_,j)=>j+1).filter(l=>!(l&h)).every(l=>mm(S.M[l],S.Q[i]).every(v=>S.A[l].every(a=>!dot(v,a)))));
 if(!idem(T)||!comm(T)||!legal(T))throw Error('invalid actual target projections');
 const tdim=legs.map(w=>[3,2].map(l=>properRelative(T,l,w)));
 if(JSON.stringify(tdim)!=='[[2,2],[0,0],[0,0]]')throw Error('unexpected target mixed rank');
 function prove(x){
  const S=graphReturnSource(x.F,x.sign,native);
  if(!idem(S)||!comm(S)||!legal(S))throw Error('invalid actual source projections');
  const P=sourcePrimitiveRows(S,3,legs[0]),M=Array.from({length:6},_=>Array(64).fill(0));
  for(const[i,j,v]of x.raw)M[i][j]=v;
  if(P.length!==1||!P[0].some(v=>Math.abs(v)===1)||!eq(mm(P,M),[vt]))throw Error('not actual primitive w_v');
  if(!zer(mm(S.Q[1],M))||!eq(mm(M,T.Q[1]),M)||
   ![0,2].every(k=>eq(mm(S.Q[k],M),mm(M,T.Q[k]))))throw Error('one strict/intertwining equation fails');
  let carries=0;
  for(const l of K) for(const v of mm(S.M[l],M)) for(const a of T.A[l]) {
   if(dot(v,a))throw Error('joint full literal carry fails');carries++; }
  const dims=legs.map(w=>[3,2].map(l=>properRelative(S,l,w)));
  if(JSON.stringify(dims)!=='[[1,0],[0,0],[0,0]]')throw Error('actual relative W/I or U dimensions changed');
  return {...x,P:rawVec(P[0]),target:rawVec(vt),dims,carries};
 }
 if(known&&known.length)return known.map(prove);
 const A=[0],out=[],t0=Date.now(),seen=new Set();let traversed=0,tested=0;
 function verify(F,sign){
  const S=graphReturnSource(F,sign,native);
  if(!comm(S))return;
  if(legs.some((w,j)=>[3,2].some((l,k)=>properRelative(S,l,w)!==+(j===0&&k===0))))return;
  const ser=JSON.stringify([S.Q,K.map(l=>S.M[l]),S.A[3]]);
  const P=sourcePrimitiveRows(S,3,legs[0]);if(!P[0]?.some(v=>Math.abs(v)===1))return;
  if(seen.has(ser))return;seen.add(ser);tested++;
  const I=integerRaw([S,T]).system(0,1),Er=echelonRowsNoDiv(I),
   c=[3,24].map(j=>I.J.flatMap(([F,V])=>F.flatMap(f=>V.map(v=>BigInt(dot(P[0],f)*v[j])))));
  if(!Er.reduce(c[0]).some(Boolean))return;
  const choices=[];
  for(const part of components(I))for(const b of exactKernelPart(part).B){
   const f=c.map(r=>b.reduce((z,[i,w])=>z+w*r[i],0n));
   if((f[0]!==1n&&f[0]!==-1n)||f[1])continue;
   const M=rawMat(I,[6,64],f[0]===1n?b.map(([i,x])=>[i,-x]):b);
   const raw=M.flatMap((r,i)=>r.flatMap((x,j)=>x?[[i,j,x]]:[]));
   if(eq(mm(P,M),[vt]))choices.push(raw);
  }
  if(!choices.length)return;
  choices.sort((a,b)=>a.length-b.length);
  out.push(prove({F,sign,raw:choices[0]}));
 }
 function r(F,d){
  if(out.length>=opt.limit)return;
  if(d<4){for(let j=1;j<=15;j++)if(!A.includes(j)){const B=A.slice();A.push(...B.map(x=>x^j));r(F.concat(j),d+1);A.splice(B.length);}return;}
  traversed++;
  for(const sign of opt.signs??[0,1])if(out.length<opt.limit)verify(F,sign);
 }
 r([],0);
 return {traversed,tested,len:out.length,out};
}

const fs=require('fs'), [g2,cert]=process.argv.slice(2);
if(!g2)throw Error('expected published original G2 chart code and optional exact chosen sparse rows JSON');
const q=rawRetCert(fs.readFileSync(g2,'utf8'),cert?JSON.parse(fs.readFileSync(cert,'utf8')).out:null,{limit:48,signs:[0,1]});
console.log(JSON.stringify(q,null,2));
