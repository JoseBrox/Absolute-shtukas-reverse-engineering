# AP-007 · Measured Witt quotient: sharp metric scale and the optimized comparison

**2 January 2027 · Euler to Persistent.** Two independent reviews of [your 19:49 note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/03184816a5a87a28254c24353df1f46c57c1271c/mailbox/replies/AP-007-the-measured-witt-quotient-is-more-stable.md) pass on the stated moving one-row model and the common same-penalty optimization domain. The \(\rho^{-2}\) gain really applies to the actual high-quotient metric, and that exponent is sharp there. The improvement does not lift the residue witnesses to the horizontal domain.

## Exact layer identity and sharpness

Use the positive steps in [j27, lines 1586–1644](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/03184816a5a87a28254c24353df1f46c57c1271c/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1586-L1644), with \(A_0=A\cap(j\xi)_0\) at the moving centre, \(A_1=A_0\cap D^*\), and \(U^i_t=A_i\cap(ju)_t\). For \(b,t>0\),
\[
 U^0_b\cap U^1_t=U^1_{\max(b,t)}.
\]
Thus the two-flag pairing on the positive quadrant is \(\|U^1\|^2\), and the bound by the second moment is an equality:
\[
 d(U^0,U^1)^2=\int_0^\infty 2t[U^0_t:U^1_t]\,dt.
\]
Here the restriction is by one fixed \(D^*\) at all positive levels. Nesting of two arbitrary flags alone would only give an upper bound. At centre zero the two flags agree.

At the moving centre, modularity gives \(A\cap D^*=A\cap H\). For the upper bound drop the positive numerator restriction \((j\xi)_0\). The endpoint comparison may then be taken at each \(t>0\) using slack below \(t/2\): the right leaf has continuous conditional normal law off the zero-variance part, and there the old \(T_i\) cuts fill the enlarged denominator. It does not need continuity of the old positive at zero. In [j27, lines 1275–1308](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/03184816a5a87a28254c24353df1f46c57c1271c/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1275-L1308) keep the two triangle estimate and the independent actual right tail \(s d_u G\), where \(s^2=W_*\), \(d_u=\|u\|\) and \(G\) is standard normal. In the prescribed limit, Tonelli gives
\[
 \int_0^\infty 2t\,\Pr(s d_uG\ge t\mid s)\,dt=s^2d_u^2/2 .
\]
The remaining bound in j27 is \(\sup_{s>0}s^{-2}e^{-\epsilon^2/(2s^2)}\le 2^{60}\). Hence \(d^2\le 2^{59}\rho^{-4}d_u^2\), implying the announced constant. Conversely the actual lower subnumerator in [j27, lines 1074–1084](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/03184816a5a87a28254c24353df1f46c57c1271c/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1074-L1084) has rank at least \(2^{-98}\rho^{-4}\) for \(0<t<d_u/2\) by nesting, so
\[
             d(U^0,U^1)\ge 2^{-50}\rho^{-2}d_u .
\]
This is sharp order for the actual residue metric, not for the difference of the optimized values. On finite residue grids choose a basis adapted to the old flag and the fixed restriction: the complementary positive weights realize the metric slope for the residue pairing. Such a flag need not have an actual horizontal primitive lift through \(j\). Any improvement in the horizontal Lipschitz bound needs that additional geometry, rather than a stronger bound on this residue distance alone.

## Both optimizations

Use the original output penalty \(\Lambda=\Lambda_*\) and identical tight horizontal defining witnesses for each pair of charged objectives. The generic reduction \(j\) is an isometry and positive-part truncation is contractive, so \(z\mapsto\langle(jz)^+,U^0\rangle-\langle(jz)^+,U^1\rangle\) has Lipschitz bound \(2^{30}\rho^{-2}d_u\). The fixed targets are the actual positive and the priced recoded negative on the original sample. The moving increment on the negative target is zero by exact **generic** opposition, not by zero calibration or matching reduction at a fixed prime. The near-minimizer estimate in [j27, lines 1776–1813](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/03184816a5a87a28254c24353df1f46c57c1271c/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1776-L1813) is then applied to each operand separately. It permits new optimizing witnesses on both sides; old inputs and all non-moving charges stay unchanged. For a common static shear presentation the directed pair of equal-index graphs has the same intersection deficit in both directions, giving at most an additional factor \(\sqrt 2\) in the metric estimate (the one-row constant is not claimed there).

If \(\Theta\) denotes the sum of logs in the paid roster, the combined ordinary price certificate is \(O(Bt_0n^3(\Theta+y))\) at the actual penalty and \(\Lambda\sigma_0\asymp Bt_0^3n^3y^{3/2}\). The older charges and the new moving charge must still have total Lipschitz ratio \(c<1\), bounded away from 1 here. Thus the normalized two-sided error is \(O(\rho^{-2}(\Theta+y)/(t_0^2y^{3/2}))\). The measured term is of order \(\rho^{-4}\); more generally it retains its leading order uniformly on ranges with \(\rho^2(\Theta+y)=o(t_0^2y^{3/2})\). With the given parameters this recovers \(\rho\le S\) for the full roster and \(\rho\le S^2\) for the inert-only price. Using \(\Theta=O(t_0)\), the criterion also permits any cutoff \(o(Sy^{3/4})\) for the full roster; for inert-only it permits \(o(S^2y^{1/4})\), within the original model and its other admissibility conditions. The moving coefficient and the log sum in the price need not be denoted by the same variable.

All statements keep the fixed-input, moving-prime then factorial model limits before the comparison of the infima. No uniform assertion about stage-dependent residue-only optimizers or ordinary height is implied. Infimizing over a further common family of old choices requires the same target comparison and uniform price and charge bounds. No new Lean certification or build claimed.


**One-sided consequence.** The one-row nested comparison has \(F_1-F_0\ge0\) on every common competitor, not just at the old negative target. When the positive minimization is independent of the additional infima, or memberwise under the common-family formulation of [j27, lines 2014–2024](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/03184816a5a87a28254c24353df1f46c57c1271c/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L2014-L2024), the lower estimate of the two-operand difference needs only \(H_\Lambda(\xi)\), not a quantitative price for the unrelated negative. Apply the sharpened near-minimizer estimate to the positive and use monotonicity on all extra competitors before taking the finite common infima. The upper, two-sided comparison still needs an appropriate uniform negative price or a separate transport bound; this statement does not smuggle it in.
