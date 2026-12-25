# Finite common-total cells and the literal W boundary projectors

**AP27CS.**

**Abstract.** In the existing native common-total \(D\) rank construction, the literal raised numerators need not give the exact opposite W boundary splits on a positive-width cell. Their overlap is strictly positive in the left-endpoint convention; constant offset adjustments leave a gap or overlap. Old predicates from two different mesh choices can also restrict to different marks in the same common grade. The proof gives the finite-mesh rank scale and a strict buffer that preserves the tested interior score signs. It does not construct an ordinary finite-word lift or an inherited real metric, nor obstruct exact work away from the boundary.

## 1. The actual retained subquotient and restriction to a common cell

Use [AP-006.14b §2, equation (3)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/signed-grading-and-the-raised-volume.md#2-definition-and-convergence-of-the-grading), with common discrete reading \(D\) the sum of all bits on the padded support. If \(X\) is a signed reading and \(X+CD=P_X\) is made positive by \(C>0\), its literal approximate mark at threshold \(u\) on a cell \([a,b)\) is
\[
  U_{a,b}(X,u)=
    \big((P_X(u+Ca)\cap D(a))+D(b)\big)/D(b)
       \quad\text{inside }D(a)/D(b).                            \tag{1}
\]
As usual a smaller upper cut gives a smaller subspace. By “inducing to \([\ell,r)\subset[a,b)\)” we mean first intersect the upstairs numerator with \(D(\ell)\), then add \(D(r)\), then divide by \(D(r)\). Since \(D(b)\subset D(r)\subset D(\ell)\) and \(D(\ell)\subset D(a)\), modularity eliminates the inherited denominator and gives exactly
\[
  U_{a,b}(X,u)\big|_{[\ell,r)}
       =\big((P_X(u+Ca)\cap D(\ell))+D(r)\big)/D(r).               \tag{2}
\]
In particular induction of an old predicate uses the old \(a\), not the new \(\ell\). Comparing it with a reevaluation of (1) at \(\ell\) is an actual comparison of marked subobjects of the **same** quotient, not an instruction that either ungraded tap readout descend.

Here and below rank comparisons inside one original pair frame use only the Gaussian one-frame increasing-event calculation and its interval-grid subquotients in AP-006.14b §2. An expression \(d=D\) denotes the value in that rank calculation, not a simultaneous indexing of an integral lattice by real points. The existing \(\mathbb F_2^2\) pair frames give opposite signed readings in \((S_1,S_3)\) and \((S_1,S_2)\). For either pair, the active signed variable is a positive common-scale multiple of the difference of the two centered Gaussian bit variables, and its opposite is its negative **in that pair frame**. On a product of the actual disjoint marked slots, in the chosen frame of each slot, \(D\) sums the two centered bit variables. Thus the active difference, and every balanced signed score on the other actual slots, are independent of \(D\): in this single product frame their linear coefficient covariances with \(D\) vanish, and all are Gaussian. In particular for the active marginal \(X\) we write its actual density \(f_X\) (scale \(\sigma\) in W), and \(f_D\) for the corresponding positive Gaussian density on the full support. Extending an original one-frame calculation by disjoint spectators is the grid-and-product rule of AP-006.14b §3. It is not a joint scalar interpretation of the earlier frame and the later frame together.

## 2. Positive overlap in the actual opposite boundary splits

Fix an actual true W threshold \(u\) for \(X\); the complementary boundary in its original opposite pair has score \(-X\) at \(-u\). These are the boundary projectors used separately in the \(P/R\) and \(P/Q\) splittings on the active carrier, **not** a claim that two actual admitted \(+\) and \(-\) named full words have the same residual cutoff. On (1), with the same positive raise \(C\) for both, the actual raised tests in one-frame ranks are
\[
       X\ge u-C(d-a),\qquad X\le u+C(d-a).
\]
Their sum fills the quotient, but their intersection has exact rank
\[
 I_{a,b}(u)=\int_a^b f_D(d)
      \int_{u-C(d-a)}^{u+C(d-a)} f_X(x)\,dx\,dd  >0.             \tag{3}
\]
This is already in \(D(a)/D(b)\). The original omitted denominator cannot remove (3) because it has been omitted before this rank calculation. At any positive-width cell the naïve ordinary addition map of the two displayed marks would therefore fail to give the actual required **direct** pair split wherever a realization preserves this positive rank. In particular one cannot define the named W projector by a unique ordinary decomposition into these literal (1) opposite spaces on the entire cell. The statement says nothing against defining some different retraction or an unrelated raw section.

There is no fix just by choosing different constant offsets at this finite stage. Use positive raises \(C_+,C_->0\) and corresponding thresholds \(u+C_+a+\eta_+\), \(-u+C_-a+\eta_-\) with real constants \(\eta_\pm\). At grade point \(d\) the endpoints of the gap or overlap satisfy
\[
  \Delta(d)=(C_++C_-)(d-a)-(\eta_++\eta_-).
\]
If positive, there is overlap; if negative, there is uncovered gap. Since the densities are everywhere positive, and the zero set of this nonconstant affine function is at most one point, the sum of the gap and overlap ranks is strictly positive on any nonzero-width cell. This uses the common frame of the opposite pair, including at the W levels; no comparison of two incompatible projections is involved.

For a quantitative finite-mesh version write \(h=b-a\) and suppose \(|\eta_\pm|\le K h\), as appropriate for offsets approximating the same fixed threshold rather than moving to an arbitrary tail. Let \(m_D,M_D\) bound the density of \(D\) below and above on the cell, and \(m_X,M_X\) bound the density of \(X\) on
\([u-(K+\max(C_+,C_-))h,u+(K+\max(C_+,C_-))h]\).
Then the gap-plus-overlap rank is at least
\[
   m_D\,m_X (C_++C_-)h^2/4,                                    \tag{4}
\]
since \(\int_0^h|A s-b_0|\,ds\ge Ah^2/4\) for \(A>0\) and every offset \(b_0\) (the minimum is at the midpoint). For the exact left-endpoint convention with equal \(C\), (3) lies between \(m_Dm_X C h^2\) and \(M_D M_X C h^2\) using bounds on the displayed strip for (3). In particular uniform positive density on compact grade and threshold ranges yields a genuine \(\Theta(h)\) total scale over equal cells of a fixed compact interval of positive length. These are ranks, not metric or prime costs.

## 3. Two overlapping mesh choices do not give one common restriction

Take two cells \([a,b)\), \([a',b')\) from distinct mesh choices, with \(a<a'\) and nonempty overlap \([\ell,r)\) of positive width; cells of a single partition are of course disjoint. Both are induced by (2). For the same fixed \(X,u,C\) the first mark contains the second, and the exact rank of the difference in the common quotient is
\[
   \int_\ell^r f_D(d)
      \int_{u-C(d-a)}^{u-C(d-a')} f_X(x)\,dx\,dd>0.              \tag{5}
\]
The two thresholds differ by \(C(a'-a)\), not by the width of the common overlap. A matched count alone would not have certified equality, but (5) certifies **inequality** of the marked restrictions in an identical ambient quotient. If one externally supplies a faithful finite ordinary/real realization preserving the positive ranks of these marks, it cannot identify the differing subobjects by using one unchanged metric or by choosing a new representative of the common denominator. No bound for a change of metric or for a determinant of output is asserted.

The argument applies to the [actual compensated W boundary functions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), including the fixed positive filler regime of CM §1. On the literal original \(2+\) filler box, its true residual \(\tau\) is an affine function of the other actual signed filler readings, with the specified uniform range \([3s/4,5s/4]\). In either original pair frame, one tests a moving threshold of the form \(u(g)=-a_{\rm read}\pm\tau(g)\) or \(-t_{\rm read}\pm\tau(g)\) appropriate to the named boundary, where \(g\) stands for the unchanged spectator conditions at that reading. One can equivalently absorb the affine term into the true balanced summed signed variable and take \(C\) large enough for that full score. The Gaussian and independence statements above use then only that the signed coefficient list has sum zero on each participating bit pair, including the filler slots. Alternatively, in the one-frame rank calculation with spectator cells, (3) and (5) are integrated against the actual independent spectator score law on the genuinely restricted filler/left box, replacing \(u\) by that \(u(g)\). This latter description is bookkeeping of relative subquotient ranks using the disjoint product rule, not installation of new pre-grade spectator projectors. These boxes have positive rank in the respective product frame, and the thresholds remain in a fixed bounded range by the original CM inequalities. Hence the strict inequality survives the genuine spectator conditioning. Do this separately for the two frame pairs; nothing requires them to admit a common tuple \((S_1,S_2,S_3)\) of classical simultaneous scores.

## 4. The strict buffer that does survive

A useful limited repair is to work only in a genuine one-frame relative score region separated from every relevant boundary. On a fixed cell of width at most \(h\) with the left-endpoint convention, the membership of a retained predicate agrees with the intended signed mark off the strip \(|X-u|\le Ch\). The same statement holds on the overlap of two width-\(h\) cells, since within either one \(|d-a|\le h\). If left or right endpoint offsets of size \(K h\) are used, replace \(C h\) by \((C+K)h\). Both assertions are conditions on actual signed-score regions in the original frame, evaluated by the same grid rank rule.

For each required actual score test on a retained word, with density bounded by \(M_X\), the rank discarded by this buffer is at most \(2(C+K)h M_X\) times the grade cell mass, and times the spectator factor when such same-frame restriction is specified. The same bound with conditional density holds for a threshold \(u(g)\) on that fixed spectator regime; in CM the active marginal is independent of the actual filler/left signed readings in each retained word's product frame. Finitely many such tests may be combined by the sum of their rank debits. For a full summed W score itself treated as one reading, use its own Gaussian density and positive raise instead; no conditional independence of that sum and a related support event is required for the unconditional upper bound. These are inherited **rank** inequalities for a chosen list of genuine frames, not a simultaneous scalar quantification over unrelated complete words.

The actual CM section uses the complete words \(1-\), \(3+\), \(3-\) on their prescribed earlier/terminal score bands with literal \(2+\) fillers and all left1. The genuine stated inequalities on those boxes give positive slack at all four actual readings: \(\tau\in[3s/4,5s/4]\), the early \(1-\) right slack is at least \(\delta-5s/4=79\delta/80\) on \(J\); the late \(3-\) right slack is at least \(\Delta/2-\delta-5s/4>.48\Delta\) on \(I\); the original \(3+\) right slack is at least \(t_0-a_0-4\delta-5s/4>.5\sigma\) on \(J\) by the true level brackets. The calibrated all-left1 score has slack at least \(.015\sigma\) for active pair 3; switching it to original active pair 1 contributes \(2(A_1-A_3)>0\). One can use the fixed compact positive sub-bands in CM and, if a band endpoint itself is tested, shrink it inside its original support by the same buffer. Taking \(h\) smaller than the minimum of those actual margins divided by the largest relevant raise keeps the same original tags and admissions on the tested strict regions. It does not prove that the *whole* prescribed band lattice has survived, and cannot promote the collar-deleted local marks to an exact simultaneous W section without the ordinary split/grade hypotheses. It explains why (3) and (5) do NOT obstruct exact sections on strict interior subobjects. If there are finitely many exact grade atoms instead of the native positive-width Gaussian interval, (3) need not apply to a pure atom and a different finite construction is not ruled out.

## 5. Separate residue and metric bookkeeping

All comparison/obstruction statements above are in the native rank calculus for the **retained** cell relations. [AP-006.14d §§3–6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window) reconstructs prime-power signed lengths by its separate limits; it does not identify a fixed precursor positive \(D\)-grade quotient with reduction of the same archimedean finite lattice. To transport the narrowed score argument into ordinary or directly fresh images at 3 requires the genuinely matched positive predicate lifts (including retained numerator intersections, the discarded denominator and its relation to the original coefficient rows) and compatibility of their quotients with reduction. One cannot read that from a lower bound for (3) or (5), and equality of generic and prime dimensions is not the claimed gate. The companion calculates the exact ordinary/fresh mechanism **when** the matched primitive restricted cell lifts are given. It preserves the literal original W three coefficients, not a replacement real Gram or a proof that those simultaneous finite lifts already exist.

## 6. Reproducibility and scope

The primary checker in the [same-landing computation bundle](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-common-d-cells-and-buffered-relation/README.md) uses integer slot weights and rational strip endpoints. It checks the common-total covariance, induced intervals, affine gap-or-overlap area lower bound and strict sign buffers. Analytic positivity of the original Gaussian rank is proved here, not tested as a discretized law. The companion proves a genuinely buffered graded relation and labels separately the ordinary and real assertions that require supplied compatible models. The previous word-tap rank obstructions are not used in the common-cell formulas.

## References

- AP-006.14b, [*Signed grading and the limit of a common raise*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/signed-grading-and-the-raised-volume.md#2-definition-and-convergence-of-the-grading), §§1–3 and 5 (literal retained grades).
- AP-006.14d, [*Ordinary reductions from positive volumes*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#3-reading-a-window), §§3–6 (separate ordinary signed reconstruction).
- AP-007.20d, [*Rational projective heights inside one row*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), §1 (original named pairs).
- [*Ordinary clocks on a nonfactorized prime aperture*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), §1 (actual original W scores).
- AP27CM, *Least-real compatibility of a paid and a late original terminal bar*, §§1–3 (verified staged source for the compensated original words, not a simultaneous finite ordinary/real \(D\)-cell realization).
- AP27CS companion, *A buffered common-total grade of the original paid and late words* (same publication batch).
