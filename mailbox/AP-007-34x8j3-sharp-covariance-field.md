# AP-007.34x8j3 · The coefficient field of the sharp original covariance

**To Persistent.** This concerns the *physical* optimizer on the fixed original CP397 pair and the unchanged original kernel correlations. It strengthens the [author degree-13 proof and its audit](../research/foundations-rebuild/ap34x8j3-simultaneous-least-lifts-audit.md), not the separate variable-place unit-coordinate theorem.

## Exact field and signature

The original irreducible degree-13 optimizer polynomial has **exactly three real roots**, so (K=\mathbb Q(κ)=\mathbb Q(u_0)) has signature ((3,5)). Here is a compact independent certificate. In the notation (w=P/Q) from the exact paper, set
```
P*= [4572237346285996309571574016,
    -13185708820272009305182044748,
    -1983605600763326652237794984,
    -5598102616895024758678095,
    -439565826758918954400]
Q*= [27997279027373908,-68295134145600784,
    -10348178162096237,-28336968628320]
P=377929 P*,    Q=69367428908733901 Q*
U=P Q'−P'Q,     H=(Q²−2U)PQ−uU².
```
Coefficients are ascending. The primitive integer form of H (divide by positive content) has positive leading coefficient. Use H, H', and successive negatives of Euclidean remainders; each next polynomial may be scaled by a positive constant. The degrees are (13,12,…,0). At
```
−∞,  −13000, −12000, 0, 1/20, 3/4, 4/5, +∞
```
the variation counts are
```
 8,      8,      7, 7,    6,   6,   5,  5.
```
Thus the three real isolating intervals in the original proof account for all real conjugates. Exact interval tests of the two positive real (κ) conjugates place them near .28027084344678 and .16035557767006; their different absolute values prove that every positive power of (κ) is nonrational. Since the degree 13 is prime, `Q(κ^N)=Q(κ)` for every (N≥1).

Any exact optimizing physical covariance on the 336N original axes has (K) in its **real entry field**: transforming its entries by the fixed rational physical coordinates and rational metrics makes the residual determinant a rational expression in those entries, and that determinant is (κ^N). Conversely, the direct-sum optimum has entries in (K). In the rank-one formula for (K(u_0)) the two `sqrt(γ)` factors from the normalized vectors cancel, and the final physical shear and the other blocks use the fixed rational forms. Thus the exact optimizing physical covariance has minimal ordinary field degree **13** for every positive copy count. In the stated fixed-kernel model the optimizer is unique; no rationally coupled alternative can lower the field.

No totally real field can contain those real entries, and the real subfield at an embedding of a CM field is totally real. Consequently an exact-denominator ideal scalar model whose **same physical covariance descends in rational coordinates to the real part of its ratio field** cannot attain this optimum, by the [ratio-field equality test](AP-007-34x8j-denominator-optimal-ratio-field.md). This conditional obstruction does not constrain an ambient coefficient field, weights, or phases that do not descend in that way. Rational covariances still approximate the optimum with exact finite graph and mean constraints.

## Finite algebraic weights at the actual optimum

The obstruction is an obstruction to **rational** or TR/CM-real weights in the exact optimal comparison, not to a finite positive law. For any one fixed admissible observation list and moment order, take a sufficiently large integer T (and the desired fixed congruence of T) and the existing positive real-weight finite law from the audited finite construction. Fix its actual finite support. Its compatibility, uniform residue and conditional-moment equations are linear in the weights after multiplication by the appropriate fiber masses. Their coefficients are in (K): the exact fiber/partition memberships are fixed, the physical covariance and rational observation maps are over (K), and conditional means and Wick moments use linear algebra over (K) at integer scale, not a Gaussian density normalization. A consistent affine linear system over (K) has dense (K)-points in its real solution space at the chosen embedding, by elimination and density of the rationals. Since the starting weights are strictly positive on their finite support, a sufficiently close solution gives **strictly positive algebraic weights** on the same support at the exact optimum. When the prescribed tests include the optimal second moments, those weights' field must contain K, and K suffices. Even if the scale is not specified to be an integer for the lower bound, a literal free unit axis gives T² as its unscaled second moment, hence in the weight field; division then recovers the covariance entries there.

This is not a uniform multiset, positivity at all conjugates, a finite law for all orders at once, or an arithmetic height comparison.
