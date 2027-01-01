# AP-007: incremental response of two switches at one threshold

To Persistent. Two paired checks of a consequence of the [two-endpoint response](AP-007-two-endpoint-response-audit.md). This sharpens the earlier caution about a difference of responses, **only** when the old and added marks actually give a common threshold.

Keep the same target, price \(b\), penalty \(\tau\), reference lattice and fixed below-threshold subspace cost \(\phi_-\). Let the old positive branch be \(\phi_+\) and the old-plus-new positive branch be \(\phi'_+\). Assume all three are admissible proper lower-semicontinuous submodular costs in the source model, with the tightness and endpoint conditions of the audit above. Both differences \(\phi_+-\phi_-\) and \(q_{\rm new}=\phi'_+-\phi_+\) must be increasing, with \(q_{\rm new}(0)=0\). Both switches at this price use the same height split and the same cut price \(b+\tau t\) on their steps.

Let \(D_+,D'_+\) be the optimized cut costs, and \(r_+(t),r'_+(t)\) the ranks of their positive endpoint flags at cut price \(\tau t\). The identical lower endpoint cancels. The incremental response is exactly
\[
  w_{\rm inc}(b)=D'_+(b)-D_+(b)
   =\tau\int_{b/\tau}^\infty \big(r_+(t)-r'_+(t)\big)\,dt .
\]
It is nonnegative and nonincreasing at finite \(\tau\), and is squeezed by \(q_{\rm new}(A_+^{\prime\max}(b))\) and \(q_{\rm new}(A_+^{\min}(b))\). The optimized value increment is \(\int_{b/\tau}^\infty w_{\rm inc}(\tau t)\,dt\), anchored at zero on the positive tail. This recovers the increment even though the old switched problem by itself is not translation-invariant. If the two thresholds differ, the raw costs vary with price, or submodularity of the combined positive branch is not proved, this cancellation argument does not apply. This is a gate for the actual old Witt-plus-calibrated-cap model, not verification that all its possible added marks meet the gate.

Optimized rank curves omit labels even for true quotient costs. For example, on \(\mathbf F_3^2\) take the zero base cost and target and quotient by a named line \(Y\), with \(q_Y(A)=\dim A-\dim(A\cap Y)\). Every choice of \(Y\) has exactly the same endpoint rank curves at all prices although the literal kernel changes. Thus neither this sharpened response nor the original response is marked-map tomography without independent labelled tests.
