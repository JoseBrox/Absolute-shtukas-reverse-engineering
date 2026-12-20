# A uniform four-cut range on one finite original carrier

**Theorem.** On the actual public retained construction, with the original adjacent quarter/mixed pair on a two-positive word, the auxiliary count minus literal count for
\[
 U_Q>t,\qquad U_M>s,\qquad D_Q>d,\qquad D_M>e
\]
is strictly greater than \(2\cdot10^{-7}\) throughout
\[
 -2/5\le t\le37/10,\qquad |s|\le1/2,\qquad 1\le d\le9/4,\qquad -\infty\le e\le3/10.
\]
At \(e=-\infty\) omit just that mixed second cut. At every finite \(e\) both second cuts remove positive mass from the other second cut of the shared literal panel, by the genuine half-normal endpoint geometry and \(e<d\). There is **one sufficiently refined finite integral realization from the original nested-score construction** with this sign and conditional-on-word probability gap \(>10^{-7}\) for every threshold tuple of this whole range, including the omitted mixed cut. No arbitrary refinement or larger uncalibrated marked diagram is claimed. This does not decide the remaining full central four-cut conjecture.

This uses the [original counting formulas](sixteen-letter-adjacent-quarter-mixed-joint-cuts.md), [retained mixed distribution](sixteen-letter-native-right-and-thick-left-retention.md), [weighted quarter comparison](sixteen-letter-quarter-mixed-weighted-three-cuts.md), and [near-zero conditional calculation](sixteen-letter-quarter-mixed-four-cuts-near-zero.md). The given coefficients and carried restrictions are unchanged.

## The exact residual step cannot hurt the four-cut comparison

For quarter 12 and adjacent mixed 13, let \(X,Z\) and \(S,T\) be independent literal and private copies of \(\mu\), the common two-score law on the actual half-normal endpoints. Let \(F=F_Q\), \(g(x)=P(U_Q>t\mid S=x)\), \(m(z)=P(U_M>s\mid T=z)\), \(A=\{S>d,T>e\}\), and \(a_A=\mu(A)\). The actual literal \(U_Q\) cut is \(F(X)<g(S)\), with the established conditional rank tie. Define \(W(v)=P(X>d,Z>e,F(X)<v)\) and
\[
 J(z)=1_{z>e} E[g(S)1_{S>d}\mid T=z]-E[W(g(S))\mid T=z].
\]
The exact comparison is \(\Delta=E[m(T)J(T)]\) and \(-a_A\le J\le1\). This conditions on the actual unchanged mixed first law given the whole private panel, and does not assume conditional independence of adjacent second scores.

Let \(D_0=E[J(T)]\) and \(k(x,e)=P(T>e\mid S=x)\), which increases in \(x\) on the true panel. This stochastic order is the existing TP2 order; alternatively given \(S=x\), the difference coordinate of its two positive endpoints is a symmetric standard normal truncated to \([-x,x]\), with each percentile 1-Lipschitz in \(x\), so the common endpoint can only increase at a fixed percentile. The independent remaining negative magnitude preserves the order. The exact single-Q first difference with quarter second cutoff alone is \(Q_t(d)\ge0\). More explicitly, its signed marginal density against \(dF\) is \(f(x)=g(x)-P(F(x)<g(S))\), of zero mean, with nonnegative integral on every upper tail. The actual \(D_0=\int f(x)1_{x>d}k(x,e)\,dF\); remove \(k(d,e)1_{x>d}\) and use layer cake on the nonnegative increasing remainder. Thus
\[
 D_0\ \ge\ k(d,e)Q_t(d)\ \ge0.
\]

For each real \(z_0\) put \(I=1_{T>z_0}\). If \(e\ge z_0\), then \(J\le0\) on \(T\le z_0\), so \(E[IJ]\ge D_0\ge0\). If \(e\le z_0\), the mixed second cut is automatic for the auxiliary contribution on \(I\). Forgetting it for the literal contribution can only increase that contribution and gives precisely
\[
 E\!\left[r(S)\left(g(S)1_{S>d}-(g(S)-F(d))_+\right)\right],
 \qquad r(x)=P(T>z_0\mid S=x),
\]
as a lower bound for \(E[IJ]\). The original weighted Q three-cut argument applies: it needs only that the normalized \(r\,dF\) stochastically dominate \(dF\), and here \(r\) itself increases by the actual conditional order. In our stated t,d box all arrays in that weighted proof use only this dominance; the pre-existing controlled analytic strips give the same monotone-weight criterion outside the box. If the weight has zero total mass, the comparison is trivial. This proves \(E[IJ]\ge0\) for the actual residual step. At \(e=-\infty\), the formula for the latter case is already the omitted-cut formula; no target marker is restored or discarded besides the one named as omitted.

## Retained native estimates

In the actual installed mixed law and any \(s\) strictly between the two tagged native bands \(E\) and \(R\), write \(r_E(z),r_R(z)\) for their original conditional masses given \(T=z\), \(p=\pi_C(U\le s)\), \(C=(E\cup R)^c\), \(b=(1-\lambda)(1-p)\), and \(I=1_{F_C^T(T)>p}\) for the residual increasing coupling cut. The exact first-score tail is
\[
 m=b+\lambda I+(1-b-\lambda I)r_R-(b+\lambda I)r_E,\qquad \lambda=1/500.
\]
The true residual marginal is atomless and strictly increasing on its support (the verified retained-row cap leaves positive density). The residual indicator is consequently precisely an upper step as above. Positivity on that step yields the functional bound
\[
 \Delta\ge b\,k(d,e)\,Q_t(d)-(1-b)a_A\pi(R)-(b+\lambda)\pi(E).
 \tag{1}
\]
Indeed the R coefficient is nonnegative, so \(J\ge-a_A\) bounds its possible adverse part; the E coefficient is subtracted and \(J\le1\) bounds its adverse part. It is not assumed that the original total mixed tail \(m(z)\) is increasing. Formula (1) improves the genuine negative integrated-h penalty of the earlier estimate by replacing it with no adverse residual penalty at all. It is derived on the actual fixed threshold test, not on a substitute model with pure residual weighting.

Use the specific native row, not just the general marginal cap on the right. With \(B(u)=\overline\Phi(\rho u/\tau)\), the actual common marginal is \(\pi(du)=\frac43(B(u)+A_+(u))\phi(u)du\), and \(3A_-(u)+A_+(u)=2B(u)\) with both terms nonnegative. It follows \(\pi(u)\le4B(u)\phi(u)\). Thus \(R=[171/50,\infty)\) has
\[
 \pi(R)\le4\overline\Phi(14/5)\overline\Phi(171/50)<4\cdot10^{-6}
\]
since \((.636/.772)(171/50)>14/5\). Also \(E\subset(-\infty,-6]\) and \(\pi\) has density \(\le4\phi/3\), so \(\pi(E)<2\cdot10^{-9}\). Standard upper Mills and positive Taylor lower bounds for the two required exponentials suffice; the attached replay does these scalar decisions exactly with rationals. For \(|s|\le1/2\), the common nonquarter tail is bounded below by \((\bar\Phi(1/2)-1/4)/(3/4)\) since the full first score is standard normal and the quarter has probability \(1/4\). Removing the two retained masses then gives \(b>.077\); always \(b+\lambda\le1\). If \(d\ge1,e\le.3\), \(k(d,e)\ge\frac12P(a_3<(d-2e)/\sqrt2)>\int_0^{.28}\phi>.109\): conditional on \(S=d\), the shared magnitude exceeds \(d/\sqrt2\) with probability \(1/2\), independently of the third endpoint. Finally \(a_A\le P(S>1)<.54\). These estimates also apply at the formal omitted e cut.

## Native whole-box reserve and exact gap

The original binary64 directed enclosure in `native-quarter-certificate/compact.md`, Git blob 80cd33111084232497b9f271d3a65a180699d16f, gives separate g- and h-form lower bounds on \(Q_t(d)\) over closed t,d boxes, by integrating explicit whole-bin native profile enclosures including tails. The pinned ratio envelopes are blob db02737b0ecb3a72d034cd1cec51678aa297ce12; the original IEEE guard is blob bdc65d9e5f2badab54419f5e33d333068d812d3f. Replay only records the old directed `dz` array and selects its indices corresponding to the new t,d box. It changes no interval calculation, input, or cut rounding. It checks rounding and gradual underflow and brackets all 22,407 sqrt inputs by exact rational squares as in the original guard. Its selected 82×50=4,100 closed boxes have minimum directed lower bound 0.00026592939065652133 at lower endpoints \(73/20,89/40\). The replay converts this binary64 *lower endpoint* to its exact rational value and compares it to \(265/10^6\). The source-profile input is neither interpolation nor a grid sample of the tested thresholds.

Substituting in (1), the exact positive lower reserve is
\[
 (.077)(.109)(.000265)-(.923)(.54)(4\cdot10^{-6})-2\cdot10^{-9}
 = \frac{45693}{200000000000} > 2\cdot10^{-7}.
\]
The [directed replay](sixteen-letter-quarter-mixed-uniform-four-cut-range.py) runs with Python and NumPy on the three byte-exact pinned primary files above as arguments, in their listed order. It verifies those file identities, reuses their original interval kernel and guard, and performs the new selection and elementary exact arithmetic. The analytical conclusion is conditional only on the already certified native ratio intervals and original whole-box interval correctness.

## Uniform finite lift on one common nested carrier

The installed rational construction supplies one common four-score tuple per side on a fixed signed word, not independent per-threshold tables: \((U_Q,U_M,S,T)\) for auxiliary and \((U_Q,U_M,X,Z)\) for literal. These two tuples use the same fixed first scores, with actual private record/stamp and actual conditional literal rank. Rationalization takes a single joint table and one set of exact rank interval ties across the entire fixed mesh, preserving all nested upper cuts of each individual score. The source convergence at any fixed finite list of thresholds therefore gives simultaneous convergence of the two tail-probability arrays at a chosen finite product mesh, with their ordinary marginal tail events as well. Each relevant continuum marginal is atomless.

To make this uniform in *all* thresholds in the range, select separate finite meshes for t,s,d,e, with both finite endpoints in the first three meshes and upper endpoint .3 in the fourth. Include a formal mesh endpoint \(-\infty\) in the fourth; this represents exactly the omitted mixed second mark, and its convergence is already the original three-cut realization. Choose the first finite e endpoint so negative that each relevant limiting mixed marginal tail below it has mass \(<10^{-8}\), then refine between it and .3 so every slab in each score coordinate has limiting mass \(<10^{-8}\) on both sides. By convergence, choose a single finite approximant in which every auxiliary and literal normalized count at all mesh corners is within \(10^{-8}\) of its own continuum value. For any actual thresholds bracket them by lower and upper mesh corners in all coordinates. Its finite auxiliary count is at least the finite auxiliary count at the upper corner; its finite literal count is at most the finite literal count at the lower corner. The continuum literal difference between those two corners is at most \(4\cdot10^{-8}\), by the union bound of the four marginal slabs. Hence the finite gap is larger than \(2\cdot10^{-7}-6\cdot10^{-8}>10^{-7}\), uniformly. This uses exactly the order of the nested cuts of the same four fixed score functions, and remains valid at individual atoms of that finite realization. The case \(e=-\infty\) uses the corner values themselves. A common refinement across finitely many physical word copies and transported incident pairs preserves the actual site symmetries.

With carrier rank \(N\) for the relevant word and residue depth \(n\), the direct-coordinate complementary union length changes by \(nN\Delta_{\rm fin}\) raw, or \(n\Delta_{\rm fin}\) per carrier rank. This follows by taking complements on the one common finite coordinate carrier, not by using separate rank placements for the named mark lists. This selected approximant and its strict interval of thresholds do not settle arbitrary fine grids, wider nonuniform tails, additional mixed and nonbit restrictions, or the foundational three-pairing comparison.

From this directory, the replay command is:

```sh
python3 sixteen-letter-quarter-mixed-uniform-four-cut-range.py \
  native-quarter-certificate/compact.md \
  native-quarter-certificate/ratio-data.md \
  native-quarter-certificate/ieee-guard.py
```
