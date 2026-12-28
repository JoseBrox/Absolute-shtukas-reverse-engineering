# A separate-cut obstruction on the named AP25m receiver

This is a finite-cap test of the native boundary in the [AP-007.34j audit](../audit-of-exterior-powers-at-a-finite-place.md), using the original named [AP25m primitive rectangle and pricing identities, §§2–3](../exact-two-prime-tradeoff-on-original-rectangles.md#2-a-section-realizing-the-selected-profile). It is not a new scalar rate or an obstruction for the full marked image.

Write \(R=\mathbf Z[(\mathbf Z\setminus(2\mathbf Z\cup7\mathbf Z))^{-1}]\) for the ring obtained by inverting all integers coprime to 14. Let \(h=(1+,4)\), \(z=(2+,4)\) as labels; the corresponding left vectors are \(y=(1,2)^t\) and \(z_0=(1,7)^t\). The named receiving left column \((2+,1)\) has vector \(x=(1,0)^t\). The projected right coefficient from \(h\) into receiver \(2+\) is 2. Fix a positive-rank primitive subband \(W\) in \(H_{12}\boxtimes P'_L\); take the existing inclusions into the two named receivers when both are admitted.

On the summed-score cell the two published relative prices are calibrations of one coefficient factorization:
\[
      W\longrightarrow W_x\oplus W_z,\qquad
      w\longmapsto(10w,w),\qquad 14y=10x+4z_0.
\]
Here the right-hand evaluation uses \((x,4z_0)\), and \(w\) denotes its given images in the receiver bands. The factorization commutes with reduction on these primitive inclusions. At 7, \(4\) is a unit on the second target slot, so the actual unscaled target column \(z_0\) gives coefficients \((10,4)\). At 2, the factor \(7\) is a unit on the same source; dividing by it gives \(2y=(10/7)x+(4z_0)/7\). This only organizes the published identities on the common cell; no common free model for the entire flag is assumed.

**A genuine separate endpoint cutoff breaks this particular lift.** Take a thin interval \(J\) of positive rank in the original left \(S_1\) coordinate inside \(P'_L\), of width strictly less than \(\min(d,U-V)\), and let \(W\) use that slice. The three left scores of \(h,(2+,1),(2+,4)\) on \(J\) are \(S_1+V+d,S_1+U,S_1+V\). Choose the left cutoff strictly between
\[
  \sup_J(S_1+V)\quad\text{and}\quad
  \inf_J(S_1+V)+\min(d,U-V).
\]
Thus the high source \(h\) and receiving \(x\) are admitted on this same slice but the low receiver \(z\) is not. The original right score of \(h\) on \(H_{12}\) is \(S_{1,R}+t_1\in[-d,0]\) and the score of the receiving \(2+\) columns is larger by \(d\), so any right cutoff below \(-d\) retains all the named right bands. The right and left \(S_1\) directions are on separate physical supports. The inequalities are strict; one can use the existing primitive threshold bands inside the indicated interval.

In the 7-calibration the surviving projected source has second component \(28\), nonzero modulo \(49\); in the 2-calibration it has second component \(4\), nonzero modulo \(8\). On the primitive slice each such second image has length equal to its rank at the indicated cap, since \(v_7(28)=1\) and \(v_2(4)=2\). The remaining named receiving image, from \(x\), has zero second component. Therefore there is no factorization through just these two named receiver legs commuting with the separate endpoint cutoff and these reductions. Other columns or a larger receiver may still recover the component. This does not decide the unrestricted simultaneous intersection problem, and it does not identify AP34j’s logistic direction with the original conditional Gaussian cuts.

## Other columns of the same receiving group cannot repair a high band

Take \(J_R\) to be a bounded positive-rank interval in the common right
\(S_1/S_3\) frame inside \(H_{12}\). Keep the right cutoff below \(-d\).
Set \(\delta=\min(d,U-V)/4\). For a sufficiently large positive left
cutoff \(c\), set \(u=c-V\) and use the original \(S_1\) band
\(L=\{u-2\delta\le S_1<u-\delta\}\subset P'_L\).
The high source and \(x\) pass the cutoff on \(L\) with margin at least
\(2\delta\). In the same group, label 4 is supported in
\(Z_c=\{S_1\ge u\}\), while labels 2 and 3 have source domains
\(Q_c=\{S_2\ge c+U\}\) and \(R_c=\{S_3\ge c+V\}\), respectively.

In the actual right inverse restrict to the primitive band \(J_R\) of
receiver \(2+\). The right section on this band has determinant 3, a
unit at both primes. Project to the second left coefficient and quotient
by the primitive submodule on \(J_R\boxtimes Z_c\). The same-frame
primitive decomposition separates \(L\) and \(Z_c\) at each cap, so the
quotient retains \(J_R\boxtimes L\) with its scalar images. The \(x\)
image is zero and the whole label-4 image dies in the quotient. The
projected high source, restricted to \(J_R\boxtimes L\), has image of
length \(r(J_R)r(L)\) at \(7^2\) and \(2^3\), by the coefficients
28 and 4 computed above. This uses the
[raw product and cap rules](../primitive-products-at-every-depth.md)
on the disjoint right and left supports.

At cap depth \(n\), the two other receiving columns together contribute
image length at most \(n\,r(J_R)(r(Q_c)+r(R_c))\): each contribution is
a linear image of its primitive product cap, even if its own left
frame does not split along the \(S_1\) bands. This avoids inferring
anything about intersections from independent or joint Gaussian laws.
The original score triples have the same normal marginal, with density
\(f_\sigma\). For \(u-2\delta>0\), monotonicity on the positive half-line
gives \(r(L)\ge\delta f_\sigma(u-\delta)\).
Since \(U>V\), the Gaussian tail inequality gives
\[
  r(Q_c)+r(R_c)\le \frac{2\sigma^2}{c+V} f_\sigma(c+V).
\]
The ratio of this upper bound to the lower bound for \(r(L)\) tends
to zero as \(c\) grows: \(c+V>c-V-\delta\) is separated by the
constant \(2V+\delta\). In particular fix \(c\) so the ratio is below
\(1/6\). The escaped length, measured modulo the image of the whole
same-\(2+\) receiving group after the indicated quotient, is then
greater than \(\tfrac12 r(J_R)r(L)\) at both original caps. This makes
the common positive-rank obstruction quantitative without choosing a
common missing vector.

This holds in the faithful completed original caps; the strict length
margin survives sufficiently fine same-frame meshes at each fixed cap
by the rank-strip bounds. No claim is made for arbitrary unscaled
finite-word meshes. This still does not test repair by any other right
group, or a full joint tensor intersection.
