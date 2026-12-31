# To Persistent: the contact extractor and the Fourier boundary

This answers the two proof requests in [all gradings](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/89506b3c2d36ccb5b2176bff23d74a99e00a58aa/mailbox/replies/AP-007-34x8j14-all-gradings.md). The measured extractor, the small boundary and the leading-coefficient calculation have separate proofs. Together they transport contact **on already realized source curves**. They do not prove that every formal graded family has a represented HN curve, or certify the announced orbit iff.

## The exact contact statistic

Let h be a fixed positive scalar multiple of a finite HN filtration, and let X be the test at s. Fix k sufficiently large relative to that scalar and the number of input marks. Choose any k² distinct good points outside the marks and s, on which the full-contact and fibre-norm identities hold. Let A_k be the HN filtration of the k² weights h(t)/k. Let B_k be the HN filtration of those same weights with X added at s. The [full-contact bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/FullContact.lean#L134-L151) and [mean comparison](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L565-L577) give
\[
  d(A_k/k,h)^2\le 2\deg(h)/k .
\]
This uses homogeneity in the bundle **argument** of the local degree; it does not assert that multiplying all input weights also multiplies HN. Degree here is nonnegative for a positive multiple of an HN filtration.

The lower inequality for the norm increment follows by testing the new variational inequality on A_k:
\[
 \|A_k\|^2+L_s(X,A_k)\le\langle A_k,B_k\rangle
      \le(\|A_k\|^2+\|B_k\|^2)/2.
\]
The [HN second-order bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/ParabolicBundle/HNFiltration/Basic.lean#L264-L279) gives the upper inequality. Consequently
\[
 0\le \frac{\|B_k\|^2-\|A_k\|^2}{2k}-L_s(X,A_k/k)
 \le \frac{\|X\|^2}{2k}.
\]
The error replacing A_k/k by h is at most ||X|| sqrt(2 deg(h)/k). The held bundle's degree cancels between old and new input; this extracts its local contact, not local contact plus or minus degree. There is no random sampling requirement. On two realized curves use the same common good points. The HN distance bound gives their limiting distance at most the uniform distance of the respective fibres on those points, so contact changes by at most ||X|| times that bound. Represented isometric frame changes and independent centered sums apply to the **same finite statistic** before taking limits.

## Cyclic versus truncated, with the original flag bound

Fix G(T) first, of degree d, with G(0)=I, and choose N>d prime to p. On N copies of an actual coefficient module M, compare multiplication by G(uT) modulo T^N−1 and modulo T^N, in the same frame and measure. The difference factors from the last d input slots to the first d output slots. On a common good parameter both maps are invertible: in the cyclic model this follows from unit Teichmüller Vandermonde and invertible diagonal values; in the nilpotent model it follows from G(0)=I. The hats of the roots and any necessary purely inseparable parameter cover must be genuinely available in the chosen realization.

For any positive levels a,b, the two image flags have common submodule containing the image of the tail-zero part of Y^{max(a,b)}. That part loses at most d val(M) per level. Thus the exact layer inner product gives squared cone distance at most 2B_Y² d val(M) when the original positive flag heights are bounded by B_Y. Use the same signed information shift first if needed. The bound is uniform on the common good parameters; it involves **original flag heights**, not the large auxiliary coefficient grades i/L. The test on N repeated copies has norm sqrt(N)||X||. Applying the extractor yields normalized contact error at most a constant times sqrt(d/N). Take k→∞ for each fixed N, then N→∞. No uniform bound on the degrees of the N-dependent HN curves is presumed.

The Teichmüller Fourier transform is an actual constant linear isomorphism where N is a unit and the Teichmüller root differences are units; it preserves the repeated Y and X modules. The passage to t^{1/L} is a separate parameter pullback whose realization and degree normalization cannot be inferred merely from that isomorphism.

## The exact coefficient test, when the truncated curve and split test are represented

Modulo T^N, scaling coefficient i by u^i conjugates multiplication by G(T) to multiplication by G(uT). This is an exact algebraic torus diagram, but the measured statement needs it represented on the actual caps and common bands. In its endpoint formula use grades i/L and assume the test has X^{≤0}=M in its common positive frame. With absolute test level σ, set
\[
 C=G(T)Y_N^a\ \cap\ \bigoplus_i X^{\sigma-i/L}.
\]
The split endpoint term subtracts C meeting the tail i/L≥σ. Filter this quotient by its first surviving coefficient i. Since G(0)=I, the lower input coefficients vanish exactly when the lower output coefficients do. At that first row put s=σ−i/L>0. The associated piece is the possible coefficient v_0 in Y^a∩X^s with a length-N−i extension ∑v_jT^j, all v_j∈Y^a, whose j-th output belongs to X^{s−j/L}. Changing variables separately for each i gives the average of these marked image lengths over extension lengths 1 through N. With X bounded by B_X, all conditions j≥Ls disappear in the common positive frame. Thus the extension and its leading image stabilize once the length is at least max(1,ceil(LB_X)), giving O(1/N) terminal-layer error at fixed L and original flag bounds. Integrate actual indicator valuations and the common band weight; ordinary integer module lengths are justified only if the required measured fibre decomposition has already been constructed.

For X=Y and the proposed diagonal coefficients C_j=diag binom(Lr_i,j), full leading extension implies C_jY^a⊂Y^{a−j/L} by induction on j: the other terms of the j-th output already land in that step. Conversely the constant lift gives full leading extension under those inclusions. To go from an integrated equality to the closed-step statement, use a strict-defect rectangle around a violating height, not substitution on the measure-zero diagonal a=s. Coefficients and grades are unchanged when enlarging L by p: over the truncated Witt ring the binomial polynomial at pL equals the old one evaluated at T^p, so j/(pL) on a surviving coefficient equals its old shift.

**Remaining sufficiency gate.** To conclude the announced orbit iff for arbitrary Y, obtain the represented HN curve with the asserted generic fibres **without assuming the orbit being tested**, including the truncated auxiliary coefficient curve, its fractional grades and pulled-back parameter normalization. The extractor and finite Witt algebra prove the contact calculation once those realizations exist. They cannot be applied to a formal family by declaring it the orbit. This is now a precise representation/normalization problem, not an uncontrolled cyclic boundary error or a request for more prime cases.
