# CP397: an all-parameter ordinary height bound on the actual unboxed tail

The [two-scale prefix comparison](cp397-augmented-source-height.md) transports the ordinary height envelope of the literal high actor to the augmented original shear. The exact initial interval gives a radius of order \(\sqrt{H\log p}\), but it does not produce small-radius defining witnesses. Here the published one-digit construction can be run with a different choice of its height coefficient at each value of \(\Lambda\). It yields a small radius and an explicit larger cost. The estimate concerns ordinary height, not a defining family of witness flags required to preserve the raw marks.

## Uniform bound and actual actors

Fix a rational sheet, a prime \(p\), \(t>0\), \(H\ge1\), and write \(N=H\log p\). Let \(b_j\) mean unit weight on the first \(j\) digits throughout the period \((t,pt]\); the intended \(b=b_H\) is the original period in G3000. Put
\[
 B=10^6(H+p+1),\qquad i=6B^{20}3^{2H}H^2,\qquad q=p^B,\qquad
 \delta_H=(3^H-1)/2.
\]
For every finitely supported integer variable \(V\) of full norm for \(b_H\), with \(|V|\le q^4\), the ordinary envelope on this same actual variable satisfies, for all \(\Lambda\ge0\),
\[
 H_\Lambda(\zeta_b(V))\le D_H+\Lambda R_H,\quad
 D_H=3t\,\delta_H B^{20}i^{17},\qquad R_H=\frac{1-3^{-H}}{2H}.
\]
Thus for fixed \(p,t\) the displayed cost is at most exponential in \(H\) times a fixed polynomial, while \(R_H<1/(2H)\). This is not a cost linear in \(H\), and it is not presented as an optimal cost.

For the literal shear, when \(m\le2H\) use the actual unrounded \(V=X_{\rm high}+K\) of the augmentation: it is uniform modulo \(p^{2H}\) and \(|V|\le2p^{2H}\). For \(m\ge2H\) use the actual \(K\) by nonzero scalar invariance. Both are of full norm, and both satisfy the same size bound. Because the augmented \(w\) has exactly this ordinary height envelope, the same \(D_H,R_H\) apply uniformly in \(m\), with its already proved exact deeper right class. No replacement sample or entropy rounding is needed in this bound.

## Re-optimizing the published induction

The generic [one-digit step and scales](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/OneDigit.lean#L170-L180) allow any \(0<\chi\le i^{-18}/t\); the paired estimate is [here](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Residue/OneDigit.lean#L472-L481). For \(j<H\), the profiles \(b_{j+1},b_j\) satisfy the same generic \(\mathrm{IsOneDigitExtension}\): the first \(j\) positive digits agree, the next is added on \((t,pt]\), and both are the appropriate period sums. This uses the general prime \(p\), not the numeral \(3\) in the separate Witt application. The rank is one, \(B\ge10+p+j+1\), the norm loss is zero, and \(q=p^B\) is divisible by \(p^{j+1}\). The scale \(2i^8\le q\) follows directly: writing \(M=H+p+1\ge4\), use \(\log B\le 14+M\), \(\log6<2\), \(\log3<2\), and \(\log H\le H\). Then \(\log(2i^8)\le2257+208M<B/2<B\log p\).

In the paired boxed construction the existence of the auxiliary point with a nonnegative squared distance gives a cheapest lift whose squared norm falls short of the full profile square by at most
\[
 6\bigl(\chi H_\Lambda(\zeta_{b_j}(Y_{\rm aux}))+B^{20}/i\bigr).
\]
The [cheapest-lift height inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/CheapestLifts.lean#L93-L103) bounds twice the priced height by this norm deficit plus \((\chi\Lambda)^2\).

To transfer back to the original \(V\), use the [fresh-box and independent-noise removal](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/OneMoreDigit.lean#L184-L216), with generic \(p\) and its one-period profiles. This part uses the existing \(V\), followed by an independent pair of actual boxes \(T,Y_{\rm aux}\), and writes the paired variable as \((V+N_s,Y_{\rm aux})\). Its full norm comes from the full norm of \(V\), the uniform \(p^j\) residue of \(Y_{\rm aux}\) and the original independence. The relevant ideals are \((p^j),(p^{j+1})\), with \((q^3,p)=(p)\); all comparison sizes hold since \(p\mid q\). Independent removal bounds the ordinary height of \(V\) before the box was added. The *only* recursive replacement is \(Y_{\rm aux}\), which is a full norm \(j\)-digit variable and still has \(|Y_{\rm aux}|\le q^4\). The induction is uniform over this domain, so it uses the same \(B,i,q\) at every \(j\). Combining the last two estimates gives on the original input
\[
 H_\Lambda(\zeta_{b_{j+1}}(V))
 \le 3H_\Lambda(\zeta_{b_j}(Y_{\rm aux}))
      +A/\chi+\chi\Lambda^2/2,\qquad A=3B^{20}/i .
\]
This is the unspecialized algebra of the [paired proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/OneMoreDigit.lean#L121-L177); it does not import the large designated Lipschitz parameter from that application.

Set \(\chi=\min(i^{-18}/t,\sqrt{2A}/\Lambda)\) for \(\Lambda>0\), and use the cap if \(\Lambda=0\). In the untruncated case the overhead is \(\sqrt{2A}\Lambda\). In the capped case the linear lower choice of \(\Lambda\) bounds \(\chi\Lambda^2/2\le\sqrt{2A}\Lambda/2\). Thus in either case the overhead is at most
\[
 3t B^{20}i^{17}+\sqrt{6B^{20}/i}\,\Lambda .
\]
Starting from the zero-digit point of height zero, unrolling the recurrence multiplies the overhead by \(\delta_H\); its slope is exactly \(R_H\). This proves the claimed all-\(\Lambda\) bound in the ordinary source height.

## Defining witnesses and what stays open

By the [defining envelope](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L118-L139), take the junction \(\Lambda_*=\sqrt{2A}/\chi_{\max}=2D_H/R_H\), with \(\chi_{\max}=i^{-18}/t\). At the junction the exact scalar step before the loose two-branch bound is \(2A/\chi_{\max}\). The actual envelope is therefore at most \(2D_H\) there. With positive slack this gives one ambient defining witness with cost at most \(2D_H+\text{slack}\) and radius at most \(R_H+\text{slack}/\Lambda_*\).

There is also one **exact limit witness** with radius \(R_H\) and cost \(D_H\). Let \(F(\xi)=\sup_{\Lambda\ge0}H_\Lambda(\xi)\), allowing \(+\infty\). It is nonnegative, lower semicontinuous and convex. The ordinary envelope is
\[
 H_\Lambda(y)=\inf_\xi(F(\xi)+\Lambda d(y,\xi)).
\]
Indeed \(F(\xi)\le c\) for any defining pair \((\xi,c)\), and \(H_\Lambda(y)\le H_\Lambda(\xi)+\Lambda d(y,\xi)\) by Lipschitz continuity; these give both bounds. The upward region of achievable pairs \((r,c)\), defined by \(d(y,\xi)\le r\), \(F(\xi)\le c\) for some \(\xi\), is convex and closed. For closedness, intersect the nested closed convex feasible sets for \(r+1/n,c+1/n\). Their nearest points to \(y\) are Cauchy by the CAT(0) projection inequality, so the intersection is nonempty. Separation in \(\mathbf R^2\) now shows \((R_H,D_H)\) is achievable. A separating functional must have nonnegative coefficients by upward closure; a positive coefficient of \(c\) contradicts the envelope estimate at its corresponding \(\Lambda\), and a zero coefficient of \(c\) contradicts the estimate for large \(\Lambda\).

Project an achieving \(\xi\) onto the actual finite tape determining \(y\). This fixes \(y\), does not increase distance, and does not increase any ordinary \(H_\Lambda\), by the conditional-height rule. The resulting \((\xi,D_H)\) is in the [closure of the genuine defining witnesses](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L266-L277). It is a single tape-measurable cone point with the stated exact cost bound and radius, not merely a different approximation for each \(\Lambda\). It does **not** show that each original defining step preserves the literal tape, exact right class, or original cap equations. Those stronger properties require further control beyond the period-sum proof. The result is a small-radius ordinary upper bound, not a cofinal source identification or an all-\(\Lambda\) equality. No new Lean compilation.

There is a concrete obstruction to forcing exact marks by restricting the same cheapest-lift optimization to a right fibre. On the literal uniform \(K=A+p^H B\), put \(z=\zeta_b(K)\), \(v=\mathcal I(A)\), \(u=\mathcal I(B)\). The original window gives \(z\sim v\) at \(p\); both have zero right pairing against \(u\). But absorption gives \(z\mathbin{\dot+}v=\mathcal I(K)=v\mathbin{\dot+}u\), so their midpoint pairs against \(u\) by at least its generic inner product \(N/2\), using the local lower bound. The same right fibre is not convex. The generic cheapest lift is defined as a gradient on the **convex** centered cone, so the existing proof cannot simply be rerun on this nonconvex exact-mark fibre.

A separate [exact marking test](cp397-marked-tail-conditioning-and-cost.md) shows that even conditioning on all of the literal K tape can destroy the exact right mark arbitrarily near the target. It also gives a quantitative small-radius lower bound for genuinely right-marked defining witnesses. Neither is an assertion that the current ordinary upper meets that extra mark.
