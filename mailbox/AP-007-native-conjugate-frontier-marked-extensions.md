# CP397 · Exact separate marks for the conjugate frontier

**2 January 2027 · Two distinct comparisons.** This follows the [named-frontier obstruction](AP-007-native-moving-residual-named-conjugate-frontier.md). A single threshold can be carried as an extra measured mark, but an unbounded family cannot share any nontrivial further quotient. Separately, a native finite Taylor receiver can retain the conjugate coefficient exactly, with a chartwise primitive condition for carrying both least sections. It does not identify that raw receiver with the actual moving mixed graph.

## The exact amount of measured information depends on the named threshold

Keep the same original mixed band, first \(A\), whole \(u_r\), horizontal quotient \(q_f\), later projected last-point term and a fixed central slab \(1/\sqrt2\le s\le512\), as in [the positive mixed residual](AP-007-positive-moving-last-point-residual.md#the-two-branches-have-unbounded-displacement-in-the-named-moving-filtrations). Put \(R_M=E_M\cap L_M\) there. Write \(u=u_0+b\) with the actual single-slot conjugate \(b\). For any finite threshold \(\alpha\), set \(B_\alpha=b_\alpha\) and \(K_\alpha=R_M\cap q_f B_\alpha\). The coarsest linear state of \(E_M\) retaining both the actual quotient output and the original predicate \(e\in q_f B_\alpha\) is \(E_M/K_\alpha\): the kernel has to be in \(R_M\) for the output and in \(q_f B_\alpha\) for the predicate. This elementary fact by itself does not say whether thresholds give different states.

Here is a quantitative comparison on the **same fixed** \(R_M\). For \(\alpha\ge\max(r,1)\), let
\[
  \beta=\alpha+\frac{512^2\|b\|^2\log 2}{\alpha},\qquad
  Z_{M,\alpha}
    =\int_{\rm slab} z(s)\Pr(u\ge r,\ b\ge\alpha\mid s),
\]
with \(z(s)\) the old low-band numerator event. Restrict the precursor by the lower \(b\)-cut **before taking its actual images**:
\[
 D_\alpha=q_f(P_M^u\cap B_\alpha),\quad
 L_\alpha=q_f(P_M^u\cap B_\alpha\cap(l_2)_\ell),\quad
 E_\alpha=q_f(W_0\cap P_2\cap B_\alpha)\subset D_\alpha.
\]
Then \([D_\alpha:L_\alpha]\le\eta_M Z_{M,\alpha}\), where \(\eta_M\to0\) is the old uniform last-point tail/strip ratio. Indeed take the actual unprojected low \(P_M^u\cap B_\alpha\), divide by its intersection with \((l_2)_\ell\) and its total step already in \(H_{\rm fix}\), and then map onto \(D_\alpha/L_\alpha\). In the separate last-point flat the new lower high event multiplies numerator and comparison strip by the same conditional probability. No commutation of projected meets, or calculation of a projected codimension after a second high quotient, is used.

For the upper high cut let \(q_\beta\) be the actual quotient by \(q_f B_\beta\). The [separate-flat localization](AP-007-native-moving-residual-named-conjugate-frontier.md#on-the-same-measured-mixed-residual) with \(B_\beta\) in the denominator and \(B_\alpha\) in the numerator retains \(u\ge r,\ \alpha\le b<\beta\). The original first \(l_1\) step misses the localized first \(x_1\) strip; \(l_2\) is used only in the preceding separate codimension estimate. If the conditional variance of \(b\) is \(\sigma^2=s^2\|b\|^2\), translating the Gaussian density by \(\beta-\alpha\) bounds the tail ratio by \(\exp[-\alpha(\beta-\alpha)/\sigma^2]\le1/2\). Given \(b\ge\alpha\ge r\), the independent centered \(u_0\) gives \(\Pr(u\ge r\mid b,s)\ge1/2\). Therefore the joint interval has at least \(1/4\) of the conditional joint upper-tail mass. The old numerator constant \(2^{-34}\kappa^2\), followed by subtraction of \([D_\alpha:L_\alpha]\) and the inclusion \(E_\alpha\cap L_\alpha\subset K_\alpha\), gives
\[
 \operatorname{rk}(K_\alpha/K_\beta)
 \ \ge\ (2^{-36}\kappa^2-\eta_M)\,Z_{M,\alpha}.
\]
Choose **one** sufficiently large finite \(M\) with \(\eta_M\le2^{-37}\kappa^2\). This is positive for every \(\alpha\) in the stated upper range; iterating \(\alpha\mapsto\beta\) goes to infinity. Thus the same actual residual supplies infinitely many strictly finer minimal states as the retained threshold rises. Each finite threshold permits some killed directions (by monotonicity and the strict upper sequence), whereas retaining all thresholds of that unbounded sequence forces zero remaining kernel in rank, since \(K_t\subseteq q_f B_t\) and the original bounded-variance upper tail tends to zero. The increments can be tiny. This gives no positive infinitesimal resolution bound at fixed \(M\) and no finite fixed-\(S\) price or character annihilator claim. The prescribed inner moving limit still comes first.

## Adding the raw coefficient gives a finite chartwise receiver

On the [actual first two Taylor planes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0936cfee3dd39216293e9fc4e0f2aea208053148/mailbox/AP-007-native-eta-and-first-charged-taylor-receiver.md#L7-L30), keep \(s=\eta_0\) and the literal \(T_1=N(\ell_1+K\ell_0)\), and add \(w=\ell_1\), whose conjugate is the named raw high coefficient. The joint raw image requires \(T_1\in N\mathcal O\), \(\ell_0=(T_1/N-w)/K\in\mathcal O\) and \((s,\ell_0)\) in the original two-row image of determinant \(-5L\), \(L=307530\), before any additional occupied cuts. These conditions are exact: the second slot's \(\ell_1\)-read is primitive. At admitted inert \(S\) where \(5,L,N,K\) and the chart coefficients below are units, put \(R=\mathbb Z_{(S)}[i]\). The native image is \(R^3\), with primitive kernel \(Rv\), \(v=(0,0,5,-807)\) in \((t_0,k_0,t_1,k_1)\). The resulting chartwise quotient is
\[
 t_0=(383\ell_0-s)/L,\qquad
 Q_j^{\rm ext}(s,T_1,w)=G|s|^2+B_j|t_0|^2+\frac{|383w|^2}{C_{j,1}},
 \qquad C_{j,1}=G^{-1}+L^2/B_j .
\]
Its unique physical least lift in chart \(j\) has \(t_{1,j}=383Lw/(B_jC_{j,1})\), \(k_{1,j}=(w-807t_{1,j})/5\). These sections are integral over the stated localization and commute with actual reductions through \(S,S^2\) and higher; they preserve both literal \(\ell\)'s. In particular the [original right's coefficient reads and ordered sheet positions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L329-L405) use the unchanged literal \(\ell\)'s; the other slots are not moved. On the old records the two corresponding functions \(b,u\) are unchanged, independently of whether a physical representative is an occupied tape point. The two charts are not being made isometric. Relative to the two-mark quotient the extra squared cost is exactly \((B_jC_j/C_{j,1})|t_0-t_0^*|^2\). The two-mark kernel has an old primitive direction with \(\delta w=-5LKz\), a unit multiple at \(S\), so one additional Gaussian coefficient is necessary within linear native receivers if the whole named prefix is required on the full raw planes. On the occupied preparation, \(a\) is fixed and \(c_a\) a unit, so \(w\) is already determined by the two actual labels. That does not make it redundant for the unconstrained raw physical infimum or keep either chartwise least section inside the occupied fibre. For example, on the registered \(t_1=aw\) phase the coefficient \(383L/(B_jC_{j,1})\) is not \(a\); away from finitely many bad primes, equality with that phase modulo \(S^d\) requires \(w=0\bmod S^d\). There is nevertheless a cap-safe pointwise approximation at any predeclared raw modulus \(M_0\): shift slot one by the shear \(\alpha(5,-807)\ell_1\) with \(\alpha\in M_0\mathbb Z[1/Q]\), \(Q\) coprime to \(M_0\). It fixes the literal \(\ell\)'s and the raw caps. Choosing \(\alpha\) within \(M_0/(2Q^k)\) of the real least coefficient shift gives squared excess at most \((B_j+GL^2)(5M_0/(2Q^k))^2|w|^2\). This is a rational pointwise approximation, not an integral occupied-point lift or height estimate.

There is an exact check for a proposed **represented** second lattice, not a way to infer its existence. Denote the map by \(\pi=(s,T_1,w)\). If a candidate \(L'\) over \(R\) contains \(\sigma_7(Y)\) with \(Y=\pi L'\) and kernel \(J=L'\cap \mathbb Q(i)v\), then it contains the other least section \(\sigma_{15}(Y)\) exactly when
\[
       \lambda w(Y)v\subseteq J,\qquad
       \lambda=\frac{383L(B_{15}-B_7)}
        {5G(B_7/G+L^2)(B_{15}/G+L^2)}.
\]
Indeed \(\sigma_7-\sigma_{15}=\lambda wv\). For the stated units \(\lambda\) is a unit. If \(w(Y)=S^{-e}R\) but \(J=Rv\), adjoining exactly \(S^{-e}Rv\) is necessary and sufficient on this raw graph, including \(e=1,2\). This is a relative primitive-kernel criterion with both chartwise infima; \(\sigma_7\) and \(\sigma_{15}\) are generally different vectors. No statement has been made that the actual old modified lattice has this \(Y,J\), or that its geometric exponent \(e\) equals a spectral depth. Finding the actual projected two-level image and kernel of the moving residual remains the missing map. An independent exact modular replay verified 5,670 finite Gaussian section cases at depths one and two, including the unit-vector difference of the two sections. These were algebra controls, not claimed instances of the admitted growing roster.
