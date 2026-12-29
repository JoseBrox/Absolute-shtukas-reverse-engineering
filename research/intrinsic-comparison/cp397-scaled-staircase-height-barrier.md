# CP397: a same-prime quadratic height barrier on the actual unboxed tail

The [fixed-range obstruction](cp397-exact-right-fixed-range-obstruction.md) rules out a defining witness with exact right mark in the pinned Gaussian realization, but does not rule out an exact marked **closure** point with a controlled cost. There is also a quantitative obstruction after that relaxation. One scaled, free information probe on the **same prime and same original sample** forces a quadratic-in-digit-length ordinary cost for any sufficiently close closure witness. No auxiliary-prime gains are added.

Use the actual independent uniform ordinary blocks \(A,B\bmod p^H\), the literal tail \(K=A+p^HB\), the original \(H\)-digit full-period profile \(b\) on \((t,pt]\), \(t\ge1\), and
\[
 z=\zeta_b(K),\quad v=\mathcal I(A),\quad W=\log p,\quad N=HW.
\]
We work on the rational sheet of the original tail. The known periodicity and independent-shift calculation give \(z\sim v\) at \(p\), \(\|z\|^2=\|v\|^2=N\), and \(\langle z,v\rangle=0\) in the generic cone. A pair \((\xi,c)\) in the closure of the ordinary defining height witnesses is understood to have \(H_\Lambda(\xi)\le c\) for each fixed \(\Lambda\), by continuity of the [defining envelope](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L118-L139). No defining witness with bounded range is assumed.

## A single scaled local test

For \(\lambda>0\) put \(a_j(\mu)=\min\{\lambda,(H-j)\mu\}\) for \(0\le j<H\), \(\mu\in(t,pt]\), and zero elsewhere. It is supported within \(b\), lies below \(\lambda b\), and satisfies the actual [right staircase condition](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L164-L174). Thus
\(\zeta_a(K)\sim\zeta_a(A)\) by the [right box replacement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L222-L228). Apply the [monotonicity theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L111-L123) on the literal \(A\), with large profile \(\lambda b\) **supported** by the period-sum \(b\). The left point \(z\) is centered and depends on finitely many original sites. Since \(\zeta_{\lambda b}(A)=\lambda v\), the local sandwich and actual full generic profile pairing give
\[
 \beta_p(z,\lambda v)\ge \beta_p(z,\zeta_a(A))
    =\beta_p(z,\zeta_a(K))
    \ge\langle z,\zeta_a(K)\rangle
    =L_H(\lambda),\qquad
 L_H(\lambda)=\sum_{j=1}^H\int_t^{pt}\min(\lambda,j\mu)\frac{d\mu}{\mu}.
\]
Full norm for every profile in this test follows by domination by a fixed multiple of \(b\) on the same uniform \(K\bmod p^H\). The last equality is the [full-norm profile inner product](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L69-L77). In particular we have **not** used right homogeneity \(\beta_p(z,\lambda v)=\lambda\beta_p(z,v)\), which is not an allowed identity.

For \(\lambda\ge Hpt\), \(L_H(\lambda)=t(p-1)H(H+1)/2\). For \(0\le\lambda\le Ht\) the elementary lower bound is
\[
 L_H(\lambda)\ge W\sum_{j=1}^H\min(\lambda,jt)
               \ge W\left(H\lambda-\frac{\lambda^2}{2t}\right),
\]
since the decreasing function \((\lambda-tx)_+\) has integral \(\lambda^2/(2t)\) on \([0,H]\), at least the sum at \(1,\ldots,H\).

## Lower bounds on actual closure cost

Apply the [divisor excess theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L180-L211) just once with the single rational divisor \(p\) and the free right test \(\lambda v\). Choose its Lipschitz parameter \(\Lambda\ge2W\lambda\sqrt N\); the free test has height zero by the ordinary information and scaling rules. Every such closure witness must satisfy
\[
 c\ \ge\ W\bigl(\beta_p(\xi,\lambda v)-\lambda\langle\xi,v\rangle\bigr).
\]
In particular a closure witness based at the exact original unboxed \(z\), if one is given, must have \(c\ge \tfrac12 t(p-1)W H(H+1)\), by the full staircase and generic orthogonality.

For a nearby \(\xi\), put \(\gamma=d(\xi,z)/\sqrt N\). Without any mark on \(\xi\), the left Lipschitz property loses at most \(\lambda\gamma N\) in the local pairing, and generic orthogonality of \(z,v\) bounds \(\langle \xi,v\rangle\le\gamma N\). Choosing \(\lambda=tH(1-2\gamma)\) for \(0\le\gamma<1/2\) yields
\[
                  c\ge \frac t2\,H^2 W^2(1-2\gamma)^2 .
\]
Thus linear-in-\(H\) cost is impossible uniformly near the actual \(z\), even without retaining its right class, at any fixed normalized radius strictly below \(1/2\).

If in addition \(\xi\sim v\), then \(\beta_p(\xi,v)=\beta_p(z,v)=N\). Use the [mixed difference bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Foundations/Filtration/BusemannPairing.lean#L132-L138) at the right tests \(\lambda v,v\), with \(\lambda\ge1\). The loss against the scaled test is at most \((\lambda-1)\gamma N\), not \(\lambda\gamma N\). The [exact marked inner bound](cp397-exact-local-right-fibre-fold.md) also gives \(\langle\xi,v\rangle\le\gamma^2N/2\). Therefore
\[
 c\ \ge\ W\left[L_H(\lambda)-(\lambda-1)\gamma N-\tfrac12\lambda\gamma^2N\right].
\]
For \(A_\gamma=1-\gamma-\gamma^2/2>0\) and \(\lambda=tH A_\gamma\ge1\), optimizing the displayed elementary lower gives
\[
              c\ \ge\ \frac{t}{2}H^2W^2 A_\gamma^2+\gamma WN .
\]
This covers any fixed \(0\le\gamma<\sqrt3-1\) as \(H\) increases. The positive \(H^2\) term is a cost for a whole ordinary height **closure** witness near the original tail, even allowing growing ranges. It is not a sharp upper, a claim of exact height equality, or a sum over independently selected prime probes. It does not exclude other source profiles, larger radii, a quadratic-cost construction, or finite raw cap preservation in a different witness category. Independent source-hypothesis and scaling checks; no new Lean compilation.
## The sharp ordinary radius for subquadratic cost

The small-radius exclusion above extends to the exact ordinary subquadratic threshold on this tail. The key is to use the same local test as a nearly norming functional, rather than compare it only at distance \(d(\xi,z)\).

Let \(0<\epsilon<1/2\), fix \(\lambda=2\epsilon tH\), and set \(F(y)=\beta_p(y,\lambda v)/(\lambda N)\). Normalize distances and norms by \(\sqrt N\). Then \(F\) is positively homogeneous in \(y\) and 1-Lipschitz in the normalized metric, and the staircase bound gives \(F(z)\ge1-\epsilon\). Write \(g=\langle \xi,z\rangle/N\) and suppose \(\|\xi\|/\sqrt N\le B\). For any real \(T>B\), the cone distance formula gives
\[
 d_*(\xi,Tz)
 \le T-g+\frac{B^2}{2(T-B)}.
\]
Indeed the squared distance is \((T-g)^2+\|\xi\|^2/N-g^2\), so use \(\sqrt{q^2+s}\le q+s/(2q)\) with \(q=T-g>0\). Testing against the far point \(Tz\) and choosing \(T=B+B/\sqrt{2\epsilon}\) proves
\[
                    F(\xi)\ \ge\ g-B(\epsilon+\sqrt{2\epsilon}).
\]
This only uses homogeneity in the **first** argument of the right pairing.

For \(d(\xi,z)\le\gamma\sqrt N\), take \(B=1+\gamma\). The generic four-point inequality gives \((\langle \xi,z\rangle-\langle\xi,v\rangle)/N\ge1-\sqrt2\gamma\), using \(\langle z,v\rangle=0\) and \(d(z,v)=\sqrt{2N}\). Thus the same one-divisor bound gives
\[
 c\ \ge\ \lambda WN\bigl[1-\sqrt2\gamma-(1+\gamma)(\epsilon+\sqrt{2\epsilon})\bigr] .
\]
For every fixed \(\gamma<1/\sqrt2\) take fixed small enough \(\epsilon>0\); the bracket is positive and the lower bound is quadratic in \(H\) at fixed \(p,t\). At \(\gamma=1/\sqrt2\) there is the actual free point \(\mathcal I(K)/2=(z\mathbin{\dot+}v)/2\) in closure, since absorption identifies the sum with the two actual block information points. Its exact normalized distance is \(1/\sqrt2\). Thus the threshold \(1/\sqrt2\) is sharp for ordinary **subquadratic** cost on this tail, not merely an exclusion radius from a single finite test. If the exact right mark is imposed instead, \(B=1\) and the [exact marked inner bound](cp397-exact-local-right-fibre-fold.md) improves \(1-\sqrt2\gamma\) to \(1-\gamma^2\), giving quadratic exclusion for every fixed \(\gamma<1\); no matching marked threshold is asserted.

In particular for positive \(\Lambda_H\) with \(\Lambda_H\sqrt{N}=o(tH^2W^2)\), the actual ordinary envelope satisfies \(H_{\Lambda_H}(z)/(\Lambda_H\sqrt N)\to1/\sqrt2\) at fixed \(p,t\). The free midpoint bounds it above. An almost minimizing defining pair then has subquadratic cost and hence normalized distance at least \(1/\sqrt2-o(1)\), which gives the lower bound on the infimum. This is asymptotic and does not extend the earlier exact finite-\(H\) linear interval by assumption.

A [qualified quadratic upper](cp397-retimed-array-quadratic-upper.md) now holds after actual retiming into a copied array over a suitable field. The scalar and exact-right upper bounds remain open.
