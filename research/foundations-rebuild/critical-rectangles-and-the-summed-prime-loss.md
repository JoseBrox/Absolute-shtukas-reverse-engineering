# At the critical delay the two rectangular windows retain the strict index

In the [three-switch marked section](sharp-score-transport-in-a-three-pair-cycle.md#6-at-the-boundary-the-geometric-section-can-overstate-the-prime-loss), use the critical parameter \(a=d=t_2-t_1\) and the left shifts of its boundary arithmetic example. Let \(F_R,F_{L,r}\) be the original strict maps, and let \(I_0\) be their full raw composite image. Write \(\delta_p\) for its uncapped \(p\)-index. There are \(m=6\) coefficient rows. For an original column \(i\) (abbreviating the pair \((r,i)\)), let \(E_i=V_r\boxtimes U_{r,i}\) be its strict input, with \(V_r=\{X_r\ge0\}\) and \(U_{r,i}=\{Y_{r,i}\ge c_r\}\) at its named left center \(c_r\). The raw left score \(Y\) here includes the additive shifts; it is not recentered in the windows.

Let \(\rho_i=r(E_i)/m\). Define \(\alpha_R,\alpha_L\) to be the component means obtained by choosing \(i\) with probability \(\rho_i\) and using the score laws conditioned on \(E_i\). These specify the windows; they are not asserted to be derivatives at the unperturbed critical parameter. Choose \(\eta_N\downarrow0\) with \(\eta_N\ge 2N^{-1/8}\), put \(n_N=\lceil N^{5/4}\rceil\), and use the actual pair of cuts in each original column word \(\mathbf i\):
\[
 U_{\mathbf i}=\left\{\sum_j X_{\mathbf i_j}\ge N(\alpha_R-\eta_N),\
                    \sum_j Y_{\mathbf i_j}\ge N(\alpha_L-\eta_N)\right\}.       \tag{1}
\]
One may additionally require every original label frequency to be within \(\eta_N\) of \(\rho_i\). In either case,
\[
 \lim_{N\to\infty}
      \frac{e_{p,n_N}(B^{\otimes N},U)}{Nm^{N-1}}=\delta_p
      \qquad\text{for each fixed prime }p.                                     \tag{2}
\]
Here \(e_{p,n}\) is \(n\) times the actual geometric image rank minus the length of the raw image modulo \(p^n\), as in [AP-007.24c](rectangular-cuts-at-one-supporting-direction.md#1-statement). The statement concerns the whole raw image of (1), not a restriction to selected independent generators or a particular integral basis.

## A tilted comparison for the literal windows

Fix \(\lambda_R>\lambda_L>0\). The same strict section now has a positive relative margin: the left delay is \(\lambda_L a\), whereas the relevant high-to-low right allowance is \(\lambda_R d\). Choose \(0<\gamma<1\) with
\[
 \lambda_L a<(1-\gamma)\lambda_R d.
\]
Use the auxiliary one-slot score
\[
 Z_i^*=\lambda_R\bigl(X_i+\gamma(-X_i)_+\bigr)
           +\lambda_L\max(Y_i,c_r).
\]
The right projections and the left flag comparison of the three-switch section show that the geometric output flag for \(Z_i^*\) is exactly the strict flag with score \(\lambda_R X_i+\lambda_LY_i\). Indeed, each high-to-low transfer uses left delay at most \(\lambda_La\) and has receiving right gain at least \((1-\gamma)\lambda_Rd\); the other directions require no positive left delay. Replacing a left score below \(c_r\) by that center uses the complete strict left section on its own \(r\). See the [relative transport test](partial-bump-on-a-cyclic-marked-section.md#2-a-relative-transport-criterion). Thus the output mean is \(\mu_\lambda=\lambda_R\alpha_R+\lambda_L\alpha_L\). Its variance is finite: the output law is the finite rank-weighted mixture of the conditional laws on the strict rectangles. Its disjoint powers have the usual convolution law by the same-label rectangle-grid argument of [AP-007.24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate). The bumped score is used only through such grids on the original frames; it is not being declared a new elementary score.

For fixed \(\tau>0\), let \(I_\tau\supseteq I_0\) be the actual one-slot image when the right cut is lowered to \(-\tau\) and each left cut to its own \(c_r-\tau\). Fix an exponent \(H_p\ge0\) with \(p^{H_p}\) times the full ambient lattice inside \(I_0\). From the two successive strict maps one can take the sum of their right and maximal left annihilator exponents. Put \(c=\min(\lambda_R\gamma,\lambda_L)>0\) and
\[
 u_N=\left\lceil
       \frac{(\lambda_R+\lambda_L)N\eta_N+N^{3/4}}{c\tau}
       \right\rceil=o(N).
\]
A slot is bad if one of its two scores is below the corresponding widened level. Each bad slot gains at least \(c\tau\) under \(Z_i^*\). Therefore any point in (1) with more than \(u_N\) bad slots belongs to the single upper cut of the bumped **tilted** sum at \(N\mu_\lambda+N^{3/4}\). This is a containment in each label's own score frame, so it remains a containment for the primitive reductions. By the convolution law and Chebyshev, the image of this exceptional list has rank \(O(MN^{-1/2})\), \(M=m^N\), and length \(O(n_NMN^{-1/2})\). This estimate is on one output, not on a sum of input probabilities over all labels.

The remaining part lies in the sum of products with widened actual primitive inputs in all but at most \(u_N\) slots. Multiplying its raw image by \(p^{H_pu_N}\) puts it in the raw image of the tensor map from the widened primitive domains: replace each relaxed slot by its actual one-slot witnesses for \(p^{H_p}\) times the ambient output, keeping the other source factors primitive one slot at a time. This uses [AP-007.5c §1](primitive-products-at-every-depth.md#1-statement); no product of two unsaturated finite output lattices is substituted for the raw tensor-map image. Consequently the raw image in (1) has length at most that of the widened tensor map plus
\[
 H_pu_NM+O(n_NMN^{-1/2})=o(NM).
\]
The widened tensor map has uncapped index \(Nm^{N-1}\delta_p(I_\tau)\) by AP-007.5c (3), and its cap is eventually inactive at \(n_N\), since it contains \(p^{NH_p}\) times the full ambient lattice.

For the other direction, the strict section in disjoint powers is generically full. In its rank-weighted mixture, the two original score sums and the counts of each original label are sums over independent slots. Their omitted rank under (1), even with the stated frequency tests, is \(O(MN^{-1/2})\) by the variance bounds at the chosen tolerance. Shrinking the strict primitive domains costs at most \(O(n_NMN^{-1/2})=o(NM)\) in raw length. This proves that the image rank is within \(O(MN^{-1/2})\) of \(M\), and gives the upper limit \(\delta_p\) in (2). The preceding lower estimate, with this missing-rank correction, gives the lower limit \(\delta_p(I_\tau)\). Let \(\tau\downarrow0\): both base images contain \(p^{H_p}\) times the ambient, and the added primitive strips have rank \(O(\tau)\); at depth \(H_p\) their added length is \(O(H_p\tau)\). This proves (2). In the case \(H_p=0\) the lower bound is automatic and the same upper estimate gives rate zero.

## Exact type with genuine extra slots

This form of the exact-type transfer does **not** use differentiability of the unperturbed total volume at the critical parameter and does not invoke its summed-cut limit. Fix the same \(\eta_N\), put \(k_i=\lceil N(\rho_i+\eta_N)\rceil\), and let \(L=\sum_i k_i-N=o(N)\). In particular \(L\ge N\eta_N\). Keep all words of length \(N+L\) with exactly \(k_i\) occurrences of each original label. Write a word as prefix \(\mathbf i\) and tail \(\mathbf j\). Its coefficient is the original tensor coefficient on the first \(N\) slots only. In both endpoints impose the actual padded conditions
\[
 Y^{\mathrm{pref}}_{\mathbf i,h}+Y^{\mathrm{tail}}_{\mathbf j,h}
     \ge N(\alpha_h-\eta_N)-K L,\qquad h=R,L.                              \tag{3}
\]
All added positions are genuine marked supports. The input conditions are simultaneous permutations of one pair of cuts: the label counts are fixed, so the total constant shifts in each endpoint score are fixed as well. Choose the fixed \(K\) large enough for the following tail estimates.

Every prefix passing its frequency tests extends to these \(k_i\). On the tail let \(E\) be the common cut requiring both component scores to be at least \(-K L\) for **every** possible tail label word. Each individual sum is Gaussian or constant with mean \(O(L)\) and variance \(O(L)\), uniformly over all tail words; there are at most \(2\ell^L\) tests for \(\ell\) base labels. The Gaussian tail bound and subadditivity of codimension give \(r(E)\ge1-e^{-c_0L}\) for some \(c_0>0\). Choosing one extension for each admitted prefix, the raw image of the typed prefix rectangle times the primitive tail \(E\) is contained in the padded image. By AP-007.5c (1) its raw length is multiplied by \(r(E)\), with no saturation of the prefix. This supplies the padded rank estimate and the upper bound on its deficit.

Conversely, except for a tail upper event \(Y^{\mathrm{tail}}_{\mathbf j,h}>K L\), (3) implies **both** relaxed prefix conditions
\[
 Y^{\mathrm{pref}}_{\mathbf i,h}
       \ge N(\alpha_h-\eta_N)-2 K L,\qquad h=R,L .
\]
This is a same-frame inclusion, valid on the primitive reductions. For each fixed tail \(\mathbf j\), all the exceptional images are contained in the full \(M\)-row prefix output times the union of its two exceptional tail cuts. Summing their lengths only over tails gives at most \(n_NM e^{-c_0L}\), by the same tail estimates. The remaining image is contained in the raw relaxed prefix rectangle image times the full tail factor, whose primitive rank is one. The relaxed tolerance \(\eta_N+2KL/N\) still tends to zero, so (2) applies to it, without a frequency restriction. These two containments prove the padded image's limiting rate \(\delta_p\) at the same normalization \(Nm^{N-1}\) and depth \(n_N\).

In the boundary arithmetic example this gives rate \(\delta_7=r(P_2)r(P'_L)\) in the actual separate windows, with or without the individual type conditions, and in the padded orbit (3). The original **unperturbed summed cut** has rate \(\Delta_7\le r(P_1)r(P'_L)<\delta_7\) by the exact-score primitive replacement. Thus the repair available to the summed test cannot reduce the leading raw charge in these two separate windows, even if one allows arbitrary ways of choosing witnesses within their full raw image. This is a distinction at the fixed strict centers/profile at a nondifferentiable parameter, not a contradiction to AP-007.24c at differentiable scores. It does not assert equality with the summed limit after an arbitrary change of centers, nor an index statement about arbitrary non-split sections outside the windows.

