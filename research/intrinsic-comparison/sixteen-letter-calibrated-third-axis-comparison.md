# A calibrated integral gain in one third-axis comparison

A [previous auxiliary](sixteen-letter-third-axis-auxiliary.md) restored commutation of four integral retractions but changed several cuts and could not enter the original positive calibration. A full copy with only one changed cut can enter that calibration. The construction preserves both complete axes and an existing third-axis isomorphism. It improves another third-axis comparison by one in each of two dual summands, relative to their diagonal comparisons on the same carrier. It does not complete the third axis.

## The new marked lattice

Use the original rank-768 tensor component \(C\) and rank-24 lower component \(T\) from the previous construction. Let \(G:C\to T\) be the verified marked correction at axis 2. Its image lies in the positive subspace of \(p_3^T\) and in the mark \(T_8\). Take a new copy \(H=C\), replace only its cut \(H_8\) by all of \(H\), and set its fourth retraction to the identity. Add the map \(b=1-p_3^C:C\to H\) to the fourth retraction and the full map \(G:H\to T\) to the third. The \(C\to H\) map preserves the original marks carried by the fourth retraction; the \(H\to T\) map preserves the original marks carried by the third and sends the enlarged cut into \(T_8\). Both first heads keep their seven partner comparisons, since the changed cut is not a partner for either head.

On the combined lattice the only cross term in the commutator not already zero by intertwining is
\[
  Gp_3^C+Gb-p_3^TG=0.
\]
Every cross term raises its own sign and has no within-axis two-step path, so the resulting four maps remain commuting retractions with the same literal images. The unchanged comparison at label \(12\) on axis \(2\) remains an integral isomorphism. The unit witness in the physical partner kernel at label \(5\) still maps to the original primitive cokernel line; the two paths into \(T\) use that same line and cannot be counted twice. On the disjoint annihilator dual there is a second unit gain.

## Primitive decompositions and positive weights

On the annihilator dual the single modification replaces the cut at label \(8\) by zero. In each original primitive triangle and two-spectator decomposition, or complementary-triangle decomposition, a named modification occurs in just one factor. On a scalar component remove that membership. On a rank-two triangle component the other two primitive lines form an integral basis, so removing the named cut splits that component into these two lines. A modification in a spectator factor changes its indicated membership to zero. This describes the integral decompositions for the named families, not just a comparison of their dimensions.

In the twelve tensor components of \(C\), the two factor hyperplanes are distinct and the changed label lies in both. The ordered pair of defining independent covectors and a nonzero label in their common kernel form a single orbit under physical changes of frame: the stabilizer of the covectors acts transitively on the three nonzero kernel vectors. An exact computation reconstructs all \(1,680\) named triangle/spectator tests and \(280\) named complementary-triangle tests on the rank-64 representative and verifies every labeled type against the above splitting. The computation of the averaging column uses all twelve components.

Using the exact positive calibration of the [two complete axes](sixteen-letter-two-complete-axes.md), the resulting paired carrier of rank \(7{,}920\) occurs with weight \(1/40\), leaving all eight original template weights positive. This is checked on all forty moment equations before compressing by the symmetries of the tests. With these eight other template types the largest possible weight is \(4668125/186390172\); the last residual scalar weight vanishes at that endpoint. The original finite rational refinements apply to these same primitive product profiles.

For the comparison at label \(5\), the enlarged paired carrier has source and target rank \(3{,}960\). Its diagonal comparison has rank \(2{,}856\), and the commuting correction raises it to \(2{,}858\). The resulting corank is \(1{,}102\). The smaller carrier, before adding either auxiliary, had corank \(900\). Thus the improvement is relative to the diagonal comparison on the **enlarged** carrier, not a decrease in corank from the previous carrier. Nor do the residual positive summands acquire the missing comparison maps.

## Reusing an existing tensor component

The same correction can be made without increasing the rank. The original paired rank-\(6{,}384\) lattice already contains both ordered cross terms \(C=L^\vee\otimes U^\vee\) and \(C'=U^\vee\otimes L^\vee\) in its primal half. The tensor flip \(\sigma:C\to C'\) identifies every old literal mark and conjugates the original four diagonal projections. Use \(C'\) as \(H\), changing only \(C'_8\) to \(C'\) and the corresponding mark on its true annihilator dual to zero. Replace the fourth diagonal projections there by identity and zero. The new legs on the primal half are \(\sigma(1-p_3^C)\) and \(G\sigma^{-1}\); on the two disjoint dual components use their actual negative transposes. The commutator calculation is unchanged. The two old cut-8 ranks on these blocks were \(192\) and \(576\); they are now \(768\) and \(0\). Their sum is unchanged, but their sublattices are not.

At label \(5\) both the source and target of the axis-2 comparison still have rank \(3{,}192\). Its diagonal image remains rank \(2{,}292\), because the axis-2 diagonal maps and the label-5 marks have not changed. The two corrections give image rank \(2{,}294\): corank decreases from \(900\) to \(898\) at the same ambient rank. There remain exactly fifteen full partner isomorphisms out of twenty-eight. The same sparse correction improves **each** of the other six comparisons at indices $5,6,7,13,14,15$ by the same two ranks, using one primitive residue in each of the primal and dual sums. The [six-comparison replay](sixteen-letter-calibrated-third-axis-six-comparisons.js) gives a separate physical kernel vector and a functional vanishing on the old integral output for every comparison, and verifies the unit pairing directly on its actual annihilator dual. For the other six comparisons on axis 2 the new auxiliary block itself has target rank \(336\) and comparison image rank \(264\), without an incoming axis-2 map. On axis 3 the untouched lower components have rank \(6\) in the source versus \(12\) in the target on six masks, and the untouched upper component has ranks \(4\) and \(16\) on the remaining mask.

For the reused component, the normalized column is the sum of the pure comb, equal-frame tensor, distinct-frame tensor and single-modified-cut columns with coefficients \(7,56,240,96\), divided by \(399\). Checking the same forty uncompressed product equations gives a strictly positive inclusion at weight \(1/40\); the sharp maximum in the eight-template menu is \(11288375/430151916\), again with only the last scalar weight zero at the endpoint. This is a fixed-rank improvement after changing the two specified cuts and recalibrating, not an isomorphism on the unchanged original marked lattice or closure of the signed atlas.

The [exact replay](sixteen-letter-calibrated-third-axis-comparison.js) checks the labeled decompositions and calibration with integer and rational arithmetic. Use `--reuse` for the fixed-rank substitution. The [original marked correction](sixteen-letter-third-axis-auxiliary-audit.js) supplies the direct integral witness used here.

## Two primitive directions simultaneously on all six comparisons

A second sparse choice of the same integral \(G\) gives two independent primitive residues on **each** of the six comparisons at indices \(5,6,7,13,14,15\). The choice is fixed before the partner index is chosen. Every term still lands in the positive fourth eigenspace and the same carried target marks, so using the very same \(G\) on both incoming legs preserves the marked commuting square and all positive calibration weights. The [optimized exact replay](sixteen-letter-calibrated-third-axis-optimized.js) rebuilds the native signed tensor bases, checks the original carried equations, and evaluates the map on each actual physical partner kernel. After quotienting by the old rank-six lower output, it finds these integral minors of order two:

| Partner indices | Minor | Determinant |
|---|---|---:|
| \(5,13\) | \(\begin{psmallmatrix}1&1\\1&0\end{psmallmatrix}\) | −1 |
| \(6,14\) | \(\begin{psmallmatrix}0&-1\\1&-1\end{psmallmatrix}\) | 1 |
| \(7,15\) | \(\begin{psmallmatrix}-2&1\\-1&0\end{psmallmatrix}\) | 1 |

The full quotient image on the lower target has rank two on each partner, not just rank two after reduction at selected primes. The actual annihilator dual supplies the same two primitive increments on its disjoint copy: for an old primal kernel vector \(k\) and a functional \(\lambda\) annihilating the old target image, pull \(\lambda\) back by \(p_2^T\) into the old dual partner kernel, then evaluate the new dual map at \(k\). The pairing matrix is the negative transpose of the displayed one. Consequently the paired comparisons have rank \(2{,}296\), increased from \(2{,}292\), with corank \(896\) on the same rank-\(3{,}192\) target. The integral isomorphism at \(12\) is unaffected, and there are still only fifteen full partner isomorphisms out of twenty-eight.

## The bound for this fixed square

The gain is sharp within the specified square, even if its two axis-2 maps are first allowed to differ. Here the four diagonal maps, the tensor flip, the \(C\to H\) leg, and the common negative signs for the two complete axes are fixed. No other arrows are allowed. The fourth commutator forces the \(H\to T\) map to land in the positive fourth eigenspace; on \(C\to T\) the only additional permitted block goes from sign word \(0\) to sign word \(4\). The three native systems, assembled with the actual marked generators and annihilators, have the following rational nullities.

| Allowed nonzero blocks | Scalar variables | Nonzero equations | Nullity |
|---|---:|---:|---:|
| \(C\to T\): \(0\to4,\ 0\to12,\ 8\to12\) | 384 | 1,660 | 12 |
| \(H\to T\): \(0\to12,\ 8\to12\) | 224 | 970 | 12 |
| Difference supported on \(8\to12\) | 64 | 970 | 0 |

In the first row the \(0\to4\) block is always zero. The two high-output systems are the same after the tensor flip, because the output lies in \(T_8\) and thus the single cut enlargement in \(H\) adds no restriction. Fourth commutation forces the two maps to agree on word \(0\); the last row forces their remaining difference to vanish. For every one of the six physical partner kernels, the scalar source functionals of the twelve allowed rational modes span a two-dimensional space even before taking the quotient by the old target image. This gives an upper bound of two new primary directions, achieved by the optimized map at each partner. The [exact bound replay](sixteen-letter-calibrated-third-axis-fixed-square-bound.js) checks the three systems and the source ranks separately. It does not bound modifications of the diagonal maps, other sign supports, or paths through different components.
