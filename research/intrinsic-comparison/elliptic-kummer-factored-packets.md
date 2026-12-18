# Factored Kummer transport packets on one faithful sample

This continues the [raw marking lower bound and projective compression](elliptic-kummer-compressed-marking.md) and the [faithful cubic arc](elliptic-kummer-sampling-and-complexity.md). It gives a different positive compression: the arithmetic instructions and sample are common, while the target packet for a row is allowed to depend on **the prime actually read in that test**. No change of polynomial representation is needed for the separate-prime version. It is exact at the level of finite group actions, and conditional at the level of an adelic measurement comparison. It does not circumvent the lower bound for tests requiring all prime readings at one named target embedding.

## 1. One sample and shared instructions, but prime-specific target packets

Use the order-four elliptic family with twist 3 and its faithful cubic sample in the positive arc. Fix a finite prime set S and tested widths w_p≥1, and put \(M_p=p^{w_p}\), \(M=\prod_{p\in S}M_p\). Let \(K/L\) be the common field obtained by marking the full level-M radical tuple at that sample, where \([L:\mathbf Q]=3\). The comparisons to the geometric orbit at every modulus are exact. Write \(G_M=\operatorname{Gal}(K/L)\) and \(G_{M_p}\) for the prime-power phase quotients. The restriction maps are onto. One may work over the corresponding common field with the fixed fourth-root level constants as well, multiplying the initial-field embedding cost by a constant; formulas below are over L for definiteness.

Take the common family of \(q=\binom{D+3}{3}\) actual Galois elements whose degree≤D rows attain the primewise Smith lattices, choosing their restrictions \(g_i\in G_M\). More generally any prescribed coherent common family may replace it; optimality is used only to identify the joint kernel bound. Fix one arithmetic fiber and prescribe the actual row test
\[
             f_{i,p}=e_*\circ g_{i,p}
       \quad\text{on the degree-D lattice modulo }M_p.
\tag{1}
\]
Here \(g_{i,p}\) is the reduction of \(g_i\). For its target use the packet
\[
   P_{i,p}=\{\,\text{embeddings above the designated embedding of }L:
                      g|_{M_p}=g_{i,p}\,\}.
\tag{2}
\]
On this entire packet the transported row on the \(p\)-test is exactly \(e_*\) by the same multiplication \(f_{i,p}g_{i,p}^{-1}=e_*\) as in Glazer's short-band argument. No condition is imposed on the other primes on that packet. The mass is
\[
           \operatorname{mass}(P_{i,p})=
                    \frac{1}{3|G_{M_p}|},
\qquad
           |G_{M_p}|=\phi(M_p)M_p^2 .
\tag{3}
\]
The mixed conductor 12 does not divide a prime power, hence the exact free phase count in (3). This follows by counting a fibre of the onto restriction map from \(G_M\); it remains unchanged on taking all extensions to any later field.

Each target in (2) is a genuine named lift **in its own prime-power cover**. Thus a finite disjoint union of these level covers, with total degree \(\sum_p |G_{M_p}|\), supplies all the target names; it is not one connected cover with one simultaneous named lift. Its common base point is supplied explicitly by the faithful cubic arc. Equivalently work over the single full arithmetic field and name only the applicable projection for each packet. This may still use the full compositum as a field, but not its full-degree packet charge. Every row index i refers to the same actual coherent \(g_i\); no independently chosen primewise maximizers are substituted.

Quantitatively, for finitely many fixed calls on a faithful sample within \(O(e^{-k^\gamma})\) of a designated positive real center, the height and overhead are \(O(k^\gamma+\log k)\). If \(T_0=\max_p M_p\), the smallest factored target packet has mass at least \(1/(3T_0^3)\). Thus a numerical U-style budget with margin is compatible with
\[
           3\log_k T_0+\gamma\le1-8\lambda-\eta
\tag{4}
\]
for fixed positive \(\eta\) and large k. This uses a **maximum** over the prime levels, instead of the product \(M\) in the bound for one full simultaneous name. The number of specified tests and packets is \(q|S|\) (times the number of graded intervals if several widths are used), so this does not make an unbounded test list free. An analogous fact for projective normalized tests uses row-specific twisted-root packets of degree \(M_p^2\) at each target and replaces 3 by 2 in the exponent of \(T_0\); that changes the polynomial representation and has the period-rank proviso of the previous note.

## 2. A comparison lemma: no simultaneous source table is required for the kernel bound

The following formulation separates what needs proving in a measurement theory from the already exact phase transport. Suppose one has a common finite arithmetic source group A (or a separately graded group \(A_p\) for each p), prescribed homomorphisms \(f_{i,p}\), and measurements at embeddings. Assume a test-transfer principle, in the manner of U: for the fixed list of image tests associated with these same arithmetic maps, one can select a source embedding from a source packet \(P_0\) and target embeddings from the packets (2) so that each tested image size agrees between source and the corresponding target. Assume also the kernel-size inequality for the source block, the desired lower size/flag bound throughout the eligible source packet, and the scalar-target bound for \(e_*\) on each target image. Then the usual source upper inequality follows with the kernel error of the actual joint arithmetic map, **without** requiring the selected source embedding to realize any prescribed labeled Betti row table.

Indeed the rows in source coordinates are \(f_{i,p}\circ \iota_0^{-1}\), where \(\iota_0\) is the arithmetic coordinate identification at the selected source. It is the same invertible identification for all i on this block. Their joint kernel has exactly the same cardinality as the joint kernel of the fixed arithmetic maps. Hence the kernel-size inequality applies to the actual source images. Transfer each image size separately to its target packet, where (1) becomes \(e_*\); then apply the scalar-target bounds. Any normalization needed for the source gauge or active-step lower bound must still hold there, but the source row coordinates themselves need not have been frozen across \(P_0\). If several prime conditions are to be summed, also require that the theory's comparison uses these separate graded or primewise outputs, rather than a single target value involving them jointly.

This is an abstract finite reduction. In the actual [Glazer U rules, raw lines 1075–1086 and 1137–1162](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L1075-L1086), tests are fixed on arithmetic groups before embeddings are selected, and the source uses exactly the joint-kernel bound and the transported scalar images on short dyadic grades [raw lines 2489–2563](https://github.com/elliotglazer/astra-6-3-math/blob/f85acaa66a368c350b9083ea1793fdc5fc294115/exponential-graph/manuscript/exponential-graph.tex#L2489-L2563). U is a dyadic statement, not the hypothetical all-prime transfer assumed above. The claim here is that this part of the finite transport argument can be factored if the desired outputs really are separate, not that such an all-prime analytic transfer is now available.

## 3. Sharp boundary: grouping conditions and source-table rigidity

If several prime tests of a given row must use the **same target embedding**, put those primes in one block B, and \(M_B=\prod_{p\in B}M_p\). Then the intersection of their packet conditions is exactly the preimage of \(g_i\bmod M_B\), and its mass is
\[
                     \frac{1}{3|G_{M_B}|}
       =\frac{2^{\mathbf 1_{12\mid M_B}}}{3\phi(M_B)M_B^2}.
\tag{5}
\]
This is not a product of unrelated local fibres: reduction onto the genuine joint \(G_{M_B}\) is used, and the quadratic compatibility accounts for the factor two. The bound is exact for the named scalar transports, since degree-one values recover each phase. Taking singleton blocks gives (3). Taking all primes in one block gives the original full marked mass. If requirements explicitly link several blocks to the same embedding, take their union; the bound then applies to that whole union. A local scalar readout, a sum of separate-prime readouts, and a readout required in one fixed common embedding are different specifications.

There is also a source-side distinction, even in the cheaper projective representation. Suppose one insists that every embedding of the **source** packet preserve one prescribed labelled table of all normalized projective rows in its common Betti basis. At modulus \(M_B\) the action on row points is affine \(w\mapsto(w+v)/u\). If the table spans the affine degree-one lattice modulo each relevant prime, fixing all its points implies \(u=1,v=0\) at those widths, by subtracting any unit affine differences. Thus this source prescription alone forces the full phase mark. Allowing an unordered table saves at most the constant permutation factor \(q!\), since the action on the distinct table points has trivial pointwise kernel. Neither restriction is needed for the kernel estimate in §2, but they would be real extra requirements on a measurement setup. This clarifies why passing to different projective target covers does not magically give simultaneous literal source coordinates.

Finally, stabilizing merely the source **row lattice** does not in general stabilize the individual image tests that are summed in the source estimate. Over \(\mathbf Z/p^w\), at projective degree one both triples of rows at
\[
     (0,0),(1,0),(0,1)
       \quad\text{and}\quad
     (0,0),(1,0),(1,1)
\]
are unimodular bases of the same evaluation lattice. On the full input line generated by the first variable, their respective scalar values are \((0,1,0)\) and \((0,1,1)\). The sum of logarithmic image orders is respectively \(w\log p\) and \(2w\log p\). This is an exact finite example with the same Smith data, and explains why fixing the arithmetic rows in §2, even without freezing their local source expressions, is essential.

Equations (2)–(5) thus give both a positive compression and its precise limitation. They preserve the declared separate Smith/short-band transports on one faithful base sample, with different eligible target packets. They neither enforce arbitrary mixed-site chart compatibility nor prove the analytic correction rank when a period direction is omitted. Requiring one common embedding to carry all prime readings restores the sharp product marking obstruction.

[Exact checker](../../computations/check_elliptic_kummer_factored_packets.py) for finite restriction packets, common rows and kernel invariance.
