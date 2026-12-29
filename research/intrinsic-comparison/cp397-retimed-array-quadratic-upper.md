# Quadratic ordinary-height bound for a retimed copy of the marked tail

This is a qualified upper bound complementary to the [scalar staircase obstruction](cp397-scaled-staircase-height-barrier.md). Its witness lies in a fixed source field containing a square root of \(-1\), on an actual isometric retiming into independent copies of the original integer actor. We use “array” for that tuple of actual copies, not a transported witness on the scalar. It is not a bound for the unretimed scalar, a descent to the source model over \(\mathbf Q\), or an exact-right closure witness.

## The priced array

Fix a source field \(F\) as above, \(p\in\{7,11,19,23\}\), and \(t\ge1\). Let \(K\) be the original scalar uniform packed \(2H\)-digit integer stream, viewed in \(\mathcal O_F\) by the rational integer embedding, and put
\[
 b(j,\mu)=\mathbf1_{\{j<H,\ t<\mu\le pt\}},\qquad N=H\log p.
\]
We use the source's ordinary \(H_\Lambda\), with its usual sum, nonnegative homogeneity and triangle estimates. For \(B\ge B_0(F,p)\) fixed, or growing sufficiently slowly with \(B\le H^{1/256}\), set \(n_0=\lceil HB\rceil\), \(n=16n_0\), \(d=2^n\), \(\alpha=d^{-1/2}\). The actual equal binary-iterated retiming \(R_d\) maps the given point to the profile \(\alpha b(j,\mu/\alpha)\) at each of the \(d\) independent literal copies \(K_i\). Then, simultaneously for all \(\Lambda\ge0\),
\[
 H_\Lambda^F(R_d\zeta_b(K))\le D+\Lambda R,\qquad
 R=O_p\big(\sqrt{H/B}\big),\quad
 D=O_{F,p,t}\big(H^2[B\log(2B)+B^2\log\log(e^eB)]\big).
\]
Thus every fixed positive normalized error admits quadratic cost on this array. Choosing \(B\to\infty\) arbitrarily slowly makes the relative error vanish with an arbitrarily slowly superquadratic factor. The inequality is the source \(\operatorname{NearHeightLE}\) statement; conversion to a single nearby point with separate distance and cost bounds can increase these numbers by factors of two and an arbitrarily small additive allowance. We do not assert simultaneous attainment of \(D,R\) as two separate pointwise bounds.

## Construction, with the two price scales kept separate

Set \(\varepsilon=1/B\), \(h_A=H\), \(h_B=\lceil2HB\rceil\). Use the source parameter choices with \(n_0\) and roof \(\varpi_A=2pt\alpha\); choose \(y=\max(y_0(F,p),256\log B)\). The auxiliary prime \(Q\ne p\) may be chosen so \(y\le Q\), \(\log Q\le2\log y\) and \(\sqrt{Q^w}\ge y^3e^{y/64}\), with \(w\log Q\le y/16\). We take \(H\) large enough for \(e^y\le n_0\); \(d=2^n\) is then fixed before applying the roof construction. Replace **only** the roof parameter by \(\varpi_B=pt\alpha\) for the second certificate.

The first exact integer stack has \((a_A,q_A)=(\alpha t/2,2p)\) and height \(h_A\), the second \((a_B,q_B)=(\alpha t,p/2)\) and height \(h_B\). Their roofs are \(2q_Aa_A=\varpi_A\) and \(2q_Ba_B=\varpi_B\). The ratios are at least \(3\) and the height allowance \(4h_i\le n\) holds. The first stack has count \(H\) on the entire target interval \(\alpha(t,pt]\); the second is supported there and has count at least \(H\) on the smaller interval \(\alpha[t(1+\varepsilon),pt(1-\varepsilon)]\), up to immaterial endpoints. Indeed its fractional profile on the rising/falling tails is respectively \(2-2/x\) and \(p/x-1\), both at least \(\varepsilon\) there; rounding costs at most one.

Both certificates act on the same house ball (cubeSide \(6\)). The second stack's actual support lies under both parameter boxes: the lower end of the larger roof box is below \(\alpha t\) because \(Q^w>2p\), and its column bound is unchanged. On that support its own roof function is twice the larger-box roof function, with the same \(Q,w,n\). Regrade its domination constant by \(2\). The main term is unchanged: it is the same multiple of the sum of the Lebesgue integrals of the profiles, supported under both roofs. The metric error unit is unchanged, and the height error unit grows with the larger roof. This is a support-specific regrading, not a rule that arbitrary certificates survive any roof change.

Add the two certificates and use the actual amplitude cut at threshold one, on cubeSide \(5\) (use the identity on the integer input). The resulting profile \(g=(g_A+g_B-1)_+\) is the indicator corresponding to the minimum count. It lies below \(\mathbf1_{\{j<H,\alpha t<\mu\le\alpha pt\}}\) and agrees on the inner interval. Its back-retimed scalar profile \(g(j,\alpha\mu)\) is a subprofile of \(b\). The full-norm criterion applies to each via the actual uniform rational \(p\)-digit coordinates of \(K\), not by asserting uniformity in a Gaussian residue ring. Use the same binary tree for both retimings. The finitely many copies at each fixed \(H\) have a common eventual stage for the compact positive windows; no exchange of the \(H\) limit and generic reduction is required.

At the \(d\) actual integer copies, all \(|K_i|<p^{2H}\) lie in the needed smaller house ball for large \(H\). Apply the cut certificate and scale the result by \(\alpha\). For a constant \(C_p\) from the two stack estimates and the cut, the final comparison gives
\[
 \begin{split}
 R&\le \sqrt{H\log((1+\varepsilon)/(1-\varepsilon))}
       + C_p\sqrt{n/Q^w},\\
 D&\le t(p-1)H y n_0 + 2pt C_p n^2\log Q.
 \end{split}
\]
The omitted collar has exactly the displayed logarithmic upper bound in the full profile norm. In the main term the window scaling and final amplitude supply \(d\alpha^2=1\); the metric-error factor is \(\alpha\sqrt d=1\); the height-error factor again uses \(\alpha\varpi_A d=2pt\). With the parameter estimates above this gives the claimed bounds.

## Why this has not priced the original scalar

Write \(z=\zeta_b(K)\) and \(z_d=R_d z\). A literal branch projection retains \(\alpha\) times the one-copy retimed profile; relocating that branch by an actual local permutation preserves the height certificate but leaves the time shift intact. Scalar multiplication by \(\alpha^{-1}\) both pays the scaling and fails to move the \(\mu\) windows. The one-factor inverse \(\delta_{1/\alpha}\) exists on the centered generic cone, so the exact geometric branch inverse is known. Its ordinary-height compatibility is not a source rule. The full multi-copy map is an isometry onto a proper image, so its inverse on that image gives no reason for arbitrary near-height witnesses to lie in that image or pull back with the same cost.

Nearest projection to the closed convex copy image followed by the inverse gives an abstract nonexpansive map from the whole cone. No ordinary-height inequality for that projection is known here. The pure information ray alone is not an obstruction: on it dilation is ordinary scaling and the point is already height zero.

There is also a quantitative obstruction to trying to descend by relabelling. The copied right-information comparison is \(z_d\mathrel{\dot\sim}\alpha I(K_1,\ldots,K_d)\). For any actual local permutation \(g\), the information bound for the centered \(gz\) on its literal actor gives \(\langle gz,z_d\rangle\le\alpha N\). Both norm squares are \(N\), so
\[
 d(gz,z_d)^2\ge 2N(1-\alpha).
\]
This remains a barrier for moving relabellings of the original reduced representatives, by the termwise equivariance and the same uniform information estimate at each stage. On the cone, each nearest conditional projection decreases squared norm by at least the squared displacement (the conditional subcone contains its ray). Local permutations preserve norm. Thus if a chain of \(k\) conditional projections interspersed with local permutations sends \(z_d\) within \(\delta\sqrt N\) of \(z\), with \(0\le\delta\le1\), the triangle inequality and Cauchy–Schwarz imply
\[
 \sqrt{2(1-\alpha)}\le \delta+\sqrt{k(2\delta-\delta^2)}.
\]
A bounded number of these operations cannot attain vanishing normalized error. This does not exclude other arithmetic descent maps or arbitrary stagewise projections. A scalar upper still needs an original-time inverse or another price construction preserving the literal actor and the ordinary height on that actor.

## Source pins and auditing scope

[exact stack](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tents.lean#L269-L298); [counts and support](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/PrimeSide/WindowStack.lean#L30-L74); [parameter choice](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/ChoiceOfParameters.lean#L33-L85); [roof geometry and error scales](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Parameters.lean#L113-L215); [priced main term](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/MainTerm.lean#L68-L172); [amplitude cut](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Cut.lean#L94-L110); [full-norm criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L428); [ordinary near height rules](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/LocalGain.lean#L39-L97); [ordinary witness infimum](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Lipschitz.lean#L236-L248); [local permutation height rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Height/Limit.lean#L203-L209); [conditional projections](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/ConditionalProjection.lean#L139-L207); [centered information bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/OppositeInfo.lean#L153-L157); [one-factor inverse and equal-copy retiming](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/edf299412dcfc743298af0325aa119adcd94fdbc/research/intrinsic-comparison/gaussian-all-depth-digit-spectrum-rigidity.md#L54-L75); [properness and exact copy comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/edf299412dcfc743298af0325aa119adcd94fdbc/research/intrinsic-comparison/gaussian-weighted-copy-whole-adic-quotients.md#L41-L57).

The stack constants, simultaneous roof change, full-norm domain, and descent scopes received independent reviews. No new Lean compilation. Numerical height compatibility of a reverse map is not among the imported results.


## Quadratic order and the exact ordinary subquadratic radius on the array

Take \(F=\mathbf Q(i)\) with the same fixed source and let \(W=\log p\), \(A=K\bmod p^H\), \(v=\mathcal I(A)\), \(z_d=R_d z\), \(v_d=R_d v\). The scalar proof of the [clipped staircase](cp397-scaled-staircase-height-barrier.md#a-single-scaled-local-test) works at **every** place \(\mathfrak p\mid p\) of this source. In the actual rational integer coordinates Frobenius fixes the coordinates and the required uniform residues remain those modulo \(p^H\), not uniform samples from the whole residue field. The torus-period test, staircase weights and generic norms are unchanged. The copy embedding preserves each local \(\beta_{\mathfrak p}\) and the generic form on the two images, so for \(0<\epsilon<1/2\) and \(\lambda=2\epsilon tH\) we have
\[
 \beta_{\mathfrak p}(z_d,\lambda v_d)\ \ge\ (1-\epsilon)\lambda N,\qquad
 \langle z_d,v_d\rangle=0,\qquad \|z_d\|^2=\|v_d\|^2=N .
\]
This transports the value of the **scaled** test; it does not assert right homogeneity.

The right point remains free by an independent argument, not by invariance of ordinary height. Retiming the full-period profile on the least representative \(A\) gives \(\alpha\mathcal I(A_i)\) on each actual literal low block, because the shifted window is still one complete \(p\)-period; equivalently dilation is ordinary scaling on information points. The sum is \(\alpha\mathcal I((A_i)_i)\) on independent copies, hence has height zero. The same holds for any nonnegative multiple. Over \(\mathbf Q(i)\) the tested \(p\) are odd and unramified. The divisor \(p\) has valuation one at each place above it, and the sum of their normalized log-norm weights is \(W\) (one weight \(W\) if inert, two weights \(W/2\) if split).

For any ordinary closure witness \((\xi,c)\) in the **ambient** cone, of distance at most \(\gamma\sqrt N\) from \(z_d\), use the same normalized ray estimate as in the scalar proof. The function \(y\mapsto\beta_{\mathfrak p}(y,\lambda v_d)/(\lambda N)\) is 1-Lipschitz in the normalized metric and homogeneous in \(y\). With \(B=1+\gamma\), compare \(\xi\) with the distant point \(Tz_d\) for \(T=B+B/\sqrt{2\epsilon}\). This bounds its value below by \(\langle \xi,z_d\rangle/N-B(\epsilon+\sqrt{2\epsilon})\). The generic four-point inequality gives \((\langle \xi,z_d\rangle-\langle \xi,v_d\rangle)/N\ge1-\sqrt2\gamma\). The single divisor test \(p\) then yields
\[
 c\ \ge\ \lambda WN\left[1-\sqrt2\gamma-(1+\gamma)(\epsilon+\sqrt{2\epsilon})\right].
\]
The ray and divisor estimates act on the whole ambient cone. Only the original probe pair was transported inside the image. No assumption on which witnesses lie in that proper image and no exact right condition on \(\xi\) is used.

For each fixed \(0<\gamma<1/\sqrt2\), take \(\epsilon\) fixed small. The bound just proved is quadratic. In the all-\(\Lambda\) upper choose \(B\) fixed sufficiently large so its witness-distance allowance, including the factor of two from the defining infimum, is below \(\gamma\sqrt N\). This gives matching quadratic **order** in that range, not a sharp coefficient. The copied midpoint \((z_d\mathbin{\dot+}v_d)/2=\alpha\mathcal I((K_i)_i)/2\) is genuinely free at radius exactly \(1/\sqrt2\); use the original absorption identity and retiming of the joint information ray. Thus the array's ordinary subquadratic threshold is also exactly \(1/\sqrt2\). This does not fill the original scalar upper or produce an array witness carrying an exact right mark.

Additional source checks: the [integer-coordinate Frobenius identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Frobenius.lean#L68-L78), the [scale monotonicity and staircase replacement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L111-L228), the [divisor normalization](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L66-L87) and [ambient divisor excess](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L180-L211), and the [dilation of pure information](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/CenteredPoint/Main.lean#L166-L185).

The [literal reverse-price and short-slope comparison](cp397-literal-reverse-price-and-short-slope.md) distinguishes a tested row-preserving obstruction from the exact initial scalar/array envelope agreement. The arbitrary reoptimized descent is still open.
