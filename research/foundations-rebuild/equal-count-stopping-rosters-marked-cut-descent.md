# Equal-count stopping rosters disagree on the same marked suffixes

This note refines **@artuskg**'s [cut-descent contribution, PR #72](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/72), as adopted in [SD1 and SD4 (5)–(8)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9c623e08b2d2cd95a2e8112b08debff07f641f47/research/foundations-rebuild/cut-descent-on-the-signed-word-quotients.md). Use the same [original CHAIN45 frame](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/540c04cd93488258cf1023d8cbe32976c2393401/research/foundations-rebuild/check-or3-source-column-chain45.js) and its [independently evaluated branch \(\epsilon=0\)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2e555f3d8462856af261ca2dca78221e365ea3c0/research/foundations-rebuild/cut-descent-published-frame-bit.md). The physical word law and scale are from Persistent's [AP-007.21c §§1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b8c5c67e095192333d04f5feb8127bba7746875/research/foundations-rebuild/a-reading-on-the-original-word-powers.md). This is a fixed-frame comparison of different stopping projectors, not a perturbation of the frame.

## Exact finite count

Retain the original prepayments, both scored columns \(E,H\), and the marked order-two probe \(x=2z=-E=2H\) at depth \(2^h\), \(h\ge2\). Put \(\theta=64/469\) and \(\sigma=\sqrt{\log 2}\). For a count \(n\ge1\) and \(L\) later consecutive pairs, let \(I,J\) count the later hits of receivers 0 and 3. Their joint law is multinomial with \(L\) trials and probabilities \(\theta^2,\theta^2,1-2\theta^2\); the latter category is neither hit. The original prescribed length is \(L=\lceil4n/\theta^2\rceil\). Shorter words below are used only for finite controls.

Write \(R_k\) for the sum of \(k\) independent fair signs (\(R_0=0\)), and \(U\) for another independent fair sign. For the strict activation complements and an integer \(d\) between 1 and \(n\), set
\[
 g_i(s)=\Pr\{\sigma R_{\min(i,n)}/\sqrt n<s\},\qquad
 A_n(s)=\mathbb E[\mathbf 1_{J\ge n}g_I(s)],\qquad
 B_n(s,t)=(1-2\theta)\mathbb E[g_I(s)g_J(t)],
\]
\[
 H_{n,d}(t)=\Pr\{\sigma(dU+R_{n-d})/\sqrt n<t\}.
\]
For \(D\subseteq\{1,\ldots,n\}\) containing \(n\), require every threshold projector of the two original receivers at the counts in \(D\), then activate \(E,H\) at \(n\) with thresholds \(s,t\). If \(q_D(s,t)\) is the normalized length of the surviving \(x\)-image, then, with \(d=|D|\),
\[
 \boxed{\quad q_D(s,t)=B_n(s,t)+\theta\,A_n(s)\,2^{-d}H_{n,d}(t).\quad} \tag{1}
\]
In particular the averaged answer depends only on the number of chosen stopping counts, even at finite length with too few hits.

**Proof.** Split over the unchanged physical suffix basis as in SD4. If the second letter lies outside receivers 0 and 3, the first pair does not hit either receiver. The two scored columns' inactive events have probabilities \(g_I(s)\) and \(g_J(t)\), independent conditional on the later hit locations because those locations are disjoint and the retained bit pairs are balanced. This gives \(B_n\). In receiver 0, the separated first-bit representatives kill \(x\) by the original SD4 argument. In receiver 3 write \(u\) for \(H\)'s first sign, and \(u_k\) for the \(k\)-th later sign, interpreted as zero if absent. At stop \(k\) the difference from the nonhit representative's unscaled score is \(u-u_k\), also for a short word. Thus the original probe survives the cuts exactly when \(u_k=u\) for every \(k\in D\), since the fixed frame has \(\epsilon=0\). As \(n\in D\), this requires \(J\ge n\). Conditional on the hit locations it has probability \(2^{-d}\). In \(H\)'s own count-\(n\) sum, \(u\) and the \(d-1\) forced later signs strictly before \(n\) account for the \(d\) copies of \(u\); the remaining \(n-d\) signs are still fair and independent. The forced sign \(u_n\) is outside \(H\)'s own count-\(n\) sum but is included in the tying probability. The resulting independent receiver-0 inactive probability is \(g_I(s)\); the actual receiver-3 inactive probability is \(H_{n,d}(t)\). This proves (1), including zero-score ties with the stated strict convention.

## Literal disagreement and its size

Identify the probe before cuts as the direct sum of its marked order-two classes indexed by the original, unchanged suffixes. At any one suffix, the survival predicates for both \(D\) and \(D'\) hold together exactly when the predicate for \(D\cup D'\) holds: outside the two receivers this is the same activation predicate, in receiver 0 both probes vanish, and in receiver 3 the same sign equalities are simply collected. Thus the normalized mass of disagreement on the literal suffixes is
\[
 q_D(s,t)+q_{D'}(s,t)-2q_{D\cup D'}(s,t). \tag{2}
\]
Equivalently, on the pre-cut probe module the kernel for the union is the sum of the two kernels. This is not a statement that arbitrary universal quotients commute.

Take odd \(n\ge3\), \(D=\{1,n\}\), \(D'=\{2,n\}\), and \(s=t=0\). The distribution \(dU+R_{n-d}\) is symmetric and odd-valued for all \(d\), so \(H_{n,d}(0)=1/2\); for even \(n\) one must instead use the strict binomial CDF in (1). The marginal readings are exactly equal, but their symmetric difference has mass \(\theta A_n(0)/8\), split equally between its two directions. At the original canonical lengths the probability of shortage at either receiver tends to zero by the AP-007.21c binomial bound. Hence \(A_n(0)\to1/2\) along the odd canonical rosters and the disagreement tends to
\[
 \theta/16=4/469.
\]
Thus equal averaged readings do not identify the marked probe through the identity on the original suffixes. This does **not** preclude a relabeling, establish inequivalence of the whole quotient modules, or give an unrestricted comparison.

## Independent finite controls

At \(n=3\) the two one-sided disagreement tuples \((u,u_1,u_2,u_3)\) in the receiver-3 sector are respectively \((-,-,+,-)\) and \((-,+,-,-)\), conditional on at least three receiver-3 hits and an inactive \(E\). On shortened words the first nonzero case is \(L=4\), with one receiver-0 hit and three receiver-3 hits; four choices of the former location, its negative sign, and the two literal tuples give exactly \(2^{52}/469^9\). The prescribed \(n=3\) length is instead \(L=645\); for it an integer count gives symmetric difference in \([0.008522934447165,\,0.008522934447166)\).

The [exact replay](../../computations/support/equal-count-stopping-rosters-check.js) propagates the actual physical pair weights on truncated signed-prefix states, evaluates the original stopped signatures directly, and compares with (1) and (2) using independently grouped count formulas. It includes every allowed \(D\), strict zero thresholds and both parities for \(n\le4\) and \(L\le6\), plus the \(225\)-state canonical-length \(n=3\) check. The replay uses the already computed fixed-frame bit; it does not rebuild the CHAIN45 matrix or formalize the proof in Lean.
