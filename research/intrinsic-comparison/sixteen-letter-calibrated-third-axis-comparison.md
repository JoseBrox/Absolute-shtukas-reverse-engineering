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

The [exact replay](sixteen-letter-calibrated-third-axis-comparison.js) checks the labeled decompositions and calibration with integer and rational arithmetic. The [original marked correction](sixteen-letter-third-axis-auxiliary-audit.js) supplies the direct integral witness used here.
