/* Exact verification only; no seed search and no seven-menu census.
Usage: node check.js [original E JS] [original D JS] [five menu JSONs in order 0,5,6,9,10].
Use public Absolute-shtukas-reverse-engineering main 1dacf6107d82ff78ff0ff94e17121302b24207fd.
The five explicit proposed invariant bases below are input data. */
const read=require('node:fs').readFileSync;
const Esource=read(process.argv[2]??'research/intrinsic-comparison/sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js','utf8');
const Dsource=read(process.argv[3]??'research/intrinsic-comparison/sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js','utf8');
const names=[0,5,6,9,10].map(i=>'ultra62-native-g1-paired-clean-eight-donor-lower-menu-'+i+'.json');
const cert=names.map((f,i)=>JSON.parse(read(process.argv[4+i]??f,'utf8')));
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

const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
const b=(xs)=>xs.reduce((a,x,i)=>a|(x&1?1n<<BigInt(i):0n),0n);
const support=(v)=>{const a=[];while(v){const c=v&-v;a.push(c.toString(2).length-1);v^=c;}return a;};
const from=a=>a.reduce((r,j)=>r^(1n<<BigInt(j)),0n);
const apply=(v,M)=>support(v).reduce((a,j)=>a^M[j],0n);
const dot2=(x,y)=>support(x&y).length%2;
function basis(rows) {
 const z=new Map();
 function reduce(v){while(v){const k=v.toString(2).length-1;if(!z.has(k))return v;v^=z.get(k);}return 0n;}
 function push(v){v=reduce(v);if(v)z.set(v.toString(2).length-1,v);}
 rows.forEach(push);
 function kernel(n){const k=[],ks=[...z.keys()].sort((a,b)=>a-b);
   for(let j=0;j<n;j++)if(!z.has(j)){let v=1n<<BigInt(j);for(const i of ks)if(dot2(v,z.get(i)))v^=1n<<BigInt(i);k.push(v);}return k;
 }
 return {reduce,push,kernel,get dim(){return z.size},get rows(){return [...z.values()]}};
}
const proj=(n,L)=>Array.from({length:n},(_,i)=>L.reduce((x,[A,a])=>apply(x,A)^(a?0n:x),1n<<BigInt(i)));
function local(C) {return {n:C.n,Q:C.Q.map(M=>M.map(b)),Qt:C.Q.map(M=>tr(M).map(b)),M:Object.fromEntries(Object.entries(C.M).map(([l,A])=>[l,A.map(b)])),A:Object.fromEntries(Object.entries(C.A).map(([l,A])=>[l,A.map(b)]))};}

const K2=[1,4,5,8,9,12,13], pv=[1,2,4,8];
const permutations=x=>!x.length?[[]]:x.flatMap(v=>permutations(x.filter(k=>k!==v)).map(w=>[v,...w]));
const gp=(f,x)=>f.reduce((z,a,j)=>z^((x&(1<<j))?a:0),0), same=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const key=xs=>xs.map(f=>f.join()).sort().join(';');
function originalE(Esource){
 const E=buildE(Esource),stop=Esource.indexOf("const R=degreeOneNaturalCompanionQuartets(),atlas="),
 raw=Esource.slice(0,stop).replace(" return {frames:base.frames,masks:scalarDonors"," return {ambient:W,R:Q,frames:base.frames,masks:scalarDonors");
 const all=new Function(raw+"\nconst g=degreeOneNaturalCompanionQuartets();return graphQuartetOrbitClasses(1,g).allBad.map(p=>[p,complementaryCoordinatePacket(g,p)]);")();
 const types=new Map();
 for(const p of permutations(pv)){
   const F=E.frames.map(f=>f.map(x=>gp(p,x)));const got=all.find(([r,M])=>key(M.frames)===key(F));assert(got,"missing original E frame");
   const [r,M]=got;
   const J=F.flatMap(f=>{const o=M.frames.findIndex(w=>same(w,f));assert(o>=0,"wrong physical E chart");return p.map(a=>4*o+pv.indexOf(a));}).concat(Array.from({length:28},(_,j)=>j+16));
   assert(new Set(J).size===44&&Math.min(...J)===0&&Math.max(...J)===43,"wrong coordinate pullback");
   for(let l=1;l<16;l++)for(let s=0;s<2;s++){
    const X=rows(E,l,s).map(x=>{const a=Array(44).fill(0);x.forEach((v,i)=>a[J[i]]=v);return a;}),Y=rows(M,l,s),A=rows(M,l,1-s);
    assert(X.length===Y.length&&X.every(x=>A.every(y=>dot(x,y)===0)),"changed physical E marks");
   }
   const B={...E,R:M.R.map(A=>J.map(i=>J.map(j=>A[i][j])))},k=B.R.map(M=>M.map(v=>b(v).toString(16)).join("/")).join("|");
   if(!types.has(k))types.set(k,{B,reps:[]});types.get(k).reps.push(r);
 }
 const ES=[...types.values()];assert(same(ES.map(v=>v.reps.length),[16,8]),"wrong E multiplicity");
 return ES;
}
function originalD(Dsource,reps){
 const stop=Dsource.indexOf("const graph=degreeOneNaturalCompanionQuartets(), D=");
 return new Function("reps",Dsource.slice(0,stop)+`
 const graph=degreeOneNaturalCompanionQuartets(),atlas=g1Head14PhysicalOrbits(graph);
 return reps.map(rep=>{
 const x=atlas.classes.find(a=>a.rep.join()===rep),row=data.find(a=>a.rep.join()===rep);
 if(!row||!x||x.nbad)throw Error('wrong approved clean donor gauge '+rep);
 const V=x.Qs.map((F,j)=>graph.atlas(F.A,row.gauge?.[j]??{})),P=V.flatMap(w=>w.W);
 return {rep,count:x.n,marks:P.map(t=>[t.P,t.Q]),frames:P.map(t=>t.A),e:P.map(t=>t.E),n4:row.n4,Q:V.map(v=>v.R)};});`)(reps);
}
function checkerType(C,name) {
 const T=local(C),heads=[1,2,4];
 for(let l=1;l<16;l++)assert(basis(T.M[l]).dim===T.M[l].length&&basis(T.A[l]).dim===T.A[l].length&&T.M[l].length+T.A[l].length===T.n&&T.M[l].every(x=>T.A[l].every(y=>!(dot2(x,y)))),"literal prime-two annihilator failed");
 for(let i=0;i<3;i++){
  const q=T.Q[i],h=heads[i],A=basis(T.M[h]);
  assert(q.every(x=>x===apply(x,q)&&!A.reduce(x))&&A.rows.every(x=>apply(x,q)===x),"bad frozen retraction");
  for(let j=0;j<i;j++)assert(q.every((x,k)=>apply(x,T.Q[j])===apply(T.Q[j][k],q)),"bad frozen commutator");
  for(let l=1;l<16;l++)if(!(l&h)){const A=basis(T.M[l]);assert(A.rows.every(x=>!A.reduce(apply(x,q))),"bad baseline physical carry");}
 }
 const F=[],G=[];
 for(let a=0;a<2;a++)for(let c=0;c<2;c++){
    F.push(basis(proj(T.n,[[T.Qt[1],0],[T.Qt[0],a],[T.Qt[2],c]])).rows);
    G.push(basis(proj(T.n,[[T.Q[1],1],[T.Q[0],a],[T.Q[2],c]])).rows);
 }
 const encode=(vs,columns)=>vs.map(v=>columns.map(c=>b(c.map(x=>dot2(v,x)))));
 return {name,T,F,G,encode,
   src:Object.fromEntries(K2.map(l=>[l,encode(T.M[l],F)])),
   ann:Object.fromEntries(K2.map(l=>[l,encode(T.A[l],G)]))};
}
function pairSystem(S,T) {
 const width=T.G.map(g=>g.length),off=[0];
 for(let i=0;i<4;i++)off.push(off[i]+S.F[i].length*width[i]);
 const w=off[4];
 const eq=(x,y)=>{let r=0n;for(let s=0;s<4;s++)if(y[s])for(const i of support(x[s]))r|=y[s]<<BigInt(off[s]+i*width[s]);return r;};
 const L=basis([]);let raw=0;
 for(const l of K2)for(const x of S.src[l])for(const y of T.ann[l]){L.push(eq(x,y));raw++;}
 return {w,eq,L,raw};
}
function auditMenus(Esource,Dsource,cert) {
 const E=originalE(Esource);
 const Ds=originalD(Dsource,[...new Set(cert.flatMap(c=>c.menu))]);
 const ET=E.flatMap(({B,reps},i)=>[0,1].map(s=>checkerType(getRaw(B,s),"E"+i+["p","d"][s])));
 const DT=new Map(Ds.map(x=>[x.rep,[0,1].map(s=>checkerType(getRaw(x,s),x.rep+["p","d"][s]))]));
 const available=new Map(Ds.map(x=>[x.rep,x.count]));const cache=new Map(),output=[];
 for(const C of cert){
   const types=ET.concat(C.menu.flatMap(n=>DT.get(n)));
   assert(types.length===C.weights.length&&C.menu.every((r,i)=>C.weights[4+2*i]<=available.get(r)&&C.weights[4+2*i]===C.weights[5+2*i]),"invalid repeated menu");
   const p=[],t=[],U=[],W=[],sU=[],sW=[],split=[];let tests=0,raw=0,nd=0,nr=0;
   for(const [i,B] of types.entries()){
    const S=B.T,P=S.M[3],X=S.M[2];p.push(P.length);t.push(X.length);
    assert(same([P.length,X.length],C.comparison[i]),"bad literal paired dimensions");
    const uv=C.invariant.V[i],wv=C.invariant.W[i];
    assert(uv.every(L=>L.every(j=>0<=j&&j<P.length)&&new Set(L).size===L.length)&&wv.every(L=>L.every(j=>0<=j&&j<X.length)&&new Set(L).size===L.length),"nonliteral certificate index");
    U[i]=uv.map(from).map(v=>apply(v,P));W[i]=wv.map(from).map(w=>apply(w,X));
    const A=basis(U[i]),Z=basis(W[i]);assert(A.dim===U[i].length&&Z.dim===W[i].length,"dependent invariant basis");
    for(const v of A.rows)assert(!Z.reduce(apply(v,S.Q[1])),"natural outside proposed W");
    sU[i]=B.encode(A.rows,B.F);sW[i]=B.encode(Z.kernel(S.n),B.G);
    split.push([A.dim,Z.dim]);
   }
   for(const [i,S] of types.entries())for(const [j,T] of types.entries()){
    const k=S.name+"->"+T.name;
    if(!cache.has(k))cache.set(k,pairSystem(S,T));
    const z=cache.get(k);
    for(const u of sU[i])for(const v of sW[j]){const r=z.eq(u,v);assert(!z.L.reduce(r),"new invariant false "+C.idx+"/"+k);tests++;}
    raw+=z.raw;nd+=z.w;nr+=z.L.dim;
   }
   const mul=a=>C.weights.reduce((r,w,i)=>r+w*a[i],0),dim=[mul(p),mul(t),mul(split.map(x=>x[0])),mul(split.map(x=>x[1]))];
   assert(dim[0]===1728&&dim[1]===1728&&same(dim.slice(2),C.invariant.dim),"wrong actual weighted bound dimensions");
   output.push({idx:C.idx,split,dim,upper:dim[0]-dim[2]+dim[3],tests,raw,nd,nr});
 }
 return {output,pairTypes:cache.size,Egroups:E.map(v=>v.reps.length),donorCounts:[...available]};
}
const result=auditMenus(Esource,Dsource,cert);
assert(same(result.output.map(o=>o.upper),[1704,1706,1706,1706,1706])&&
       same(result.output.map(o=>o.tests),[225984,224272,206856,220672,202920])&&
       same(result.output.map(o=>o.nr),[54486,54624,59021,54528,58925])&&
       result.output.every(o=>o.raw===2258368&&o.nd===77984)&&result.pairTypes===360,"unexpected system count");
console.log(JSON.stringify(result,null,2));
