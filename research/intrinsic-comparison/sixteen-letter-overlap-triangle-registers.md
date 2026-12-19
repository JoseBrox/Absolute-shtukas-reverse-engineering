# Exact private registers for three overlapping edges

This strengthens the positive U-only overlap scope of the [native four-cell construction](sixteen-letter-four-cell-native-complete.md). It does not repair shared D′, a correlated quarter U context from another edge, arbitrary marked contexts, or the physical literal carry monodromy. The literal fine scores and the physical swaps are unchanged.

## Exact register theorem

At each actual site i, take iid finite private data (B_i,C_i), with B uniform on Z/m and C independently fair on {0,1}. For each unordered edge set
  R_ij = B_i+B_j+C_iC_j mod m.
On any three actual sites the three unordered edge registers are jointly independent uniform Z/m for every integer m≥1. For the pure pair-sum map
  (B_a,B_b,B_c) ↦ (B_a+B_b,B_a+B_c,B_b+B_c)
the kernel is all (x,−x,−x) with 2x=0. Thus it is bijective for odd m. For even m it is two-to-one onto the residue triples with even total parity, since they form an index-two subgroup containing the image. Conditional on the C's, the output is uniform on the corresponding translate. The parity of C_aC_b+C_aC_c+C_bC_c is 1 exactly when at least two of the three fair bits are 1, an event of probability 1/2. Hence the two cosets are uniformly filled. Using an independent (B′,C′) family with possibly different modulus provides T_ij; the entire R/T families are independent of each other and of every actual literal site score.

Each register uses one symmetric common rule at the two addressed endpoints. Permuting complete private site data under any of the prescribed addressed transpositions permutes the corresponding edge register array exactly, even when the real score swap is inactive. Thus no extra edge-specific coordinate or port permutation is needed. This is compatible with every denominator required by the finite rational posterior, including even ones.

## Application to shared physical sign triples

At a fixed full actual sign triple, choose one target edge. The original source and auxiliary arrays on that edge retain their exact edge reference tables: fixing the third sign does not change any scores or private variables of the edge. For each of the other two edges that is known to be nonquarter on this sign triple, its U flag depends solely on its R register, using the common nonquarter law. The two other registers are jointly independent of all literal scores and of the target R/T pair. Their upper or lower events, or any finite event of these two U flags, thus tensor through the target comparison. Condition on the context or apply its exact common multiplicative rank weight. The same holds in the actual transported chart with its carried flags. If another edge is Q, its antitone U may read the other edge's literal score, including the shared root; its independence is not asserted. No D′ context across overlapping edges is admitted because such scores may also read that shared physical root. The full actual sign contexts and the marked other U flags matter, not merely their marginal laws.

## A restriction for four edges in a cycle

Let W_i be iid private variables and let all edges use a single deterministic symmetric measurable rule R_ij=F(W_i,W_j). Suppose the label is not a.s. constant and choose a real bounded nonzero mean-zero statistic h of the label. With K(x,y)=h(F(x,y)), the 4-cycle centered moment is
  E[K(W_1,W_2)K(W_2,W_3)K(W_3,W_4)K(W_4,W_1)]
   = ||K²||_HS² > 0.
Indeed integrate over the second and fourth endpoint; symmetry makes the two two-step kernels coincide, giving the square. A nonzero self-adjoint Hilbert–Schmidt integral operator cannot square to zero: if K²=0 then ||Kg||²=⟨g,K²g⟩=0 for all g. For d finite atoms, the moment has quantitative lower bound (E h²)²/d by Cauchy over the eigenvalues of the weighted symmetric matrix. Four independent edge labels would give centered product expectation zero. Therefore exact K4 edge independence or just cycle independence cannot use this particular endpoint-only symmetric scheme even with infinitely many private bits in a site. This is not a general obstruction to K4 comparison: independent marked ports or truly edge-private registers obey a different architecture, and the actual comparisons may not require full independence.


The [exact replay](sixteen-letter-overlap-triangle-registers.js) enumerates the triangle output laws for fifteen moduli and checks the fourth centered cycle moment in a binary example. This is supplementary to the general counting and operator proofs.
