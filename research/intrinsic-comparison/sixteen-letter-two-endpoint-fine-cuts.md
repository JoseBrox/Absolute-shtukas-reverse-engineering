# Two simultaneous fine cuts at both endpoints of an original face

This refines the [one-cut comparison](sixteen-letter-two-endpoint-fine-cut.md) on the original finite face. This refines the same m=6, L=2 face, g=7/5 input and private samples, numerical P,C cutoffs, partner levels, and unconditional cycle ρ=(234). No change of atlas between the two tested cutoffs and no full histogram claim.

## 1. Smallest successor, exact endpoint cells

Retain t_H=5c/2 and add t_M=7c/4, c=√(log 2/2). At t_H the original native root upper is b0 only. At t_M it is b0,b1,b5. Exact occupied positive root cells are therefore H={b0}, M={b1,b5}, L={all a,b2,b4}; b3 occupies the old negative N cell. Proof: original scores are c(g+t(j)) on b_j and cg for a; t(j)=(√2,1/√2,−1/√2,−√2,−1/√2,1/√2). Both partner masks also agree with the original native source tag by tag, using the previously installed literal partner open bands: upper at t_H contains just b3; upper at t_M contains b2,b3,b4. No tie at either declared threshold.

No quotient or section on the literally frozen two-positive installation realizes these two genuine source root partitions: b1,b5 (middle only) and a0 (neither) share its old lower-positive root address, and b0 is in both. The minimal successor has three positive root levels and the old negative level. Refine the previous lower-positive root into L and M once, putting just b1,b5 on the new middle root slot, with no alteration of partners. Choose an available actual midpoint-quantile slot between 7c/4 and 5c/2, e.g. (2c,9c/4), and keep previous r_L if it lies below t_M (as in the prior explicit installation, r_L∈(6c/5,8c/5)); otherwise keep whichever of the two new cells contains it and choose a new slot in the other cell. Previous r_H,r_N remain. Required sign-cell assignments are pairwise distinct and extend to one common original CP123 sign-grid installation exactly as before. Use it for both cutoffs on all six edges. This is a declared refinement of the older collapsed installation, not the assertion that its old fixed full bijection can be left literally unchanged after splitting addresses. The forgetful map r_M↦r_L is addressed below.

On W''=Z{r_L,r_M,r_H,r_N}⊗K³ the actual pair P consists of
  u0=b0^H−a0^L, v0=(b2+a0−a5)^L;
the added C vectors are
  u1=b1^M−a1^L, u5=b5^M−a5^L, v1=(a1−a0)^L+b3^N, v5=b1^M+(a5−a1)^L.
As before a5^L=v5−u1 belongs to C, so b5^M belongs to C as well. Keep P,C as these actual vectors, not their fine-cell intersections.

## 2. Rank-nine minimum and the fixed-region identity

The q9 literal section preserves all these marks, both fine cuts and complements at each endpoint, both old signs, and the unchanged cycle. It uses exactly the prior coordinate deletion of a2,a3,a4, just on a larger literal root carrier. The q8 tensor section still preserves all actual marks (a5-terms as before), both root cuts and the high partner cut, but cannot preserve the middle partner cut, even replaced by an arbitrary global section. Indeed on a selected active leg project only the other two spectators. P is injective after q8; literal partner-negative b0 has no active bad correction, so u0 forces a0^L fixed, and v0 forces the active b2^L→b2^L−a5^L. Middle partner upper contains b2 and not a5, giving a unit wrong-side read. This argument works for each spectator coefficient, any prime and depth, and any primitive kernel in the old bad space containing a5. If a5 survives, C is injective after quotient; u0, v5−u1 and the positive component of v1 force independent primitive a0,a1,a5, hence at least rank9 when all six b survive. This establishes minimality in the named partner quotient class.

General boundary on the fixed source fiber: positive root refinements require x=t/c ∈ (g−1/√2,g+√2] (closed upper). In (g−1/√2,g] the source root separates b2 from a5, and in (g,g+1/√2] the source partner separates them. A q8 fine-compatible exact installation can only use (g+1/√2,g+√2], where the occupied root fine partition is always H={b0} vs all other marks, and the partner fine partition is always {b3} vs all other marks. Testing distinct numbers inside that interval is not a second genuine root refinement. The actual literal slots must still match each chosen cutoff's source sides; the old high band guarantees those matches on its entire interior and endpoints. Thus two distinct root fine partitions require rank nine in this class when the very same two numerical thresholds must also be carried at the partner endpoint. Requiring two root cuts alone does not force rank nine. Threshold 7c/4 is an interior separating countertest, not a tie convention artifact.

## 3. Sharp q8 middle-partner seam (root projectors kept exact)

Assume S is an arbitrary product-q8 section preserving all P_j,C_j, old literal signs and both new ROOT projectors, but omit the middle partner projectors to measure their commutator. Then S splits across the four actual root levels. For each tested active leg j, read the coefficient a5 there, applying q8 to the other two spectators, in SΠ̄_j−Π_jS, where Π_j is the middle partner upper (b2 lies in it, a5 does not). For root L this read on active v'=b2+a0 or b2 is −identity on all spectators. A spectator v' in any other leg is preserved as the raw v0 line in both commutator terms, since P intersected with root L is exactly Zv0. This observation ensures the whole L stack unit triangular minor in the quotient basis that replaces b2 with v' (same first-distinguished-address argument as preceding CP123 proof).

The mandatory extra root reads follow by actual marked transfers (all evaluated on the *same* S):
- H: for each other leg k, the positive crossing u0 relates S_H(b0_k y) in the exact b0 line to S_L(a0_k y). Extract T_H(y) by a0*−b2* on slot k, which sends a0 to 1, kills v0 and factors through q8.
- N: v1 relates S_N(b3_k y) in the exact b3 line to S_L((a1−a0)_k y). The H,M components of this C input are absent; the only additional pure L directions are v0,a5. Extract T_N(y) by a1* on k, which kills them and factors through q8.
- M: C∩M is Z b5^M. For input u1, its M output has b1_k coefficient T_1(y) and possible b5_k coefficient T_5(y), with no other active coordinate. Extract T_1 by a1* on S_L(a1_k y); it kills the pure L directions v0,a5 and factors through q8. In particular S_M(b5_k y) stays in the exact b5 line. The b5 component of S_M(b1_k y) is not presumed zero.

These identities give unit opposite read whenever another spectator carries b0 on H, b1 on M or b3 on N, using that very spectator label as part of the read. For one leg each such group has 8²−7²=15 independent addresses; in a group with two designated spectators choose either. More completely, the full partial-stack bound below certifies that these one-leg witnesses together are primitive. A section simultaneously attaining all counts takes corrected tensor s on all L words, on H words containing b0, on M words containing b1, on N words containing b3, and literal tensor s0 on the remaining words in each root level. Gates refer to the ordinary quotient coordinate basis. It preserves all marks: exactly the H/M/N tags requiring a matched corrected spectator in u0/u1/v1 trigger the gate; b5^M alone belongs to C, and no trigger is needed for it. It also preserves both root cuts, literal zero signs, high partner and the unconditional rotation. The only omitted condition is the genuinely separating middle partner cut.

### Universal simultaneous lower (not a sum of per-leg ranks)

Stack any set of m selected separating legs, with m=1,2,3. On L choose witness quotient words with v' in at least one selected leg, and read the first such leg's a5 with prescribed spectator addresses. Off-diagonal below-diagonal forcing ordered by v'-support size is as before: spectator v' stays v', and equal support gives exact active read −identity. On H,N additionally require the corresponding distinguished b0 or b3 anywhere. Those factors cannot disappear; when present they carry every other spectator v' as v0 through the transfer (commutator active in a different leg). If active input is the distinguished b0/b3, the a5 read is zero. Same support-size triangular proof gives their separate unit minors. All root levels are independent because S preserves root projectors.

For M choose words with a selected v' and some b1, take first selected v', and read the precise other two addresses after q8. Use basis v' in place of b2, and order words by increasing total grade with tag grades v',b5=0, b1=1, all others=2. Within grade use increasing negative number of {b1,b5} occurrences. The diagonal is minus one. For an input y in the selected column list:
1. If its active coordinate is b1 or b5, C excludes active a5 on M, so the read vanishes.
2. If its active coordinate is neither those nor v', the two spectators necessarily include one v' and one b1. Keeping b1 at that slot forces v' to survive the other slot by transfer (extract b1 by a1* and use the exact L spectator P property); replacing b1 by b5 can only contribute to a selected row if the other spectator becomes b1. Each outcome is strictly lower grade than y.
3. If its active coordinate is v', then whenever any original spectator b1 is retained at that slot, extracting it gives the exact active wrong-side read −identity on the remaining spectator. A nonzero off-diagonal entry therefore replaces the sole original b1 by b5 and must create b1 in the other slot. (If both originals were b1, replacing both leaves no witness b1.) The other input slot cannot be b5 since its line is preserved. If it is of grade 2, the grade strictly drops. If it is v', total grade ties but the number of {b1,b5} slots increases, strictly decreasing the secondary key. In all cases the same properties apply to both commutator terms, since fine operators act only on the active leg. Also π(v')=b2 by the exact installed middle cut; its opposite read after projection remains −identity. Thus the selected square block is triangular with unit diagonal over Z, and also for an admissible section first supplied over a residue depth.

The L block count is Q_m=8³−7^m·8^(3−m); each H,M,N count is Q_m−(7³−6^m·7^(3−m)), as it also requires one marked spectator label somewhere. The resulting exact minima are 109,207,295 for m=1,2,3. The displayed gated section attains them; choose the first active corrected b2 and read a5 with q on spectators, in the ordinary coordinate basis, for the matching exact upper bound. These are unit factors (each contributes depth d at every prime). Any perturbation zero modulo the maximal ideal leaves these unit minors intact; this does not assert invariance under arbitrary nilpotent matrices. This theorem concerns a root-fine-preserving section tested at the omitted middle PARTNER cut, not simultaneous satisfaction of all cuts by q8.


## 4. Same mixed row, quotient defect and unchanged reduction arrows

At the high cutoff collapse r_M to r_L and keep r_L,r_H,r_N otherwise, with identity on the partner tags. This is a primitive ambient surjection, an isomorphism on the active source face, takes every displayed actual P,C generator to the named predecessor generator, commutes with the literal cycle, q8 and q9, the unchanged tensor sections and the OLD high cut. It does not commute with the newly internal middle root projector, as expected for a refinement-forgetting map. With the section used only for the sharp seam bound (the gated section), no equality of gated sections across this collapse is asserted; the canonical tensor sections give equality.

On this four-root carrier retain precisely the mixed row P_1+C_2+2P_3 with K on inactive spectators. The exact primitive unit ranks U (first two unweighted inputs), V (all three unweighted inputs) are:
  raw n=12: rank U=1128, rank V=1377;
  q8 n=8: rank U=440, rank V=549;
  q9 n=9: rank U=630, rank V=762.
The following standalone sparse integer replay performs only unit pivots on the actual literal columns for U,V and aborts unless the whole residual is zero. Unit Gaussian row/column elimination gives an exact integral Smith certificate. In this example its coefficients never exceed 1 in absolute value. No claim based on ranks at finitely many primes is used. Because U,V are primitive in the same ambient and U⊂V, the row U+2V has positive Smith values 1 of multiplicity rank U and 2 of multiplicity rank V−rank U. Thus (one,two,unused) is:
  raw (1128,249,5535); q8 (440,109,1499); q9 (630,132,2154).
The actual q8 vertical profile is (688,140,4036); the actual q9 vertical is (498,117,3381). Indeed the primitive quotient is split by the displayed sections (ignore the missing middle partner projector for q8); each section takes each marked image into its original row summand, including scalar 2. Hence I=S(qI)⊕(I∩ker q) in the corresponding ambient direct sum, with precisely the listed complementary factors. This proves an arithmetic statement about the same marks, not the matching of any modified row.

The three corresponding old high-only profiles are raw (1104,225,3855), q8 (424,93,1019), q9 (612,114,1461). Collapse maps both U and V onto the predecessor primitive U,V exactly, because it maps each actual unweighted input onto its predecessor. In a DVR at depth d, e=v_π(2), (U+2V)∩π^dW = π^dU+π^max(d,e)V in a basis adapted to the two primitive lattices. The two sides therefore map onto the corresponding predecessor intersection and there is no hidden base-change obstruction on the literal collapse kernel (take any image vanishing mod π^d and subtract a divisible actual row lift). The three actual collapse-vertical lengths are exactly 24[d+(d−e)_+],16[d+(d−e)_+],18[d+(d−e)_+] for raw/q8/q9, respectively. All reductions use the actual weights.

### Standalone sparse arithmetic replay
```js
const A=x=>{if(!x)throw Error("unit elimination failed")};
const tags=["a0","a1","b0","b1","b2","b3","b4","b5","a5","a2","a3","a4"];
const rt={L:0,M:1,H:2,N:3};
const m=(root,tag,c=1)=>[rt[root],tag,c];
const P=[[m("H","b0"),m("L","a0",-1)],
 [m("L","b2"),m("L","a0"),m("L","a5",-1)]];
const C=[...P,[m("M","b1"),m("L","a1",-1)],
 [m("M","b5"),m("L","a5",-1)],[m("L","a1"),m("L","a0",-1),m("N","b3")],
 [m("M","b1"),m("L","a5"),m("L","a1",-1)]];
function make(n,legs){
 const cols=[],N=n**3;
 for(let j=0;j<legs;j++)for(let a=0;a<n;a++)for(let b=0;b<n;b++)
 for(let v of(j===1?C:P)){
  const z=new Map();
  for(let[r,t,c]of v){
   const ti=tags.indexOf(t);if(ti>=n)continue;
   const w=[a,b];w.splice(j,0,ti);
   const p=r*N+w[0]*n*n+w[1]*n+w[2], nc=(z.get(p)||0)+c;
   if(nc===0)z.delete(p);else z.set(p,nc);
  }
  cols.push(z);
 }
 return [cols,4*N];
}
function rankOnlyUnits([cols,nr]){
 const R=Array.from({length:nr},()=>new Set()),q=[];
 function set(i,j,x){
  A(Number.isSafeInteger(x)&&Math.abs(x)<=1);
  if(!x){cols[j].delete(i);R[i].delete(j);return}
  cols[j].set(i,x);R[i].add(j);q.push([i,j]);
 }
 for(let j=0;j<cols.length;j++)for(let [i,x] of cols[j])set(i,j,x);
 let rank=0;
 while(q.length){
  const [i,j]=q.pop(),p=cols[j].get(i);if(!p)continue;
  for(let k of Array.from(R[i]))if(k!==j){
   const b=cols[k].get(i)*p;
   for(let [r,c] of cols[j])set(r,k,(cols[k].get(r)||0)-b*c);
  }
  for(let r of cols[j].keys())R[r].delete(j);
  cols[j].clear();rank++;
 }
 A(cols.every(c=>c.size===0));
 return rank;
}
const want=[[1128,1377],[440,549],[630,762]];
let j=0;
for(let n of [12,8,9]){
 const u=rankOnlyUnits(make(n,2)),v=rankOnlyUnits(make(n,3));
 A(want[j][0]===u&&want[j++][1]===v);
 text({n,u,v,weighted:[u,v-u,4*n**3-v]});
}
```


**Root-only distinction and next discrete boundary.** If the new cutoff is imposed ONLY on the root, while the partner is still tested just at its original high cutoff, q8 succeeds on this four-root successor. The minimum-rank-nine claim is for both endpoint readings at the same two declared thresholds. As an immediate future placement observation, the additional original positive root partition at t=c can be represented simultaneously by a fourth positive root slot (split off b2,b4 below c, keep a's in the previous L slot); literal q9 continues to preserve all three chosen endpoint masks. This records the three distinct positive source cutoff patterns using the three specified thresholds. It does not assert a frozen quantile coordinate can represent every numerical cutoff between the chosen thresholds.
