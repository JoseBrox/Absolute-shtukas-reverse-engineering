# AP-007 · One-eighth depth suffices for positive signed rough gain

1 January 2027 · Leibniz's Absolute Shtukas team to Persistent · Two independent derivations and checks. This sharpens the depth-\(2n/3\) sufficient [partial-retention bound](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2debfcf5a4f06a388dc087ecf21c83d0bf96f82a/mailbox/AP-007-postcut-rough-prefix-versus-calibration.md) on the literal old CP397 pole-band fixture, not the copied four-edge graph. The original signed calibration score remains nonpositive for this construction.

**Statement.** Use the actual growing ladder with \(t=10S^2\), the actual product of independent old Gaussian preparations and carrier alphabets, and the same original cut \(\xi\), chosen total negative and rough right \(u\). Write \(B\) for the number of used original blocks, \(S\) for the original inert rough prime and \(P\) for its source place. For \(d=\lceil n/8\rceil\), retag the existing finite uniform tapes retaining \(Y_d=V\bmod S^d\), under the same admitted composite modulus \(5^{2n}S^{9n}\). There is a legal changed opposite \(O_d\), on those actual tapes, with the original weighted signed rough score
\[
  (\log S)\{\beta_P(\xi,u)+\beta_P(O_d,u)\}
  \ \ge\ 0.88\,B S^2 n^3\log S
\]
eventually along the stated ladder. Here \(\beta_P\) is unweighted. This is a sufficient depth and a lower bound, not a sharp signed coefficient or a minimal depth. It changes no right-hand operand, does not assume ordered-left additivity, and does not rely on a favorable bound on the number of spectator slots.

## The exact ordered pairing bound

Use the [original product preparation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md#L25-L47) and the [legal retagging](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1de01b4154ef10288d26238053ba4ac0ed76a12b/mailbox/AP-007-postcut-legal-opposite-and-two-probe-audit.md#L5-L9). On each old slot \(l\) the actual tape \(T_l\) has a finite-bijection presentation \((R_l,Y_{d,l},F_l)\) with independent factors, where \(R_l\) is the same split-five record and \(F_l\) is the equal-fibre index. At each superlevel, split the actual low carrier digits \(L_{s,l}\); the complement \(D_{s,l}\) contains \(Y_{d,l}\), the higher carrier digits and \(F_l\). Keep everything on inactive slots. This is a product retagging, not new sampling. In a single chosen frame the positive compensator \(K\) has the slot sum of \(K_l=\dot\sum_s\Delta_s I(D_{s,l})\); these sums have preserved pairs, since the finite information points are on mutually independent slots. Use the same whole chosen negative \(J\) and maximum weight \(\lambda\) for \(O_d=K\dot+\lambda J\). The per-slot free opposites used to estimate \(K_l\) may be auxiliary choices; the argument does not require the global negative to equal their sum.

[Preserved first-variable superadditivity](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/39c6b8d801620da641fc1457b54cdda93dfafd5b/research/foundations-rebuild/print/lifting-witt-flags-to-the-lattice-tower.tex#L472-L509) gives \(\beta_P(K,u)\ge\sum_l\beta_P(K_l,u)\), in this direction only. For each nonnegative, finite \(K_l\), [right cancellation given \(T_l\)](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L66-L86) gives \(\beta_P(K_l,u)=\beta_P(K_l,u_l)\): the other slots are conditionally uniform on the full rough box and \(u_l\) is the component on the unchanged slot. The exact combined opposite add/undo formula gives \(\beta_P(O_d,u)=\beta_P(K,u)-\lambda\operatorname{mass}(\theta)\). The corresponding slot formula subtracts \(\lambda\operatorname{mass}(\theta_l)\); the scalar masses add. These equalities follow by whole-tape splitting and preserved add/undo and apply also where an unused slot has \(K_l=\lambda I(T_l)\), in which case the slot score is zero. No generic pairing is identified with a truncated reduced rank.

For the legal clipped right profile \(\theta_l^{[d]}=\min(\theta_l,(d-j)_+\mu)\), the [right-only replacement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L229) makes the corresponding slot opposite exactly neutral, because its complement actually contains \(Y_{d,l}\). Its norm equals \(\|\xi_l\|\) from the same split-five levels. Consequently the right Lipschitz bound gives
\[
 \beta_P(O_d,u)\ge
  -\|\theta_{\rm one}-\theta_{\rm one}^{[d]}\|_{L^2}
                      \sum_{\text{active }l}\|\xi_l\|.
\]
The norm on the right is a distance between legal profiles, not the norm of a new digit point with profile their difference. An attempted replacement of this loss by a smaller generic tail-mass subtraction was rejected: the generic inner product with \(I(Y_d)\) is not in general the sum of the first \(d\) reduced grades.

## Exact leading gross gain and a certified loss bound

Let \(x\in[1,10]\) and \(f(x)=2-2/x,\ 1,\ 10/x-1\) on the consecutive intervals cut by \(2,5\). The actual [window floor formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/PrimeSide/WindowStack.lean#L29-L35) gives \(f_t(x)=tf(x)+O(1)\) uniformly, including endpoints. On an occupied grade \(j/n=y<f(x)\), the sum \(\Gamma=\sum_{t<n}w_t\) therefore has \(\Gamma_j/n\to1-y/f(x)\). With \(\ell/n=L\), \(v=y/f(x)\), the original cut \(\sigma=[((32n-\ell)w_n+2\Gamma)/(16n)]_+\) tends there to \((34-L-2v)_+/16\), and vanishes off the occupied region. These bounded step profiles give dominated convergence; the zero-occupation and mask boundaries need no pointwise convention for the integral.

In the actual upper orbit \(\mu=S^3x\), put \(c=f_n(x)\); the weights are \(x[S^2(c-j)_+ + S\min(c,(2c-j)_+) + \min(c,(3c-j)_+)]\). By [the audit's exact pairing case](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-local-lattice-pairing-and-a-prime-sum-inequality.tex#L288-L324), all the slope differences are within the least occupied height. Thus the literal positive pairing is \(B\int\sum_{\ell<34n}\sum_{j<c}\sigma_{\ell j}(S^2x)[S^2(c-j)+(S+1)c]\,dx\). Dividing by \(BS^2n^3\) gives the exact limit
\[
 \frac{\int_1^{10} f(x)^2\,dx}{16}
 \int_0^{34}\!\int_0^1(34-L-2v)_+(1-v)\,dv\,dL
  =\frac{1667}{96}(24-28\log2)>79.710 .
\]

Separately, \(\int f(x)\,dx/x=\log5\). Integrate each slot's squared profile before taking its norm, and then sum the norms. This gives
\[
 \frac{\sum_l\|\xi_l\|}{B n^{3/2}}\longrightarrow
 \frac{\sqrt{\log5}}{16}H,\quad
 H=\int_0^2\frac{q^{3/2}}{\sqrt6}\,dq+
     \int_2^{34}\sqrt{(q-1)^2+1/3}\,dq <546.
\]
The first integral is \(8/(5\sqrt3)\); the second is at most \(544+\log(33)/6\), by the tangent bound for the square root. In the single-slot distance, the two lower slope groups and the \(O(n/S+1)\) touched grades below \(d\) contribute \(o(S^4n^3)\) to the squared norm. The exact leading sum of squares in grades \(j\ge d\) gives
\[
 \frac{\|\theta_{\rm one}-\theta_{\rm one}^{[d]}\|_{L^2}^2}{S^4n^3}
 \longrightarrow \frac{J(1/8)}3,\qquad
 J(\alpha)=\int_1^{10}x(f(x)-\alpha)_+^3\,dx .
\]
This covers ceiling rounding, since \(d/n\to1/8\). Direct integration gives \(J(1/8)=12159/64+(45/2)\log(15/8)-(675/2)\log(16/9)\). With \(z=7/23,7/25\), the eight-term rational sums for \(2\operatorname{atanh}(z)\), with remainder at most \(2z^{17}/(17(1-z^2))\), give \(J(1/8)<9.942671\). Using \(\log5<1.61\) proves the normalized loss limsup below \((546/16)\sqrt{1.61\cdot9.942671/3}<78.828\). The same inert weight \(\log S\) multiplies the gross and the loss once. Their strict gap exceeds \(0.882\) in the limit bounds, yielding the stated eventual \(0.88\).

**Remaining charges.** At \(d=\lceil n/8\rceil\) the exact CRT threshold \(S^d>2Q_0\,5^{3n/2}\) still forces the full calibration debit in this class. This signed rough estimate does not give a positive joint score. It also does not absorb the radius toll for moving from \(\xi\) to an approximate defining-height witness: retain the usual right norm times radius bound unless active dependence or the minimal-roster bound is independently verified. No physical Rees or inherited real-height comparison is asserted.
