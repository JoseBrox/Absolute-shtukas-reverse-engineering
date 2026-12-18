# The literal star cannot add the other split orientation as a scalar pair

The [literal fixed-bit shared-triad star](literal-flat-spectator-star.md) realizes the listed common-\(x\) split biases and all independent coordinate-bit carries on three edges. This note rules out one natural enlargement **with the actual singleton flags fixed**: on any edge \(i=(x,y_i)\), put two opposite biases on \(y_i\) itself using a scalar diagonal pair \(C'_+,C'_-\) in the original row-and-filler grid. This is not a theorem against new noncommuting split shapes, a changed center, or changing the singleton carrier.

## The conditional input

Assume the extra pair has the native center \(N'=B_{y_i}+B_x/2\), i.e. \(C'_\pm=N'\pm D'\) for an arbitrary scalar score \(D'\) on the original common diagonal grid, and the two norms squared are \(3/2\). The center condition is natural when the total opposite-split center is required (and is forced in the applicable opposite-bias comparison regime), but it is an explicit hypothesis here. \(D'\) need not be independent of any row or filler coordinate. Require the fine comparison \(2p\) and merged comparison \(p\) with the **actual** four singleton labels already constructed, for both biases. In each fixed common-\(x\) group the two labels have different values of \(y_i\), so one is fine and the other merged for \(C'_+\), with the roles reversed for \(C'_-\).

## Proof

Every original selected singleton shear is from source \(s\) into the corresponding low target. Its original singleton source-minus-target grade gap is \(g>0\). For a **diagonal** comparison score \(H\), that shear cannot increase the comparison of the singleton with \(H\): on the two-dimensional packet the covariance loss is \(g\max(0,H_s-H_{\mathrm{target}})\) divided by total rank. This is just the two possible relative positions of the new graph line and the two coordinate lines. It holds separately in each scalar fill cell. It also holds if the global order of the other grades interleaves those two grades, because the packet and its complement are common invariant direct summands.

The shear preserves \(N'\): along its involved rows \(B_{y_i}\) is constant and \(B_x\) rises from source to target. Both the original and the modified singleton compare with \(N'\) by \(3p/2\). In the original common grid its raw two comparisons with \(C'_+,C'_-\) sum to \(3p\). The two required modified comparisons also sum to \(3p\). Since neither individual comparison can rise under the shear, both losses must be **zero**. Thus all fine/merged prescriptions for \(C'_+\) must already hold on the raw singleton scores.

For the two common-\(x\) labels the difference of raw scores is \(2bF_i\); for the other pair it is \(2bG_i\). Their \(N'\)-comparisons are equal, while their required \(C'_+\) comparisons differ by \(p\), in either order according to which \(y_i\) value is fine. Hence
\[
            |\langle F_i,D'\rangle|
              =|\langle G_i,D'\rangle|
              =p/(2b).
\]
The two filler sectors are orthogonal, in the *actual scalar grid* now being used. Bessel implies
\[
             \|D'\|^2\ge p^2/(2b^2)>\tfrac14,
\]
because \(b^2=2p-3p^2-e^2 \le 2p-3p^2<2p^2\) as \(p>2/5\). But the two split norm equations and \(\|N'\|^2=5/4\) force \(\|D'\|^2=1/4\), contradiction.

Thus the finite table closure on the shared split coordinate does not itself supply new opposite orientations. This statement allows any scalar \(D'\) depending on triad rows or existing fills, not just an independent fill, and the proof applies all-prime because it relies on the primitive two-row graph shear. A new split flag not diagonal in this grid can escape the monotone loss premise.


## Stronger: no arbitrary rank pair with this actual center on the fixed star

The diagonal assumption on the two new flags can in fact be dropped, **if their actual half-convolution center** remains
\[
                    (C'_+*C'_-)/2=N'.
\]
Allow any total rank flags \(C'_\pm\) satisfying this exact center, their norm squared \(3/2\), and the full intended own fine and merged comparisons on the unchanged \(U\)'s. In their *actual pair splitting* the difference \(D'=C'_+-N'\) has opposite \(-D'=C'_- -N'\) and squared norm \(1/4\). Each of these flags reduces the \(N'\)-grade slots in that grid; no rowwise scalar formula for \(D'\) is assumed.

Take the associated graded of flags for the upper-cut filtration of \(N'\). A selected singleton shear in the literal star adds a strictly higher-\(N'\) target to the source (the \(y_i\)-bit is constant on the triad and the common bit rises), so it induces the identity on \(\operatorname{gr}_{N'}\). With the original diagonal slot identifications this gives \(\operatorname{gr}_{N'}U_a=U_a^{\rm raw}\), since the raw flags already split those slots. For each cut pair there is an inclusion of associated-graded subspaces
\[
   \operatorname{gr}(K\cap L)
              \ \subseteq\ \operatorname{gr}(K)\cap\operatorname{gr}(L).
\]
The score marginals do not change, so each pairing against \(C'_\pm\), which are already graded over \(N'\), can only rise after this replacement. But the sum of the two intended comparisons for a singleton is exactly \(3p\), while on the graded singleton rank-convolution superadditivity gives an upper bound
\[
  \langle U_a^{\rm raw},C'_+\rangle+\langle U_a^{\rm raw},C'_-\rangle
               \ \le\ 2\langle U_a^{\rm raw},N'\rangle=3p.
\]
Both individual comparisons are therefore preserved **exactly**, despite the general warning that associated grading need not preserve all pair comparisons.

The actual summands \(N'\) and \(\pm D'\) are compatible within each \(N'\)-slot, and \(U_a^{\rm raw}\) is also graded there. Its pair split with either \(D'\) flag inside those slots shows that the last equality gives
\(\langle U_a^{\rm raw},D'\rangle+\langle U_a^{\rm raw},-D'\rangle=0\).
For a fixed opposed pair, this forces the tested flag to reduce every complementary cut of that pair by the nonnegative intersection-rank defect identity. Consequently **all four raw flags reduce the actual grading decomposition of the same** \(D'\) **pair**.

Here this really yields one common grid, not just four separate pair splittings. The raw flags already simultaneously diagonalize in their original scalar grid, so their finite lattice of subspaces generated under sum and intersection is distributive. Each grading projection of the opposed \(D'\) pair preserves every generating raw cut and hence that whole lattice. On each grading slot restriction preserves sums and intersections, so the restricted lattice is distributive. For clarity, a finite distributive subspace lattice has a simultaneous split: in a linear order extending inclusion, select a complement in each member to the sum of its strictly contained members. Each selected complement is disjoint from the span of the earlier ones, by distributing intersection with the current member over their sum. These complements span each member; their concatenated bases split the lattice. Apply this in each grading slot to obtain a common pair-compatible grid for \(D'\) and all four raw marks.

In that actual grid form the two normalized signed differences \((U_1^{\rm raw}-U_2^{\rm raw})/(2b)\), \((U_3^{\rm raw}-U_4^{\rm raw})/(2b)\). They are orthonormal by the original raw pair covariances (so no claim about transporting a signed fill between different bases is needed). The two fine/merged contrasts force absolute \(D'\)-pairings \(p/(2b)\) on each. The Bessel contradiction of the scalar proof now applies on this actual grid. Thus **new noncommuting split flags alone are not a way around this particular extension problem if the center remains \(N'\) and the original singleton carrier is kept**. Changing the carrier or the actual center, or weakening another comparison, is not covered. This is an exact finite-rank result; no stability theorem for these arbitrary new split flags is asserted here.
