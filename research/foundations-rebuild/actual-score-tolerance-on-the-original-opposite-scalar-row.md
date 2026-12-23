# Actual score tolerance on the original opposite scalar row

On the original scalar row with columns \(4,9\), increasing the score tolerance lets an admitted word flip some of its cheapest paid slots. This lowers the late ordinary defect at each prime by order \(N\sqrt{\eta_N}\) in the moderate regime. Missing generic rank adds a different term, multiplied by the depth. The actual two-reading meet still violates the same inherited coefficient Gram bound.

The starting point is the [actual fixed-Gram example](ordinary-tensor-overlaps-from-common-primitive-sources.md#5-genuine-actual-fixed-gram-failure-under-prime-drift), using the [original opposite pair on one physical row](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths). The two original scores on a slot share one marked frame; they are not independent coordinates.

## 1. Statement

Fix the physical Gaussian scale \(\sigma>0\). For any fixed finite list of shifts \(t\), put \(b_t=\Phi(t/\sigma)\), \(\alpha_t=\mathbb E|S+t|\), \(S\sim N(0,\sigma^2)\), and let \(I_t\) be the actual ordinary image of the original words whose own summed score is at least \(N(\alpha_t-\eta_N)\). We first take
\[
 \bar\eta_N=\eta_N/\sigma\to0,\qquad
 N\bar\eta_N^2/\log(N+1)\longrightarrow\infty .
\]
This includes \(\eta_N=\sigma N^{-1/8}\). Define \(w_{2,t}=b_t,\ w_{3,t}=1-b_t\), and \(d_t=\varphi(t/\sigma)/\sigma\). Physical total row rank is one. If \(C_{p,h}\) is the ambient ordinary missing length at depth \(h\) and \(I_t^0\) is the uncut original strict image, then uniformly for \(0\le h\le N^A\) for any fixed \(A\),
\[
 \begin{split}
 C_{p,h}(I_t^0)&=\min(h,2Nw_{p,t})+O(\sqrt N),\\
 C_{p,h}(I_t)&=\min(h,2Nw_{p,t}-2N\sqrt{d_t\eta_N})+o(N\sqrt{\bar\eta_N}),
 \qquad p=2,3.                                                \tag{1}
 \end{split}
\]
In particular the actual window saves \(2N\sqrt{d_t\eta_N}+o(N\sqrt{\bar\eta_N})\) at \(h_N=\lceil N^{5/4}\rceil\), and has the explicit clipped transition through its strict center \(2Nw_{p,t}\). After subtracting depth times the exact missing generic rank, the same approximation is uniform over all \(h\), because the missing generic rank is then removed. At every other prime the ambient charge is exactly depth times missing generic rank.

For the actual ordinary meet \(J=I_{-a}\cap I_a\), where \(a=\sigma\Phi^{-1}(9/10)\), both primes have (1) with \(w=9/10,\ d_*=\varphi(a/\sigma)/\sigma\):
\[
 C_{p,h}(J)=\min(h,(9/5)N-2N\sqrt{d_*\eta_N})+o(N\sqrt{\bar\eta_N}),
 \qquad p=2,3.                                                \tag{2}
\]
These are separately generated actual windows in one genuine marked frame. The reading that is typically worse at a prime need not be worse on every original piece. Section 4 gives a strict reversal. The common late defect still exceeds the inherited Gram budget.

## 2. Exact original rank-piece formula, at ordinary depths

In the original opposite frame a single original slot has scores \(X=S+t\) for the original column 4 and \(-X\) for the original column 9. There is one common opposite primitive frame before any shifts, so all readings are attached to the same physical \(S\) on that slot. On disjoint slots the physical product rank of primitive interval rectangles is the product of their ranks. This is the only independence used. The \((S_1,S_2)\) in one slot are opposite in the specified pair frame, not independent.

Fix \(N,h\) first. For each of the finitely many readings refine the one common opposite frame into a shared interval mesh in \(S\), including all sign breakpoints \(-t\); truncate only at a large symmetric radius. The cells on each slot are original primitive interval pieces. Their disjoint products give ordinary complementary pieces, by the [disjoint primitive product rule](primitive-products-at-every-depth.md#1-statement) on the original opposite frame. For each original word this yields a lower sum of product pieces surely admitted at the true summed cutoff and an upper sum of pieces possibly admitted. On a bounded product mesh of width \(\delta\) all uncertainty for that word is in the strip where its actual affine score lies within \(N\delta\) of the threshold. In the actual disjoint product rank law its normalized rank tends to zero as \(\delta\downarrow0\), since a fixed signed sum of the \(N\) normal coordinates has continuous bounded density. At this fixed \(N\) there are finitely many original words and readings, so one can discard their joint boundary mesh and then send the tail cutoff to infinity. The length error is bounded by \(h\) times the discarded rank. This fixed-\(N,h\) passage is not an asymptotic union bound over words.

Ordinary generated images are sandwiched by the scalar-piece lower and upper images; this also sandwiches their **ordinary intersection** before reduction. On an undiscarded piece each allowed coefficient multiplies the same original physical carrier. The ideal of admitted scalar products has exponent the minimum of their valuations at \(p\); the ordinary meet of two such ideals has exponent the maximum. An empty offer has exponent \(\infty\). Passing to the mesh limit gives exact cap identities as integrals (expectations) for fixed \(N,h\), not a claim about a new ordinary chart after reduction. This uses scalar multiplication and the same original primitive pieces at every level, with no saturation of nonunit images and no resort to fresh modular solves.

On a common-frame point \((S_i)_{i=1}^N\), let \(Y_i=|S_i+t|\), \(W_t=\sum_i Y_i\), and \(B_t=(W_t-N(\alpha_t-\eta_N))/2\). Its best original label is 4 if \(X_i\ge0\), and 9 otherwise (zero is irrelevant in rank). The genuine strict word has score \(W_t\). If \(B_t<0\), no word is admitted. Otherwise starting from the strict word, a set of literal label switches is admitted precisely when the sum of its \(Y_i\)'s is at most \(B_t\). At 2 a paid slot is \(X_i>0\); at 3 it is \(X_i<0\). Each paid switch reduces valuation by 2, and any switch on a nonpaid slot can be reverted to improve the score and not worsen valuation. Thus among the paid costs, take the increasing order statistics. The largest initial segment of total cost at most \(B_t\) has size \(F_{p,t}\), and the actual exponent is exactly
\[
 e_{p,t}=
 \begin{cases}
 2K_{p,t}-2F_{p,t},& W_t\ge N(\alpha_t-\eta_N),\\
 \infty,& W_t<N(\alpha_t-\eta_N),
 \end{cases}
 \quad K_{p,t}=\#\{\text{strict paid slots}\}.                 \tag{3}
\]
This is an exact optimization on the allowed original coefficients, not a local replacement divided by \(p\). Define \(F_{p,t}=0\) on empty pieces where needed. Then \(C_{p,h}(I_t^0)=\mathbb E\min(h,2K_{p,t})\), \(C_{p,h}(I_t)=\mathbb E\min(h,e_{p,t})\) with \(\min(h,\infty)=h\), and \(C_{p,h}(J)=\mathbb E\min(h,\max(e_{p,-a},e_{p,a}))\). The source of all these expectations is the one marked frame and the primitive passage above. In particular, if \(q_N=\Pr(B_t<0)\), then exactly
\[
 C_{p,h}(I_t)
   = h q_N+\mathbb E\bigl[\mathbf 1_{\{B_t\ge0\}}\min(h,2K_{p,t}-2F_{p,t})\bigr]
 \qquad(p=2,3).
\]
At another prime this is just \(hq_N\), since every nonempty offer is a unit. For the meet, the exact missing-rank term is \(h q_N^\cup\), where \(q_N^\cup\) is the common-frame probability that at least one endpoint has no offer. Rank-correct length drops exactly the corresponding \(h q\) term.

The two valuations are minima over the same list of admitted original words, not necessarily at the same word. Each literal word has \(v_2+v_3=2N\); if the trimming saves any paid slot, the sum of the two minima is smaller. Then no single admitted word realizes both minima.

## 3. Paid-side trimming and the moderate-tolerance constant

Write \(f_t(z)=\varphi((z-t)/\sigma)/\sigma\) for the density of \(X\). The subprobability law of a paid cost \(Y\) has density \(f_{p,t}(y)=f_t(y)\) for \(p=2\), \(f_t(-y)\) for \(p=3\), \(y>0\). Its density at zero is \(d_t\) on both sides by continuity. Equivalently the conditional one-sided densities are \(d_t/b_t\) and \(d_t/(1-b_t)\); when multiplied by the paid rank mass they give \(d_t\), **not** the doubled folded density \(2d_t\). Inferring all slot ranks from an independent folded/paid-sign surrogate would not justify (3) or the crossed calculation.

For \(\tau>0\) let \(L(\tau)\) count the paid costs at most \(\tau\), and \(Q(\tau)\) be their total cost. On a fixed compact set of \(t/\sigma\),
\[
 \mathbb E L(\tau)=N[d_t\tau+O((\tau/\sigma)^2)],\qquad
 \mathbb E Q(\tau)=N[d_t\tau^2/2+O(\sigma(\tau/\sigma)^3)].
\]
Let \(\epsilon_N=(\log(N+1)/(N\bar\eta_N^2))^{1/4}+\bar\eta_N^{1/4}\) and \(\tau_\pm=(1\pm\epsilon_N)\sqrt{\eta_N/d_t}\). Then \(\epsilon_N\to0\), \(\epsilon_N\gg\sqrt{\bar\eta_N}\), and \(\epsilon_N^2N\bar\eta_N^2/\log(N+1)\to\infty\). Except on an event of rank \(O_A(N^{-A})\) for every fixed \(A\), the budget differs from \(N\eta_N/2\) by at most \(N\epsilon_N\eta_N/8\), and \(Q(\tau_\pm)\) differs from its mean by at most \(N\epsilon_N\eta_N/8\). The budget bound is Chernoff for the actual truncated/folded score, with bounded centered exponential moments in fixed Gaussian units. The cost sums have summands bounded by \(\tau_+\), so Hoeffding gives exponents of order \(N\epsilon_N^2\bar\eta_N\) for the indicated deviations, which is stronger. The same bound with Bernoulli summands gives deviations at most a constant times \(N\epsilon_N\sqrt{\bar\eta_N}\) for the two counts. All constants are uniform on the fixed compact set. In particular on this event the strict word is admitted and, for \(N\) large,
\[
 Q(\tau_-)\le B_t<Q(\tau_+),\qquad
 L(\tau_-)\le F_{p,t}< L(\tau_+).
\]
The second inequality uses the least-cost rule on the original words: no collection of \(L(\tau_+)\) paid slots can be cheaper than their \(L(\tau_+)\) smallest costs. Hence \(F_{p,t}=N\sqrt{d_t\eta_N}+O(N\epsilon_N\sqrt{\bar\eta_N})\) there. The rare exceptional event has a possible ambient missing charge of at most \(h\) per unit rank; in rank-correct lengths no-word pieces are removed and their exceptional error is at most \(2N\) per unit rank. The rank of the empty-word set alone is \(O(e^{-cN\bar\eta_N^2})\) by the true lower score tail. The paid strict count is exactly binomial \(K_{p,t}\sim{\rm Bin}(N,w_{p,t})\), so \(\mathbb E|2K_{p,t}-2Nw_{p,t}|=O(\sqrt N)\). Clipping is 1-Lipschitz. These observations prove (1), including a uniform error bounded by
\[
 O(N\epsilon_N\sqrt{\bar\eta_N}+\sqrt N)+(h+2N)O_A(N^{-A})
\]
for the ambient estimate. For rank-correct defect replace \(h+2N\) in this bound by \(O(N)\) for all \(h\). At any fixed \(\xi>0\), the visible length satisfies \(\operatorname{len}_{p,h}(I_t)\le h\,O_\xi(e^{-c_\xi N})\) for \(h\le (2w_{p,t}-\xi)N\): choose a small fixed cost cutoff with paid mass \(\ll\xi\); on a constant-width central event for \(W_t/N\), which has exponentially small complement, the number of large flips is bounded by \(B_t/\tau\ll\xi N\). The count of small costs and the original paid count are exponentially concentrated. Empty pieces only decrease visible length. This stricter tail statement does not assert small generic rank.

There is also a signed second term in the still cleaner regime \(N\bar\eta_N^3\gg\log(N+1)\), which also contains \(N^{-1/8}\). Write \(f_{p,t}(y)=d_t+\ell_{p,t}y+O((y/\sigma)^2/\sigma)\), with \(\ell_{2,t}/d_t=t/\sigma^2,\ \ell_{3,t}/d_t=-t/\sigma^2\). Let \(\widehat\tau\) solve \(\int_0^{\widehat\tau}y f_{p,t}(y)\,dy=\eta_N/2\) exactly on the small positive branch. Taylor inversion at \(\rho=\sqrt{\eta_N/d_t}\) gives
\[
 \widehat\tau=\rho-\frac{\ell_{p,t}}{3d_t}\rho^2+O(\sigma\bar\eta_N^{3/2}),
 \quad
 \int_0^{\widehat\tau} f_{p,t}(y)\,dy
 =\sqrt{d_t\eta_N}+\frac{\ell_{p,t}}{6d_t}\eta_N+O(\bar\eta_N^{3/2}).
\]
Use the cutoffs \((1\pm\delta_N)\widehat\tau\), with \(\delta_N=\sqrt{\bar\eta_N}(\log(N+1)/(N\bar\eta_N^3))^{1/4}\). Then \(\delta_N=o(\sqrt{\bar\eta_N})\) and \(N\delta_N^2\bar\eta_N^2\gg\log(N+1)\). The expectation gaps of the cost sums from the exact central cost are of order \(N\delta_N\eta_N\) by the positive small-\(y\) density, so the same concentration and greedy sandwich apply without losing the Taylor term. The replacement in (1) is an exponent saving \(2N\sqrt{d_t\eta_N}+N(\ell_{p,t}/(3d_t))\eta_N\), with uniform error \(o(N\bar\eta_N)\) in the stated depths. The first coefficient is the same at both primes; the next coefficient distinguishes the two sides already for a single nonzero shift.

## 4. Crossed original meet, and why the exact adverse endpoint can reverse

For \(t=\pm a\) in the **one** common rank sample, the difference of the two strict paid counts at 2 in the adverse direction \(a\) versus \(-a\) is the number of slots with \(-a<S_i<a\), exactly \({\rm Bin}(N,4/5)\). At 3 it is the same count in the opposite direction. On a jointly high-rank event this gap is at least a fixed positive multiple of \(N\), both endpoints have original admitted words, and both actual flip counts are \(O(N\sqrt{\bar\eta_N})=o(N)\) by the preceding deterministic sandwich and the actual joint event bound (finite union over the four lanes). Therefore the maximum of the two actual exponents is the original adverse endpoint exponent on this event, at 2 the \(+a\) reading and at 3 the \(-a\) reading. Its exceptional cost is smaller than every inverse polynomial when measured in rank, and the same clipping and missing-rank estimates prove (2). The leading actual saving is not the sum of the two endpoint savings at one prime. In the stronger regime the signed second saving term is \(Na\eta_N/(3\sigma^2)\) at each prime, by the corresponding one-sided density derivative. The exponential subcritical visible-length bound of §3 also holds for \(J\), by containment in an adverse actual endpoint. On the same jointly typical pieces, the two valuations of the common ideal sum to \((18/5)N+o(N)>2N\). No literal word can be admitted to both there: its coefficient would have to belong to the common ideal, but its two valuations sum to just \(2N\). The nonzero ordinary meet is generated by intersecting the two separately generated ideals, not by keeping common admitted words.

The adverse endpoint ordering need not hold on every nonempty actual piece. For a strict native reversal take \(N=5\), any \(\eta\) sufficiently small that the two true symmetric thresholds \(T=5(\alpha_a-\eta)\) satisfy \(T>3a\), and an open box in the actual common frame around
\[
 (S_1,\ldots,S_5)=(T/2,T/2,T/2,T/2,0).
\]
The strict plus counts at the low/high readings are 4 and 5. For \(k\le4\) plus labels the best original score is \((2k-4)T/2+(2k-5)t\), by placing them on the largest \(S_i\)'s. At \(t=-a\) every \(k\le3\) fails (\(k=3\) gives \(T-a\)), and \(k=4\) passes (score \(2T-3a>T\)). At \(t=+a\) every \(k\le2\) fails, and \(k=3\) passes (score \(T+a\)). Thus the 2-exponents \(8<10\) of the strict pieces become \(8>6\) in the actual images with both endpoints nonempty. The strict inequalities persist on an open native box of positive rank. This is a genuine ordinary reversal, and is precisely why (2) uses the statistically large common-frame strict gap, not an asserted global nesting of actual images.

## 5. Unchanged Gram and the leading obstruction

With the original whole-word unit prices the inherited real coefficient Gram is exactly \(G_N=(4^2+9^2)^N=97^N\). No score selection or primitive refinement changes it. The separate profiles retain the strict leading means and the log-sum slack \(H(b_t)\) per slot: \(\log97\ge b_t\log16+(1-b_t)\log81+H(b_t)\). For the actual common meet at late polynomial depth, (2) gives twice the weighted arithmetic cost
\[
 \frac{18}{5}N\log6
       -4N\sqrt{d_*\eta_N}\log6
       +o(N\sqrt{\bar\eta_N}).
\]
Its linear gap over \(N\log97\) is positive, as certified by the integers \(6^{18}>97^5\). The correction is sublinear throughout the stated vanishing-tolerance regime and does not change the leading obstruction. There is no physical metric reset or assertion about balanced prime families.

## 6. Exact checks

The [replay packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/opposite-scalar-tolerance) contains two separate standard-library checks. The first tests 4,016 literal score/gcd cases, including empty pieces, and 45,648 ordinary crossed lcm/valuation/depth comparisons, as well as a finite reversal, the Taylor coefficient identities and the integer Gram gap. The independently written replay tests 10,544 trim/gcd cases, 203,112 capped identities and 19,704 crossed threshold pairs, including 212 nonzero ordinary meets with no common admitted word. These are pointwise integer controls; they do not simulate the physical Gaussian rank law or its limits.

## Appendix. Exact missing rank at weaker tolerances

This appendix concerns regimes where admission may affect the ambient defect at leading or correction scale. It is not used in the moderate polynomial-depth estimates or the inherited Gram comparison above.

### A.1. When a small missing rank can dominate the correction

In the weaker moderate regime \(N\bar\eta_N^2\to\infty\), the integrated paid trimming is still \(2N\sqrt{d_t\eta_N}+o(N\sqrt{\bar\eta_N})\), but this is not in general the **net** ambient saving. At \(h\ge2N\), the exact admission split gives
\[
 \begin{aligned}
 C_{p,h}(I_t)-C_{p,h}(I_t^0)
   &=(h-2Nw_{p,t})q_N\\
   &\quad-2N\sqrt{d_t\eta_N}+o(N\sqrt{\bar\eta_N}).
 \end{aligned}
\]
To see the integrated trim without the logarithmic condition, work in units of \(\sigma\), scale the cost radius by \(\sqrt{\bar\eta_N}\), and divide the count and cumulative cost by \(N\sqrt{\bar\eta_N}\) and \(N\bar\eta_N\) respectively. The one-sided density at zero gives the limiting count and cost at rescaled radius \(u\) as \((\sigma d_t)u\) and \((\sigma d_t)u^2/2\). Variance bounds and monotonicity give uniform convergence in probability on compact radii. The normalized budget \(2B_t/(N\eta_N)\) tends to 1 in \(L^2\). Invert the cumulative cost. A bound by the count below unit rescaled radius plus the positive normalized budget divided by two gives uniform integrability of the normalized trim. Finally \(\mathbb E|K_{p,t}-Nw_{p,t}|=O(\sqrt N)\), negligible on this scale.

For example, set \(\bar\eta_N=\sqrt{\log\log N/N}\) and take \(h=2N\). In Gaussian units, exponentially tilt the centered folded score to mean \(-\bar\eta_N-2c/\sqrt N\) for a sufficiently large fixed \(c\). Smoothness of its cumulant and positive variance give a tilt of size \(O(\bar\eta_N+N^{-1/2})\); the tilted variance is uniformly bounded. Chebyshev gives probability bounded below for the sample mean interval
\[
 [-\bar\eta_N-3c/\sqrt N,\ -\bar\eta_N-c/\sqrt N].
\]
Undoing the tilt there costs at most \(\exp[O(N(\bar\eta_N+N^{-1/2})^2)]\), so \(q_N\ge(\log N)^{-C}\) for a fixed \(C\). Hence the positive surcharge \((h-2Nw_{p,t})q_N\) dominates the admitted trimming saving, which is of order \(N^{3/4}(\log\log N)^{1/4}\). The actual ambient defect is then larger, not smaller, than the strict defect. The stronger logarithmic condition in §1 is sufficient to suppress this surcharge uniformly at polynomial depths; no sharp boundary for doing so is asserted.

### A.2. Critical joint admission and the clipped correction

Suppose \(\sqrt N\,\bar\eta_N\to\kappa\in[0,\infty)\), and let
\[
 Z_{t,N}=(W_t-N\alpha_t)/(\sigma\sqrt N),\qquad
 H_{t,N}=Z_{t,N}+\sqrt N\,\bar\eta_N .
\]
Then the admission event of that reading is exactly \(H_{t,N}\ge0\). Put \(d_0=\sigma d_t=\varphi(t/\sigma)\). In the normalization \(v=Y/\sigma\), count paid costs up to \(uN^{-1/4}\) and sum their normalized costs. Dividing the counts by \(N^{3/4}\) and costs by \(\sqrt N\) gives limits \(d_0u\) and \(d_0u^2/2\) in probability, uniformly for \(u\) on fixed compact intervals. These follow from the one-sided Taylor law, variance bounds, and a finite monotonicity grid. Invert this real cumulative-cost function with budget \(H_{t,N}/2\) on the normalized scale. The smallest-cost rule gives
\[
 \frac{F_{p,t}}{N^{3/4}}-\sqrt{d_0(H_{t,N})_+}\longrightarrow0
 \quad\text{in }L^1.
\]
To justify the inversion near 0 and for random \(H_{t,N}\), first restrict to bounded \(H_{t,N}\), sandwich by fixed cost radii and use continuity of the square root at 0. For the tails use the deterministic bound by the normalized count of paid costs up to \(N^{-1/4}\), plus \((H_{t,N})_+/2\); both are bounded in \(L^2\). This uses no independence between total score and cheap costs. The one-slot centered vector of folded scores divided by \(\sigma\) has finite covariance; for a single reading let \(G_t\) be the Gaussian with variance \(\operatorname{Var}(|S+t|/\sigma)\).

For late \(h\ge2N\) formula (3) and \(\mathbb E|2K_{p,t}-2Nw_{p,t}|=O(\sqrt N)\) now give
\[
 C_{p,h}(I_t)=h q_N + 2N w_{p,t}(1-q_N)
  -2N^{3/4}\sqrt{d_0}\,\mathbb E\sqrt{(\kappa+G_t)_+}
  +o(N^{3/4}).
\]
Here \(q_N=\Pr(H_{t,N}<0)\) remains exact even at superlinear depths. The rank-correct defect merely drops \(hq_N\), not the admitted-rank factor \(1-q_N\). At \(h=2Nw_{p,t}+uN^{3/4}+o(N^{3/4})\), the same constant term \(h q_N+2Nw_{p,t}(1-q_N)\) is followed by
\[
 N^{3/4}\,\mathbb E\!\left[
 \mathbf1_{\{\kappa+G_t>0\}}\min(u,-2\sqrt{d_0(\kappa+G_t)})\right]
 +o(N^{3/4}).
\]
This follows by clipping (3) on the original admission event, the \(L^1\) convergence just proved, and the zero Gaussian boundary probability, rather than clipping the expectation of the exponent.

For \(\pm a\) in the actual common frame, \((G_a,G_{-a})\) is the joint CLT limit of the two centered folded scores on the **same** \(S_i/\sigma\). Their limiting covariance need not vanish and is obtained from that common law; the matrix is nondegenerate since no nontrivial linear combination of \(|S+a|\) and \(|S-a|\) is constant on all three open regions separated by \(\pm a\) (differentiate on them). Set
\[
 q_N^\cup=\Pr(H_{a,N}<0\ \text{or}\ H_{-a,N}<0),\qquad
 \mathcal A=\{\kappa+G_a>0,\ \kappa+G_{-a}>0\}.
\]
In either displayed formula for the meet replace \(q_N,w_{p,t},d_0\) by \(q_N^\cup,9/10,\varphi(a/\sigma)\); restrict the expectation of the saving or clipped correction to \(\mathcal A\), using \(G_a\) at 2 and \(G_{-a}\) at 3. Indeed the rare wrong-adverse-endpoint event on cells where both exist is exponentially small by the same fixed cheap-cut/tail bound, and changing winners there costs at most \(2N\) even at very large depths. Exact union missing rank is not a product of the two separate missing ranks. No near-full rank conclusion holds at this tolerance; the late formula leaves its exact ambient missing-rank term in place. The example in A.1 shows why the missing-rank charge can matter even before admission becomes critical.
