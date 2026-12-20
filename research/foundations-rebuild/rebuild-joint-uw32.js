"use strict";
// UW32: independent exact joint named solve and determinant-one comparison.
// This loads only fixed native stock, companion data and an extractor of the named target rows.
// It never executes the published repaired second head or uses its determinant edits.
function finitePorts(){
const V=[0,1,2,4,8],L=Array.from({length:15},(_,j)=>j+1),H=[1,3,5,7];
const plus=(a,b)=>a^b, gp=(A,l)=>A.reduce((r,a,j)=>r^((l>>j)&1?a:0),0);
const b4=Array.from({length:4},(_,j)=>Array.from({length:4},(_,k)=>+(j===k)));
const sub=(x,y)=>x.map((a,j)=>a-y[j]), vv=[b4[0].map(()=>0),...b4], edges={};
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)edges[V[i]^V[j]]=[i,j];
const Q=(A)=>[0,2,4,6].map(l=>[A[0]^gp(A,l),...A.slice(1)]);
const graph=(A,i)=>({kind:'graph',A,i,d:4});
const scalars=(b,dense,copy)=>H.map(t=>({kind:'scalar',mask:L.filter(l=>(l===t||l===b)!==dense),key:[b,+dense,copy,t],d:1}));
const E=Q([3,5,9,14]).map(graph).concat(...[[14,false,0],[14,true,0],[2,true,0],[2,true,1],[4,false,0],[6,false,0],[12,false,0]].map(a=>scalars(...a)));
function C(F){
 const fs=[];for(const a of [1,4,5])for(const d of [1,4,5])if(a!==d)for(const p of [0,2])for(const q of [0,2])
   fs.push([a^p,2,d^q,8].map(x=>gp(F,x)));
 const seen=new Set(),C=[];for(const f of fs)if(!seen.has(f.join()))for(const y of Q(f)){seen.add(y.join());C.push(y);}
 if(C.length!==24)throw Error('wrong clean stock');return C.map(graph);
}
const eA=C([1,7,2,8]),eJ=C([3,4,9,5]); const specs=[E,E,eA,eJ];
const ord=[0,0,0,0,1,1,1,1,2,2,3,3,4,5,6,7], mate=[4,5,6,7,0,1,2,3,10,11,8,9,13,12,15,14];
function graphmark(A,l,sgn){
 const x=gp(A,l),e=edges[x];if(x===15)return sgn?[]:b4;if(!e)return sgn?b4:[];
 const a=sub(vv[e[1]],vv[e[0]]);if(!sgn)return [a];
 const t=a.findIndex(v=>v);
 return b4.flatMap((v,k)=>k===t?[]:[v.map((x,j)=>x-(j===t?a[k]*a[t]:0))]);
}
function graphmeet(A,ls,sgn){
 const zz=ls.map(l=>gp(A,l));
 if(!sgn){
  if(zz.some(z=>z!==15&&!edges[z]))return [];
  const es=[...new Set(zz.filter(z=>edges[z]))];return !es.length?b4:es.length>1?[]:[sub(vv[edges[es[0]][1]],vv[edges[es[0]][0]])];
 }
 if(zz.includes(15))return [];
 const p=[0,1,2,3,4],find=i=>p[i]===i?i:find(p[i]);for(const z of zz)if(edges[z]){const [i,j]=edges[z];p[find(j)]=find(i);}
 const c=V.slice(1).map((_,j)=>find(j+1));
 return [...new Set(c)].filter(j=>j!==find(0)).map(j=>c.map(x=>+(j===x)));
}
function merge(A,ls,sgn,meet){
 const n=A.reduce((n,x)=>n+x.d,0);let off=0, rows=[];
 for(const a of A){
 const M=a.kind==='graph'?(meet?graphmeet(a.A,ls,sgn):graphmark(a.A,ls[0],sgn)):
  ls.every(l=>a.mask.includes(l)!==!!sgn)?[[1]]:[];
 for(const row of M)rows.push([...Array(off).fill(0),...row,...Array(n-off-a.d).fill(0)]);off+=a.d;
 }
 return rows;
}
function type(t,l,meet=false){return merge(specs[t>>1],l,t&1,meet);}

function natural(t,head=2){
 const A=specs[t>>1], n=A.reduce((n,x)=>n+x.d,0);let off=0, rows=[];
 function bt(a,b){let r=0;for(let t=a&b;t;t&=t-1)r^=1;return r;}
 for(const a of A){
 let M;
 if(a.kind==='scalar')M=[[+a.mask.includes(head)]];
 else {
  const x=gp(a.A,head), e=edges[x];
  if(x===15)M=b4;
  else if(!e)M=b4.map(v=>v.map(()=>0));
  else{
   const k=L.find(k=>L.every(l=>bt(k,gp(a.A,l))===+(!!(l&head))));
   const g=sub(vv[e[1]],vv[e[0]]),ap=V.slice(1).map(x=>bt(k,x));
   const u=ap.reduce((z,x,j)=>z+x*g[j],0);if(Math.abs(u)!==1)throw Error('nonunit edge channel');
   M=ap.map(x=>g.map(y=>u*x*y));
  }
 }
 if(t&1)M=M.map((r,i)=>r.map((_,j)=>+(i===j)-M[j][i]));
 for(const row of M)rows.push([...Array(off).fill(0),...row,...Array(n-off-a.d).fill(0)]);off+=a.d;
 }
 return rows;
}
return {E,eA,eJ,ord,mate,type,graphmark,graphmeet,natural,L};
}



function targetUWI(Q,z,f){
const named={U:[1,5,13],W:[4,9,12],I:[1,5,13,4,9,12]},old=[];
for(const [i,t] of z.ord.entries()){
 const N=Q.nodes[i],G=f.big(z.type(t,[3])),c=f.coords(G,Q.T[t].n);
 if(N.a!==t||N.r!==G.length)throw Error('wrong physical carrier');
 for(const [name,l]of Object.entries(named)){
   const F=f.big(z.type(t,[3,...l],true));
   for(const v of F){const a=c(v),b=f.row(a,Q.Z.slice(N.p,N.p+N.r),456);
    old.push({name,i,v:v.flatMap((x,k)=>x?[[k,String(x)]]:[]), b:b.flatMap((x,k)=>x?[[k,String(x)]]:[])});
   }
 }
}
return old;
}
function portsW(t,z,f,targets){
const P=z.ord, pm=z.mate, K=[1,4,5,8,9,12,13], N=[4,5,6,7,10,11], paired=N.map(i=>pm[i]), T=P.map(i=>t.T[i]), n=T.map(B=>B.n);
const grp=[N,...[0,1,2,3,8,9,12,14,15].map(i=>[i])], occ=Array(n.length).fill(-1);
for(const [i,B] of grp.entries())for(const x of B)occ[x]=i;
const zero=n=>Array(n).fill(0n), unit=(n,i)=>zero(n).map((_,j)=>BigInt(i===j)),
 dot=(a,b)=>a.reduce((r,x,i)=>r+x*b[i],0n), add=(a,b,c=1n)=>{for(let j=0;j<a.length;j++)a[j]+=c*b[j];return a;}, diff=(a,b)=>a.map((x,j)=>x-b[j]),
 T0=T.map((_,i)=>f.big(z.natural(P[i]))), G=T.map(B=>B.Q.map(f.big)),
 B=G.map((_,i)=>f.herm(T0[i].map((v,j)=>diff(unit(n[i],j),v)),n[i]).B),
 BC=B.map((V,i)=>f.coords(V,n[i])), X=P.map(i=>f.big(z.type(i,[2]))), 
 XO=X.map((V,i)=>X.slice(0,i).reduce((a,A)=>a+A.length,0)),
 XC=X.map((V,i)=>f.coords(V,n[i])),
 DC=B.map((F,i)=>f.coords(X[pm[i]].map(v=>F.map(u=>dot(v,u))),F.length));
const U=zero(44).map((_,i)=>BigInt([0,1,3,5,6,8,9,11,13,14].includes(i))), F=zero(44).map((_,i)=>BigInt(i===22||i===23)),
 M=[[0,-1,1,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-1,3,-2,-1,0,0],[0,-2,-1,0,1,2]].map(a=>a.map(BigInt));
const sp=(V)=>V.flatMap((v,i)=>v?[[i,v]]:[]);
const raw=(A,i)=>{const a=zero(i);for(const [j,x]of A)a[j]=BigInt(x);return a;};
const pr=(v,i)=>BC[i](diff(v,f.row(v,T0[i],n[i])));
function H(V,h){
 const w=V.map((v,i)=>f.row(v,G[i][h],n[i]));
 if(h===2)for(let i=0;i<6;i++)for(let j=0;j<6;j++)if(M[i][j]){
  add(w[N[j]],U,-M[i][j]*dot(V[N[i]],F));add(w[paired[i]],F,M[i][j]*dot(V[paired[j]],U));
 }
 return w;
}
const one=(i,v)=>n.map((s,j)=>i===j?v:zero(s));
function group(slots,k){
 const d=slots.reduce((a,i)=>a+B[i].length,0), offs=slots.map((_,i)=>slots.slice(0,i).reduce((a,j)=>a+B[j].length,0));
 const fit=(i,v)=>[...zero(offs[i]),...v,...zero(d-offs[i]-v.length)];
 const original=slots.flatMap((i,j)=>B[i].map((v,x)=>({i,j,x,v})));
 const Q=[0,2].map(h=>original.map(({i,j,v})=>{
  const A=H(one(i,v),h);
  if(A.some((w,j)=>!slots.includes(j)&&w.some(Boolean)))throw Error('kernel group not invariant under raw companion');
  return slots.flatMap(r=>BC[r](A[r]));
 }));
 const sig=[], bas=[], dim=[];
 for(let h=0;h<4;h++){
   const A0=(h&1)?Q[0]:Q[0].map((v,i)=>diff(unit(d,i),v)), A1=(h&2)?Q[1]:Q[1].map((v,i)=>diff(unit(d,i),v));
   const PJ=f.mm(A0,A1,d), R=f.herm(PJ,d).B;
   for(const v of R)for(const [j,C]of Q.entries())
     if(f.row(v,C,d).some((x,i)=>x!==(h&(1<<j)?v[i]:0n)))throw Error('wrong integral eigensplit');
   sig.push(...R.map(()=>h));bas.push(...R);dim.push(R.length);
 }
 if(bas.length!==d)throw Error('joint kernel projectors do not split');
 const pos=f.coords(bas,d), Xfirst=Array.from({length:d},(_,i)=>pos(unit(d,i)));
 const proj=(v,i)=>pos(fit(i,pr(v,slots[i])));
 const marks=K.map(l=>f.herm(slots.flatMap((i,j)=>z.type(P[i],[l]).map(v=>proj(v.map(BigInt),j))),d).B.map(sp));
 return {slots,d,offs,fit,original,Q,sig,bas,dim,pos,proj,marks,Xfirst,rows:[],k};
}
const groups=grp.map(group);
const source=targets.map((a)=>{
 const v=raw(a.v,n[a.i]), b=raw(a.b,456), dest=X.map((A,i)=>f.row(b.slice(XO[i],XO[i]+A.length),A,n[i])), nv=f.row(v,T0[a.i],n[a.i]);
 add(dest[a.i],nv,-1n);
 const rawPair=B.map((V,i)=>V.map(x=>dot(dest[pm[i]],x)));
 const rhs=groups.map(G=>G.bas.map(w=>dot(w,G.slots.flatMap(i=>rawPair[i]))));
 const A=groups[occ[a.i]];
 if(A)A.rows.push({source:a.i,v:sp(v),b:sp(A.proj(v,A.slots.indexOf(a.i))),rhs,rawPair});
 else if(rhs.some(v=>v.some(Boolean)))throw Error('source outside K support has nonzero frozen correction');
 return {source:a.i,v:sp(v),rhs,rawPair};
});
return {P,pm,K,N,n,grp,occ,zero,unit,dot,add,diff,sp,raw,T0,G,B,BC,X,XO,XC,DC,H,one,groups,source};
}


function independentUW(w,f,targets){
const {groups,occ,pm,n,T0,B,BC,X,XC,DC,H,one,K,zero,sp,unit,dot,add,diff,raw}=w;
const nz=a=>a.some(Boolean);
function active(L,R){return L.rows.some(a=>nz(a.rhs[R.k]))||R.rows.some(a=>nz(a.rhs[L.k]));}
function insert(a,j,v){const b=(a.get(j)||0n)+v;if(b)a.set(j,b);else a.delete(j);}
function prepare(L,R){
 const same=L.k===R.k, cols=[], N=R.d, idx=new Map();
 for(let i=0;i<L.d;i++)for(let j=same?i+1:0;j<R.d;j++)if((L.sig[i]^R.sig[j])===3){
  idx.set(i*N+j,cols.length);cols.push([i,j]);
 }
 return {same,cols,N,idx};
}
function equations(L,R,C,fn){
 const {same,N,idx}=C, us=[L,R].map(a=>a.sig.map((_,i)=>[[i,1n]]));
 const stats={W:0,carry:0};
 function emit(u,v,b,k){
   stats[k]++;
   const A=new Map();
   for(const [a,s] of u)for(const [d,t] of v){ 
     if(same&&a===d)continue;
     const flip=same&&a>d,i=flip?d:a,j=flip?a:d,id=idx.get(i*N+j);
     if(id!==undefined)insert(A,id,s*t*(flip?-1n:1n));
   }
   if(A.size||b)fn(A,b,k);
 }
 for(const v of L.rows)for(const [i,t] of us[1].entries())emit(v.b,t,v.rhs[R.k][i],'W');
 if(!same)for(const v of R.rows)for(const [i,t] of us[0].entries())emit(t,v.b,-v.rhs[L.k][i],'W');
 for(const [l,M] of L.marks.entries())for(const [i,a] of M.entries())for(const b of (same?M.slice(i+1):R.marks[l]))emit(a,b,0n,'carry');
 return stats;
}
function solve(L,R){
 const C=prepare(L,R), piv=[], wait=[];
 function put(A,b){
  for(const [i,S,y]of piv){const c=A.get(i);if(c){b-=c*y;for(const [j,z]of S)insert(A,j,-c*z);}}
  if(!A.size){if(b)throw Error('affine inconsistent '+L.k+','+R.k+': '+b);return;}
  const a=[...A].find(([,z])=>z===1n||z===-1n);
  if(!a){wait.push([A,b]);return;}
  const [i,s]=a;
  if(s<0n){for(const [j,x]of A)A.set(j,-x);b=-b;}
  piv.push([i,A,b]);
 }
 const stats=equations(L,R,C,put);
 let count=-1,pass=0;
 while(count!==piv.length&&wait.length){count=piv.length;const P=wait.splice(0);for(const [A,b]of P)put(A,b);pass++;}
 const residual=wait.length;
 let v=zero(C.cols.length);
 if(wait.length){
  const vs=[...new Set(wait.flatMap(([A])=>[...A.keys()]))].sort((a,b)=>a-b);
  const F=vs.map(i=>wait.map(([A])=>A.get(i)||0n)), y=wait.map(([,b])=>b);
  const Q=f.herm(F,wait.length,true), coeff=zero(vs.length);
  for(const [i,j] of Q.P.entries()){
   const p=Q.B[i][j];if(y[j]%p)throw Error('nonintegral residual column target '+L.k+','+R.k+': '+y[j]+'/'+p);
   const c=y[j]/p;add(y,Q.B[i],-c);add(coeff,Q.up[i],c);
  }
  if(nz(y))throw Error('nonintegral residual target after Hermite');
  for(const[i,x]of vs.entries())v[x]=coeff[i];
 }
 for(let k=piv.length-1;k>=0;k--){
  const [i,A,b]=piv[k];v[i]=b-[...A].reduce((r,[j,s])=>r+(j===i?0n:s*v[j]),0n);
 }
 function verify(A,b){if([...A].reduce((r,[i,x])=>r+x*v[i],0n)!==b)throw Error('witness violates raw system');}
 equations(L,R,C,verify);
 return {cols:C.cols,v,stats,piv:piv.length,residual,pass,eliminators:piv,wait};
}
const blocks=[], G=groups.map(A=>A.slots.map(() => []));
let variableBudget=0,nnz=0,res=0,piv=0;const stat={W:0,carry:0}, gap=[];
for(const [i,L] of groups.entries())for(let j=i;j<groups.length;j++){
 const R=groups[j];
 if(!active(L,R)){gap.push([i,j]);continue;}
 const Q=solve(L,R), support=sp(Q.v).map(([k,x])=>[...Q.cols[k],x]);
 blocks.push({i,j,d:[L.d,R.d],vars:Q.cols.length,piv:Q.piv,res:Q.residual,stats:Q.stats,support});
 variableBudget+=Q.cols.length;nnz+=support.length;res+=Q.residual;piv+=Q.piv;
 for(const k in stat)stat[k]+=Q.stats[k];
}
function Q2(V,extra=[]){
 const Y=V.map((a,i)=>f.row(a,T0[i],n[i])),
   vs=groups.map(A=>A.pos(A.slots.flatMap(i=>BC[i](diff(V[i],Y[i]))))),
   rd=groups.map(A=>zero(A.d));
 for(const {i,j,support} of [...blocks,...extra]){
  if(!nz(vs[i])&&!nz(vs[j]))continue;
  for(const [a,b,x]of support){ rd[j][b]+=x*vs[i][a];rd[i][a]-=x*vs[j][b];}
 }
 for(const [a,A] of groups.entries()){
  if(!nz(rd[a]))continue;
  const r=A.Xfirst.map(q=>dot(q,rd[a]));
  for(const [j,i]of A.slots.entries()){
   const b=r.slice(A.offs[j],A.offs[j]+B[i].length);
   if(nz(b))add(Y[pm[i]],f.row(DC[i](b),X[pm[i]],n[pm[i]]));
  }
 }
 return Y;
}
let W=0,reads=0,coord=0;const byName={};
for(const a of targets){
 const y=Q2(one(a.i,raw(a.v,n[a.i]))), c=y.flatMap((v,i)=>XC[i](v)), ex=raw(a.b,456);
 if(c.some((v,i)=>v!==ex[i]))throw Error('failed exact full W output '+a.i);
 W++;coord+=c.length;reads+=c.filter(Boolean).length;byName[a.name]=(byName[a.name]||0)+1;
}
const ext=w.source.flatMap(a=>a.rawPair.flatMap((r,j)=>r.flatMap((x,k)=>x&&Math.abs(Number(x))===1&&(occ[a.source]!==0||occ[j]!==0)?[{source:a.source,v:a.v,sourceGroup:occ[a.source],probe:j,k,target:pm[j],value:x}]:[])));
ext.sort((a,b)=>(a.v.length-b.v.length)||a.source-b.source||a.target-b.target||a.k-b.k);
const sink=ext[0];
if(!sink)throw Error('no unit CORE30 counterexample outside the six-group');
const string=o=>JSON.parse(JSON.stringify(o,(_,v)=>typeof v==='bigint'?String(v):v));
return {internals:{solve,prepare,equations,active},summary:{blocks:blocks.length,gap,variableBudget,nnz,res,piv,stat,W,reads,coord,byName,dims:groups.map(a=>[a.slots,a.dim]),sink:string(sink)}, blocks:string(blocks), Q2};
}


function exactRankW(A){
 const n=A[0].length, P=Array(n).fill(null), abs=x=>x<0n?-x:x;
 function gcd(x,y){x=abs(x);y=abs(y);while(y){const z=x%y;x=y;y=z;}return x;}
 function primitive(v,s){let g=0n;for(let i=s;i<n;i++)if(v[i]){g=gcd(g,v[i]);if(g===1n)return;}if(g>1n)for(let i=s;i<n;i++)v[i]/=g;}
 let rank=0;
 for(const r of A){
  const v=r.slice();
  for(let j=0;j<n;j++)if(v[j]){
   const p=P[j];
   if(!p){primitive(v,j);if(v[j]<0n)for(let i=j;i<n;i++)v[i]=-v[i];P[j]=v;rank++;break;}
   let x=p[j],y=v[j];const g=gcd(x,y);x/=g;y/=g;
   v[j]=0n;for(let k=j+1;k<n;k++)v[k]=x*v[k]-y*p[k];
   if(x!==1n)primitive(v,j+1);
  }
 }
 return rank;
}


function auditW(t,z,f,w,R,targets,progress=()=>{}){
const {P,pm,n,B,T0,G,K,X,XC,one,H,zero,sp,unit,dot,add,raw,groups,occ}=w;
const eq=(a,b)=>a.every((v,i)=>v.every((x,j)=>x===b[i][j]));
const Y=n.map((d,i)=>Array.from({length:d},(_,j)=>R.Q2(one(i,unit(d,j)))));
const off=n.map((_,i)=>n.slice(0,i).reduce((a,r)=>a+r,0)); 
const sparse=Y.map(A=>A.map(q=>q.flatMap((v,i)=>sp(v).map(([k,x])=>[i,k,x]))));
function q(V){
 const W=n.map(zero);
 for(const [i,v]of V.entries())for(const [j,x]of sp(v))for(const [k,l,y]of sparse[i][j])W[k][l]+=x*y;
 return W;
}
let rows=0,mates=0,carry=0,carryTotal=0,peak=0n,deltaPeak=0n;
const aabs=x=>x<0n?-x:x;
for(const [i,d]of n.entries())for(let j=0;j<d;j++){
 const V=one(i,unit(d,j)), A=Y[i][j];rows++;
 for(const [k,l,x]of sparse[i][j]){
  const y=x-(k===i?T0[i][j][l]:0n);
  if(aabs(x)>peak)peak=aabs(x);if(aabs(y)>deltaPeak)deltaPeak=aabs(y);
 }
 for(let l=0;l<d;l++){const x=aabs(A[i][l]-T0[i][j][l]);if(x>deltaPeak)deltaPeak=x;}
 if(!eq(q(A),A)||!eq(q(one(i,T0[i][j])),one(i,T0[i][j])))throw Error('wrong literal X2 retraction');
 for(const h of [0,2])if(!eq(H(A,h),q(H(V,h))))throw Error('new full raw commutator');
 for(const [k,m]of n.entries())for(let l=0;l<m;l++){
  mates++;if(A[pm[k]][l]+Y[k][l][pm[i]][j]!==BigInt(k===pm[i]&&j===l))throw Error('wrong true mate');
 }
}
progress('raw rows and true mate');
for(const l of K){
 const marks=P.map(t=>f.big(z.type(t,[l]))),ann=P.map((_,i)=>marks[pm[i]].map(sp));
 for(const [i,A]of marks.entries())for(const a of A){
  const y=q(one(i,a));
  for(const [j,V]of ann.entries()){
   carryTotal+=V.length;if(!sp(y[j]).length)continue;
   for(const v of V){carry++;if(v.reduce((r,[k,x])=>r+x*y[j][k],0n))throw Error('raw carried mark failed');}
  }
 }
}
if(!eq(Y[4][30],one(4,unit(44,30)))||X[0].some(a=>a[30]))throw Error('wrong physical receiver/mate');
progress('raw carry and receiver');
const Pool=P.map(t=>f.big(z.type(t,[3]))), C=Pool.flatMap((p,i)=>p.map(v=>q(one(i,v)).flatMap((a,k)=>XC[k](a))));
const fRank=exactRankW(C), mod={}, modDet={};
for(const p of [2,3,7]){
 let rk=0, detp=1, M=C.map(v=>v.map(x=>(Number(x%BigInt(p))+p)%p)); 
 for(let k=0;k<456;k++){
  const h=M.findIndex((v,i)=>i>=rk&&v[k]);if(h<0)continue;if(h!==rk)detp=(p-detp)%p;[M[h],M[rk]]=[M[rk],M[h]];detp=detp*M[rk][k]%p;
  let q=1;while(M[rk][k]*q%p!==1)q++;
  for(let j=rk+1;j<456;j++)if(M[j][k]){
   const d=M[j][k]*q%p;for(let i=k;i<456;i++)M[j][i]=(M[j][i]-d*M[rk][i]+p*p)%p;
  }rk++;
 }mod[p]=rk;modDet[p]=rk===456?detp:0;
}
progress('modular raw ranks');
let nw=0,nraw=0; 
for(const [i,d] of n.entries()){
 const V=targets.filter(x=>x.i===i), oldP=V.map(x=>raw(x.v,d)), oldY=V.map(x=>raw(x.b,456)), p=Pool[i], TT=t.T[P[i]],
   ff=[4,9,12].flatMap(l=>f.big(TT.A[l]));
 const cut=f.annih(f.mm(ff,f.tr(p,d),p.length),p.length).map(x=>f.row(x,p,d));
 const cc=f.coords(oldP,d);
 for(const a of cut){
   const b=cc(a), ex=f.row(b,oldY,456), actual=q(one(i,a)).flatMap((v,j)=>XC[j](v));
   if(actual.some((x,j)=>x!==ex[j]))throw Error('failed exact native cut basis');
   nw++;nraw+=ex.length;
 }
}
progress('native ordered W basis');
const gcd=(x,y)=>{x=aabs(x);y=aabs(y);while(y){const z=x%y;x=y;y=z;}return x;};
const lookup=new Map();
for(let i=0;i<groups.length;i++)for(let j=i;j<groups.length;j++)lookup.set([i,j].join(),0n);
for(const a of w.source)for(const [j,rhs]of a.rhs.entries()){
 const i=occ[a.source];if(i<0)continue;
 const tag=[Math.min(i,j),Math.max(i,j)].join(), g=rhs.reduce(gcd,lookup.get(tag)||0n);lookup.set(tag,g);
}
const gh={};for(const [,g]of lookup){const t=String(g);gh[t]=(gh[t]||0)+1;}
const byMod={};
for(const m of [2,3,4,7,9,49]){
 const k=BigInt(m);byMod[m]=[...lookup].filter(([_,g])=>g%k!==0n).map(([t])=>t).sort();
}
const support=R.blocks.map(a=>[a.i,a.j].join()).sort();
if(support.join()!==[...lookup].filter(([_,g])=>g!==0n).map(([t])=>t).sort().join())throw Error('support not necessary/sufficient per block');
const a2=Y[4][6], sink=R.summary.sink, source=raw(sink.v,n[sink.source]),
 y=q(one(sink.source,source)), v=B[sink.probe][sink.k];
const diffVal=dot(y[sink.target],v)-(sink.target===sink.source?dot(f.row(source,T0[sink.source],n[sink.source]),v):0n);
if(diffVal!==BigInt(sink.value))throw Error('support certificate root replay');
return {rows,mates,carry,carryTotal,peak:String(peak),deltaPeak:String(deltaPeak),fRank,mod,modDet,nw,nraw,gh,modSupport:Object.fromEntries(Object.entries(byMod).map(([k,v])=>[k,v.length])),modDrops:Object.fromEntries(Object.entries(byMod).map(([k,v])=>[k,support.filter(x=>!v.includes(x))])),WRead:[String(a2[0][22]),String(a2[2][22])],sink:{...sink,rawProbe:sp(v).map(([j,x])=>[j,String(x)])}};
}



function quotient32(w,z,f,rawBlocks){
 const Koff=w.groups.map((_,i)=>w.groups.slice(0,i).reduce((a,A)=>a+A.d,0)), S=[], inter=[];
 for(const [i,t] of w.P.entries()){
  const A=f.big(z.type(t,[3])), yr=A.map(v=>w.BC[i](w.diff(v,f.row(v,w.T0[i],w.n[i])))),
    H=f.herm(yr,w.B[i].length,true);
  if(H.P.some((p,j)=>H.B[j][p]!==1n))throw Error('π(P3) not primitive in actual chart '+i);
  inter.push(A.length-H.r);
  for(const [j,b] of H.B.entries()){
   const p=f.row(H.up[j],A,w.n[i]), k=f.row(b,w.B[i],w.n[i]), x=f.row(p,w.T0[i],w.n[i]), G=w.groups[w.occ[i]], y=w.zero(456);
   if(G){const b=G.proj(p,G.slots.indexOf(i));for(let l=0;l<G.d;l++)y[Koff[G.k]+l]=b[l];} 
   S.push({i,j,p,k,x,y});
  }
 }
 const F=S.map(a=>a.y), base=S.map(a=>S.map(b=>a.i===w.pm[b.i]?w.dot(a.x,b.k):0n)),
    centers=Array.from({length:456},()=>[]);
 for(const [i,a] of base.entries())for(const [j,t] of a.entries())if(t!==-base[j][i]||(i===j&&t))throw Error('nonalternating natural quotient');
 function addFormTo(A,use,vectors=F){
  const cent=vectors===F?centers:Array.from({length:456},()=>[]);
  if(vectors!==F)for(const [i,v]of vectors.entries())for(const [j,x]of w.sp(v))cent[j].push([i,x]);
  for(const {i,j,support}of use){
   const b=Koff[i], c=Koff[j];
   for(const [k,l,z]of support)for(const [r,x]of cent[b+k])for(const [s,y]of cent[c+l]){
    A[r][s]+=z*x*y;A[s][r]-=z*x*y;
   }
  }
  return A;
 }
 for(const [i,v]of F.entries())for(const [j,x]of w.sp(v))centers[j].push([i,x]);
 const B=rawBlocks.map(q=>({...q,support:q.support.map(([i,j,x])=>[i,j,BigInt(x)])})),
   matrix=addFormTo(base.map(v=>v.slice()),B);
 return {B,Koff,base,proj:F,S,inter,addFormTo,matrix};
}
function pfFractionFree(A){
 const n=A.length, M=A.map(v=>v.slice()); if(n&1)return 0n;
 let p=1n,sgn=1n;
 function swap(i,j){if(i===j)return;[M[i],M[j]]=[M[j],M[i]];for(const w of M)[w[i],w[j]]=[w[j],w[i]];sgn=-sgn;}
 const abs=x=>x<0n?-x:x;
 for(let k=0;k<n;k+=2){
  let a=-1,b=-1,t=null;
  find:for(let i=k;i<n;i++)for(let j=i+1;j<n;j++)if(M[i][j]&&(t===null||abs(M[i][j])<t)){
    a=i;b=j;t=abs(M[i][j]);if(t===1n)break find;
  }
  if(a<0)return 0n;
  swap(a,k);if(b===k)b=a;swap(b,k+1);const q=M[k][k+1];
  for(let i=k+2;i<n;i++)for(let j=i+1;j<n;j++){
   const x=q*M[i][j]-M[k][i]*M[k+1][j]+M[k][j]*M[k+1][i];
   if(x%p)throw Error('Pfaffian condensation denominator');M[i][j]=x/p;M[j][i]=-M[i][j];
  }
  p=q;
 }
 return p*sgn;
}
function altUnitSplit(A,F=null,opt={}){
 const n=A.length,C=A.map(v=>v.slice()), L=F?.map(v=>v.slice());
 let u=0,pf=1n,bez=0;
 function swap(i,j){
  if(i===j)return;[C[i],C[j]]=[C[j],C[i]];for(const w of C)[w[i],w[j]]=[w[j],w[i]];
  if(L)[L[i],L[j]]=[L[j],L[i]];pf=-pf;
 }
 function abs(a){return a<0n?-a:a;}
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
 function eg(a,b){let s=1n,t=0n,u=0n,v=1n;while(b){const q=a/b;[a,b]=[b,a%b];[s,u]=[u,s-q*u];[t,v]=[v,t-q*v];}return a<0n?[-s,-t]:[s,t];}
 function lift(j,l,a,b,s,t){
  for(const M of [C,L])if(M){const x=M[j],y=M[l];M[j]=x.map((v,k)=>s*v+t*y[k]);M[l]=x.map((v,k)=>a*y[k]-b*v);}
  for(const v of C){const x=v[j],y=v[l];v[j]=s*x+t*y;v[l]=a*y-b*x;}
 }
 for(;u<n;u+=2){
  const nn=C.map(v=>v.slice(u).filter(Boolean).length);
  let i=-1,j=-1,best=Infinity;
  search:for(let r=u;r<n;r++)for(let s=r+1;s<n;s++)if(C[r][s]===1n||C[r][s]===-1n){
   const a=(nn[r]-1)*(nn[s]-1);if(a<best){i=r;j=s;best=a;if(!a)break search;}
  }
  if(i<0&&opt.bezout)search:for(let r=u;r<n;r++)for(let s=u;s<n;s++)if(C[r][s])for(let t=s+1;t<n;t++)if(C[r][t]&&gcd(C[r][s],C[r][t])===1n){
   const a=C[r][s],b=C[r][t],[x,y]=eg(a,b);lift(s,t,a,b,x,y);i=r;j=s;bez++;break search;
  }
  if(i<0)break;
  swap(i,u);if(j===u)j=i;swap(j,u+1);
  const a=C[u][u+1];if(abs(a)!==1n)throw Error('not alternating unit pivot');pf*=a;
  const zz=C[u].slice(),yy=C[u+1].slice();
  for(let r=u+2;r<n;r++){
   const x=a*yy[r],y=-a*zz[r];
   if(x||y){
    if(L){for(let j=0;j<L[r].length;j++)L[r][j]+=x*L[u][j]+y*L[u+1][j];}
    for(let s=r+1;s<n;s++)if(zz[s]||yy[s]){
     C[r][s]+=x*zz[s]+y*yy[s];C[s][r]=-C[r][s];
    }
   }
   C[r][u]=0n;C[u][r]=0n;C[r][u+1]=0n;C[u+1][r]=0n;
  }
 }
 return {u,pf,bez,C,L,tail:C.slice(u).map(v=>v.slice(u))};
}

function certifyUnit32(t,z,f,w,out,all,alt,pre,final,other,progress=()=>{}){
 const n=alt.S.length, C=alt.matrix.map(v=>v.slice()), form=altUnitSplit(C,alt.proj,{bezout:true}),
  flag=out.Q2, probe=a=>({...out,Q2:v=>flag(v,a)});
 function named(r){
  const counts={U:0,W:0,I:0}, checked={U:0,W:0,I:0};
  for(const a of all){
   const y=r.Q2(w.one(a.i,w.raw(a.v,w.n[a.i]))), c=y.flatMap((v,i)=>w.XC[i](v)), ex=w.raw(a.b,456);
   if(c.some((v,i)=>v!==ex[i]))throw Error('wrong literal '+a.name+' target');
   counts[a.name]++;checked[a.name]+=c.length;
  }
  return {counts,checked};
 }
 const B=alt.addFormTo(C.map(v=>v.slice()),pre), X=alt.addFormTo(C.map(v=>v.slice()),[...pre,final]), Y=alt.addFormTo(C.map(v=>v.slice()),[...pre,other]);
 const pp=[B,X,Y].map(pfFractionFree).map(String);
 if(pp.join()!=='3,1,1')throw Error('wrong near-threshold or exact primitive quotient');
 const old=probe(pre), r=probe([...pre,final]), s=probe([...pre,other]), na=[old,r,s].map(named);
 progress('all named targets exact for all three graphs');
 const tW=all.filter(a=>a.name==='W'), raw=auditW(t,z,f,w,r,tW,progress), rawAlt=auditW(t,z,f,w,s,tW,progress);
 const diff={};
 for(let i=0;i<n&&!diff.raw;i++)for(let j=i+1;j<n;j++)if(X[i][j]!==Y[i][j]){
  const v=alt.S[i], k=alt.S[j], x=r.Q2(w.one(v.i,v.p)), y=s.Q2(w.one(v.i,v.p));
  const read=y=>w.dot(y[w.pm[k.i]],k.k);
  if(read(x)!==X[i][j]||read(y)!==Y[i][j])throw Error('raw same-unit mismatch');
  diff.raw=[i,j,[v.i,w.sp(v.p).map(([i,x])=>[i,String(x)])],[k.i,w.sp(k.k).map(([i,x])=>[i,String(x)])],String(read(x)),String(read(y))];break;
 }
 return {inter:alt.inter,S:n,baseUnitDirections:form.u,pf:pp,named:na,raw,rawAlt,alternateDifference:diff.raw};
}

function setup32(pub,E,D,S,helpers){
 const z=finitePorts(), f=new Function(helpers.slice(helpers.indexOf('const ck='),helpers.indexOf('const W='))+
              '\nreturn {herm,annih,coords,mm,big,row,tr};')();
 const end=pub.indexOf('const fs=require("node:fs")');
 const A=(()=>{
  const Q=new Function('E','D','S',pub.slice(0,end)+'\nreturn auditSmall(E,D,JSON.parse(S));')(E,D,S);
  if(Q.seed!==2195225099||Q.rawPeak[3]!=='9')throw Error('wrong predecessor');
  return targetUWI(Q,z,f);
 })();
 const t=new Function('E','D',pub.slice(0,pub.indexOf('function integerRaw('))+'\nreturn intTypes(E,D);')(E,D);
 const direct=A.filter(a=>a.name!=='I'), w=portsW(t,z,f,direct), out=independentUW(w,f,direct);
 return {t,z,f,A,w,out};
}

function selectedUW32Modes(w,f,out){
 const choices=[
   [1,2,15,1],[1,3,20,1],[4,5,22,1],[1,5,3,1],[4,5,15,1],[6,6,19,1],
   [1,1,12,1],[2,2,11,1],[2,3,39,1],[3,3,12,1],[4,5,35,1],[2,6,20,1],
   [1,4,44,-1],[1,6,44,-1]
 ], cache=new Map(), by=out.internals;
 return choices.map(([i,j,k,sgn])=>{
  const L=w.groups[i],R=w.groups[j],loc=i+','+j;
  if(!by.active(L,R))throw Error('retune spends a named-zero group pair');
  let Q=cache.get(loc);if(!Q){Q=by.solve(L,R);cache.set(loc,Q);}
  const used=new Set(Q.eliminators.map(p=>p[0])),
    rem=[...new Set(Q.wait.flatMap(([A])=>[...A.keys()]))].sort((a,b)=>a-b), remSet=new Set(rem);
  const F=Q.cols.flatMap((_,k)=>!used.has(k)&&!remSet.has(k)?[[[k,1n]]]:[]);
  if(rem.length)for(const v of f.annih(Q.wait.map(([A])=>rem.map(i=>A.get(i)||0n)),rem.length))F.push(w.sp(v).map(([k,x])=>[rem[k],x]));
  if(!F[k])throw Error('wrong mode index');
  const c=w.zero(Q.cols.length);for(const [i,x]of F[k])c[i]=x*BigInt(sgn);
  for(let j=Q.eliminators.length-1;j>=0;j--){
   const [i,A]=Q.eliminators[j];c[i]=-[...A].reduce((r,[k,x])=>r+(k===i?0n:x*c[k]),0n);
  }
  by.equations(L,R,by.prepare(L,R),A=>{
    if([...A].reduce((s,[i,x])=>s+x*c[i],0n))throw Error('retune does not preserve the homogeneous equations');
  });
  return {i,j,k,sgn,support:w.sp(c).map(([k,x])=>[...Q.cols[k],x])};
 });
}

function replay(pub,E,D,S,helpers,progress=()=>{}){
 const {t,z,f,A,w,out}=setup32(pub,E,D,S,helpers);
 const alt=quotient32(w,z,f,out.blocks), m=selectedUW32Modes(w,f,out),
   r=certifyUnit32(t,z,f,w,out,A,alt,m.slice(0,12),m[12],m[13],progress);
 const same=(a,b,n)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(n);};
 same(out.summary.byName,{U:90,W:162},'joint solve input census');
 same([out.summary.blocks,out.summary.variableBudget,out.summary.nnz,out.summary.res,out.summary.piv], [44,19080,3580,231,16872], 'joint solve census');
 same(out.summary.stat,{W:85824,carry:72258},'joint equation census');
 same([r.S,r.inter.reduce((a,b)=>a+b,0),r.baseUnitDirections],[180,276,156],'primitive quotient census');
 for(const y of r.named)same(y,{counts:{U:90,W:162,I:40},checked:{U:41040,W:73872,I:18240}},'wrong literal target rows');
 for(const [a,i] of [[r.raw,246831],[r.rawAlt,246811]]){
  same([a.rows,a.mates,a.carry,a.carryTotal,a.fRank,a.peak,a.deltaPeak],[912,831744,i,1455552,456,'8','8'],'wrong signed verification census');
  same(a.mod,{2:456,3:456,7:456},'wrong full comparison rank');
  same(a.modDet,{2:1,3:1,7:1},'wrong oriented determinant');
  same(a.gh,{0:11,1:44},'joint target group support content');
 }
 same(r.alternateDifference,[13,63,[0,[[33,'1']]],[3,[[41,'1']]],'1','0'],'wrong same-unit hostile read');
 same(m.slice(0,13).reduce((a,b)=>a+b.support.length,0),27,'wrong number of adapted homogeneous entries');
 const M=m.map(e=>({...e,support:e.support.map(([i,j,x])=>[i,j,String(x)])}));
 return {construction:out.summary,unit:r,modes:M};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231', '5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a', '2eb2fd3e7697220d80fe8a58e2b364be239e489c',
   '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node rebuild-joint-uw32.js outgoing.js exceptional.js clean.js old-max9.json scalar-obstruction.js (see proof for pins)');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(replay(...data),null,2)+'\n');
}
module.exports={replay};
