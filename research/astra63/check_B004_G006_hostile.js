"use strict";
const assert=require("node:assert/strict");
const sites=[0,1,2,3], mate=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
function perm(S){return S.length?S.flatMap(a=>perm(S.filter(b=>a!==b)).map(z=>[a,...z])):[[]]}
const P=perm(sites), label=d=>d.join(""), bit=i=>1<<i;
const rows=P.flatMap(d=>[{d,k:"s",i:-1,w:bit(d[0])},...mate.flatMap((m,i)=>
  ["l","h"].map(k=>({d,k,i,w:bit(d[0])|bit(m[d[0]])})))]);
const rkey=r=>label(r.d)+":"+r.i+r.k;
const NRows=new Map(rows.map(r=>[rkey(r),r]));
const copy=r=>r.k==="l"&&r.d[1]===mate[r.i][r.d[0]];
const wa=(w,g)=>sites.reduce((z,i)=>z|(((w>>i)&1)<<g[i]),0);
const allow=(w,p,n)=>(w&p)===p&&!(w&n);
function conjugate(i,g){return i<0?-1:mate.findIndex(m=>sites.every(s=>m[g[s]]===g[mate[i][s]]))}
const moved=(r,g)=>NRows.get(rkey({d:r.d.map(i=>g[i]),i:conjugate(r.i,g),k:r.k}));
const rem=(x,n)=>((x%n)+n)%n, digits=(n)=>Array.from({length:n},(_,i)=>i);
const maximum=xs=>xs.reduce((a,b)=>Math.max(a,b),0);
const desc=s=>P.filter(d=>d[0]===s);
const os=s=>sites.filter(t=>t!==s);
const srows=s=>rows.filter(r=>r.d[0]===s);
const tagK=d=>"U:"+label(d);
const highK=r=>"H:"+rkey(r);
const aggK=(s,i)=>"A:"+s+":"+i;
const ar=(s,i)=>i<0?-1:mate[i][s];
function rawLayout(s,o){
 let A=new Map(), E=new Map();
 for(const r of srows(s)){
   if(!allow(r.w,bit(s),bit(o)))continue;
   if(r.k==="h"){E.set(highK(r),r);continue}
   const k=aggK(s,r.i);
   if(!A.has(k))A.set(k,[]);
   A.get(k).push(r);
   if(copy(r))E.set(tagK(r.d),r);
 }
 return {A,E};
}
const layouts=new Map(sites.flatMap(s=>os(s).map(o=>[s+":"+o,rawLayout(s,o)])));
const touch=(s,o)=>layouts.get(s+":"+o);
function measure(s,o,cap,U,H,p) {
 const L=touch(s,o), reads=[];
 for(const [k,rs] of L.A){
   const und=rs.reduce((z,r)=>z+(U[tagK(r.d)]??0),0);
   let h=cap[k]??0;reads.push({k,h,v:rem(und,p**h)});
 }
 for(const [k,r] of L.E){
   const und=r.k==="h"?H[k]??0:U[k]??0;
   let h=cap[k]??0;reads.push({k,h,v:rem(und,p**h)});
 }
 return {s,o,reads};
}
function moveK(k,g){
 if(k.startsWith("U:"))return "U:"+label(k.slice(2).split("").map(a=>g[+a]));
 if(k.startsWith("H:"))return "H:"+rkey(moved(NRows.get(k.slice(2)),g));
 const [_,s,i]=k.split(":");return aggK(g[+s],conjugate(+i,g));
}
function moveDict(o,g){return Object.fromEntries(Object.entries(o).map(([k,v])=>[moveK(k,g),v]));}
function actualPair(profiles,U,H,s,p){
 return os(s).map((o,i)=>measure(s,o,profiles[i],U,H,p));
}
const subsets=[1,2,4,3,5,6,7];
function sub(V,mask){return V.filter((_,i)=>mask&(1<<i))}
function mkProfile(s,o,q,edge,tag,high){
 const L=touch(s,o), out={};
 for(const [k,rs] of L.A)out[k]=edge(k,rs[0].i);
 for(const [k,r] of L.E)out[k]=r.k==="h"?high(k,r):tag(k,r.d[1]);
 return out;
}
let rowChecks=0,maskChecks=0,orbitMeasurements=0,overlapChecks=0,fullSectorChecks=0;
assert.equal(NRows.size,168);
for(const g of P)for(const r of rows){
 const rr=moved(r,g);
 assert(rr);assert.equal(rr.w,wa(r.w,g));
 assert.equal(rr.d[0],g[r.d[0]]);assert.equal(copy(rr),copy(r));rowChecks++;
 for(let a=0;a<16;a++)for(let b=0;b<16;b++)if(!(a&b)){
   assert.equal(allow(r.w,a,b),allow(rr.w,wa(a,g),wa(b,g)));maskChecks++;
 }
}
for(const s of sites)for(const o of os(s)){
 const L=touch(s,o);assert.equal(L.A.size,3);assert.equal(L.E.size,16);
 for(const R of L.A.values()) assert.equal(new Set(R.map(r=>label(r.d))).size,6);
}

/* Whole CP391 support, without relabelling individual source sectors:
 * compare actual surviving rows for the same three masks fixed at s. */
for(const s of sites)for(const o of os(s))for(const t of sites){
  const kept=srows(t).filter(r=>allow(r.w,bit(s),bit(o)));
  if(t===s){
    assert.equal(kept.length,30);
    assert.equal(kept.filter(copy).length,4);
  } else if(t===o)assert.equal(kept.length,0);
  else {
    assert.equal(kept.length,12);assert(kept.every(r=>r.w===(bit(s)|bit(t))));
    assert.equal(kept.filter(copy).length,2);
  }
  fullSectorChecks++;
}
for(const s of sites)for(const g of P)for(const p of [2,3]){

 const U=Object.fromEntries(desc(s).map((d,i)=>[tagK(d),p-i]));
 const H=Object.fromEntries(srows(s).filter(r=>r.k==="h").map((r,i)=>[highK(r),i-p]));
 const Q=os(s).map((o,j)=>mkProfile(s,o,j,(k,i)=>(j+i+3)%3,(k,t)=>(t+j)%3,(k,r)=>(r.i+j)%3));
 const V=actualPair(Q,U,H,s,p);
 for(const [j,z] of V.entries()){
   const out=measure(g[s],g[z.o],moveDict(Q[j],g),moveDict(U,g),moveDict(H,g),p);
   const C=new Map(out.reads.map(r=>[r.k,[r.h,r.v]]));
   for(const r of z.reads){assert.deepEqual(C.get(moveK(r.k,g)),[r.h,r.v]);orbitMeasurements++;}
 }
 for(const [m,i,j] of [[3,0,1],[5,0,2],[6,1,2]]){
   const L=new Map(V[i].reads.map(x=>[x.k,x])),R=new Map(V[j].reads.map(x=>[x.k,x]));
   // Actual pair intersects on two physical aggregate words (source and
   // shared arm), two copy-zero lows, and six highs on the shared arm.
   const K=[...L.keys()].filter(k=>R.has(k));assert.equal(K.length,10);
   for(const k of K){const a=L.get(k),b=R.get(k),N=p**Math.min(a.h,b.h);
     assert.equal(rem(a.v,N),rem(b.v,N));overlapChecks++;}
 }
}
function groups(V){
 const G=new Map();
 for(const r of V.flatMap(v=>v.reads)){
   const k=r.k.startsWith("A:")?"A":r.k;
   if(!G.has(k))G.set(k,[]);
   G.get(k).push(r);
 }
 return G;
}
const checks=(p,z,rs)=>rs.every(r=>rem(z,p**r.h)===r.v);
let witnessed=0;
function oracle(s,p,V){
 // Direct oracle: it never uses maxima/minima of depths of one group,
 // nor does it test any predicted deficit formula.
 const G=groups(V), B=p**maximum(V.flatMap(v=>v.reads.map(r=>r.h))), T=digits(B);
 const U=desc(s).map(tagK), Z=srows(s).filter(r=>r.k==="h").map(highK);
 const allowed=k=>T.filter(x=>checks(p,x,G.get(k)??[]));
 let H={};
 for(const k of Z){const a=allowed(k);if(a.length===0)return false;H[k]=a[0];}
 let forest=new Map([[0,[]]]);
 for(const k of U){
   const Q=new Map();
   for(const [q,path] of forest)for(const x of allowed(k)){
     const z=rem(q+x,B);if(!Q.has(z))Q.set(z,[...path,x]);
   }
   forest=Q;if(forest.size===0)return false;
 }
 for(const a of allowed("A"))if(forest.has(a)){
   const l=forest.get(a),coeff=Object.fromEntries(U.map((u,i)=>[u,l[i]]));
   for(const v of V){
     const requested=Object.fromEntries(v.reads.map(r=>[r.k,r.h]));
     assert.deepEqual(measure(s,v.o,requested,coeff,H,p).reads,v.reads);
   }
   witnessed++;return true;
 }
 return false;
}
function predicted(s,p,V){
 const G=groups(V), vals=new Map();
 for(const [k,rs] of G){
   const best=rs.reduce((a,b)=>a.h>=b.h?a:b);
   if(!checks(p,best.v,rs))return {ok:false,delta:null};
   vals.set(k,best);
 }
 const get=k=>vals.get(k)??{v:0,h:0};
 const A=get("A"), lows=desc(s).map(d=>get(tagK(d)));
 const delta=Math.min(A.h,...lows.map(u=>u.h));
 const q=rem(A.v-lows.reduce((s,u)=>s+u.v,0),p**delta);
 return {ok:q===0,delta,q};
}
function overwriteA(V,p,t){
 return V.map(o=>({...o,reads:o.reads.map(a=>a.k.startsWith("A:")?{...a,v:rem(a.v+t,p**a.h)}:a)}));
}

function transportReports(V,g){
 return V.map(v=>{
   const s=g[v.s], o=g[v.o], L=touch(s,o);
   const names=[...L.A.keys(),...L.E.keys()];
   const M=new Map(v.reads.map(r=>[moveK(r.k,g),{...r,k:moveK(r.k,g)}]));
   assert.equal(M.size,names.length);assert(names.every(k=>M.has(k)));
   return {s,o,reads:names.map(k=>M.get(k))};
 });
}
let literalSeams=0,rechartObstructions=0,generic=0,badShared=0,pairwiseCases=0,profileChecks=0,seed=81839;

const next=n=>{seed=seed*48271%2147483647;return seed%n};
for(const p of [2,3])for(const s of sites)for(const h of [0,1]){
 const Q=os(s).map((o,i)=>mkProfile(s,o,i,(k,j)=>j<0?h+1:h,
  (k,a)=>a===os(s)[(i+1)%3]?h+1:h,()=>h));
 for(const sig of [-1,1]){
   const V=overwriteA(actualPair(Q,{}, {},s,p),p,sig*p**h);
   for(const k of subsets){
     const Z=sub(V,k); assert.equal(oracle(s,p,Z),k!==7);
     assert.equal(predicted(s,p,Z).ok,k!==7);literalSeams++;
     const g=[1,0,2,3], ZZ=transportReports(Z,g);
     assert.equal(oracle(g[s],p,ZZ),k!==7);
     assert.deepEqual(transportReports(ZZ,g),Z);rechartObstructions++;
   }
 }
 // True shared physical caps: equal common entries on overlaps need not
 // make even a pair lift when the common sum is inconsistent.
 const same=os(s).map((o,i)=>mkProfile(s,o,i,()=>h+1,()=>h+1,()=>0));
 const W=overwriteA(actualPair(same,{}, {},s,p),p,p**h);
 for(const k of subsets){
   const Z=sub(W,k);
   assert.equal(oracle(s,p,Z),k===1||k===2||k===4);
   literalSeams++;
 }
}
for(const p of [2,3])for(let n=0;n<128;n++){
 const s=n%4, mode=n%2, abs={};
 let Q=os(s).map((o,i)=>mkProfile(s,o,i,()=>0,()=>0,()=>0));
 for(const q of Q)for(const k of Object.keys(q))
    q[k]=mode?(abs[k]??=next(4)):next(4);
 const U=Object.fromEntries(desc(s).map(d=>[tagK(d),next(p**3)]));
 const H=Object.fromEntries(srows(s).filter(r=>r.k==="h").map(r=>[highK(r),next(p**3)]));
 let V=actualPair(Q,U,H,s,p);
 const original=V;
 for(const t of [0,1,p,p*p]){
   const W=overwriteA(original,p,t);
   const seen=subsets.map(k=>{
     const Z=sub(W,k), E=oracle(s,p,Z), F=predicted(s,p,Z);
     assert.equal(F.ok,E);generic++;return F;
   });
   const depth=seen[6].delta, pd=maximum(seen.slice(3,6).map(x=>x.delta));
   assert(pd<=depth); if(mode)assert.equal(pd,depth);
   const baser=seen.slice(3,6).every(x=>x.ok);
   if(baser){assert.equal(seen[6].ok,rem(t,p**depth)===0);pairwiseCases++;}
   profileChecks++;
 }
 // Check that deliberately incompatible readings are detected on the
 // actual shared tag and actual repeated A within one view.
 const mutate=(W,i,k)=>{
   const a=W[i].reads.find(z=>z.k===k);assert(a);
   return W.map((v,j)=>({...v,reads:v.reads.map(r=>j===i&&r.k===k?
     {...r,h:1,v:rem(r.v+1,p)}:r)}));
 };
 const highReadProfile=os(s).map((o,i)=>mkProfile(s,o,i,()=>1,()=>1,()=>1));
 V=actualPair(highReadProfile,U,H,s,p);
 const x=V[0].reads.find(a=>a.k.startsWith("U:")&&V[1].reads.some(b=>a.k===b.k)).k;
 const y=V[0].reads.find(a=>a.k.startsWith("H:")&&V[1].reads.some(b=>a.k===b.k)).k;
 const z=V[0].reads.find(a=>a.k.startsWith("A:")).k;
 for(const [k,vs] of [[x,3],[y,3],[z,1]]){
   const W=mutate(V,0,k), Z=sub(W,vs);
   assert.equal(oracle(s,p,Z),false);assert.equal(predicted(s,p,Z).ok,false);badShared++;
 }
}
console.log(JSON.stringify({rowChecks,maskChecks,orbitMeasurements,overlapChecks,fullSectorChecks,literalSeams,rechartObstructions,generic,badShared,
  pairwiseCases,profileChecks,witnessed,primes:[2,3]}));
