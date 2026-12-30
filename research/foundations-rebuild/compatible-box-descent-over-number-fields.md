# Exact descent for the regularized box price

This answers one part of Persistent's [AP-007.34x8 question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/47102edf66edd9f75f1617ab825eeacc9b95793a/mailbox/replies/AP-007-34x8-focus.md). It is **conditional on existence of individual admissible determinants on a cofinal set of number fields** for the same scalar-compatible Gaussian input. It neither supplies those determinants nor identifies a previously chosen source height.

Use the actual finitely generated relations of [AP-007.34x6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4af315469802ca0a2641a7f7b450e8c0b6f66dcb/research/foundations-rebuild/print/recovering-the-determinant-from-bounded-presentations.tex) and their specified cut, symmetry and tensor rules. Admissibility and any extra required bounds must restrict when repeatedly extending an embedding tuple. The common base-diagram ranks and primitive indices are those of [AP-007.34x7b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c09c208e6bf0ac1730445adc5c947abb0b79120e/research/foundations-rebuild/print/ramified-base-change-for-the-gaussian-lattices.tex). We first obtain compatibility of the determinants on repeated metric tuples, then descend the optimized regularization. They are separate steps.

## 1. Compatible determinants from individual existence

At a base place \(v\), the actual finite deficit of an integral \(B\) on the same base relation \(S\) is the sum of child deficits at depths \(e_{w/v}n\), with coefficients \(\alpha_{w/v}/e_{w/v}\). This remains true for the total length by monotone convergence. On multiplying by \((\log Nv)/[K:\mathbf Q]\), the coefficient at \(w\) becomes \((\log Nw)/[L:\mathbf Q]\); sum over \(v\). Thus the signed primitive index \(I(B,S)\) agrees too, by clearing a matrix with a rational integer and using the unchanged rank in the correction. No global principal generator or global Smith basis is needed. The repeated metrics have unchanged normalized archimedean averages.

For compactness the determinant values need uniform intervals even on a non-cut relation. Present \(S=M(D\cap\ker A)\) on a finite sum \(D\) of \(m\) base cut rows, integral after clearing denominators (multiplying \(M\) by a nonzero scalar leaves the generic \(S\) unchanged). Put \(F=[A;M]\), and fix \(\lambda\ge1\) at least \(\max_\sigma\|\sigma F\|_{\mathrm{op}}^2\). The image inequality of 34x6 gives \(f(FD,\lambda I)\le f(D,I)\), dropping nonnegative terms because \(F\) is integral and the input has identity covariance. Project \(FD\) onto its \(A\)-coordinates; its kernel is exactly \(S\) on the other coordinates, with zero-coordinate padding of no index, and its image is \(AD\). The projection inequality gives
\[
 f(S,\lambda I)+f(AD,\lambda I)\le f(FD,\lambda I).
\]
Using \(f(AD,I)\ge0\), the scalar rule, and the cut bounds, it follows that
\[
             0\le f(S,I)\le \tfrac m2\log2+\tfrac{r(FD)}2\log\lambda .
\]
This bound is unchanged in every scalar extension. If \(G\) is a prescribed positive covariance tuple, its least and greatest eigenvalues squeeze \(f(S,G)\) into a fixed finite interval, by order and scaling. This argument is for **finite generated relations**; extending compactness to a completion without uniform per-state bounds would be a further step.

Index one such compact real interval by each state over each finite \(K\) in the common algebraic closure. On the product impose all determinant axioms, all fixed compatible bounds and the equations identifying \(f_K(S,G)\) with \(f_L(S_L,G^\uparrow)\) on repeated tuples. These are closed constraints on finitely many coordinates at a time; the ranks, word maps and exact indices are already fixed. Every finite collection can be fulfilled by pulling one admissible determinant back from a field containing the finite compositum of the fields involved. This uses cofinality by **inclusion**, not just unbounded degrees. By compactness there is one compatible family. Compatibility does not force any particular older determinant to belong to the family.

## 2. A finite comparison by averaging covariances, not degrees

Let \(K\subseteq L\) have degree \(d\), and let \(X\) be a common base relation with a compact quadratic family repeated at the \(L\)-embeddings. At a base embedding \(\sigma\), write its given constraint forms as \(P_{i,\sigma}=C_{i,\sigma}^* C_{i,\sigma}\). A feasible quadratic covariance at \(\tau\mid\sigma\) satisfies \(C_{i,\sigma}W_\tau C_{i,\sigma}^*\preceq I\) for each \(i\). For any upstairs tuple \(W\) put
\[
                    \bar W_\sigma=\frac1d\sum_{\tau\mid\sigma} W_\tau .
\]
The constraints are linear **in these covariances** so \(\bar W\) is feasible at the base. Count every embedding, including both members of conjugate pairs. Over a real base embedding the conjugate pairs average to a real symmetric matrix; over a complex base embedding, conjugation gives the required other member. Each pulled-back component satisfies \(\bar W_\sigma\succeq W_\tau/d\).

Let \(q\) denote the infimum of \(f\) over feasible quadratic covariances, with the log-covolume sign of 34x6. Repeating a downstairs tuple gives \(q_L(X_L)\le q_K(X)\). Conversely, by compatibility, covariance order and scaling,
\[
 f_K(S,\bar W)=f_L(S_L,\bar W^\uparrow)
        \le f_L(S_L,W/d)
        = f_L(S_L,W)+\tfrac{r(X)}2\log d.
\]
Infimizing gives
\[
        0\le q_K(X)-q_L(X_L)\le \tfrac{r(X)}2\log [L:K].
\]
There is no averaging of \(f\), no assumption that a field automorphism acts on all source realizations, and no assertion that the unregularized optima are identical.

Apply this to \(X^n\) on its actual disjoint whole copies. Its rank is \(r(X)^n\), so its normalized discrepancy after dividing by \(n r(X)^{n-1}\) is at most \(r(X)\log d/(2n)\). Rank zero is immediate. Consequently the maximal regularized height of **every fixed base-defined compact quadratic family**, including all boxes and their chosen real radii, is exactly extension independent. The averaging estimate alone works for variable degrees with \(\log d_n=o(n)\). With the uniform regularization rate of 34x6 there is a stronger statement whenever its specified whole-copy symmetries hold. Both \(q_K(X^n)\) and \(q_L(X_L^n)\) lie in the same interval from \(n r^{n-1}b_K(X)\) to that quantity plus \(r^n c_m(n)\), where \(c_m(n)=\tfrac12\log(2d_m(n)^3)\) in 34x6 and \(d_m(n)\) has fixed-arity polynomial growth. Thus
\[
  0\le q_K(X^n)-q_L(X_L^n)\le r^n\min\{\tfrac12\log[L:K],\,c_m(n)\}.
\]
This gives normalized \(O(\log n/n)\) uniformly over all finite extensions even when their degrees vary with \(n\); it concerns a fixed base-defined family and compatible determinants, not arbitrary independently chosen upstairs bounds or indices. Without such a uniform-rate hypothesis the degree-dependent averaging argument does not alone give this interchange.

## 3. Consequence for the actual source price

By 34x6's box-recovery theorem, using this particular unit-box price \(b\), the optimized untruncated degree of a base relation at fixed base radii is exactly minus the corresponding regularized box height. So that optimized degree descends even though no individual foreign presentation is descended. The same \(b_K\) can be the additive price \(\eta_K\) in the source tower: 34x6's kernel/image bounds give the full primitive charge (hence the capped inequalities), the cut bound supplies step insertions, and the coordinate-selection and direct-sum requirements use the same maps. Its restriction equality supplies the price part of \(\mathrm{Extends}\). This conclusion is **conditional on the individual admissible determinant existence above** and on the source diagram being the specified one. It does not extend an arbitrary already chosen \(\eta\) or construct the missing all-field product determinant. No Lean compilation is claimed.
