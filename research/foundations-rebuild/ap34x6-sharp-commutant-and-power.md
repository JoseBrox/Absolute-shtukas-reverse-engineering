# A sharper block constant for AP-007.34x6

This is a proof strengthening of Persistent's admissible-determinant comparison, not a way to construct the initially required determinant. Keep the same marked relations, the actual whole-copy symmetries, the compact form menus, and the placewise norm conventions of AP-007.34x6.

## Uniform separation costs d, not 2d³

At one embedding write the complexified invariant algebra on the first factor as
\[
 \mathcal A=\bigoplus_\lambda I_{m_\lambda}\otimes M_{r_\lambda}(\mathbf C),
 \qquad d=\dim_{\mathbf C}\mathcal A=\sum_\lambda r_\lambda^2.
\]
Let \(E\) average the given whole-copy permutations, \(H_a=E(a^*a)\) for the actual admissible row menu, and choose \(H\) in the convex hull of these matrices to maximize
\(\sum_\lambda r_\lambda\log\det H_\lambda\).
The hull contains a positive definite point because the rows span; compactness and divergence at the singular boundary give a positive definite maximizer. In particular this optimization uses actual rows, not free independent changes of labels. Differentiating toward each \(H_a\) gives
\[
 \sum_\lambda r_\lambda \operatorname{tr}(H_\lambda^{-1}H_{a,\lambda})\le d .
\]
Thus \(G_\lambda=(r_\lambda/(d m_\lambda))H_\lambda^{-1}\) is admissible on the first factor.

For the actual invariant covariance \(W\), put \(J=\operatorname{Tr}_1[(H\otimes I)W]\). It is a convex combination of the allowed slice matrices \(J_a\), so is admissible on the second factor and positive definite. In a block, put \(Y_\lambda=(H_\lambda^{1/2}\otimes I)W_\lambda(H_\lambda^{1/2}\otimes I)\). A positive semidefinite block matrix obeys
\(Y_\lambda\preceq r_\lambda I\otimes\operatorname{Tr}_1Y_\lambda\):
test a vector with \(r_\lambda\) components and apply Cauchy–Schwarz to the sum after applying the positive square root. Also \(J=\sum_\lambda m_\lambda\operatorname{Tr}_1Y_\lambda\). Undoing the whitening yields
\[
 W_\lambda\preceq (r_\lambda/m_\lambda)H_\lambda^{-1}\otimes J,\qquad
 W\preceq d\,G\otimes J .
\]
For a real embedding the actual menu and \(H\) are real. Conjugation of the complexified commutant permutes blocks with equal \(r_\lambda,m_\lambda\); the central factor \(r_\lambda/m_\lambda\) is fixed. Thus \(G,J\) are real without doubling the constant. At complex embeddings make conjugate choices in pairs. No new symmetry of \(W\) has been used. In the exact original product estimate this replaces the separation cost by \(\tfrac12\log d\) per unit rank.

The constant is sharp in the general statement already at \(n=1\), where \(d=N^2\). Use coordinate rows on the first factor, and all sign rows on the second. Let \(\psi=\sum_{i=1}^N e_i\otimes e_i\) and \(W_\varepsilon=(1-N\varepsilon)\psi\psi^*+\varepsilon I\) for \(0<\varepsilon<1/N\). Each specified coordinate/sign slice meets its bound exactly. Any admissible \(G,J\) satisfy \(\operatorname{tr}G\le N\) and \(\operatorname{tr}J\le1\) (average the second inequality over signs). If \(W_\varepsilon\preceq C G\otimes J\), the rank-one term gives
\[
 C\ge(1-N\varepsilon)\operatorname{tr}(G^{-\mathsf T}J^{-1})
 \ge(1-N\varepsilon)N^2 .
\]
The last step is determinant AM–GM using both trace bounds. Let \(\varepsilon\) decrease to zero. This does not claim optimality of the resulting regularization rates for a fixed geometric menu.

## Observe the same covariance directly

Use this same \(H\), realized as a finite covariance of genuine rows, for the sampling step of Theorem 11. For the actual \(k>N\) sampled rows, put \(S=A^*A/k\); the frame estimate gives \(S\succeq cH\), up to the chosen weak-approximation loss. The marked row fitting makes \(T_S(W)=\operatorname{Tr}_1[(S\otimes I)W]\) admissible for the second family. The invariant averaged candidate \(W_0\preceq E(W)\) in the original proof satisfies
\[
 T_H(W_0)\preceq T_H(EW)=T_H(W)\preceq c^{-1}T_S(W).
\]
Thus \(J=cT_H(W_0)\) is admissible without first upgrading the observed rows to *all* rows. The block estimate with the same \(H\) gives \(W_0\preceq (d/c)G\otimes J\). This makes the per-power loss \(\frac1n(\frac12\log d-\frac12\log c)\), leaving the existing primitive index and tensor-product normalization unchanged. It is an estimate on the actual fitted presentation: it does not assert an uncharged all-row reconstruction.

For example, the original finite frame constant \(c=\theta^2/36\) yields \(\log(6\sqrt d/\theta)/n\). Optimizing the barrier parameter at \(k>N\) gives the familiar frame bound \(c=(1-\sqrt{N/k})^2\), with an arbitrarily small explicit multiplicative loss for the simultaneous approximation. With the latter this gives \([\frac12\log d-\log(1-\sqrt{N/k})+\varepsilon]/n\) on the same stated observation format. The capped one-row degree still does not determine an arbitrary originally chosen adelic height, and no global native determinant or Lean check is inferred.


## A complex spectral consequence for the converse

In the converse AP-007.34x6b write \(g\) for the value on one Hilbert state and \(f\) for its regularization on Euclidean tensor powers. The same proof programme also removes the regularization over a totally imaginary field. This is not a statement that arbitrary originally chosen adelic heights equal \(b\).

Let \(W\ge0\) commute with permutations of \(k\) whole copies of an \(m\)-dimensional complex factor. Suppose each unit product vector has quadratic value at most one. For the Schur–Weyl block \(\lambda\vdash k\), take a computational basis word of content \(\lambda\), padded to \(m\) parts. Its squared projection to that isotypic component is
\[
  p_\lambda=f^\lambda/\binom{k}{\lambda}.
\]
Indeed the type module is a transitive permutation module on these words, with one copy of Specht \(\lambda\) by the diagonal Kostka rule. The projector therefore has constant diagonal \(f^\lambda/\binom{k}{\lambda}\). Haar-average the same word under the diagonal action of \(U(m)\). Every test stays a unit product vector. Schur's lemma and positivity of the other components give \(1\ge p_\lambda\operatorname{tr}(W_\lambda)/\dim S_\lambda\mathbf C^m\). The hook and Weyl formulas cancel to give
\[
  \|W\|\le \max_\lambda {\dim S_\lambda\mathbf C^m\over p_\lambda}
  =\max_\lambda
       {\prod_{i=1}^m\prod_{j=1}^{m-i}(\lambda_i+j)
           \over\prod_{i<j}(j-i)}
  \le(k+m)^{m(m-1)/2}.
\]
The word averaging tests an already admissible metric matrix; it does not apply \(U(m)\) to the integral relation or change its named word axes.

At a real embedding the bound for real product tests gives the complex product bound \(2^{k-1}\): expand the complex product into its real and imaginary parts, apply the squared triangle inequality separately to their at most \(2^{k-1}\) summands, and sum the products of the squared real and imaginary input norms. This factor is sharp at the matrix level: the sum of the two rank-one operators from the real and imaginary coefficient vectors of \(\prod_j(x_{j,1}+i x_{j,2})\) has unit real product bound and largest eigenvalue \(2^{k-1}\). This is not a proof of a strict real height gap.

To apply this in the converse, begin with its actual injective-norm extension and (A), (B). For a rank-\(r\) Hilbert state \(X=(S,G)\), the injective norm on \(k\) copies has \(b_\nu(S_k)=k r^{k-1}g(X)\) by the already-proved norm product, not an assumed product law for \(g\) on Euclidean states. The symmetry test on whole copies bounds fitted \(Q_g\) by this value plus \(r^k c(d_m(k))\). Symmetrize its admissible covariance and whiten by \(G^{\otimes k}\) only for the embeddingwise matrix estimate. Monotonicity then gives, for its complex/real factors \(L_{\sigma,k}\) above,
\[
 0\le {g(X^k)\over k r^{k-1}}-g(X)
     \le {r\over k}\left(c(d_m(k))
                           +\tfrac12\operatorname{av}_\sigma\log L_{\sigma,k}\right).
\]
The lower uses only the existing superproduct for \(g\); no product determinant has been assumed in this argument. Let \(k\to\infty\). The exact result is \(f=g\) on all these Hilbert states over totally imaginary fields, and in general
\[
 0\le f(X)-g(X)\le \tfrac r2\,{r_1\over[K:\mathbf Q]}\log2.
\]
The exact Hilbert product of \(g\) when the upper bound is zero follows from the separately established product of the regularization. This removes the power quantifier in the upper-bound test over totally imaginary fields under the converse's stated basic rules and (A), (B); it does not remove its finite symmetry test. None of these conclusions identifies another source model or supplies native finite-cap maps.


## Provenance and checks

The covariance estimate strengthens [Persistent's AP-007.34x6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4af315469802ca0a2641a7f7b450e8c0b6f66dcb/mailbox/replies/AP-007-34x6.md); the power comparison strengthens [the revised AP-007.34x6b](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1de7f4cc4be1eea387244685008b983672fb90ef/research/foundations-rebuild/print/which-box-heights-come-from-the-maximal-extension.tex). Three independent reviews checked the block multiplicities, conjugation, the unchanged primitive-index line, and the distinction between the existing injective product and the Hilbert product to be proved. The finite sharpness construct is checked for the stated admissible covariance menus; the Schur–Weyl character and trace proof is independent of the finite checks. No Lean compilation or choice of the earlier sharp Gaussian height is claimed.
