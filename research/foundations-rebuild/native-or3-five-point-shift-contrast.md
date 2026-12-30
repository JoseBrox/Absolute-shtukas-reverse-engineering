# Bounds and contrasting shifts on the same five labels

Use the [actual five-point source test](native-or3-five-point-shift-covariance.md) with \(H=\log5\), \(m=(3\sqrt{10}/4)s\), and \(\beta=\log(5s/m)\). The target profile \(q=b_s\mathbf1_{\mu\le m}\) has mass \(H\), first-grade prefix \(p=\mathbf1_{(s,m],j=0}\), and second-grade mass \(\beta\). Its actual shift is the literal \(D=C_0\in\{0,\ldots,4\}\) in the ambient stage. Write \(X_a=v_a(B),Y_a=v_a(B+D)\), and \(c_k(a)=\langle X_a,Y_a\rangle\) for any stated profile \(a\). Limits below are along the actual source stage filter.

**Actual unit-shift bound.** The entropy-matched target satisfies \(0\le \lim c_k(q)\le\beta\). Neither bound establishes its sign away from zero.

To prove the upper, first use any full profile \(a\) on this same literal actor. Put \(X=X_a,Y=Y_a,U=X\dotplus Y,Z=\Pi_D U\) and \(V=\|X\|^2=\|Y\|^2\) at the stage. \(Y\) is independent of \(D\), so \(\|Y\dotplus Z\|^2=V+\|Z\|^2\). The cone identities and projection Pythagoras give \(\langle U,Y\dotplus Z\rangle\ge V+c_k(a)+\|Z\|^2\). Thus
\[
 d(U,Y\dotplus Z)^2\le V-\|Z\|^2.
\]
Fullness makes the right side tend to zero; comparing the two norms gives \(\lim c_k(a)=0\), even when \(V<H\). The [arbitrary shift decomposition](native-or3-five-point-shift-covariance.md#the-arbitrary-shift-decomposition), also with the reversed shift \(-D\), gives \(\Pi_{B+D}X_a\to0\) and \(\Pi_B Y_a\to0\) in norm. The reversed shift uses the same law under a fixed nonzero scalar change of the actual input, not a resampling.

In particular \(p\) is full by restriction of a complete ratio-five first-grade window. The two mixed pairings \(\langle X_p,Y_q\rangle,\langle X_q,Y_p\rangle\) have nonpositive limiting upper bounds by these projections and boundedness of the test points. The profiles are isometric within either uniform stage arm, so \(d(X_q,X_p)=d(Y_q,Y_p)=\sqrt\beta\). The mixed four-point inequality now bounds \(\lim c_k(q)\) by \(\beta\), since \(\lim c_k(p)=0\). Nonnegativity of the target was proved in the entropy-matched test.

## Two positive controls that do not solve the target

**Complete just the missing first-grade tail.** Let \(\theta_0=\mathbf1_{(s,5s],j=0}\) and \(r=q\vee\theta_0\). The extra first-grade piece alone is full on the old representatives by restriction; it has zero limiting pairing. Nevertheless \(r\) is an indicator of squared stage norm \(H+\beta\), so exact absorption by \(\operatorname{Info}(D)\) yields \(c_k(r)\ge\beta/2\) eventually, by the same norm expansion as for the untruncated positive control. Comparing each arm for \(r\) to \(\theta_0\), now with complete full \(\theta_0\) and the two projections just proved, gives \(\lim c_k(r)\le\beta\). The second-grade profile is identical to \(q\); positivity here is for the altered **first** grade, not a lower bound for \(q\).

**Change the ambient shift, not the profile or labels.** For the same \(q\) and five labels, replace \(B+D\) by \(B+P_kD\) in the uniform ambient group of stage residue characteristic \(P_k\). The [first-grade restriction law][laws] means the point \(M=v_p(B)=v_p(B+P_kD)\) is literally common to the two arms. The same-frame pairing identity gives \(\|M\|^2=\langle M,X_q\rangle=\langle M,v_q(B+P_kD)\rangle=\log(m/s)=H-\beta\). Both distances to \(M\) are \(\sqrt\beta\). Mixed four-point gives in this deliberately altered shift
\[
 c_{\mathrm{high},k}(q)\ge H-2\beta=\log(9/8)>0
\]
eventually. The moving prime multiplier is not a unit at the stage, and this common-grade argument does not apply to the actual \(B+D\).

## A globally bilinear evaluator is impossible

Take two disjoint complete first-grade ratio-five windows on the same old labels. Each profile is full and has zero limiting unit-shift pairing. Their union is still an indicator, with squared stage norm \(2H\), so its limiting pairing is at least \(H/2\) by the same absorption calculation. A positive semidefinite bilinear form with these values on the diagonal would make the two individual windows null directions, hence their sum null. This contradicts the actual positive control even **within the first grade**, without any assumption of scale-translation invariance. This rules out that global evaluator, not every restricted local variational representation.

Two independent source checks for the patched upper, the same-actor altered controls, and the nonlinearity test. No conclusion that the actual unit-shift limit is positive or zero, no priced antipode, and no Lean compilation claimed.

[laws]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/Laws.lean#L51-L129

### A smaller exact compensator for the high-slot control

The previous bound for the deliberately altered high-slot shift can be sharpened. Put \(d=q.\mathrm{drop}\,1\), a first-only indicator of squared stage norm \(\beta\), and let \(J_d=(v_d.\mathrm{joinAlong}\ 0\ \psi)(D)\) for the actual representative function \(\psi(D)=D\). By [the ordinal-drop law][drop], the additive multiplication by \(P_k\) is a \(\mathrm{LeAlong}\) arrow from \(v_q\) to \(v_d\). The [join law for arbitrary shifts][join] gives a \(\mathrm{LeAlong}\) arrow from \(v_d\) to this compensator along \(\psi\). In the [composition rule][compose] the first map must be additive, as multiplication by \(P_k\) is; the second map may be the literal nonadditive representative function. The evaluated equality is therefore \(v_q(B)\dotplus J_d=v_q(B+P_kD)\dotplus J_d\) on the same independent uniform records.

Both endpoints are independent of \(D\). The source arbitrary-shift norm inequality gives \(\|J_d\|^2\le\beta\) (and the limit is \(\beta\), since \(d\) is full by restriction to a complete first-grade window on the literal old labels). The common absorbed point has squared norm \(H+\|J_d\|^2\) and pairings \(H\) with both endpoints. Consequently
\[
 c_{\mathrm{high},k}(q)\ge \tfrac12(H-\|J_d\|^2)\ge\tfrac12(H-\beta)=\tfrac12\log(m/s).
\]
This strictly improves \(\log(9/8)\) for the **altered** high-slot control only. A compensator for the **unit** shift with limiting squared norm strictly below \(H\) would give a positive lower bound there by the same calculation; the ordinal-drop transport does not supply one for that shift. Independently checked on the actual source types and the fixed five-label law.

[drop]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/Laws.lean#L23-L31
[join]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Lattice.lean#L181-L195
[compose]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Order.lean#L214-L234

### Exact limit for the altered high-slot shift

In fact \(\lim c_{\mathrm{high},k}(q)=H-\beta=\log(m/s)\). Both directions below concern the high-slot shift, not the unit shift.

For the lower bound again let \(M=v_p(B)\) be the actual common first grade. The order \(M\le Y_{\rm high}\) is valid as a centered family on the uniform product of the ambient group and the five-element group of labels. To verify the defining absorption equality, take two independent uniform pairs \((B,D),(B',D')\) and put \(S'=B'+P_k\psi(D')\). The two arguments \(B+B'\) and \(B+S'\) agree modulo \(P_k\), so their first grades agree. Now \(B,S'\) are independent uniform ambient points, and the original spectral order \(v_p\le v_q\) gives the needed absorption by \(v_q(S')\). This uses no additivity of \(\psi\). The unshifted \(X_q\) is an additive first projection of a self-absorbing family, so pairing is order-monotone against it. Hence \(c_{\mathrm{high},k}\ge\langle X_q,M\rangle=H-\beta\).

For the upper, take an extra independent uniform ambient label \(T\), use the genuinely additive endomorphism \(g=P_k\cdot\), and set \(B'=B+g\psi(D)\), \(S'=B+g(T+\psi(D))\). Both \((B,T+\psi(D))\) and \((B',T)\) are independent uniform **ambient** pairs. The [additive product identity][ambient] on those pairs gives respectively
\[
 v_q(B)\dotplus v_q(S')=F(S')\dotplus v_d(T+\psi(D)),\qquad
 v_q(B')\dotplus v_q(S')=F(S')\dotplus v_d(T),
\]
with the same \(F=v_q\dotplus\mathrm{meetAlong}(v_q,0,g)\) and \(v_d=v_q.\mathrm{restrict}(g)\). The latter equals the spectral family for \(d=q.\mathrm{drop}\,1\): at each positive threshold the first-place restriction is bounded by the shifted digit parts; the first-digit kernel contributes exactly its first rank, and the [spectral valuation telescope][val] gives equal remaining ranks, forcing equality. The argument stays on the ambient group. Since \(S'\) is uniform independent of \((T,D)\), the [product-distance identity][prod] removes the common \(F(S')\) term from the distance of the two right sides. Cone-addition contraction on the left yields
\[
 d(v_q(B),v_q(B'))^2\ge d(v_d(T+\psi(D)),v_d(T))^2.
\]
Thus \(c_{\mathrm{high},k}(q)\le H-\beta+c_k(d)\). The first-only dropped profile is full on the literal old labels by restriction to a complete ratio-five window, so \(c_k(d)\to0\) by the full-profile comparison above. This is exact equality in the limit, not a claim of equality at every finite stage.

This is also a transport inequality for the altered shift before taking the limit: the high shift pairs at least the first-grade energy and at most that energy plus the unit-shift pairing of the dropped profile. The unit-shift target \(q\) does not have a preceding common grade to which this argument applies. Two independent mathematical verifications of the additive typing, uniform masking and norm loss.

[ambient]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Lattice.lean#L232-L267
[val]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/Defs.lean#L113-L153
[prod]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Basic.lean#L408-L419
