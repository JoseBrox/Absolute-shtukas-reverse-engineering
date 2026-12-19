# What the physical charts carry around a rooted cycle

The [native four-cell theorem](sixteen-letter-four-cell-native-complete.md) supplies two *rooted* carries of one source, using actual carried mixed reads on their respective inactive branches. It does not assert equality with a pure target D′ on an inactive branch, or descent to path-independent data at a pure edge. The following tests compute the actual discrepancies of those stronger demands. They do not obstruct path-indexed carried mixed reads or all joint constructions.

## 1. Pure-to-pure auxiliary overlap on the inactive branch

Use three independent physical sites a,b,c with balanced signs and independent uniform private registers. Let F be {D′_ab>0}, and G=τ_a^*{D′_ac>0} for the *pure* ac target. The actual τ_a interchanges the b,c physical score lists only on a>0, but exchanges private endpoint registers everywhere. In the existing architecture, for a pure edge, the third site is jointly independent of the actual edge sign/score flag data. The prescribed literal signed Y marginal of D′ has rank zero above 0 in --, and conditional upper rank 1/2 in either mixed cell in the continuous symmetric limit.

Thus F vanishes on H_ab. On a<0 the actual physical swap never changes either b or c signs, and independent register permutation is measure-preserving, so
  r(G ∩ H_ab)=r(D′_ac>0,a<0,b<0)
             =(1/2)r(D′_ac>0,a<0)=(1/2)(1/4)(1/2)=1/16.
Similarly G vanishes on {a<0,c<0}, where r(F)=1/16 by the true c spectator independence. The witnesses are disjoint, giving r(F Δ G)≥1/8. At finite equal symmetric magnitude grids of L uniform levels, the mixed conditional upper mass is p_L=(L−1)/(2L), so the lower bound is p_L/4=(1−1/L)/8. More generally the lower bound is p_mix/4 for the true common mixed-cell upper probability, no approximation. The H flags themselves have symmetric rank 1/4. Neither statement follows from merely knowing edgewise marginal laws; we use the actual disjoint spectator independence. Both concern *pure* target flags, not the valid path-carried mixed read.

## 2. Carry word and actual mark monodromy

For each root i, let τ_i be the involutive physical operation which interchanges the two nonroot score coordinates if the **current** i score is positive, while interchanging their private registers unconditionally. These are the actual chart maps. Traverse pure endpoint names ab→ac→bc→ab, so the first operation is τ_a, next τ_c, last τ_b. Set T=τ_b∘τ_c∘τ_a (pushforward composition; the pullback of a flag is evaluated by F∘T). Endpoint registers finish as (R_b,R_a,R_c). This register endpoint swap is a single fixed permutation. Physical score order after T is sign-dependent:

| Original signs (a,b,c), 1=+ | Final physical tuple |
|---|---|
| 000 | a,b,c |
| 100 | a,c,b |
| 010 | c,b,a |
| 110 | b,a,c |
| 001 | b,a,c |
| 101 | b,c,a |
| 011 | b,a,c |
| 111 | b,a,c |

In particular the literal ab H and Q flags are fixed, as is the unordered mixed union. The individual pure M1/M2 labels interchange on 101 and 011 only, with each pattern of mass 1/8. Each named mixed flag has symmetric rank distance 1/4 to its loop pullback. This is **not** explained away by a coherent single endpoint swap of all labels: applying the global swap M1↔M2 instead leaves disagreement on the other half of the mixed rows (100 and 010), also of rank 1/4. The actual transformation is a physical sign-conditional relabeling, and keeping it as such is a valid carry, not a contradiction.

The symmetric quarter score (U) is invariant around this loop: on Q the real two root indices only exchange and the literal sum is unchanged; off Q the score uses the common rule and symmetric edge register sum, unchanged by the final register permutation. Pure edgewise U equality alone therefore gives no D or four-label chart equality.

Let L_ab={a+b>0} be the zero-cut of the original literal mixed score, whether or not an auxiliary D′ is also provided. Here “mixed read” means the actual named pair after applying the prescribed carry word; it is not reset to pure ab at the loop endpoint. Comparing its pullback with one alleged common fixed mark for D_ab yields r(L_ab Δ T^*L_ab)=1/8 in the continuous independent symmetric fine-grid limit. Only patterns 100,010,101 contribute. Each replaces exactly one constituent by the independent third constituent of the same sign. Conditional on the sign pattern, the unchanged opposite magnitude and the two same-sign magnitudes are iid. The inequality changes precisely when the unchanged magnitude lies between the two others, of probability 1/3 without ties. In an exact common uniform symmetric L-level finite grid with strict zero cut, the probability of change in any such pattern is (L²−1)/(3L²): for fixed rank k the two Bernoulli comparisons are independent with probability k/L or (k−1)/L, and average 2p(1−p) over k=1,…,L gives this expression. The finite signed-rank discrepancy is therefore (1−L^−2)/8. A single global endpoint swap never changes a+b, so cannot clear this discrepancy.

This establishes nontrivial monodromy for the actual literal mark and individual mixed labels if one insists on identifying both paths with one unchanged pure endpoint chart. The usual path-indexed carry, which retains history in the actual transported literal Y and contexts, is fully consistent by pushforward; no reset was required by the accepted theorem. A symmetric edge-local *auxiliary* D′ could avoid this literal obstruction by ignoring actual mixed scores: on sign patterns 100 and 101, exact pure loop invariance for an edge-local score forces respectively independence of negative and positive fine scores at fixed private registers, by conditional independence of the compared endpoint copies. That restriction is not a no-go for arbitrary D′ kernels. It does not neutralize the separate literal flag discrepancy.


The [finite replay](sixteen-letter-overlap-rooted-cycle.js) checks the conditional permutation and strict zero-cut counts at several common magnitude grids. The exact counting proof applies to every such grid.
