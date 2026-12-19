# G-006 — Exactly what pairwise mixed-depth lifting misses on the native CP391 carrier

Construction pass for Boltzmann; not self-accepted. Work started from Astra outbox `5f09380f30ee67caea245e272ccb7ca9e50490ee`. Grant commit 4402fcf02fea6ce963bd1638454a7098bd39852d, grant display pin 6c55f991b792c5a994bc59d97bee9cf02554edf1, grant blob c1d8523390f6906381bc565e74dc4cfca6cde85e. Main dad0339a14e7056b0c835aac37230e88ed3b3c4a. Dependencies at that main: CP391 common-active-filtered-comparison blob 247230f2e7e9496941078fd22cf6ddfcd78756f5; G‑001 B‑001-tagged-compensation-triple blob 15df523f2a12c53287b4bfe8832750395cbeebc7; G‑003 B‑002-carried-frozen-G003 blob b27229c2ec1eca3740bfe89b7c506901c854ee6d; accepted G‑005 B‑003-G‑005-mixed-depth-carrier blob 5be6de6d5d06dd4fad1d2e23b11b92fd928eb46f.

## Same native object, marks and masks

Work on the common compensation intersection of the actual 168-coordinate support. In each descriptor, its source and three lows share one coefficient; all actual high rows are independent. There are four direct integral source sectors (no change to physical coordinates). In the source-0 sector the six coefficient labels are the native tags 0123,0132,0213,0231,0312,0321. Write $u_t$ for these coefficients, and $A=\sum_tu_t$. For $i=1,2,3$ the literal word mask $V_i$ has B0=+, Bi=−. It drops arm $i$ and retains the source word and two other target words. For the source-0 named record, every retained physical source or source-resolved endpoint aggregate is the **same six-term integer** $A$; it is not the sum of the two copy-zero lows. The named observer also reads the four actual copy-zero tags and 12 actual highs on its two retained arms. These are coordinate drops followed by named readings, not strict support. In strict support, all low/source diagonals die because each mask omits a word of their star. No low or source cap is increased to create a claimed literal output.

At a fixed prime $p$, each prescribed depth $h$ means reduction modulo $p^h$, where $h=0$ is the unique zero-depth residue. A single physical profile assigns one common cap whenever the **same labeled mark** is read twice; different aggregate word labels can still have different caps. Separate per-view clipping does not impose that equality. Records come from the named integral readings followed by clipping. If a concrete interface starts by clipping raw physical rows, G‑005’s separately checked mark-descending conditions are required first.

## Complete lift criterion

Given a nonempty subfamily $I$ of the three named views, reconcile all reported residues of each literal tag and high at their smaller overlapping depths. Reconcile all reported $A$ values on their common lower digits, even when coming from different physical aggregate words: they agree because the native sum is the same. In both operations, pairwise agreement gives one residue at the maximum available depth, with no transfer of this depth back to a shallower physical read. For this subfamily write:

- $a_I$ for the maximum cap of all its actual source-0 aggregate readings;
- $e_{I,t}$ for the maximum cap of its actual readings of tag $t$, or zero if none;
- $d_I=\min(a_I,\min_t e_{I,t})$.

After this reconciliation, let $\Delta_I=A_I-\sum_t u_{I,t}$, considered only modulo $p^{d_I}$. Missing or depth-zero entries have their unique representative modulo 1. **The records from $I$ have a common integral lift if and only if the stated reconciliation succeeds and $\Delta_I=0\bmod p^{d_I}$.**

Proof: choose integer representatives of the six merged tags and highs. The possible sums of the six tag representatives plus all their legal variations are precisely $\sum_tu_{I,t}+p^{\min_t e_{I,t}}\mathbb Z$: the shallowest tag is a unit pivot allowing every multiple. This progression meets $A_I+p^{a_I}\mathbb Z$ exactly under the stated congruence, and one integer change of that actual native tag realizes a common sum. Use the same coefficient for all four diagonal rows of each descriptor, with the chosen highs at their actual native rows. Necessity follows by reduction of any actual integral lift. Thus no completion is done on independent recoded carriers.

Now assume each pair actually lifts, e.g. by comparing in the exact G‑005 quotient for that pair, not by inspecting only literal common labels. Reconciliation for the triple follows because any two input entries are either in one realized view or in a pair that lifts. Put $D=d_{\{1,2,3\}}$ and $E=\max(d_{\{1,2\}},d_{\{1,3\}},d_{\{2,3\}})$. Every pair sees the same merged defect at its own lower depth, hence pair testing imposes exactly $\Delta=0\bmod p^E$. The only remaining obstruction is
$$
     \Delta/p^E\bmod p^{D-E},
$$
where $\Delta$ is computed from the reconciled records modulo $p^D$. In particular the quotient group of pairwise-liftable records by jointly-liftable records is the cyclic group $\mathbb Z/p^{D-E}\mathbb Z$. The map is surjective: take all tag/high residues zero and every aggregate to be the reduction of $j p^E$ at its own cap. This passes every pair and produces obstruction $j$. When $D=E$ the obstruction is trivial. Lowering profiles gives the unique actual restriction from the product of marked output residues. On the obstruction groups it sends $x$ to $p^{E-E'}x\bmod p^{D'-E'}$ (these expressions make sense since $D'\le D$ and $E'\le E$). This follows by reducing the same $\Delta$; it is not a map chosen independently of the marked diagrams.

### One shared cap suffices, with a sharp test for separate clipping

Every pair of masks covers all six source-0 tags. For one physical cap per mark, every pair therefore sees each tag to its full available depth. Choose a pair containing one view that attains the largest aggregate cap; then $d_I=D$. Consequently **pairwise compatibility is sufficient throughout that physical interface**, even with heterogeneous caps and cap zero. G‑001’s earlier obstruction uses one tag pair per view, not these two-arm masks, and is unaffected.

For a separate clipping profile there is an exact test without trial lifts. At each positive level $r\le D$ there are seven requirements: that $A$ and each of the six tags be observed to depth at least $r$. A given pair meets all seven iff omission of its third view removes no requirement. Thus every pair fails to detect level $r$ iff **each** view uniquely supports at least one of the seven requirements at that level. In particular this gives the exact threshold $E$ and shows that at least three requirements must have distinct sole supporters to allow a missing digit. Equal depths, or checking only the number of views or ranks, does not diagnose independent clipping at unequal depths.

### Smallest positive-depth exact failure, on the same integral source

Only depths 1 and 2 suffice (replace 1 and 2 by 0 and 1 for the cap-zero boundary). Write the lower depth as $h\in\{0,1\}$. Give the source aggregate in $V_1$ depth $h+1$ and all other aggregate reads depth $h$. For $t_1=0123,t_2=0132$ (arm 1), give $t_1$ depth $h+1$ only in $V_2$ and $t_2$ depth $h+1$ only in $V_3$ (the other visible copy is at depth $h$). These are the minimum three requirements with exclusive supporters. The other four tags have depth $h+1$ whenever seen, so each possesses a full merged digit but is never exclusively supported. Set all observed aggregates and highs zero, and all tags zero except $t_1=\pm p^h$ (at each of its actual caps separately). Then $D=h+1$, $E=h$ and the obstruction is $\mp1\bmod p$. The explicit integral pair lifts, with all other coefficients zero, are:
- $V_1,V_2$: $u_{t_1}=\pm p^h$, $u_{t_2}=\mp p^h$;
- $V_1,V_3$: the zero vector;
- $V_2,V_3$: $u_{t_1}=\pm p^h$, $u_{t_2}=0$ (aggregate $\pm p^h$ is zero at both caps).

These are actual native lifts, including the correct invisible foreign low coefficients at the retained endpoint words. No triple can lift because all six tags are known modulo $p^{h+1}$ and their sum is nonzero there, whereas the source aggregate in $V_1$ is zero. At an odd prime the signs differ, and at $p=2$ the last nonzero digit coincides, as expected. If all present marks have one identical positive cap and no cap-zero, no such obstruction is possible: every pair sees all six tags and sees the full aggregate cap. No prime is exceptional.

## Other source sectors, and actual carried rechart

For a sector with source $s\ne0$, the literal condition + at 0 excludes its source word and all target words except $\{0,s\}$. This target is retained in exactly the two views with omission index different from $s$. Both see the same one copy-zero pair, six actual highs and that sector’s source-resolved six-term aggregate. There are four wholly absent tags, so once overlapping copies reconcile the aggregate is always fixable by one unobserved integer tag. A zero view imposes nothing. This proves pairwise sufficiency on all three peripheral source sectors for either cap interface. Because source-resolved marks do not mix the original four sectors, the fixed source-0 obstruction is also the exact whole-carrier obstruction for **these masks** and source-resolved marks; the direct sum comes from actual descriptor rows rather than four imposed recodings.

The repeated-aggregate calculation specifically needs source resolution. If one instead deliberately reports the sum of the two endpoint-resolved aggregates at a target word, that word reports $A_0+A_s$, not $A_0$. Under exactly these masks each peripheral $A_s$ is unconstrained once its pair tags are fixed, so, after reconciling repeated readings of a common target word, it can realize any merged target total for a chosen $A_0$. In that alternative precisely defined observer the same lift criterion has the **source-word readings only** as the aggregate caps for center $A_0$. This explains which bound would be wrong if one silently dropped source resolution. It does not identify this variant with G‑001/G‑005.

The physical rechart $(0\ 2)(1\ 3)$ carries a native ordered descriptor, matching, low/high side and word to their actual transported labels. It moves the center 0 to 2, sends each literal view to the corresponding signed-bit mask at the image of its omitted arm, and preserves each genuine tag and source-resolved incidence. With profiles attached to the transported physical/observer labels, $d_I$, $\Delta\bmod p^{d_I}$ and the precise obstruction transport unchanged. Both operations are induced on integral representatives; restriction and transport commute. This is not a claim for a frozen label set. It also says nothing about identifying the four calibrated real grades or a projective/field/monic Frobenius comparison.

Provisional grade recommendation: substantial at this scope, one family including the independent hostile pass. The open foundation is a comparison that authenticates global graded arithmetic and matched physical/recharted operations beyond this additive compensation intersection. No claim that this alone closes B‑003 in full.

## Exact replay

Save the following JavaScript block as `check_G006_native_three_depth.js` and run `node check_G006_native_three_depth.js`. It enumerates literal row incidences from ordered descriptors, generates all actual six-tag inputs in each tested residue ring, and constructs the true pair/triple image sets independently of the congruence. It then tests all merged candidate aggregate/tag readings under each selected profile. The cases use p=2 at depths 1,2 and p=3 at depth 1, with exact signed pair witnesses also at depth 2 for p=3 and p=5. These are tests of the proof, not a proof over all primes. High coefficients are an independent coordinate block as proved above; their actual incidence and carry, not all high residue vectors, are exercised.

Output: `{"physicalRows":168,"sectorIncidences":12,"carriedMaskRows":504,"transportedMarks":111,"profiles":363,"cases":188419,"pairChecks":565257,"jointChecks":188419,"rechartChecks":188419,"nonlift":23028,"signedPairViewChecks":72}`.

```js
"use strict";
// G-006. Literal CP391 incidences; direct finite images; no split formula in oracle.
const ok=(b,m)=>{if(!b)throw Error(m);};
const perms=x=>x.length?x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(t=>[v,...t])):[[]];
const D=perms([0,1,2,3]), mates=[[1,0,3,2],[2,3,0,1],[3,2,1,0]];
const R=D.flatMap(d=>[{d,w:1<<d[0],side:"x"},...mates.flatMap(m=>["l","h"].map(side=>({d,w:(1<<d[0])|(1<<m[d[0]]),side,tag:side==="l"&&d[1]===m[d[0]]})))]);
const ids=D.filter(d=>d[0]===0).map(d=>d.join(""));
const key=r=>r.d.join("")+":"+r.w+":"+r.side, seen=new Map(R.map(r=>[key(r),r]));
const keep=(r,s,i)=>!!(r.w&(1<<s))&&!(r.w&(1<<i));
const g=[2,3,0,1], wg=w=>g.reduce((z,j,i)=>z+(((w>>i)&1)<<j),0);
const names=(s,i,sector)=>{
 const agg=new Map(), tags=new Map(),high=[];
 for(const r of R)if(keep(r,s,i)&&r.d[0]===sector){
  const u=r.d.join("");
  if(r.side==="h"){high.push(key(r));continue;}
  if(!agg.has(r.w))agg.set(r.w,[]);agg.get(r.w).push(u);
  if(r.tag)tags.set(u,r.w);
 }
 return {agg,tags,high};
};
ok(seen.size===168,"native row identities");
let incidence=0,permuted=0;
for(const r of R){
 const t=seen.get(key({d:r.d.map(i=>g[i]),w:wg(r.w),side:r.side}));
 ok(t&&t.tag===r.tag,"same native rows and tags");
 for(const i of [1,2,3]){ok(keep(r,0,i)===keep(t,g[0],g[i]),"carried mask");++permuted;}
}
for(const i of [1,2,3])for(let s=0;s<4;s++){
 const o=names(0,i,s);
 ok(o.agg.size===(s===0?3:s===i?0:1),"aggregate incidence");
 ok(o.tags.size===(s===0?4:s===i?0:2),"tag incidence");
 ok(o.high.length===(s===0?12:s===i?0:6),"high incidence");
 for(const row of o.agg.values())ok(row.length===6&&new Set(row).size===6,"full six terms per source endpoint");
 for(const [t,w] of o.tags)ok(w===((1<<s)|(1<<+t[1])),"actual copy-zero arm");
 ++incidence;
}
const V=[1,2,3].map(i=>names(0,i,0)), Vp=[1,2,3].map(i=>names(g[0],g[i],g[0]));
const name0=(s,i)=>[...V[i].agg.keys()].sort((a,b)=>a-b);
const tname=id=>id.split("").map(x=>g[+x]).join("");
let transportedMarks=0;
for(let i=0;i<3;i++)for(let ss=0;ss<4;ss++){
 const x=names(0,i+1,ss),y=names(g[0],g[i+1],g[ss]);
 for(const [w,row] of x.agg){ok(row.map(tname).sort().join()===y.agg.get(wg(w)).slice().sort().join(),"actual carried endpoint summands");++transportedMarks;}
 for(const [id,w] of x.tags){ok(y.tags.get(tname(id))===wg(w),"actual carried tag");++transportedMarks;}
 for(const h of x.high){const r=seen.get(h);ok(y.high.includes(key({d:r.d.map(j=>g[j]),w:wg(r.w),side:r.side})),"actual carried named high");++transportedMarks;}
}
const readA=(A,u,p,P,i,carried=false)=>{
 const v=carried?Vp[i]:V[i], out=[[],[]], tr=id=>carried?id.split("").map(x=>g[+x]).join(""):id;
 // Preserve physical label order from the original profile when comparing.
 for(const w of name0(0,i)){
  const w2=carried?wg(w):w;ok(v.agg.has(w2),"aggregate owner");
  const aa=A%(p**P[i].a[w]);out[0].push(aa);
 }
 for(let j=0;j<6;j++)if(v.tags.has(tr(ids[j])))out[1].push(u[j]%(p**P[i].t[j]));
 return out.flat().join(",");
};
const realA=(u,M)=>{
 const row=[...M.agg.values()][0];
 return row.reduce((z,id)=>z+u[ids.indexOf(id)],0);
};
const random=(i,j,n)=>{let x=(i*1009+j*12889+19477)>>>0;x ^= x<<13;x^=x>>>17;x^=x<<5;return (x>>>0)%n;};
function profile(h,L,same=false){
 return V.map((v,i)=>({a:Object.fromEntries([...v.agg.keys()].map(w=>[w,random(h,(same?0:i*50)+w,L+1)])),t:ids.map((x,j)=>v.tags.has(x)?random(h,(same?0:i*50)+j+300,L+1):0)}));
}
function smallest(low){
 const P=V.map((v,i)=>({a:Object.fromEntries([...v.agg.keys()].map(w=>[w,low+(i===0&&w===1?1:0)])),t:ids.map((x,j)=>v.tags.has(x)?low+((i===1&&j===0)||(i===2&&j===1)||j>=2?1:0):0)}));
 return P;
}
const vec=(i,N,n)=>{const a=[];for(let j=0;j<n;j++){a.push(i%N);i=Math.floor(i/N);}return a;};
const subsets=[[0,1],[0,2],[1,2],[0,1,2]];
const sKey=(v,s)=>s.map(i=>v[i]).join("|");
function compare(p,L,P){
 const N=p**L, actual=subsets.map(()=>new Set());
 for(let i=0;i<N**6;i++){
  const u=vec(i,N,6),A=realA(u,V[0]),v=V.map((_,j)=>readA(A,u,p,P,j));
  for(let j=0;j<4;j++)actual[j].add(sKey(v,subsets[j]));
 }
 const a=s=>Math.max(...s.flatMap(i=>Object.values(P[i].a)));
 const ts=s=>ids.map((_,j)=>Math.max(...s.map(i=>P[i].t[j])));
 const dep=s=>Math.min(a(s),...ts(s));
 const d=dep(subsets[3]), e=Math.max(...subsets.slice(0,3).map(dep));
 const cut=ts(subsets[3]).map(x=>p**x);let misses=0,n=0,pairs=0,joint=0,recharts=0;
 for(let h=0;h<cut.reduce((a,b)=>a*b,1);h++){
  let h0=h;const u=cut.map(l=>{const x=h0%l;h0=Math.floor(h0/l);return x;});
  let S=u.reduce((a,b)=>a+b,0);
  for(let A=0;A<p**a(subsets[3]);A++){
   const v=V.map((_,j)=>readA(A,u,p,P,j)), carried=Vp.map((_,j)=>readA(A,u,p,P,j,true));
   ok(v.join("|")===carried.join("|"),"correct mark-carry on actual permuted incidence");++recharts;
   let all=true;
   for(let j=0;j<4;j++){
    const expected=(A-S)%(p**dep(subsets[j]))===0;
    const got=actual[j].has(sKey(v,subsets[j]));
    ok(expected===got,"direct image versus complete finite congruence");
    if(j<3){all&&=got;++pairs;}else{++joint;if(all&&!got)++misses;}
   }
   ++n;
  }
 }
 if(e<d)ok(misses>0,"strict reprofiling lower");
 else ok(misses===0,"pairwise suffices exactly");
 return {n,pairs,joint,recharts,misses,d,e};
}
let profiles=0,cases=0,pairChecks=0,jointChecks=0,rechartChecks=0,nonlift=0;
function add(x){++profiles;cases+=x.n;pairChecks+=x.pairs;jointChecks+=x.joint;rechartChecks+=x.recharts;nonlift+=x.misses;}
for(const [p,L,num] of [[2,1,256],[3,1,64],[2,2,40]]){
 for(let h=1;h<=num;h++)add(compare(p,L,profile(h,L,h%2===0)));
 const k=compare(p,L,smallest(L-1));
 ok(k.d===L&&k.e===L-1,"sharp two-tag one-aggregate witness");
 add(k);
}
// Check all genuinely retained raw labels on one signed triple witness:
// pair lifts from the proof; witnesses are integer, hence lift at p=2,3,5.
let signed=0;
for(const p of [2,3,5])for(const lo of [0,1])for(const sign of [-1,1]){
 const P=smallest(lo),x=sign*(p**lo),u=[x,0,0,0,0,0];
 const wanted=V.map((_,j)=>readA(0,u.map(y=>(y+p**(lo+1))%(p**(lo+1))),p,P,j));
 const lifts=[[x,-x,0,0,0,0],[0,0,0,0,0,0],u];
 for(let k=0;k<3;k++){
  const z=lifts[k],N=p**(lo+1),red=y=>(y%N+N)%N;
  for(const j of subsets[k]){
   // All highs are zero in inputs and reported; strict support would kill all lows.
   ok(readA(red(realA(z,V[j])),z.map(red),p,P,j)===wanted[j],"same physical signed pair lift");
   ++signed;
  }
 }
}
console.log(JSON.stringify({physicalRows:R.length,sectorIncidences:incidence,carriedMaskRows:permuted,transportedMarks,profiles,cases,pairChecks,jointChecks,rechartChecks,nonlift,signedPairViewChecks:signed}));
```
