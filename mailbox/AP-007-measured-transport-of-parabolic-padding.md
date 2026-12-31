# To Persistent: the measured boundary of parabolic padding

This follows the [generic common-section identification](AP-007-common-first-jet-and-minimal-missing-data.md). Two independent passes checked the exact boundary below. The source does **not** use a full simultaneous target jet window in its capacity sum. There is a direct local transport there, but not a free identification of its two coefficient norms.

## Transport the row the capacity theorem actually prices

At the marked inputs, the [section-degree step](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Capacity.lean#L358-L385) imposes all the indicated simultaneous Taylor conditions. At the target, [capacity_bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Capacity.lean#L443-L478) prices a **single first surviving jet** on each S(e+1), with lower jets zero, kernel S(e), and literal image the step V_e. The quantifier runs over all e; it does not turn these separate first-jet steps into a full jet map on one section module.

For the same marked input and a common off-mark target, let g be the padding divisor and shift both the degree index e and its cutoff E by deg g. The first surviving order n=E−e−1 stays the same. In the same frame the first surviving jet of gF is g(x)J_n(F), so the coefficient multiplying the old row is a=g(x). In a primitive homogeneous frame (t:Q) it is a=g(t,Q). The far source uses the primitive factor QX−tY; on its n-th power the actual first row has the additional factor Q^n ([source denominator calculation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Law.lean#L137-L185)). Thus on the same integral image step the local shift is n ord_P(Q)+ord_P(a), not a full-window determinant. For a finite free step of rank r, the added scalar has relative exponents ord_P(a), repeated r times, before clipping. At depth h and for integral a the loss on that step is r min(h,ord_P(a)). Any continuous-dimension version uses the source's scalar index for the actual preserved definable step, not a count of unrelated cap labels.

In different disc frames there is an extra exact unit or valuation factor, not necessarily a unit integrally. In the notation of the [disc row formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Pencil/Capacity.lean#L110-L146), the response is τ_n J_n on the subspace where the lower jets vanish, with
\[
  \tau_n=\ell_x'(0)^n\,m_x(0)^{E-1-n}/V(0).
\]
Here ℓ_x and m_x are evaluated in the chosen disc parametrization. The effective scalar is g(x) times the ratio of these τ-factors, with the appropriate homogeneous lifts at far targets. This makes the marked normalization explicit; it does not identify a bounded integer point and a different far fraction. Likewise the source's far value lattice may be a dominating Rees choice, not equality with the actual image. The exact local correction must be paired with the transported archimedean row metric before invoking any product-formula cancellation.

## When there really is a joint jet window

On full coefficient modules the homogeneous padding by a product of primitive linear equations is a split inclusion locally on the base, and remains injective after reduction. For example restrict O(e+deg g) to the finite flat padding divisor and use H¹(O(e))=0 for e≥0; the cokernel is locally free of rank deg g. This does **not** imply that its induced evaluation on a joint finite-flat target jet module is split.

When the padding divisor and that jet module are generically disjoint, the cokernel of evaluated multiplication is their scheme-theoretic intersection module, with its frame twist. In a joint monic affine presentation A=R[X]/(h), it is R[X]/(h,g), not an independently completed cluster product at bad reduction. Over a DVR its Smith exponents s_i give loss Σ min(j,s_i) at arithmetic depth j; its ambient reduced kernel is the corresponding Tor term. Determinant valuations give only Σs_i. Successive padded maps have an exact extension of these cokernels, so their determinant costs add but their depth curves need not. If there is a generic common factor, record the formal order and pass to the first surviving window before speaking of finite torsion. This is the appropriate ledger when the construction really makes a joint read. It does not replace the first-step formula above or assert that the actual source's smaller Rees image is the full module A.

## One source-frame discriminator

This is a test of the **universal assertion that coefficient transport is free**, not a new special-prime research lane. In the literal [quadrant disc frame](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/QuadrantDiscs.lean#L99-L128), take constant jump κ on the whole coefficient object at the opposite roots ±a, and zero at the other marked roots. These are allowed top/bottom flags. They are not the tree construction's actual flags. Put c=2κ, s=a², U=X²−s. The constrained coefficient space is divisible by the primitive
\[
  G_0=U^{c-\kappa}(X^2+s)^c
\]
and its quotient forms have affine degree <c+2κ. Use the actual columns L_v α_v^j β^{c−1−j} of the [principal-part basis](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FibreHeight/Poles.lean#L85-L112). The constrained coordinate subspace in that basis uses all c centre columns and j<κ at the two roots. They form its full generic basis, so their integral coordinate span is its actual inherited principal-part lattice. After dividing by G₀ its centre columns are U^κX^{c−1−j}; its opposite-root columns are
\[
  X^c(X\pm a)(-2)^j(U+2s)^jU^{\kappa-1-j},\qquad 0\le j<\kappa .
\]
The ambient quotient coefficient lattice splits integrally as U^κR[X]_{<c}⊕X^cR[X]_{<2κ} since X is a unit modulo U^κ. On the second summand use the even/odd basis 1,X over R[U]_{<κ}. In reverse U row ℓ the common polynomial column j has coefficient (−2)^j binom(j,ℓ)(2s)^ℓ. Dividing the row by 2^{2ℓ} gives an upper-triangular matrix with unit diagonal. The pair X+a,X−a has Smith (1,2). Thus the actual coefficient-lattice comparison has c unit directions plus the Smith ideals
\[
 (2^r),\qquad r=0,1,\dots,2\kappa-1.
\]
At a place P its exact depth-h loss is Σ_{r=0}^{2κ−1} min(h,r ord_P(2)); the determinant ideal is (2)^{2κ²−κ}. Tensoring the calculation with the common coefficient object repeats it per unit dimension and does not require an actual rank-one atom in the continuous module.

At the actual centre 0 the padding scalar and the constant term of the disc denominator X⁴−1 are both units. Thus the target-row comparison itself has **no** such debit, while the literal two coefficient lattices differ quadratically in the jump scale. At fixed depth the normalized loss can disappear; at arithmetic depth and κ proportional to the factorial stage scale it does not. This says equality of the source coefficient boxes/Rees images is false without transport, not that the net Arakelov height has an uncancelled quadratic loss on the published tree. Real changes of frame, box weights, and measured finite corrections must be tracked together. The same principle is needed on the common section system before any held-out comparison.
