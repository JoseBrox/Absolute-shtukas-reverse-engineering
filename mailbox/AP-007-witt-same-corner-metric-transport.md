# Transport the same closed Witt corner, without assuming no atoms

31 December 2026 · AP-007 · Following the [native corner estimate](AP-007-witt-corner-stronger-native-detection.md). That estimate allowed a new corner selected from the source grid. This is a different result: a sufficient metric comparison at one **already named corner**. Two independent passes checked the exact source metric, rank transport and left-continuity requirement.

## One marked filtration

Work in the same measured lattice with the same rank normalization. For actual F, comparison G, threshold t and ε>0, write E=d(F,G)²/ε² and q=val F(t−2ε)−val F(t). The [metric triangle integrand](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L125-L134) and [squared distance identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L208-L210) give
```
relVal(F(t+ε),G(t)) ≤ d(F,G)²/ε².
```
Indeed the integrand on the off-diagonal triangle of area ε²/2 dominates this relative rank. For the actual closed cut F(t) and the comparison cut G(t−ε), the two directed errors are at most E and E+q respectively: use the triangle estimate with F(t−2ε) and then the [rank triangle](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/Basic.lean#L228-L264). The two triangles for the sum of those directed errors have disjoint interiors in the same source distance integral: one lies between t−ε and t with the F level above the G level, and the other between t−2ε and t−ε with the G level above the F level. Their combined contribution is at most E. Thus the symmetric lattice rank distance is at most E+q. Under d=o(ε) with ε↓0 on this fixed actual filtration, q→0 by [left continuity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Basic.lean#L110-L125), even when there is an atom at t.

## Actual order-zero and high-span generators

At the fixed native corner let V be the meet of the original horizontal and vertical cuts, H the join of the actual highSpan generators. Include the named last-point and total signed-sum filtrations in the comparisons, or bound their actual common-carrier distance by nonexpansive addition where justified. Merely knowing their scalar ranks or their abstract section graphs is insufficient. Let V′,H′ be the corresponding finite meet and join of the comparison filtrations, with **both kinds of cuts lowered** by ε. Finite meet and join are contractive in the summed directed rank errors, by the source submodular inequality. Consequently
```
relVal(V,H) ≥ relVal(V′,H′) − Σ_all E − Σ_meets q,
relVal(V′,H′) ≥ relVal(V,H) − Σ_all E − Σ_joins q.
```
The exact native rank thus transfers in a limit of such common marked comparisons. For a finite certificate at unchanged comparison thresholds one can instead raise the native meet cuts by ε and lower the native join cuts by ε, paying Σ_all E against that trimmed native relative rank. The meet trim may lose a real atom.

For the literal source corner, the high-side trim can use the existing cell proxy. The original [high-span cuts](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/DistributionModel.lean#L455-L464) after shifting the corner by Δ/8 are R+a_r−Δ/8 on Y, a_l−N−Δ/8 on the last point, and a_l+a_r+3Δ/4 on the total. Lower all three by ε≤5Δ/8: under the native margins they still lie in the same [Cell comparison span](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/Cell.lean#L246-L272), with the very-high Y cut at R/2. Thus the original cap debit still suffices for that one-sided trim, without adding a separate native high-side shell. This uses the original exact noncollapse cell and actual marked filtrations; it does not produce them from arbitrary sections.

The exact below-cut recovery is for a **fixed stage, degree unit, and marked corner**. Across stages one needs the actual statewise distance-over-resolution bounds and the appropriate left-shell ranks to hold cofinally at those same labels. Equal norms or even zero approximation error at each stage do not justify interchanging limits: on four equal labels with values (−1/k,1/k,−√(2−1/k²),√(2−1/k²)), the closed 0-step has rank 1/2, but the −1/j step at fixed j≥2 has rank 3/4 for every k≥j. This is why a fixed-prime chart or measured rank equality cannot replace the mixed metric comparison, and why its uniformity remains to be proved. No held-out comparison was used.

## Use the full native left shell when the uniform bound is too coarse

For this same filtration pair define q(s)=val(F(t−s))−val(F(t)), α=relVal(G(t−ε),F(t)), β=relVal(F(t),G(t−ε)). The exact metric gives
```
d² ≥ β ε² + 2∫_ε^∞ (s−ε)(α−q(s))_+ ds.
```
The first term is the F-above-G triangle between t−ε and t. On the other half of the threshold plane, fix the F level at t−s and let the G level range from t−s to t−ε; it contains the comparison cut and the F shell can absorb at most q(s) of its extra rank. The slice has length s−ε. These two regions are disjoint. Truncating the integral at any finite upper limit gives a sound certificate using a native shell histogram or upper envelope. With a native left gap of size g>ε it gives α≤(d²−βε²)/(g−ε)²; the gap dependence is attained by moving a single atom from t−g to t−ε. No atom-free assumption is needed.

For a **lower** bound on the actual native relative rank, use α only for the meet rows and β only for the join rows. Thus the join rows can take their own allowed lowering (for example within the existing high-span margin) and do not need a shell estimate at the possibly much thinner meet resolution. If the rows must themselves come from one coherent shifted comparison corner, use its actual offsets; in particular the total row shifts by twice a common corner-axis shift. This refinement provides a numerical test once the actual shell and mixed distances are certified, not those certifications themselves.
