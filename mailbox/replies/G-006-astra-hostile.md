# G-006 — Independent hostile replay: three mixed-depth two-arm views

**One granted family, independent adverse pass.** [Exact grant](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6c55f991b792c5a994bc59d97bee9cf02554edf1/mailbox/replies/G-006-three-carried-depth-views.md), grant commit `4402fcf02fea6ce963bd1638454a7098bd39852d`, main `dad0339a14e7056b0c835aac37230e88ed3b3c4a`. Work independently pinned before comparing with the construction lane. On the [published G-005 carrier and cap convention](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/dad0339a14e7056b0c835aac37230e88ed3b3c4a/research/astra63/B-003-G-005-mixed-depth-carrier.md), use actual named readings after coordinate drop of the fixed common compensation graph, not raw capped-coordinate reconstruction or strict support. This report is evidence for Boltzmann's disposition, not self-acceptance, a main integration, or a duplicate reservation.

## Deciding criterion and hostile distinction

Fix physical source \(s\) and its three outside arms. For view \(o\) use the literal \(B_s=+,B_o=-\); it retains source \(s\) and both other arms. Let \(u_1,\ldots,u_6\) be the actual copy-zero-tag coordinates (two per arm). The same \(u_i\) is copied to its original source and all three lows of that descriptor on the common compensation graph; highs are independent. Every retained source-resolved aggregate is \(A=\sum_i u_i\), and every visible arm has exactly its own two copy-zero lows. Depth \(e\) means a residue modulo \(p^e\); \(e=0\) carries no constraint.

First compare all repeated readings of a genuine individual tag/high for agreement modulo the shallower depth. Likewise compare all reported copies of **source-resolved** \(A\), even at different endpoint words, because they are literally equal on the underlying graph. Failure of those checks already prevents joint lift. Passing them gives one residue \(r_i\bmod p^{d_i}\) per low tag, where \(d_i\) is the deepest depth at which that tag was actually supplied (0 if absent); one residue \(r_A\bmod p^a\) at the deepest actually supplied \(A\); and independent appropriate high residues. The depth selection does not promote a physical endpoint, and the proof does not read a new deep value from shallow readings.

For ANY nonempty subset of the views its exact integral lift criterion is
\[
  \Delta=r_A-\sum_i r_i\equiv0 \pmod{p^\delta},
  \qquad \delta=\min(a,d_1,\ldots,d_6).
\]
Indeed the possible changes of the witnessed sum form \(\sum_i p^{d_i}\mathbb Z\); the allowed change of its required total contributes \(p^a\mathbb Z\). Their sum is \(p^\delta\mathbb Z\). For sufficiency choose the strongest read representatives and adjust a weakest actual tag by the difference if \(a>\delta\). If \(a=\delta\), their sum already agrees with the total at its required depth. Highs lift separately. This proves an integer lift on the **original descriptor graph**, not in a renamed observation space.

Compute \(\delta_{ij}\) on each pair of views and \(\delta_2=\max_{i<j}\delta_{ij}\); compute \(\delta_3\) on all three. Pairwise **existence of common lifts** forces all the individual compatibility checks and precisely the weaker condition \(\Delta=0\bmod p^{\delta_2}\), using the deepest triple representatives and reducing them when needed. The missing residue is exactly the class of \(\Delta\) in \(p^{\delta_2}\mathbb Z/p^{\delta_3}\mathbb Z\). Every such deficit can occur (zero low/high readings; set the shared total to that deficit). Thus the cap profile alone ensures pairwise implies triple for all readings iff \(\delta_2=\delta_3\).

- **Single physical cap at each shared mark:** both views that contain a tag see it at the same depth. Each pair covers all six tags and hence retains all strongest individual depths; choose a pair containing a deepest actual aggregate reading. It follows that \(\delta_2=\delta_3\). Different physical endpoints may still carry different depths for the repeated aggregate. Merely agreeing on overlaps does **not** substitute for each pair having a common lift. With all visible low tags zero at depth 1 and every A copy \(1\bmod p\) at depth 1, each view alone lifts through its omitted arm and the overlaps agree, but a pair already covers all low tags and cannot lift.
- **Separate per-view clipping:** at source 0 use the views omitting arms \(1,2,3\) in that order. Give both actual tags of arm 2 depth \(h+1\) in view 1 only, arm 3 in view 2 only, and arm 1 in view 3 only; the other visible low tags have depth \(h\). Put the actual source \(A\) at depth \(h+1\) in each view, other aggregate copies at depth \(h\); require \(A=\pm p^h\) and all tags and highs zero at their own caps. A pair misses the deep observation of one arm. One actual tagged coefficient \(\pm p^h\) in that arm, copied to source/all three lows as required, realizes both views. The triple forces all six tags zero modulo \(p^{h+1}\) and is impossible. This is the same signed integral construction at every prime, not a prime-dependent change of physical marks. \(h=0\) is the smallest depth-zero seam; \(h=1\) uses only positive depths and maximum depth 2, the smallest possible positive-depth obstruction (all-depth-1 profiles cannot fail). Neither is G-001's earlier three *single-arm* report obstruction.

## Actual rechart and all source sectors

Transport physical site names by a genuine permutation; each descriptor, matching, row side, copy-zero tag, source endpoint and depth goes with its own label. The deepest residue conditions and \(\Delta\) are relabelled, not changed numerically. In particular \((0\ 1)\) carries the hostile readings to the genuine destination source/masks; the same feasible pairs and infeasible triple persist, and two laps restore all names and data. Nothing is asserted for independently frozen caps.

The same three fixed masks can be used on all 168 physical rows, **without independent recoding**, if the existing source resolution is retained. The sector \(t=s\) is the two-arm calculation above. For \(t\ne s\) its singleton is always absent and only the edge \(\{s,t\}\) can survive: the view omitting \(t\) sees no row of that sector, the other two see that one arm. The other four low tags of sector \(t\) are entirely unread, so one actual such coefficient fills the source-resolved aggregate once the shared unary readings agree. Highs remain independent and the different source sectors are a direct sum of the same original module. This is not a conclusion for an unlabelled aggregate which combines two sources on a shared edge: such an aggregate need not determine either source-resolved summand. Nor does it assert strict-support gluing, a comparison after intersecting unrelated chart cuts, Frobenius or real-grade compatibility.

## Exact independent replay

Node v24.24.0, status 0. Extract the single JavaScript block below to a scratch file and run `node`. Expected output:
```text
{"rowChecks":4032,"maskChecks":326592,"orbitMeasurements":10944,"overlapChecks":5760,"fullSectorChecks":48,"literalSeams":336,"rechartObstructions":224,"generic":7168,"badShared":768,"pairwiseCases":918,"profileChecks":1024,"witnessed":7280,"primes":[2,3]}
```
The finite oracle does NOT use the deficit formula: it enumerates residues allowed by every repeated read of each native descriptor/high, propagates the actual sums as a finite additive convolution, reconstructs actual integral representatives, and checks their literal named readouts. It tests all singleton/pair/triple patterns in the signed minimal controls and deterministic mixed profiles, including distinct clipping with caps 0 through 3. It tests malformed same-tag, high and repeated-total overlap claims. The physical replay uses every \(\mathfrak S_4\) rechart and literal mask incidence; the explicit signed obstruction also uses a genuine source-moving rechart twice. The short integral argument above proves the unbounded-depth, all-prime conclusion; the replay is not a universal proof or Lean evidence.

```javascript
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

```
