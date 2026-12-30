# AP-007.34x8g: a finite overlap certificate for coefficient descent

This is a finite test on the unchanged carrier and its literal cuts, extending the [two-chain rank calculation](./ap34x8g-two-chain-generated-ranks.md). It uses the actual modular rank, not pairwise marginals substituted for actual joins. It is not a test for conjugation that relocates the physical cuts.

## Statement

Work in the finite part of the [source rank-module calculus](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/RankModule/Defs.lean#L41-L142). Use a finite roster of distinct actual cuts (U_p), ordered by inclusion, containing all leaf cuts and the ambient (M). Extra actual cuts, such as intersections, may be included. Write (L_p=Σ_{q<p}U_q) for the sum of strict predecessors and (J_p) for the sum of earlier cuts in any linear extension. Put (w_p=r(U_p)-r(L_p)), (e_p=r(U_p∩ J_p)-r(L_p)). Modularity gives
```
E:=Σ_p w_p-r(M)=Σ_p e_p ≥ 0.
```
Only the individual (e_p) depend on the ordering. In particular, (E=0) says each cut meets the sum of earlier cuts in exactly its strict-predecessor sum (rank faithfulness).

Flatten a finite positive-primitive equation as (B(D∩ker A)), where (D) is the direct sum of its literal input leaf slots, (A) imposes the equations, and (B) reads the output. Subterm witnesses can be carried as further input slots. At (p) let (I_p) be the ordinary coefficient span of the slots whose leaves contain (U_p), and set (V_p=(A,B)I_p, W_p=AI_p). Under coefficient conjugation fixing the literal cuts, the output rank changes by at most
```
Σ_p e_p · dim_K V_p.
```
Consequently (E=0) certifies rank invariance for every such term on the roster. Apply it also to the join and meet of two terms to exclude flipped equality and inclusion.

## Proof

For an inclusion-decreasing coefficient array (C_p), sum (C_p · U_p) in linear-extension order. The intersection of the term at (p) with the earlier sum contains (C_p · L_p), by monotonicity on strict predecessors. It lies inside (C_p · (U_p∩ J_p)): the earlier sum is in the slotwise (J_p), and a coefficient basis adapted to (C_p) gives the claimed intersection. This chooses a basis of a finite ordinary coefficient space, not a geometric complement. For (C_p=I_p), the sum is exactly (D), so the analogous sums for (V_p,W_p) are the joint and constraint images.

At step (p) denote the two intersections with their earlier sums by (P,Q), and the projection from the joint to the constraint image by (π). It sends (P) into (Q) and sends (V_p · L_p) onto (W_p · L_p). Define the excesses (α=r(P)-r(V_p · L_p)), (β=r(Q)-r(W_p · L_p)). On the resulting quotients the kernel of this projection has rank at most (e_p dim ker (π|_{V_p})) by the same adapted coefficient basis; the cokernel has rank at most (e_p dim W_p) by the overlap bound on (Q). Thus
```
-e_p dim W_p ≤ α-β ≤ e_p dim ker (π|_{V_p}).
```
The output rank is the joint-image rank minus the constraint-image rank, by rank-nullity for the very same witnesses. Its step increment is (w_p dim ker (π|_{V_p})-(α-β)). Conjugation keeps the ordinary dimensions and the actual cut ranks, so the possible increments lie in the same interval of width (e_p dim V_p). Sum those widths. This avoids counting the constraint dimension twice; the kernel and cokernel contributions cannot instead be replaced just by the ordinary local output kernel.

### Optimize the ordering

Write v_p = dim V_p. It decreases as cuts increase, so sorting by nonincreasing v_p, with ties broken by any linear extension, is permissible. If incomparable p and q are adjacent after an earlier sum J, placing either one second adds the same nonnegative amount δ to its overlap: this follows by applying modularity to r(J+U_p+U_q) in the two orders. Their other overlap terms and all later terms are unchanged. Placing the larger v first therefore never raises the bound. The minimum weighted bound can be computed without trying permutations: for each positive integer k let I_k be the lower ideal {p : v_p ≥ k}; add the excess Σ_{p∈I_k}w_p − r(J(I_k)) over these ideals. This is the weighted sum in the sorted order, by layering the integer weights and telescoping within each ideal.

## Why the ordinary output kernel is not enough

An ordinary rank example suffices. Over K=Q(a), a=√2, take the four fixed lines spanned by e₁, e₂, e₁+e₂, e₁+a e₂ in K², one in each slot. Set A=(1,1,1,1) and B=(0,1,2,b), where b=2a/(2a−1). Each local coefficient slot has zero kernel for the projection from its joint image, and the top cut activates no slot. Eliminating the first two unknowns in A=0 leaves the output matrix with rows (2,b) and (1,a(b−1)). Its determinant (2a−1)b−2a vanishes, and the matrix has rank one. Conjugate only the coefficients, keeping all four given lines fixed. Then b becomes 2a/(2a+1), the determinant becomes −4a/(2a+1), and the matrix has rank two. This tests the finite rank estimate, not the normalized-copy axioms of the Gaussian source.

## Geometric meaning of zero excess

For a lower ideal I in the cut roster write J(I) for the sum of its cuts. The map J always preserves joins. It preserves meets exactly when E=0. In that case choose an order with I first; telescoping gives r(J(I))=Σ_{p∈I}w_p. Modularity then gives r(J(I)∩J(H))=r(J(I∩H)) for every pair of ideals I,H, and rank faithfulness gives equality of the subobjects. Conversely, apply meet preservation to the earlier cuts in the chosen order and the principal ideal ↓p. This forces e_p=0. Thus the image of the join-ideal map is a distributive lattice when the certificate passes, with no choice of complements.

## The original mixed three-cut test

For the [published nonsplit half-cut example](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a31ff3a773d44fc865cf937eebadd71d25278c6a/research/foundations-rebuild/ap34x8e-quotient-monotonicity-on-a-fractional-block.md#L24-L28), write (P_a,P_b,P_c) for the literal half cuts with (c=a⊕ b). Each has rank (1/2), and each pair meet has rank (1/4). Let (s) be the rank of the three-way sum and (t) the rank of their triple meet. Using just the three leaves and (M) gives (E=3/2-s), which is at least (1/2). Including the pairwise and triple intersections gives the sharper exact defect
```
E = 3/4 + t − s
 =r(P_c∩(P_a+P_b))-r((P_c∩ P_a)+(P_c∩ P_b)).
```
Indeed the total increment weight through all intersections is (3/4-2t), and the three leaf increments add (3t); the top contributes (1-s). When (t=1/4) the three pairwise intersections coincide with the triple meet, and the same expression counts that cut just once. The result tests one literal distributive identity, not merely the nine one- and two-cut ranks. The displayed one- and two-cut ranks alone do not decide whether this roster passes. Even positive (E) only means that this sufficient certificate stops.

There is a specific reason not to infer three commuting projections from the pair splits. In the [literal partition-profile definition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Profile/Basic.lean#L16-L33), zero weights are active at coefficient thresholds t≤0. Thus the natural profile with weights (−1,0) in (a,b) reports partition b for −1<t≤0, while that in (a,c) reports c. Those partitions differ on the same physical words. The positive profile for a is shared, but this does not identify its chosen pairwise complements.

## A positive excess on the actual three-cut roster

The *full two-site* profile H, with weights (+1,+1), is the same literal profile in the three frames; likewise −H with (−1,−1). Both report the same full two-bit partition whenever the block is active, and the same outside-site readings at other levels. The [same-frame split and opposite laws](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/Laws.lean#L57-L69) and the [actual step split](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/Filtration/Split.lean#L99-L120) apply with those common marks. Common H bands can therefore be formed as actual intersections of lower cuts from H and opposite cuts from −H. The atomless one-site law removes endpoint differences. For any finite band partition, these form a direct sum of the carrier. Each P_i splits over the very same sum: in a chart containing its letter and H, the joint rank law shows that the ranks of its intersections with the bands add to r(P_i), and rank faithfulness gives equality. Therefore joins and meets of the three P_i split over the same bands. This uses a common opposite of H, not a common opposite of P_a, P_b or P_c.

By the [signed same-frame Gaussian grid calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/021f35d104066a2a38cf4b67dd5aedc7244d8f27/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md#L13-L16), in any pair chart the independent scores X,Y have variance log 2 and H=X+Y. Write u=Φ(H/√(2 log 2)), with Φ the standard normal distribution function, so u is uniform. Given H, the conditional law of X has mean H/2 and variance (log 2)/2, giving probability u for X≥0. Given H<0 both scores cannot be nonnegative; given H≥0 at least one must be nonnegative. Thus the individual cut density is u and the actual pair meet density is max(0,2u−1). These are rank integrals for each literal band in the corresponding pair chart, not assertions about a three-letter Gaussian law.

On the negative half, a band has three-way sum rank at least its pair sum rank and at most both the sum of its three cut ranks and its whole band rank. The triple intersection is zero. On the positive half the three-way sum fills the carrier band. The triple meet is contained in the pair meet, and its rank is at least the sum of two pair-meet ranks minus the single-cut rank containing both. The following bounds use only the displayed finite subdivisions (split the negative half at 1/3 and the positive half at 2/3):
```
1/2 + ∫₀^{1/2} 2u du ≤ s ≤ 1/2 + ∫₀^{1/2} min(3u,1) du,
∫_{1/2}^1 max(0,3u−2) du ≤ t ≤ ∫_{1/2}^1 (2u−1) du.
```
The finite cells themselves give the following exact checks:

| u interval | Band rank | Individual cut rank | Pair meet rank |
|---|---:|---:|---:|
| [0,1/3] | 1/3 | 1/18 | 0 |
| [1/3,1/2] | 1/6 | 5/72 | 0 |
| [1/2,2/3] | 1/6 | 7/72 | 1/36 |
| [2/3,1] | 1/3 | 5/18 | 2/9 |

Consequently 3/4 ≤ s ≤ 5/6 and 1/6 ≤ t ≤ 1/4. The meet-closed roster has 1/12 ≤ E ≤ 1/4 (and the bare roster has 2/3 ≤ E ≤ 3/4). The positive lower bound needs just the two literal bands u∈[1/3,1/2] and u∈[1/2,2/3], each contributing at least 1/24 to the defect. No mesh limit is needed. For the original published sum-kernel Z₀, rank-nullity now gives 2/3 ≤ r(Z₀) ≤ 3/4, improving the previous lower endpoint 1/2. This is a genuine failure of the zero-excess certificate on the named fixed source roster, **not** a flipped equality or a counterexample to coefficient descent.

### Arbitrary finite cut thresholds

Let the three thresholds be s_a,s_b,s_c, and put m=min_{i≠j}(s_i+s_j), M₀=max_{i≠j}(s_i+s_j). For the meet-closed three-leaf roster the general formula for E is the alternating sum of the three leaf ranks, minus the three pair meet ranks, plus the triple meet rank, minus the three-way sum rank. To see it, on each leaf the strict predecessors are generated by its two pair meets, whose meet is the triple one. Modularity gives r(leaf)=Σw over its lower ideal; the same identity holds for pair meets and the triple. Inclusion-exclusion over the three lower ideals sums all their weights once, even if some of the cuts coincide or are comparable. The ambient contributes the complement of the rank of the three-way sum. Equivalently E is the literal three-cut distributivity defect used above.

In the common H bands the individual cut densities are p_i(d)=Φ((d−2s_i)/√(2 log 2)), where d is the H score, and set c(d)=Σ_i p_i(d). Below m all pair meets vanish; the defect on any such band is at least its integral of c(d)−1. Above M₀ all pair joins fill the band; the defect is at least its integral of 2−c(d), by the alternating rank formula and nonnegative triple measure there. Use only two bands, the subsets of these respective regions on which the stated lower integrands are positive; each is an interval because c increases continuously. At d=m the two conditional probabilities associated to a minimizing pair sum to one, and the third is strictly positive. At d=M₀ the two for a maximizing pair likewise sum to one, and the third is strictly below one. Thus both selected bands have positive Gaussian mass and give strictly positive defect. Every remaining band contributes a nonnegative literal distributivity defect. This proves E>0 at all finite triples of literal thresholds. It does not evaluate the exact excess or decide the general rank-flip question.

The finite overlap test was identified in source follow-through and independently checked by two reviewers, who sharpened the estimate using the coupled projection and proved positive excess on the named mixed-cut roster. No geometric complements, completion, native metric identification, or Lean compilation are asserted.
