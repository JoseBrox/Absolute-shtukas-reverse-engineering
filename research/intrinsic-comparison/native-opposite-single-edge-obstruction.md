# A native bit moment alone forces an impossible opposite-split calibration

**Scope.** This strengthens the [two-edge opposite-grading obstruction](native-antipodal-two-edge-obstruction.md). It does **not** assume that the mixed covariance against a carried-bit refinement is additive, nor that any auxiliary split co-splits with the carried bit. It needs just one adjacent opposite-bias witness to force a forbidden **single-edge** configuration. The assumptions are actual total rank flags for the stated carry observations, their entropy/comparable laws (including covariance zero for the independent carried bit), one native base bit moment, the fixed within-edge coefficient pairing and residual norms, the two local fine-sign comparisons, and the equal tables specified below. Relinquishing these coefficient/comparability assumptions is not ruled out.

## 1. Force the own opposite biases using one total rank carry

Use the bits, quarter entropy notation, and split biases of the earlier two-edge note. Write \(f=(x,y)\), \(g=(x,z)\). In this section compare **total** flags, not only their auxiliary components. The carried bit \(B_y\) and the adjacent opposite-bias split \(C_g^-\) are independent observations; require that their total flag covariance is zero. Let \(L=(B_y,C_g^-)\) be their actual carried-bit refinement. The native entropy squared norms in units of \(\log 2\) are respectively \(1,3/2,5/2\). Require the comparable pairings for **both** \(B_y\le L\) and \(C_g^-\le L\), hence \(1,3/2\). Then
\[
 T=B_y*C_g^-,\qquad \|T\|^2=5/2,\qquad
 \langle L,T\rangle\ge1+3/2=5/2.
\]
The first norm is computed in an actual pair grid of \(B_y,C_g^-\); the inequality is rank-convolution superadditivity. Cauchy in the pair grid \(L,T\) forces **literal equality of their flags**. There is still no reason for the pairing of another mark against \(T\) to be additive.

But \(C_f^+\le L\) since \(L\) reveals \(x,y\). Set \(k=\langle C_f^+,B_y\rangle\). Superadditivity now gives the directional inequality
\[
 \langle C_f^+,C_g^-\rangle
    \le \langle C_f^+,L\rangle-k=3/2-k .
\]
The paired tables of \((C_f^+,C_g^-)\) and \((C_f^+,C_f^-)\) are the same, up to permuting rows and columns:
\(\bigl(\begin{smallmatrix}0&0&4\\0&0&4\\4&4&0\end{smallmatrix}\bigr)\).
Require that they have the same total covariance. On the **own** opposite-bias pair retain the native coefficient dot \(5/4\) and auxiliary split norms \(1/2\). Let \(D_+,D_-\) denote those auxiliary flags rescaled to unit norm. Their covariance \(s\) satisfies
\[
  1\le 5/4+s/4
       =\langle C_f^+,C_f^-\rangle
       \le 3/2-k .
\]
The lower bound uses pairwise Cauchy, not additive carrying. Consequently with the native base bit moment \(k=1/2\), \(s=-1\): in their genuine pair splitting the two auxiliary flags have opposite score assignments. If the rest of these assumptions hold but \(k=1/2-\varepsilon\) varies, then \(\varepsilon\ge0\) and \((1+s)/2\le2\varepsilon\).

## 2. A one-edge obstruction even without the merged and outgoing tests

On \(f\) all four singleton partitions are pairwise disjoint. Require equality of their within-edge distinct-label comparisons (same table \(\bigl(\begin{smallmatrix}0&4\\4&8\end{smallmatrix}\bigr)\)), fixed singleton coefficient norms and dot \(2p^2\), and auxiliary norm \(\sqrt R\) with \(R=2p(1-p)\). Their unit auxiliary flags \(U_i\) then have a shared distinct-label covariance \(r_0\). On each of the two bias choices require the **two fine** unit pairings \(+\rho\), \(\rho=p/\sqrt R\), as forced by the native own coefficient pairing \(3p/2\) and comparable total \(2p\). No own merged sign is needed here.

Write \(R_\rho=\rho^2\), \(\ell=(1+r_0)/2\), and for the two opposite groups let \(F=(U_1*U_2)/2,\ G=(U_3*U_4)/2\), using one group fine on each bias. Actual pair splittings give \(\|F\|^2=\|G\|^2=\ell\). By superadditivity \(\langle F,D_+\rangle,\langle G,D_-\rangle\ge\rho\); hence \(\ell\ge R_\rho\). Double superadditivity gives \(\langle F,G\rangle\ge r_0\). Therefore the norm of the difference in an actual \(F,G\) pair grid is at most \(\sqrt{2(1-\ell)}\).

If \(D_+,D_-\) are exactly opposed, \(\langle G,D_+\rangle\le-\rho\). This uses the nonpositive sum for an opposed pair, which follows from \(D_+*D_-=0\) and superadditivity. For any \(H,F,G\), the pair-grid inequality
\[
 |\langle H,F\rangle-\langle H,G\rangle|\le\|H\|\|F-G\|
\]
follows by writing \(F=G*(F-G)\) and \(G=F*(G-F)\) in their **actual pair grid**, and applying superadditivity and two-flag Cauchy. Thus \(2\rho\le\sqrt{2(1-\ell)}\), implying \(\ell\le1-2R_\rho\). Combined with \(\ell\ge R_\rho\), this demands \(R_\rho\le1/3\), whereas \(R_\rho=p/[2(1-p)]>1/3\) by \(3^5<2^8\). No common grading repair, adjacent singleton comparisons, same-bias cross split comparison, or outgoing-zero test was used.

### Quantitative base-bit deviation: an angular bound

Write \(R_\rho=\rho^2\). The pair-grid norm distance is a metric for the present argument. Indeed take \(D=F-G\) in an actual \(F,G\) split; then \(\|D\|^2=\langle D,F\rangle-\langle D,G\rangle\). Insert any flag \(H\) and apply the Lipschitz estimate twice to get \(\|F-G\|\le\|F-H\|+\|H-G\|\) after dividing by \(\|D\|\). Hence for unit flags the angles \(\theta(F,G)=\arccos\langle F,G\rangle\) obey the spherical triangle inequality. If \(\theta(F,H)=\alpha,\theta(H,G)=\beta\) and \(\alpha+\beta<\pi\), put Euclidean model points at angles \(\alpha,-\beta\) around the ray of \(H\). Their joining segment crosses that ray at \(t\ge0\). The actual rank distances from \(F,G\) to \(tH\) equal the two Euclidean distances by the pair norms. The rank triangle through \(tH\) therefore bounds the chord \(\|F-G\|\) by \(2\sin((\alpha+\beta)/2)\). The case \(\alpha+\beta\ge\pi\) is automatic.

Apply this to the chain \(D_+,F/\sqrt\ell,G/\sqrt\ell,D_-\). Then
\[
 \theta(D_+,D_-)\le2\alpha+\beta,\qquad
 \alpha=\arccos\sqrt{R_\rho/\ell},\qquad
 \beta=\arccos(2-1/\ell).
\]
For \(\ell\ge R_\rho>1/3\) the bound is below \(\pi\): in fact
\[
 \cos(\alpha+\beta/2)
  =\frac{\sqrt{R_\rho(3\ell-1)}-\sqrt{(\ell-R_\rho)(1-\ell)}}{\sqrt2\,\ell}>0,
\]
since the difference of squares in the numerator is \(\ell(\ell+2R_\rho-1)>0\). The derivative of \(2\alpha+\beta\) in the interior has sign of
\[
 \frac{\sqrt{R_\rho}}{\sqrt{\ell-R_\rho}}
       -\frac1{\sqrt{(1-\ell)(3\ell-1)}}.
\]
Squaring positive terms reduces its sign to that of \((4R_\rho-1)-3R_\rho\ell\). Thus the maximum occurs at \(\ell_*=(4R_\rho-1)/(3R_\rho)\), in the stipulated range, where \(\cos(\alpha+\beta/2)=\sqrt{(3R_\rho-1)/2}\). Consequently
\[
  d=\frac{1+\langle D_+,D_-\rangle}{2}\ge\frac{3R_\rho-1}{2}.
\]
With \(d\le2\varepsilon\) from §1, **this one carried-bit moment** must satisfy
\[
    \varepsilon=\tfrac12-k\ge\frac{3R_\rho-1}{4}
       =0.00592975357146\ldots .
\]
The checker certifies the number by rational intervals. This is not an endpoint construction of the full total system.

The angular estimate on \(d\) is sharp for the **isolated one-edge auxiliary comparisons used here**. At \(\ell=\ell_*\), use two Euclidean planar vectors \(F,G\) of norm \(\sqrt\ell\) at angles \(\beta/2,-\beta/2\) around the bisector, and unit \(D_+,D_-\) at angles \(\beta/2+\alpha,-\beta/2-\alpha\). With two extra orthonormal scalar axes \(e_1,e_2\) perpendicular to the plane, take singleton scores \(F\pm\sqrt{1-\ell}\,e_1\) and \(G\pm\sqrt{1-\ell}\,e_2\). The four unit norms and six equal covariances \(r_0=2\ell-1\) are exact, and each pair of prescribed fine signs is exactly \(\rho\). These scores can be realized on an ordinary finite scalar grid with independent symmetric two-point axes. They do **not** realize the fixed total coefficients, both merged signs, or the carry equations; sharpness is only for the auxiliary inference.

## 3. Limit robustness, independent of compactness of cut grids

Both arguments use only finitely many norms and pairwise inequalities. In a sequence of approximate finite rank sheets, assume the total norm/comparability/independence limits of §1, the stated fixed within-edge coefficient and local signs, and the equal-table limits. The actual \(T=B_y*C_g^-\) on each sheet has norm squared tending to \(5/2\), and \(\langle L,T\rangle\) tends to \(5/2\) by the same two-sided comparison; hence \(\|L-T\|\to0\) in their actual pair grid. The pair-grid Lipschitz estimate transfers the comparison with \(C_f^+\), without requiring it to co-split with \(L,T\). This forces the same limiting bound on \(s\). The fine-half norms and comparisons then pass through the same inequalities of §2, taking a convergent subsequence of \(r_0\) if the same-edge parameter has not been fixed. In particular the native \(k=1/2\) remains impossible. This argument neither assumes Gaussian tails nor obtains exact antipodes at intermediate finite stages: it is continuous in the finite comparison data and can use the quantitative \(d\)-inequality directly.

**Relation to prior work.** The structural input is a subset of the tables of CP113-Q §3, but this proof is a rank-convolution obstruction rather than that paper's scalar Gram argument. It strengthens the exact/approximate two-edge result by dropping the mixed four-zero assumptions, the lifted covariance additivity assumption, all adjacent singleton calibration, and exact within-edge merged signs. The rank packet examples calibrating selected local and outgoing comparisons remain valid in their stated domains.

[Exact checker for the numerical constant](../../computations/check_native_opposite_one_edge.py).
