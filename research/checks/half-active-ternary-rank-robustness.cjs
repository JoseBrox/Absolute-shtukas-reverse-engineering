const assert=(x,m)=>{if(!x)throw Error(m)};
const comb=(n,k)=>{if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n+1-i)/BigInt(i);return x;};
const bit=i=>1n<<BigInt(i);
const pop=x=>{let k=0;for(;x;x&=x-1n)k++;return k;};
const tern=n=>Array.from({length:3**n},(_,idx)=>Array.from({length:n},()=>{let a=idx%3;idx=Math.floor(idx/3);return a;}));
const ident=d=>Array.from({length:d},(_,i)=>i);
function pivots(rows,order){
 const P=new Map();
 for(let a of rows)for(const i of order){
  if(!(a&bit(i)))continue;
  if(P.has(i))a^=P.get(i);
  else {P.set(i,a);break;}
 }
 return P;
}
const rank=(rows,d)=>pivots(rows,ident(d)).size;
function data(N){
 const r=N/2,j=Math.ceil(N/3),W=tern(N),d=W.length;
 const act=ident(r).map(i=>2*i),pas=ident(r).map(i=>2*i+1);
 const score=w=>act.reduce((s,i)=>s+Number(w[i]===0)-Number(w[i]===1),0);
 const sel=W.map((w,i)=>[w,i]).filter(([w])=>w.filter(x=>x===0).length>=j);
 const ids=W.map((w,i)=>{
  let pass=0,mask=0,bits=0,m=0;
  pas.forEach((v,k)=>pass+=w[v]*3**k);
  act.forEach((v,k)=>{if(w[v]===2)mask+=2**k;else{bits+=w[v]*2**m;m++;}});
  return {i,key:pass*2**r+mask,bi:bits,m};
 });
 const order=[...ids].sort((a,b)=>a.key-b.key||a.bi-b.bi).map(x=>x.i);
 let blocks=[];for(let i of order){
  let x=ids[i], b=blocks.at(-1);
  if(!b||b.key!==x.key){b={key:x.key,inds:[],mask:0n,m:x.m};blocks.push(b);}
  assert(b.inds.length===x.bi,"binary labels shuffled");
  b.inds.push(i);b.mask|=bit(i);
 }
 const U=sel.map(([w])=>W.reduce((res,v,i)=>{
  return pas.every(k=>v[k]===w[k])&&act.every(k=>w[k]===0||v[k]===w[k])?res|bit(i):res;
 },0n));
 const Uflat=sel.map(([w])=>W.reduce((res,v,i)=>{
  return pas.every(k=>v[k]===w[k])&&act.every(k=>w[k]===0?v[k]!==2:v[k]===w[k])?res|bit(i):res;
 },0n));
 const gamma=BigInt(r)*comb(N-1,j-1)*2n**BigInt(N-j);
 return {N,r,j,W,d,act,pas,score,sel,ids,order,blocks,U,Uflat,gamma};
}
function grad(rows,D){
 const P=pivots(rows,D.order), G=new Map(), B=new Map(D.blocks.map(b=>[b.key,b]));
 for(const [i,row] of P){
  const key=D.ids[i].key,b=B.get(key);
  if(!G.has(key))G.set(key,[]);
  G.get(key).push(row&b.mask);
 }
 return G;
}
const union=G=>[...G.values()].flat();
function coeff(row,block){
 let a=block.inds.map(i=>Boolean(row&bit(i)));
 for(let j=0;j<block.m;j++)for(let k=0;k<a.length;k++) if(k&(1<<j))a[k]=a[k]!==a[k^(1<<j)];
 return a.reduce((x,v,i)=>v?x|bit(i):x,0n);
}
function profile(G,D){
 let weights=0,sets=new Map();
 for(const b of D.blocks){
  const B=G.get(b.key)??[],Q=pivots(B.map(row=>coeff(row,b)),ident(b.inds.length).reverse());
  sets.set(b.key,new Set(Q.keys()));
  for(const z of Q.keys())weights+=b.m-2*pop(BigInt(z));
 }
 return {weights,sets};
}
let seed=92821343;
const rand=()=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return seed>>>0};
const maskrand=d=>ident(d).reduce((a,i)=>rand()%2?a|bit(i):a,0n);
function tierBound(vals,k){return vals.sort((a,b)=>b-a).slice(0,k).reduce((a,b)=>a+b,0)}
let tests=0,gradingBoundaries=0,leadComparisons=0,strict=0,bench=null;
for(const N of [2,4,6]){
 const D=data(N),{U,Uflat,d,sel,W,blocks,order,act,pas,j,r}=D;
 const gU=grad(U,D), PU=profile(gU,D), G0=union(gU);
 const M=U.length;
 assert(rank(U,d)===M&&rank(Uflat,d)===M&&rank([...G0,...Uflat],d)===M,"wrong target gr");
 assert(BigInt(PU.weights)===D.gamma,"wrong pivotal value");
 for(const b of blocks){
  const w=W[b.inds[0]], z=pas.filter(i=>w[i]===0).length;
  const B=PU.sets.get(b.key);
  const pred=ident(b.inds.length).filter(x=>b.m-pop(BigInt(x))+z>=j);
  assert(B.size===pred.length&&pred.every(x=>B.has(x)),"wrong block target ball");
 }
 let trials=[];
 for(let q=0;q<24;q++){
  const perturb=Array.from({length:1+q%4},()=>maskrand(d));
  let V=U.map(row=>perturb.reduce((z,a)=>rand()%2?z^a:z,row));
  if(q%3===0)V=V.slice(1).concat(maskrand(d));
  trials.push(V);
 }
 if(N===4){
  const ix=sel.findIndex(([w])=>pas.every(i=>w[i]===0));
  const e=W.findIndex(w=>pas.every(i=>w[i]===2)&&act.every(i=>w[i]===0));
  const V=[...U];V[ix]^=bit(e);trials.push(V);
  const Vr=rank(V,d),stack=rank([...U,...V],d);
  let naive=0;const pm=new Map();
  for(let i=0;i<d;i++){
   let x=W[i], k=pas.reduce((v,j,p)=>v+x[j]*3**p,0);
   pm.set(k,(pm.get(k)??0n)|bit(i));
  }
  for(const x of pm.values())naive+=Vr-rank(V.map(z=>z&~x),d);
  const GV=grad(V,D);
  bench={N,ambient:d,rank:Vr,delta:stack-M,naivePassiveIntersections:naive,gradedRank:union(GV).length,nominalWeight:PU.weights,gradedWeight:profile(GV,D).weights};
  assert(bench.delta===1 && naive===Vr-1 && bench.gradedRank===Vr,"hostile passive graph missing");
 }
 for(let q=0;q<trials.length;q++){
  const V=trials[q],VG=grad(V,D),Gv=union(VG),PV=profile(VG,D);
  const Vr=rank(V,d),joint=rank([...U,...V],d),gj=rank([...G0,...Gv],d);
  assert(Gv.length===Vr&&rank(Gv,d)===Vr,"gr drops rank");
  assert(gj<=joint,"gr increases joint rank");
  let del=0,add=0;
  for(const b of blocks){
   const A=PU.sets.get(b.key),B=PV.sets.get(b.key);
   for(const a of A)if(!B.has(a))del++;
   for(const z of B)if(!A.has(z))add++;
   leadComparisons++;
  }
  assert(del<=joint-Vr&&add<=joint-M,"global budget does not reach leaders");
  const wb=W.map(D.score), wp=wb.filter(x=>x>0),wm=wb.filter(x=>x<0).map(x=>-x);
  assert(PV.weights>=PU.weights-tierBound(wp,joint-Vr)-tierBound(wm,joint-M),"incorrect weight loss");
  if(PV.weights!==PU.weights)strict++;
  if(q<4){
   let low=0n, running=Vr;
   for(const b of blocks){
    low|=b.mask;
    const nu=Vr-rank(V.map(x=>x&low),d);
    assert(running-nu===(VG.get(b.key)??[]).length,"pivot grading disagrees with literal filtration");
    running=nu;gradingBoundaries++;
   }
  }
  tests++;
 }
}
const gcd=(a,b)=>{if(a<0n)a=-a;while(b)[a,b]=[b,a%b];return a;};
class Q {
 constructor(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}const g=gcd(a,b);this.n=a/g;this.d=b/g;}
 mul(x){return new Q(this.n*x.n,this.d*x.d);}
 add(x){return new Q(this.n*x.d+x.n*this.d,this.d*x.d);}
 neg(){return new Q(-this.n,this.d);}
 lt(x){return this.n*x.d<x.n*this.d;}
}
const q=(a,b)=>new Q(a,b), a=q(5,3),ga=q(399,1000), piLow=q(333,106), piHigh=q(22,7);
assert(q(1).lt(q(2).mul(piLow).mul(ga).mul(ga)),"invalid normal amplitude");
assert(q(61,250).mul(q(61,250)).lt(q(3,16).mul(q(7,22))),"invalid baseline");
let E=q(0),I=q(0), u=q(1);
for(let k=0;k<=12;k++){
 E=E.add(u);
 I=I.add(a.mul(u).mul(q(1,2*k+1)));
 u=u.mul(q(-1,2*(k+1))).mul(a).mul(a);
}
const eU=ga.mul(E.add(a.mul(I))).add(a.mul(q(-1,2)));
assert(eU.lt(q(1,50)),"normal tail not certified");
assert(q(1,150).mul(piHigh).mul(q(7,4)).lt(q(14,375)),"coefficient not certified");
console.log(JSON.stringify({tests,gradingBoundaries,leadComparisons,strict,bench,normalTailUpperPpm:Number(10n**6n*eU.n/eU.d)}));
