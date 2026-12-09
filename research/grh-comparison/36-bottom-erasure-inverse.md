# CP-058 / CB61 — The actual inverse cost of forgetting the cyclotomic bottom

**Scope:** D/main, F0.5c. This is a new restriction on comparisons that erase the actual bottom Tate cohomology line. Use AP65/AP69 on their modern rational period and integral lifting inputs, CB38–39/CB49, and the actual source lattices of CB37/CB41. No additional period theorem is assumed. The construction below is a test of possible target compression, **not** a replacement of the actual common quotient by a more favorable assigned metric.

## CB61a. All active primes: a depth loss even with a nonzero bottom

Fix an active Tate completion, even \(k\ge4\), \(d=v_p(t)=d'_p>0\). Retain AP69's actual rational cohomology classes and their markings:
\[
 X,\quad Z=C+A,\quad H=X-r_pZ,\qquad v_p(r_p)\ge d .
\]
Here \(C\) is the bottom cyclotomic term, \(A\) the analytic even direction, and \(H\) the marked relation. Use the actual rational-image integral lattice \(\Lambda=\operatorname{im}H^1(\mathbb Q_p,T_p)\) and its zero-valuation sublattice \(L\), as in CB49. All orders may be negative if the actual weight normalizations are not integral.

Let \(\mathcal B\) denote the entire rational line obtained by including \(H^1(\mathbb Q_p,\mathbb Q_p(k+1))\) into the local cohomology of \(V_p\); this inclusion is injective, since the quotient of the coefficient by its bottom has no rational invariants (its Tate grades all have nonzero weights). The line lies in \(L[1/p]\). In particular \(\mathcal B\) is defined even if the actual \(C\) is zero. Use the **actual quotient-image lattice**
\[
 L_1=L/(L\cap\mathcal B)
\]
in the rational quotient. Denote images in this quotient by tildes. Form \(L_2\) by quotienting \(L_1\) by its saturated intersection with the rational line of \(\widetilde H\). Define \(L^{\rm mix}_{\rm nb}\) to be the image of the full integral lattice \(\Lambda\) in
\[
 H^1(\mathbb Q_p,V_p)/
   (\mathbb Q_p\eta+\mathbb Q_p H+\mathcal B).
\]
Using AP65's nonbottom minor of \(X,Z\) (the rows \(0,1\), or the specified rows \(0,2\) at the ternary exception), \(\widetilde H,\widetilde Z\) are independent. The row indices here are strictly below \(k\). Also \(\eta\) has nonzero valuation. Thus the rational distinguished class survives these quotients. The question is its order, not whether the bottom-free quotient can be defined.

Use \(E=C^-_{p,k}+B_{p,k}+|v_p(u)|\) and \(L^*_{p,k}\) of AP69. The absolute actual cube lifting and the analytic coordinate estimates of AP69.3 yield
\[
 \operatorname{ord}_{L_1}(\widetilde X)\ge d-E,\qquad
 \operatorname{ord}_{L_1}(\widetilde Z)
    =\operatorname{ord}_{L_1}(\widetilde A)\ge 2d-E .
\]
Therefore \(s_1:=\operatorname{ord}_{L_1}(\widetilde H)\ge d-E\). Put \(b_2=\operatorname{ord}_{L_2}(\overline Z)\). Quotienting a lattice by a saturated rational subspace cannot decrease the order of its image. Hence \(b_2\ge 2d-E\). The elementary exterior-order identity gives
\[
 s_1+b_2=\operatorname{ord}_{\wedge^2 L_1}
                         (\widetilde X\wedge\widetilde Z).
\]
The contraction to degree one (degree two at the ternary exception), with the integral multipliers of AP69b, kills the original bottom, since \(k\ge4\). It factors through the actual integral quotient image \(L_1\). Consequently the identical nonbottom-minor argument in AP69b bounds this exterior order from above by \(3d+L^*_{p,k}\). This use of that argument requires only the actual smaller-degree integral lattice bound and the given rational minor; it does not assert that the original \(L\) is a diagonal lattice. We obtain
\[
 \boxed{2d-E\ \le b_2\ \le 2d+E+L^*_{p,k}.}                 \tag{61.1}
\]
In particular the bound is independent of the actual value or order of \(C\).

Removing \(\eta\) further enlarges \(L_2\) into \(L^{\rm mix}_{\rm nb}\) under the canonical identification of the rational quotients. As in CB49, the valuation image is rank one, so this is a cyclic enlargement. Its exponent is at most \(v_p(D_kd)\): for \(y\in\Lambda\), remove the valuation by subtracting \(v(y)\eta/d\), with \(v(\eta)=d\). Multiplication by \(D_kd\) puts the result in \(L\) because \(D_k\eta\in\Lambda\) and \(v(\Lambda)\subseteq\mathbb Z_p\). This last integrality uses the original-base even-weight Tate identification of GT7; if using split restriction and a normalized extension valuation one may instead charge the fixed splitting factor 2. Passing to the two saturated zero-valuation quotients preserves the inclusion. Hence the actual full mixed-image order satisfies
\[
 2d-E\ \le b^{\rm mix}_{\rm nb}
    \le 2d+E+L^*_{p,k}+v_p(D_kd).                          \tag{61.2}
\]
The same harmless fixed splitting allowance applies if using the alternative convention. This is the inverse order when the target image line has the actual saturated quotient-image lattice. The reduced factor \(p\) must be used on both source and target; it cancels in computing their signed order difference. The CB41/CB37 finite source sandwich adds the usual local normalization errors. We do not equate this new bottom-free target with the original AP70 target or its inverse order.

## CB61b. Consequence for the actual comparison and logistic tests

For fixed \(p,k\), forgetting the bottom forces positive inverse log loss \(2d\log p+O_{p,k}(\log(2+h))\) on this active-prime comparison, even if the actual cyclotomic class is nonzero and primitive. More generally (61.2) is uniform with the displayed weight allowances. A functional integral on the unmodified quotient-image lattice and killing the whole bottom line evaluates on the distinguished reduced generator with the corresponding extra divisibility, when expressed using the matching reduced dual. To produce a primitive detecting functional using this compression, one must account for the inverse order, not just for rational nonvanishing. This also applies to the bottom-annihilating subspace of the non-de-Rham rational marked dual identified in (60.2).

On the simultaneous-degeneration families of CB55, take any prescribed prime \(p\in S_0\) with positive allocation \(\alpha_p\). The actual corrected depth satisfies \(d\log p\ge ((\sqrt e-\lambda)\alpha_p-o(1))\sqrt H-O(1)\), where \(H\) is the auxiliary height and \(h\le H\). At the AP20 cutoff \(k=O((1+h)^{1/5})\), the fixed-prime weight allowances in (61.2), the finite source factors, and the additional valuation saturation allowance have total log size \(O_{S_0}(k\log(2+k+h)+\log(2+h))\). This is \(o(\sqrt H)\). Thus even on the common weight progression of CB56 for which the **full** local quotient has small inverse cost at \(S_0\), this bottom-erasing compression has inverse loss \(\Omega_{S_0}(\sqrt H)\) at each such fixed prescribed prime. In particular it cannot have inverse cost \(o(\sqrt h/\log h)\) uniformly on these families. The statement concerns the guaranteed deficit scale, not a bound in terms of the unknown actual deficit along the constructed sequence, and does not assume \(h\sim H\).

For a separate linear-height obstruction fix a good-normalization odd prime, for example \(p=11,k=4\), and use the primitive balanced triples
\[
 (a,b,c)=(p^d,p^d+1,2p^d+1),\qquad d\longrightarrow\infty .
\]
At the \(a\)-channel prime the corrected contact is \(d\), and \(h=d\log p+O(1)\). Formula (61.2) implies inverse cost at least \(2h-O_k(\log(2+h))\) for the actual bottom-free mixed-image comparison there. All three channels are active eventually. We do not assert that these balanced triples have a fixed large positive height deficit. This is an obstruction to a specified two-sided comparison (including inverse extraction) or to a normalized bottom-blind dual, not to an arbitrary one-sided forward map into an independently lower-bounded target. In particular (61.2) does not give the desired independent lower bound.

## CB61c. Exact finite-degree truncations at good primes

At a good-normalization odd prime \(p>k+2\), truncate the local symmetric Tate representation through bottom index \(r\), with \(1\le r<k\). To avoid confusion with the global parity restriction, this is a **local** operation on the Tate Kummer model. The normalized iterated symmetric contraction, using the augmentation of \(H_q\), identifies the quotient by the grades \(>r\) with \(\operatorname{Sym}^r H_q(1)\). Its factors on grade \(j\le r\) are \((r)_j/(k)_j\), units at these primes, and it kills the other grades. The induced coefficient map is integral and surjective in this range. Its kernel has graded characters \(\chi^{j+1}\) for \(r<j\le k\), so its integral \(H^2\) vanishes by local Tate duality: the dual characters after the Tate twist are \(\chi^{-j}\), nontrivial modulo \(p\) because \(0<j<p-1\). Thus the actual cohomology-image lattice of the quotient is the image of the actual full lattice, and this holds on the zero-valuation sublattices by the common top projection. No integral full-lattice diagonalization is required for this step.

Let \(s_r,b_r\) be the actual zero-valuation orders of the projected marked line and surviving quotient class, respectively, in degree \(r\). The actual rational formula on the retained rows has \(X_j\) of valuation \(d\), and the even analytic \(Z_j\) of valuation \(2d\); the scalar multipliers from contraction are units. In each series the first term has strictly least valuation, as in AP65, and the original bottom has been killed. Applying GT24 in degree \(r\) gives \(s_r\ge d-(2r+1)\), \(b_r\ge 2d-(2r+1)\). The degree-one contraction and its actual determinant \(p^3\) of CB25 give exterior order at most \(3d-3\) (the \(0,1\) minor, with unit multipliers, has valuation \(3d\)). Consequently
\[
 2d-(2r+1)\le b_r\le 2d+(2r+1)-3 .                        \tag{61.3}
\]
Full mixed-image saturation costs at most an additional \(v_p(d)\) at these good normalizations. In particular fixed lower-degree compression does not remove this depth loss by making the degree independent of \(k\).

For \(r=1\) the exterior determinant is exact because it is the full two-dimensional zero-valuation lattice determinant. Also the first-logarithm bound gives \(s_1\le d-1\), whereas GT24 gives \(s_1\ge d-3\) in this degree-one calculation (here \(s_1\) denotes the degree-one truncated order). It follows that
\[
 b_1=3d-3-s_1,\qquad 2d-2\le b_1\le 2d .
\]
The bound does not require the high-power diagonal condition.

In the actual high-power regime of CB25, \(q=q_0^{p^M}\) with \(M\ge k+1\), the degree-\(r\) zero-valuation lattice in the contracted Hodge coordinates has exactly the factors \(p^{j+1}\mathbb Z_p\), \(0\le j\le r\). This follows either by projection of the proved diagonal lattice or by CB25 in degree \(r\); it is not assumed for general parameters. The smallest order of \(X-r_p Z\) is \(s_r=d-r-1\). Every \(i,j\) nonbottom minor, \(i<j\le r\), has valuation at least \(3d\): the leading coefficient ratios of the even to the moving series differ by \(2^{i-j}\), so for the **top two indices** \(i=r-1,j=r\) their difference is a unit. For nonadjacent pairs it suffices that the minor has valuation at least \(3d\) (and it may be larger if \(2^{j-i}=1\bmod p\)). Thus the unique least possible integral-lattice wedge valuation is attained at the two highest indices and equals \(3d-(2r+1)\). The exact result is
\[
 s_r=d-r-1,\qquad b_r=2d-r.                               \tag{61.4}
\]
Only the adjacent-pair unit assertion is needed. If in addition the matching Kummer/valuation divisibility condition of CB59 holds, the CB59 reference-cocycle proof works after this integral contraction: \(R/d\) is integral and the analytic difference between the \(\eta\) and the \(Z\) tails has order at least \(v_p(d)\). Hence the extra mixed order is \(\max(v_p(d),b_r)=b_r\) in this deep case. Outside the matching condition we retain the actual extra-saturation bound rather than assert it is zero.

Equations (61.1)–(61.4) explain why the full cyclotomic grade is substantive in the comparison. They are restrictions on the specified ordinary lattice quotients/dual annihilators; they do not prove that a new independently metrized derived target must have these same orders. In particular the active-place forward budget of CB38 for the original common quotient is unchanged.

**Verification and limitations:** the finite arithmetic script check_dual_bottom_irregularity.js checks the diagonal row-order minimum and mixed cyclic index models, not the actual higher period comparison. The statements on actual classes follow on AP65/AP69, GT24/CB25, GT7 and AP70/CB49 as pinned inputs; modern rational period formulas retain their stated audited comparison-theorem dependencies and independent expert review. The higher integral supported trace remains separate. No independent marked lower bound, AP4 or RAG-P1.
