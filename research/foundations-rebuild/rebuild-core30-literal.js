
"use strict";
// CORE30: literal finite port decoder and one solved signed mixed W reading.
// Run with the four files listed in the proof, in that exact order.
// No old comparison or repaired second-head input is loaded.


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


function firstMixedW(t,z,f){
const ids=[4,5,6,7,10,11],m=[0,0,0,0,1,1], K=[1,4,5,8,9,12,13], M=[
[0,-1,1,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-1,3,-2,-1,0,0],[0,-2,-1,0,1,2]
].map(v=>v.map(BigInt));
const mat=m.map(k=>t.T[k?3:1]), n=44;
const z0=d=>Array(d).fill(0n), E=(d,i)=>z0(d).map((_,j)=>BigInt(i===j));
const dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],0n);
const add=(a,b,c=1n)=>{for(let j=0;j<a.length;j++)a[j]+=c*b[j];return a;};
const diff=(a,b)=>a.map((x,j)=>x-b[j]);
const N=mat.map((T,h)=>f.big(z.natural(m[h]?3:1))), kbase=N.map(A=>f.herm(A.map((v,i)=>diff(E(n,i),v)),n).B),
  kc=kbase.map(A=>f.coords(A,n)), 
  d=kbase.reduce((r,A)=>r+A.length,0), off=kbase.map((_,i)=>kbase.slice(0,i).reduce((r,A)=>r+A.length,0)),
  u=z0(n).map((_,i)=>BigInt([0,1,3,5,6,8,9,11,13,14].includes(i))), cov=z0(n).map((_,i)=>BigInt(i===22||i===23)),
  embed=(i,v)=>[...z0(off[i]),...v,...z0(d-off[i]-v.length)];
const projection=(i,a)=>embed(i,kc[i](diff(a,f.row(a,N[i],n))));
const q=(h,i,a)=>{
 const v=embed(i,kc[i](f.row(a,f.big(mat[i].Q[h]),n)));
 if(h===2)for(let j=0;j<ids.length;j++)if(M[i][j])add(v,embed(j,kc[j](u)),-M[i][j]*dot(a,cov));
 return v;
};
const Q=[0,2].map(h=>kbase.flatMap((A,i)=>A.map(a=>q(h,i,a))));
const dk=new Map(), pairs=[];
for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){dk.set(i*d+j,pairs.length);pairs.push([i,j]);}
const sp=x=>x.flatMap((v,i)=>v?[[i,v]]:[]);
const En=Array.from({length:d},(_,i)=>[[i,1n]]);
const arr=()=>new Map(), addc=(R,k,x)=>{const a=(R.get(k)||0n)+x;if(a)R.set(k,a);else R.delete(k);};
const cross=(R,a,b,c=1n)=>{for(const [i,x] of a)for(const[j,y]of b)if(i!==j)addc(R,dk.get(Math.min(i,j)*d+Math.max(i,j)),c*x*y*(i<j?1n:-1n));return R;};
const piv=[], seen=new Set(), pending=[];
function insert(M,b,allowHold=true,kind=0){
 if(!M.size){if(b)throw Error('inconsistent proof row');return;}
 const kkey=[...M].sort((a,b)=>a[0]-b[0]).flat().join()+':'+b;
 if(allowHold&&seen.has(kkey))return;
 seen.add(kkey);
 for(const [k,[W,c]] of piv){const x=M.get(k);if(x){b-=x*c;for(const [j,y]of W)addc(M,j,-x*y);}}
 if(!M.size){if(b)throw Error('inconsistent residual row');return;}
 const a=[...M].find(x=>x[1]===1n||x[1]===-1n);
 if(!a){if(allowHold)pending.push([M,b,kind]);return;}
 const [j,u]=a;
 if(u===-1n){M=new Map([...M].map(([k,x])=>[k,-x]));b=-b;}
 piv.push([j,[M,b]]);return true;
}
let head=0, carry=0;
for(const R of Q.map(A=>A.map(sp)))for(let i=0;i<d;i++)for(let j=i+1;j<d;j++){
 const M=cross(cross(cross(arr(),R[i],En[j]),En[i],R[j]),En[i],En[j],-1n);head++;
 insert(M,0n);
}
for(const l of K){
 const V=kbase.flatMap((_,i)=> z.type(m[i]?3:1,[l]).map(x=>projection(i,x.map(BigInt))));
 const B=f.herm(V,d).B.map(sp);
 for(let i=0;i<B.length;i++)for(let j=i+1;j<B.length;j++){carry++;insert(cross(arr(),B[i],B[j]),0n);}
}
const ct=0;
if(pending.length)throw Error("unexpected nonunit equation pivot");
const solve=(free={})=>{
 let x=z0(pairs.length);for(const [i,z] of Object.entries(free))x[i]=BigInt(z);
 for(let j=piv.length-1;j>=0;j--){const [k,[A,b]]=piv[j];x[k]=b-[...A].reduce((r,[i,c])=>r+(i===k?0n:c*x[i]),0n);}
 return x;
};
const val=(A,x)=>[...A].reduce((r,[i,v])=>r+v*x[i],0n);
const wanted=cross(arr(),sp(projection(0,E(n,6))),sp(projection(2,E(n,22))));
const piv0=piv.length;
function readableW(){
 const R=new Map(wanted);
 for(const [k,[W]] of piv){const x=R.get(k);if(x)for(const [j,y]of W)addc(R,j,-x*y);}
 const control=[...R].map(([k,v])=>[k,String(v)]);
 const u=[...R].find(([k,v])=>v===1n||v===-1n); if(!u)return {control,piv0,head,carry};
 const B=solve({[u[0]]:-u[1]});
 if(val(wanted,B)!==-1n)throw Error('wrong unit read');
 for(const A of Q.map(A=>A.map(sp)))for(let i=0;i<d;i++)for(let j=i+1;j<d;j++)
 if(val(cross(cross(cross(arr(),A[i],En[j]),En[i],A[j]),En[i],En[j],-1n),B))throw Error('verify head');
 for(const l of K){
 const V=kbase.flatMap((_,i)=> z.type(m[i]?3:1,[l]).map(x=>sp(projection(i,x.map(BigInt)))));
 for(let i=0;i<V.length;i++)for(let j=i+1;j<V.length;j++)
 if(val(cross(arr(),V[i],V[j]),B))throw Error('verify raw carry');
 }
 const W=ids.map((_,i)=>ids.map((_,j)=>String(val(cross(arr(),sp(projection(i,E(n,6))),sp(projection(j,E(n,22)))),B))));
 return {head,carry,piv0,nd:pairs.length,reads:W,why:control,free:[u[0],String(-u[1])],nz:sp(B).map(([k,v])=>[pairs[k],String(v)]),ct};
}
return readableW();
}


function rawCheck(t,z,f,o){
const ids=[4,5,6,7,10,11],mates=[0,1,2,3,8,9],d=48,p0=z.ord, PM=z.mate, K=[1,4,5,8,9,12,13], G=p0.map(i=>t.T[i]), Ns=G.map(t=>t.n);
const Z=n=>Array(n).fill(0n), E=(d,i)=>Z(d).map((_,j)=>BigInt(i===j)),
 dot=(u,v)=>u.reduce((a,x,j)=>a+x*v[j],0n), add=(a,b,c=1n)=>{for(let j=0;j<a.length;j++)a[j]+=c*b[j];return a;}, diff=(a,b)=>a.map((x,j)=>x-b[j]),
 g=G.map(t=>t.Q.map(f.big)), N=z.ord.map(t=>f.big(z.natural(t))), 
 Xp=mates.map(i=>f.big(z.type(p0[i],[2]))), 
 Kb=ids.map(i=>f.herm(N[i].map((v,j)=>diff(E(44,j),v)),44).B), kc=Kb.map(A=>f.coords(A,44)),
 C=Kb.map((F,i)=>f.coords(Xp[i].map(u=>F.map(v=>dot(u,v))),8)),
 A=Array.from({length:d},()=>Z(d));
for(const [[i,j],x]of o.nz){A[i][j]=BigInt(x);A[j][i]=-A[i][j];}
const M=[
[0,-1,1,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[-1,3,-2,-1,0,0],[0,-2,-1,0,1,2]
].map(v=>v.map(BigInt));
const u=Z(44).map((_,i)=>BigInt([0,1,3,5,6,8,9,11,13,14].includes(i))), cov=Z(44).map((_,i)=>BigInt(i===22||i===23));
const zero=()=>Ns.map(Z);const rawOne=(i,v)=>{const a=zero();a[i]=v;return a;};
const head=(V,h)=>{
 const W=V.map((a,i)=>f.row(a,g[i][h],Ns[i]));
 if(h===2)for(let i=0;i<6;i++)for(let j=0;j<6;j++)if(M[i][j]){
  add(W[ids[j]],u,-M[i][j]*dot(V[ids[i]],cov));add(W[mates[i]],cov,M[i][j]*dot(V[mates[j]],u));
 }
 return W;
};
const Q2=(V)=>{
 const W=V.map((v,i)=>f.row(v,N[i],Ns[i])), base=ids.flatMap((i,j)=>kc[j](diff(V[i],W[i]))), b=f.row(base,A,d);
 for(let i=0;i<6;i++)add(W[mates[i]],f.row(C[i](b.slice(8*i,8*i+8)),Xp[i],44));
 return W;
};
const eq=(a,b)=>a.every((v,i)=>v.every((x,j)=>x===b[i][j])); 
const Y=G.map((T,i)=>Array.from({length:T.n},(_,j)=>Q2(rawOne(i,E(T.n,j)))));
let rows=0,mates0=0,carries=0;
for(let i=0;i<G.length;i++)for(let k=0;k<Ns[i];k++){
 const v=rawOne(i,E(Ns[i],k)), y=Y[i][k];rows++;
 if(!eq(Q2(y),y)||!eq(Q2(rawOne(i,N[i][k])),rawOne(i,N[i][k])))throw Error('wrong literal X2 image');
 for(const h of [0,2])if(!eq(Q2(head(v,h)),head(y,h)))throw Error('wrong raw companion');
 for(let j=0;j<G.length;j++)for(let l=0;l<Ns[j];l++){mates0++;if(y[PM[j]][l]+Y[j][l][PM[i]][k]!==BigInt(j===PM[i]&&k===l))throw Error('wrong mate');}
}
for(const l of K){
 const F=G.map((T,i)=>f.big(z.type(p0[i],[l]))), B=G.map((T,i)=>f.big(z.type(p0[PM[i]],[l])));
 for(let i=0;i<G.length;i++)for(const a of F[i]){
   const y=Q2(rawOne(i,a));for(let j=0;j<G.length;j++)for(const b of B[j])if(y[j].some(Boolean)){carries++;if(dot(y[j],b))throw Error('lost carry');}
 }
}
for(const j of [26,30])if(!eq(head(rawOne(4,E(44,j)),2),rawOne(4,g[4][2][j])))throw Error('fourth release changed a receiver tag');
 const w=Y[4][6];if(w[2][22]!==-1n||w[0][22]!==1n)throw Error('wrong mixed/failed old readings');
if(!eq(Y[4][30],rawOne(4,E(44,30)))||z.type(0,[2]).some(a=>a[30]))throw Error('receiver/mate lost');
const p=G.map((T,i)=>f.big(z.type(p0[i],[3]))), x=G.map((T,i)=>f.big(z.type(p0[i],[2]))), c=x.map((a,i)=>f.coords(a,Ns[i]));
const R=p.flatMap((V,i)=>V.map(v=>Q2(rawOne(i,v)).flatMap((a,j)=>c[j](a))));
const rh=f.herm(R,456); 
const ranks={};for(const pp of [2,3,7]){
 let rr=0, b=R.map(v=>v.map(x=>(Number(x%BigInt(pp))+pp)%pp));for(let k=0;k<456;k++){
  const h=b.findIndex((v,i)=>i>=rr&&v[k]);if(h<0)continue;[b[h],b[rr]]=[b[rr],b[h]];
  let q=1;while(b[rr][k]*q%pp!==1)q++;
  for(let j=rr+1;j<456;j++)if(b[j][k]){
   const d=b[j][k]*q%pp;for(let i=k;i<456;i++)b[j][i]=(b[j][i]-d*b[rr][i]+pp*pp)%pp;
  }rr++;
 }ranks[pp]=rr;
}
const show=F=>F.map(v=>v.flatMap((x,j)=>x?[[j,Number(x)]]:[]));
const hold=f.herm(A,d).r;
return {rows,mates0,carries,k0:show(Kb[0]),k1:show(Kb[4]),c0:show(Xp[0]),c1:show(Xp[4]),betaUpper:o.nz.length,betaRank:hold,rational:rh.r,ranks,
w:show(w).flatMap((v,i)=>v.length?[[i,v]]:[]),mate:'fixed e30−'};
}

function replay(pub,E,D,helpers){
 const t=new Function('E','D',pub.slice(0,pub.indexOf('function integerRaw('))+'\nreturn intTypes(E,D);')(E,D);
 const z=finitePorts(), f=new Function(helpers.slice(helpers.indexOf('const ck='),helpers.indexOf('const W='))+
              '\nreturn {herm,annih,coords,mm,big,row,tr};')();
 const same=(x,y,n)=>{if(JSON.stringify(x)!==JSON.stringify(y))throw Error(n);};
 const w=[[1,5,13],[4,9,12],[1,5,13,4,9,12]], ps=[0,0,0],xs=[0,0,0], naturalRanks=[], marks=240; let nr=0,p=0,x=0,domainChecks=0,markChecks=0;
 for(const i of z.ord){
   const B=t.T[i], n=B.n, N=f.big(z.type(i,[3])),X=f.big(z.type(i,[2])),T=f.big(z.natural(i));
   nr+=n;p+=N.length;x+=X.length;
   same(z.natural(i),B.Q[1],'natural raw head');
   for(const l of z.L){same(z.type(i,[l]),B.M[l],'literal ordered mark '+i+'/'+l);markChecks++;}
   for(const [V,l,out] of [[N,3,ps],[X,2,xs]])for(const [j,S]of w.entries()){
     const A=f.big(z.type(i,[l,...S],true));
     const C=f.annih(f.mm(S.flatMap(k=>f.big(B.A[k])),f.tr(V,n),V.length),V.length).map(x=>f.row(x,V,n));
     same(A.length,C.length,'different relative dimension');
     const c1=f.coords(A,n),c2=f.coords(C,n);
     A.forEach(c2);C.forEach(c1);out[j]+=A.length;domainChecks++;
   }
   const c=f.coords(X,n), G=f.mm(N,T,n).map(x=>c(x)), R=f.herm(G,X.length);
   if(R.P.some((p,i)=>R.B[i][p]!==1n))throw Error('nonunit natural profile');
   naturalRanks.push(R.r);
 }
 same([nr,p,x,markChecks,domainChecks], [912,456,456,marks,96], 'port/cut census');
 same(ps,[90,162,40],'source cuts');same(xs,[128,168,66],'target cuts');
 same(naturalRanks,[7,7,7,7,23,23,23,23,7,7,23,23,0,72,12,72],'natural rank by physical slot');
 const swap=i=>24<=i&&i<28?i+4:28<=i&&i<32?i-4:i;
 const swapRow=a=>a.map((_,j)=>a[swap(j)]);
 for(const i of [0,1]){
   const B=t.T[i];
   for(const l of z.L)
     same(B.M[l].map(a=>a.join()).sort(),B.M[l].map(a=>swapRow(a).join()).sort(),'lost repeated-mask swap');
   for(let j=0;j<44;j++)for(const h of [0,1])
     same(swapRow(B.Q[h][j]),B.Q[h][swap(j)],'swap loses first/natural second');
 }
 const F=t.T[1].Q[2], nz=a=>a.flatMap((x,j)=>x?[[j,x]]:[]);
 same(nz(F[26]),[[4,-1],[6,-1],[7,-1]],'wrong first fourth read');
 same(nz(F[30]),[[4,-1],[5,-1],[6,-1],[7,-1]],'wrong second fourth read');
 const R=firstMixedW(t,z,f);
 same([R.piv0,R.nd,R.head,R.carry],[891,1128,2256,1932],'linear system census');
 same(R.why,[[281,'-1'],[321,'1']],'reduced mixed read');
 const O=rawCheck(t,z,f,R);
 same([O.rows,O.mates0,O.carries,O.betaUpper,O.betaRank,O.rational],[912,831744,53247,53,12,336],'raw verification census');
 same(O.ranks,{2:336,3:336,7:336},'raw comparison residue ranks');
 same(O.w,[[0,[[22,1]]],[2,[[22,-1]]],[4,[[5,-1]]]],'signature of actual mixed and hostile slot0 reads');
 return {static:{nr,p,x,markChecks,domainChecks,ps,xs,naturalRanks,naturalTotal:naturalRanks.reduce((a,b)=>a+b,0)},solve:R,raw:O};
}
if(require.main===module){
 const fs=require('node:fs'), crypto=require('node:crypto'), files=process.argv.slice(2);
 const pins=[
   '6e60551abe5ece6be170b5b3cd3254f2b4a03231', '5bfdcda3130ace3ce3671444882e0fb5add23fe7',
   '4f8479776deb26dcb086e4b751b2b1c1ad38b71a', '6466990b322bf5b560f12a62bab930aa28b7e556'
 ];
 if(files.length!==pins.length)throw Error('Usage: node rebuild-core30-literal.js outgoing.js exceptional.js clean.js scalar-obstruction.js (see proof for exact pins)');
 const data=files.map((p,i)=>{
   const bytes=fs.readFileSync(p);
   const id=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
   if(id!==pins[i])throw Error('source blob does not match pin '+pins[i]);
   return bytes.toString('utf8');
 });
 process.stdout.write(JSON.stringify(replay(...data),null,2)+'\n');
}
module.exports={replay};
