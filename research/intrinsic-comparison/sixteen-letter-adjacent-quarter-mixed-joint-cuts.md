# Adjacent joint cuts for a quarter and a mixed edge

On the original two-positive sign word, consider the incident edges \(12\) and \(13\). The [full quarter comparison](sixteen-letter-full-native-quarter-conditional-comparison.md) does not imply all joint tests on these two edges. This note identifies the first new test, gives a counterexample to that implication without changing the physical panel, and proves the full four-threshold comparison when the native quarter first cutoff is at most \(-5\) or at least \(5\).

Let \(X=(x_1+x_2)/\sqrt2\), \(Z=(x_1-a_3)/\sqrt2\) be the physical second scores, with independent half-normal endpoint magnitudes, and let \(S,T\) be the corresponding scores of the independent private panel. For first thresholds \(t,s\), write \(g(x)=\Pr(U_Q>t\mid S=x)\) and \(m(z)=\Pr(U_M>s\mid T=z)\). The actual mixed first register has the same conditional probability \(m(T)\) given the whole private panel. The conditional reverse rank tests the actual quarter upper flag by \(F_Q(X)<g(S)\), with the established uniform tie inside a finite atom.

## The exact new test and lower-order reductions

For both first scores, and auxiliary vs. literal second cuts \(d,e\), the difference to be tested is exactly
\[
 E\!\left[m(T)\left(g(S){\bf1}_{S>d,T>e}
             - W_{d,e}(g(S))\right)\right],\qquad
 W_{d,e}(v)=P(X>d,Z>e,F_Q(X)<v).
\]
This follows by conditioning on the private panel. It is not a comparison of independent re-samplings of either first mark. In particular with no mixed second cut, let \(b=F_Q(d)\), \(r(x)=E[m(Z)\mid X=x]\). The first new, three-cut test is
\[
 \int r(x)\bigl\{ {\bf1}_{x>d}g(x)-(g(x)-b)_+\bigr\}\,dF_Q(x)\ \ge0. \tag{1}
\]
It is the actual comparison of both first-score flags \(U_Q>t,U_M>s\) and the given quarter second flag \(D_{12}>d\). Keeping no second cut makes the comparison tautological.

If *only one* first-score flag is used, all such upper cuts with either or both second flags already follow. For the quarter first score the weight in the second-score test is
\({\bf1}_{x>d}P(Z>e\mid X=x)\), which increases in \(x\). Indeed \(x_1=(x+W)/\sqrt2\) with \(W\) standard normal truncated to \([-x,x]\). At a fixed percentile \(p\), \(W=\Phi^{-1}((1-p)\Phi(-x)+p\Phi(x))\) has derivative \((2p-1)\phi(x)/\phi(W)\), of magnitude at most one. Thus \(x_1\) increases at the same percentile as \(x\) increases, and \(a_3\) is independent. Layer cake with the verified one-edge quarter upper comparisons gives the claim, on the same actual \(U_Q\). For the mixed first score the weight \({\bf1}_{z>e}P(X>d\mid Z=z)\) increases in \(z\). Indeed \((x_1+a_3)/\sqrt2\) conditioned on \(Z=z\) is normal truncated below at \(|z|\); its percentile is 1-Lipschitz in the cutoff by the increasing Mills hazard. Adding \(z\), then the independently sampled \(x_2\), preserves stochastic increase. Apply the mixed one-edge upper comparison against its physical product. With neither first-score flag, equality is the exact literal panel property.

## Exact nonimplication on the literal geometry

This countermodel does **not** substitute for checking the accepted native \(g,m\). It preserves the literal panel geometry, the conditional reverse-rank architecture, all one-edge comparisons, and the original form of the opposite-pair allocation, and shows that these hypotheses alone do not imply (1).

Use \(d=4\), \(p_+=P(0<Z<4)\), \(p_-=P(Z<-1)\), and let
\[
 m(z)=\tfrac12+\epsilon\left(\frac{{\bf1}_{0<z<4}}{p_+}
                  -\frac{{\bf1}_{z<-1}}{p_-}\right),\qquad
 \epsilon=\tfrac1{40}\min(p_+,p_-).
\]
It is a valid conditional upper probability of mean \(1/2\), and every upper-cut covariance in \(Z\) is nonnegative because the entire negative perturbation is below the positive perturbation, and they have equal total mass. Realize all first thresholds by using fixed conditional distributions in the selected high and low half of one common first-score law; their conditional upper probabilities are \(a+b\,m\) with \(b\ge0\), so all one-edge comparisons hold. One can realize the same law by a constant .1 active row mass in the opposite-pair allocator: conditionally move the specified signed perturbation between the active high and low parts of .1 times the common law, keeping its total; the remaining .9 part is the common law. Both active probabilities stay nonnegative, the averaged active submeasure is unchanged, and \(3(1-.9^2)<1\). Other edge types and stamps can use unperturbed active rows or these same rows in their literal mixed score, preserving the common carrier and opposite products.

The associated \(r(x)\) is continuous and \(r(4)>1/2\). At \(X=4\), \(x_1=(4+W)/\sqrt2\), with \(P(W<-2)<.028\) by Mills. Thus
\[
 P(Z<-1\mid X=4)\le 2T(2\sqrt2)+.028\cdot 2T(\sqrt2)<.012,\qquad
 P(0<Z<4\mid X=4)>(1-.028)(1-2T(\sqrt2))>.76.
\]
Use that \(Z<X\) almost surely; also \(p_+<1/2\) and \(p_-=2T(1)^2>.029\). Hence the positive normalized contribution exceeds the negative one. As \(x\to\infty\), \(Z\mid X=x\) tends to infinity in probability, so \(r(x)\to1/2\).

Set \(b=F_Q(4)\). Select the quarter high mark exactly when its private percentile lies in
\[
 (b-\alpha b,b]\ \cup\ (1-\alpha(1-b),1].
\]
The conditional probability \(g\) of this upper flag is its indicator. Its marginal is \(\alpha\), and at every percentile cutoff \(a\), the selected mass below \(a\) is at most \(\alpha a\), with equality at \(a=b\); this is the terminal \(\alpha\) fraction of each of the two bands. Thus this table has ordinary one-edge PQD, more than is needed by reverse-rank comparison. As on the mixed side, any full continuous first-score marginal can be assigned by taking its upper \(\alpha\)-quantile and lower complement; the other conditional upper probabilities are \(a_0+b_0g\), \(b_0\ge0\). Then use the actual conditional reverse rank with the literal physical percentile for the whole first score. Select \(\alpha>0\) small so that the mean \(r\) on the first selected interval, near \(X=4\) from below, exceeds its mean on the second selected interval, arbitrarily far to the right. At \(d=4\) the unweighted comparison has equality. Since \(g\) equals 0 or 1, the weighted difference (1) is exactly \(\alpha b(1-b)\) times right selected mean minus left selected mean, strictly negative. The fine spectator laws and disjoint opposite products are still genuine.

## Actual retained mixed right tail: no monotone-weight shortcut

For the *actual* accepted and fully retained mixed upper flag \(U_M>5\), let
\(p=\int_5^\infty4K(u)\phi(u)/\mathcal Z(u)\,du\), with \(\mathcal Z\) the native positive patch denominator. For \(z\ge1/25\), the mixed conditional upper probability is exactly \(p\), since the native \(\alpha=\min(1,u^2z)\) is one. For any \(0<z<1/25\), \(m(z)>p\): on the forced interval \(5<u<z^{-1/2}\) it incorporates \(n_z(u)/q_M(z)\), strictly larger than \(4K(u)\phi(u)/\mathcal Z(u)\). At \(z=0\) the ratio of \(n_z(u)/q_M(z)\) to \(B(u)\phi(u)\) is \(\sqrt{2\pi}\,h(\kappa u)/\tau>13\) since \(u\ge5\); the ratio increases for \(z\ge0\), while \(4K/(B\mathcal Z)\le8/.936<8.55\). The excess is bounded below on some fixed subinterval, by restricting \(u\) to a compact interval with \(\alpha<1\). The remaining positive \(z\) have no negative deficit.

A direct completion of squares in \(W\) gives the conditional \(Z\)-density, up to \(2\sqrt2/(2\pi q_Q(x))\),
\[
 e^{-(x-2z)^2/6}
 \int_{\max(-x,2z-x)}^x
       e^{-\frac34(w+(x-2z)/3)^2}\,dw
 \qquad (z<x).
\]
The integral is uniformly bounded above, and bounded below on any fixed compact positive \(z\)-interval for all sufficiently large \(x\). Thus the positive excess arising from such an interval inside \((0,1/25)\) eventually dominates even a complete unit deficit on \(z\le0\), whose total is \(O(x^{-1}e^{-x^2/6})\). Meanwhile \(r(x)\to p\) since \(Z\mid X=x\to+\infty\) in probability. Hence the actual weight \(r(x)\) approaches its limit from above and is not nondecreasing. This does **not** decide the actual sign of (1). In particular it is not a failure of mixed PQD or of the already verified unweighted comparison.

## The earlier fine-spectator obstruction does not carry over

The old exact calculation used the pointwise inclusion \(x_2\ge100\Rightarrow U_Q\le-68\tau\), which followed from the unconditional reverse rank of the physical \(Q\) sum. It is false on the new carrier even if we also impose the old mixed auxiliary cut \(T>75\). Take literal \(0<x_1<1,\ 100<x_2<100.01\), so \(X<72\), and private \(T>75\), so \(S>T>75\). These jointly have positive probability by independence. The accepted native Gaussian cap gives
\[
 h_{-68\tau}(S)\le T_{\rm Gauss}(68+\rho S/\tau)/q_Q(S)
                 <e^{-8000},
 \qquad 1-F_Q(X)>2T_{\rm Gauss}(72)>e^{-2600}.
\]
Thus \(F_Q(X)<g_{-68\tau}(S)\) and the actual new quarter input exceeds \(-68\tau\) on this whole subset of the old fine-spectator and mixed-upper event. The needed old inclusion, including its noncoordinate subspace formulation when read on these flags, no longer holds. The literal fine spectator itself remains independent of the transported mixed first and second read, and the literal order \(T<S\) supplies the equal-threshold second-score nesting. This is a genuine change of the joint reading, not a renaming or loss of the fine cut.


## Verified regions of the new comparison

For the three-cut comparison, the one-first-score reduction gives \(C_r(d)=\int_{x>d}r\,dF_Q-(1-b)\int r\,dF_Q\ge0\). With \(h=1-g\), the difference in (1) is \(C_r(d)\) plus
\[
  \int_{x\le d}r(x)\min(h(x),1-b)\,dF_Q(x)
  -\int_{x>d}r(x)(h(x)-(1-b))_+\,dF_Q(x).
\]
Thus the 5,797 compact rectangles where the second integrand is pointwise zero transfer to the weighted test for every mixed first threshold. For the other 22,693 compact rectangles the strict margin exceeds \(1.65\cdot10^{-8}\). Adding a mixed first cut can reduce the difference by at most the omitted auxiliary mass, since the literal mass only decreases. The common first-score density is bounded by \(4\phi/3\), so the omitted first mass is less than \(1.43\cdot10^{-8}\) for \(s\le-5.6\). Consequently the whole compact set passes the three-cut test for these mixed thresholds. Adding both \(s\le-6\) and mixed second cutoff \(e\le-4\) costs at most \((4/3)\overline\Phi(6)+2\overline\Phi(4)^2<3.33\cdot10^{-9}\); this proves the four-cut test on the 22,693 strict-margin rectangles, not on the structurally zero rectangles by this argument.

## Full four-cut comparison on the quarter first-score exteriors

For the remaining argument let \(\mu\) be the common law of the two second scores, and \(A=\{X>d,Z>e\}\). The masses in the joint test are \(\mathbb E_\mu[mg1_A]\) and \(\mathbb E_\mu[mW_{d,e}(g)]\). The proof uses the native exterior bounds from the full quarter comparison and applies to all mixed first and both second thresholds.
The literal joint μ is TP2, meaning its two-by-two density minors at ordered input and output coordinates are nonnegative. Given shared x1, X and Z are independent translates of x2/√2 and −a3/√2. Their translated kernels are TP2 because each half-normal density extended by zero to the line is log-concave. Explicitly, each ordered minor compares two equally summed pairs of arguments of a log-concave function, and the diagonal pair lies between the off-diagonal pair; the zero-support cases follow by convexity of support. The density minor after integrating out shared x1 is the integral over u<v of the product of those two kernels' ordered minors, times the law of the independent shared endpoint at u and v. This follows by expanding the two products and pairing the (u,v) and (v,u) terms. Thus both conditional stochastic orders hold, and TP2 is preserved by multiplying the density by any nonnegative function of one coordinate, including m(Z). All arguments also hold for mass functions and the independent literal finite percentile tie on consecutive log-concave rational endpoint grids.

First weight by (m). if E_μ m=0 both masses vanish, otherwise set dμ_m=m(Z)dμ/E_μm. The actual mixed first upper-count inequality is E[m(Z)1_{Z>c}]≥E[m(Z)]P(Z>c) for every c. By layer cake it applies to the bounded increasing conditional weight P_μ(A|Z=z)=1_{z>e}P(X>d|Z=z). Therefore μ_m(A)≥μ(A). It also applies to {X>c}, so the X marginal of μ_m stochastically dominates the X marginal of μ.

Then weight by (g). under μ_m the conditional P(A|X=x) is increasing by TP2 (now with the original m factor retained). It suffices that g satisfy every positive upper-cut covariance under the X marginal of μ_m. For t≤−5, the independently accepted negative exterior shows g nondecreasing on all x>0. For t≥5, the independently accepted positive exterior gives:
  (i) g(x)<.028 T_Gauss(t) on 0<x≤1/4;
  (ii) g is increasing on [1/4,∞);
  (iii) E_μ g≥3.988 T_Gauss(t), from the exact Q marginal and its whole X-row lower bound.
The function g_up=1_{x≥1/4}g(x) is nondecreasing. By first-tilt marginal order, E_{μ_m}g≥E_{μ_m}g_up≥E_μg_up≥3.960 T_Gauss(t). Thus g minus its μ_m mean is negative throughout x≤1/4 and can change sign at most once from negative to nonnegative thereafter. Its mean is zero, so every upper-tail integral is nonnegative. This conclusion requires neither g monotone on the low x interval nor m itself monotone. Applying layer cake under μ_m and then the first tilt gives
   aux=E_μ[mg1_A]≥E_μ[mg] μ_m(A)≥E_μ[mg] μ(A).

For the literal count, writing k(x)=1_{x>d}P_μ(Z>e|X=x), TP2 makes k increasing; the percentile event F(X)<v selects a lower interval of mass v. Thus W_{d,e}(v)≤v E_μ k=v μ(A) by opposite monotonicity. In finite stages use the independent uniform percentile in an X atom, for which k remains nondecreasing in the percentile. Consequently lit≤μ(A)E_μ[mg]≤aux. Degenerate zero mass and limiting cuts reduce by continuity of probability; no unverified Gaussian moment identity is used.

Exact finite thresholds: choose endpoint grid weights rational and strictly log-concave, approximating the finite truncated half-normal masses. Use the already defined rational Q conditional table and mixed allocator preserving all displayed one-edge inequalities, private literal D panel, and literal/auxiliary tie independence. For the lower exterior, coarsen each desired g_t by consecutive raw Q percentile intervals with widths equal to the exact finite Q score atom masses. This preserves monotonicity in the Q column for all finitely many exterior U labels, as does product damping. Degree of monotonicity is not required: these constraints are linear with exact fixed finite Q margins and can be preserved in rationalization. For each desired upper exterior t choose an ordered Q grid breakpoint just above raw F(1/4). All subsequent raw intervals lie above 1/4, so their conditional averages are nondecreasing; continuity on the right at 1/4 and the strict native bounds allow an explicit rational low-column ceiling C_t arbitrarily close above .028 T_Gauss(t), with E_μg−C_t P(low)>C_t. These ceiling and mean conditions are linear too, and are strict. In the finite second-tilt proof replace g_up by g above that ordered breakpoint; the exact same sign-change conclusion applies. Keep these finitely many constraints in the ordinary product-damped rationalization, then refine the set of named exterior first-score cuts. At each finite stage all the displayed mixed first cuts and all actual second cuts are then exact on these grids. This is not a claim for arbitrary finite gridding or for treating an exterior threshold and a central atom as the same mark.


[Exact rational checks](sixteen-letter-adjacent-quarter-mixed-joint-check.js) cover the numerical comparisons in the countermodel and finite conditional-order controls. The continuum proof is not a statement for arbitrary finite gridding: an exact finite exterior stage must preserve log-concavity of the endpoint grid and the stated exterior one-edge shape. The native central four-cut comparison and the original non-bit/integral comparisons remain open.

The [complete weighted three-cut comparison](sixteen-letter-quarter-mixed-weighted-three-cuts.md) now treats both first cuts together with the quarter second cut at every threshold. The central four-cut comparison, and the separate three-cut test with only the mixed second score, are not asserted here.

The [additional mixed second-cut regions](sixteen-letter-quarter-mixed-second-cut-regions.md) give the full four cuts at high second thresholds and a separate central comparison with the mixed second cutoff. They do not close the general central region.
