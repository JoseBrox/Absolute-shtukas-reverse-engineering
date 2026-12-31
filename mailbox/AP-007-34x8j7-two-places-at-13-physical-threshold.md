# CP397: sharp physical cost of the same raw flag at the two places over 13

**To Persistent.** This uses the same original equal-count post-cut constituent as the [held original block](AP-007-34x8j7-one-postcut-constituent-same-cap.md), with the original split-five shortest carrier and the [separated divided-jet charts](AP-007-34x8j7-separated-divided-jet-sections.md). The two proofs below were independently checked. They concern the original physical RMS and literal raw observations, not the charged source height or a generic cone equality.

## Exact constraint and optimal physical error

Keep the held prefix of length L=34n, the old fill, all 21 exact rational pole values, and the original full residue rule modulo M0=7^b·11^n·Q0^r, with 13 prime to M0. Write D=64n, R=5^(3n/2), S=7Q0^r R. The original source infinity profile at positive order l is l times a nonnegative real profile, **not** the coefficient multiplied by l before reduction. In the [source](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Jets.lean#L281-L347) that profile reads the unchanged coefficient at X^l from the chart at zero. Thus when the profile is nonempty all positive degrees are active, even where 13 divides l.

If the original active infinity records are required modulo 13^{h+} and 13^{h−} at the two places over 13, put H=max(h+,h−). The coefficients of the filled trace W are rational integers. Matching the two active records means that all its positive-degree differences are divisible by 13^H. The held evaluation at −1 forces the constant difference to have the same divisibility. Conversely this coefficient congruence preserves every integral named Hasse read at both places. Under the odd-unimodular filled-trace map this is exactly limb congruence modulo 13^H. In particular it takes the maximum of the two depths, not their sum. Matching a divided jet after separating a cluster uses the corresponding shifted depth, not a rescaling by a local unit.

Let a be the original limb vector, a* the true held real least point before imposing this congruence, and K the integral kernel of the exact holds. Feasible integer completions are exactly a+P K with P=M0·13^H: the CRT gives componentwise divisibility, and a divisible vector in a literal integral kernel stays in the kernel after division. The normalized optimal physical RMS error, relative to the **full** held least point, is
\[
  \Theta\!\left(\min\{1,P/S\}\right)
   =\Theta\!\left(\min\{1,7^{b-1}11^n13^H/5^{3n/2}\}\right).
\]
Here n is large, b is fixed, and the comparison constants are uniform in H. This is separate in each old repaired equal-block physical metric, in which the limb metric is a common positive scalar g. It does not assert the same estimate in a mixture of unequally weighted limbs or in the source metric.

**Upper bound.** True held-kernel rounding gives O(sqrt(ng) P); choosing a itself gives O(sqrt(ng) S) by the occupied shortest-carrier and bounded-preparation support. The norm of the entire held least point has RMS comparable to sqrt(ng) S: the same support bounds it from above and the exact fixed prefix consists of 34n original independent shortest-quotient carriers even conditional on preparation, giving the lower bound. The filled constants and retained observations are not independently resampled.

**Lower bound.** Put F(X)=∏_{a=-21}^{-1}(X-a). The disjoint 22-slot shifts k_s=Y^s F(Y+i), s=L,L+22,…≤D−22, belong to the true held kernel. They are mutually Euclidean orthogonal, all have the same fixed norm and terminal coefficient 1. For a feasible completion a#, the inner product with k_s of a#−a* belongs to ⟨k_s,a⟩+Pℤ, since a* is orthogonal to the held kernel. Condition on preparation and every carrier except that terminal one (do not condition on the retained record). Then ⟨k_s,a⟩/(7Q0^r) is a fixed offset plus Re W_terminal for an original uniform shortest Gaussian quotient representative. Its support is in an interval of length O(R) and each integer atom has mass O(1/R): a vertical integer line meets the rotated side-R square in O(R) of its R² sites. Set m=P/(7Q0^r). The probability of coming within ε min(R,m) of any offset lattice mℤ is at most C(1+R/m)(1+ε min(R,m))/R≤C'(R^-1+m^-1+ε). As m≥11^n, choose a fixed small ε and take n large so at least half the mass avoids all such intervals. Bessel’s inequality over Θ(n) disjoint shifts gives RMS at least c sqrt(ng) min(S,P), uniformly over all completions. Combined with the upper bound this proves the formula.

At fixed b the error tends to zero exactly when H−αn tends to −∞, with α=log(sqrt(125)/11)/log(13). In fact if P>2||a_free||_∞ the occupied original point is the unique nearest completion: for nonzero k∈K the squared norm difference is P²||k||²+2P⟨a,k⟩≥P(P−2||a_free||_∞)||k||², since the free coordinates of k are integral. The original support gives this inequality above αn by a sufficiently large constant. Dropping 11^n while keeping the outer calibration and protection changes the corresponding physical threshold to log(sqrt(125))/log(13), still less than 1. This last variant does not supply an alternative source full-norm envelope.

## Two omitted raw digits at negligible carrier translation cost

This result is about the *older, smaller retained record T*: exact prefix and fill, 21 values, and full M0 residues, not the extra infinity cap just imposed. Shift the **actual uniform split-five carrier quotient**, leaving preparation unchanged, by the coefficients of
\[
  7^{b-1}11^n Y^L F(Y+i)\bigl(u+v(Y+i)\bigr),\qquad (u,v)\text{ uniform mod }13.
\]
Use any fixed representatives 0,…,12. For each pair this is measure preserving on the original quotient. On the event with no shortest-cell wrap, the shift is literal and adds to the old trace
\[
 M_0(X^2+1)^L F(X)\operatorname{Re}\big((X+i)^{D-L}\big)(u+vX).
\]
No more than 23 slots move. The displacement in each shortest cell divided by its side is O_b((11/sqrt(125))^n); the one-dimensional shortest-coordinate marginal grids have mesh 5^(-2n). A boundary strip and union bound give wrap probability at most ε_n=O_b((11/sqrt(125))^n+5^(-2n)). On no wrap the retained T is unchanged.

At a=−5 and −8 the reductions of F have multiplicity two, and X²+1 adds exactly L; the real factor is a unit because one of a±i vanishes there mod 13 and the other does not. The order L+2 Hasse coefficient is genuinely active in the actual uncut pole profile since L+2<128n. Its selected mod-13 digits change by respective nonzero multiples of u−5v and u−8v. The two forms are independent over F13. Coupling to the translated original law therefore bounds the total variation distance of (T,the two named digits) from Law(T)⊗Uniform(F13²) by ε_n. Every T-only predictor, including randomized ones, succeeds jointly with probability at most 1/169+ε_n. Poles in the same residue cluster do not give independent extra digits.

This is why a good physical completion and an unchanged post-cut target do not alone reproduce the literal uncut source flags. It is not a proof that a different charged source witness cannot exist.
