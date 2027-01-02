# Near-minimum harmonic charge forces the paid marks toward the original target

**AP-007, 2 January 2027.** Independently checked on the actual finite \(E,F\) observer and the pure whole-information moving mark of [the original two-digit variation test](AP-007-old-complement-and-harmonic-deficit-tests.md). This is a quantitative obstruction to attaining the cheapest harmonic quadratic bill without already paying for the target. It is not a uniform upper bound.

Write \(B=I(E,F)\), \(L=\log5\), and \(P=\zeta_{w_2}(E+25F)\). Use the free whole-observer axes of [j38](../research/foundations-rebuild/print/first-variation-and-the-arithmetic-cost-of-nonuniform-samples.tex#L1415-L1474) to center each mark and direction. The distinguished original mark \(x=rB\) becomes zero. Let \(P'\) be the centered target, \(R=\|P'\|=\sqrt L\), and \(b_1,b_2,b_3\) the centered actual paid marks. Set \(a_i=\|b_i\|\), \(S=\sum_i a_i\), and \(C=\sum_i a_i^2\). Suppose the actual projected deficit is \(\Delta\) and
\[
  C\le R^2/3+\eta,\qquad \eta\ge0 .
\]
This measures excess over the limiting minimum at zero deficit, not over the arithmetic cost of an assumed minimizing witness.

**Use the distinguished evaluation, not another marked fibre.** Since the centered moved mark is zero, the initial symbol there is the actual evaluation \(H_v\) of the other marks at the unmarked point ([j33's zero-mark identification](../research/foundations-rebuild/print/the-arithmetic-height-of-first-variation-at-a-marked-point.tex#L1032-L1044)). The [second-order bound for adding a new mark](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L259-L283) gives \(m_j'\le\langle H_v,y_j'\rangle\) for the actual admissible lower variation after centering, at each stated finite step. The energy comparison in the zero-mark case extends to tight inputs without a finite-cost assumption, as in j38 L1531–1536. The information-axis translation cancels the projected adjustment, so the resulting unprojected deficit is precisely \(\Delta\). By product superadditivity through the actual parentheses of the target and the generic norm bound on \(H_v\),
\[
 d(H_v,P')^2\le\Delta .
\]
There is no loss proportional to \(1/t_j\).

The [fibre Lipschitz bound at this same point](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L187-L201), comparing with the system having only \(b_i\) nonzero, gives \(d(H_v,b_i)\le S-a_i\) since the latter fibre is exactly \(b_i\). Put \(e=\sqrt{\Delta}\); then \(d(P',b_i)\le S-a_i+e\). Apply CAT(0) convexity along the segment from zero to \(P'\):
\[
 d(b_i,P'/3)^2
 \le \tfrac23 a_i^2+\tfrac13(S-a_i+e)^2-\tfrac29 R^2 .
\]
Summing and applying Cauchy, then \(S^2\le3C\), gives the explicit estimate
\[
 \sum_i d(b_i,P'/3)\le
 \sqrt{3C+S^2-2R^2+4Se+3e^2}
 \le \sqrt{6\eta+4\sqrt{R^2+3\eta}\sqrt{\Delta}+3\Delta}=:\mathcal E .
\]

**At the actual requested penalty** the free observer-axis translations preserve \(H_\Lambda\) on the stated original centered flags. The Lipschitz property and homogeneity therefore give
\[
 \sum_{i=1}^3 H_\Lambda(z_i)
          \ge H_\Lambda(P)-\Lambda\mathcal E .
\]
Here \(z_i\) are the original uncentered marks. For actual competitors \(w_i\) the same lower bound on \(\sum_i\Phi(w_i)\) holds after adding \(\Lambda\sum_i d(w_i,z_i)\) to the error. This uses a separate comparison at each paid mark and sums the resulting inequalities; it does not assert additivity of height on independent factors. At exact minimal bill and zero deficit the paid centered marks are each \(P'/3\). A proof via *near* minimality only pre-pays \(H_\Lambda(P)\) to \(o(1)\) if the displayed error times \(\Lambda\) tends to zero; for example \(\eta=o(\Lambda^{-2})\) and \(\Delta=o(\Lambda^{-4})\) suffice. The usual first-variation requirement \(\Lambda\sqrt{\Delta}\to0\) alone is weaker.

**The fourth-root scale is real in the marked geometry.** Split the occupied two-digit profile by an angular cut into two half-mass masks, keeping all occupied prefix digits at each frequency on its chosen side. Their full flags \(P_1,P_2\) lie on the literal old \(S=E+25F\) chart. They are orthogonal with squared norms \(L\) and each has product \(L\) against \(B\). After centering, \(a_1=P_1\dotplus B^-/4,\ a_2=P_2\dotplus B^-/4\) have squared norms \(3L/4\) and mutual product \(-L/4\); their sum is \(P'\). In their common chart with the free axis adjoined, take the three paid marks
\[
 u_\pm=\tfrac13\bigl[
  (\cos\theta\pm\sin\theta/\sqrt2)a_1\dotplus
  (\cos\theta\mp\sin\theta/\sqrt2)a_2\bigr],\qquad u_3=P'/3
\]
for small positive \(\theta\), so all displayed coefficients are nonnegative. They have total quadratic bill \(L/3\), and the fibre is \((1+2\cos\theta)P'/3\). The single direction \(P'\) has the exact variation given by this common chart. Thus \(\sqrt\Delta=(2R/3)(1-\cos\theta)\) and each squared distance of \(u_\pm\) from \(P'/3\) is \((R/3)\sqrt\Delta\). This witnesses the fourth-root distance scale with \(\eta=0\) inside the original actor. It does not claim that the arithmetic prices of these mixed paid marks are separately known or that the height lower bound itself is sharp. A changed moving mark or a deliberately nonminimal paid bill is outside this near-minimum test.
