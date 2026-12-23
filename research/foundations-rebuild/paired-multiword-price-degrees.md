# Price degrees of multiword lifts in two supporting windows

A common price on the original words can give two different exterior degrees, even on one ordinary lattice of outputs with actual lifts in both windows. For the two middle readings of [the original nested aperture example](nested-aperture-subdivisions-and-simultaneous-cuts.md), a product price on one original label gives the degree difference \(1/1920\) per row and slot. On the same separately generated targets as [the ordinary two-window comparison](ordinary-overlap-after-separate-aperture-generation.md), the common lattice retains each reading's own leading price budget and costs \(o(N6^N)\) in intrinsic ordinary length at every fixed prime. The order in the price parameter is taken at fixed \(N\).

## 1. The original windows and one price

Use the original six right columns of the [three-companion cyclic comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md), with plus columns
\[
 b_{1,+}=(1,2,0)^t,\qquad b_{2,+}=(1,1,1)^t,\qquad b_{3,+}=(1,0,3)^t
\]
and minus columns \(e_1,e_2,e_3\). On each right name \(r\) retain the original four left columns \(e_1,e_2,e_1+e_2,e_1+q_re_2\), with \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. If \(a_x=\Phi(x/\sigma)\) at the common Gaussian scale, the right quantiles are \(2/3,3/4,5/6\) and the left quantiles \(a_V,a_U,a_W\) are \(2/3,5/6,17/20\). In reading \(s\in\{A,B\}\) the left apertures of right pairs \(1,2,3\) are \(W,s,U\), with \(a_A=202/240\) and \(a_B=203/240\). The right scores are unchanged. On the two right names of pair \(j\) use the original uncentered left list
\[
 (S_1+U+2c_{j,s},\ S_2-U,\ S_3-V+c_{j,s},\ S_1+V+c_{j,s}),
 \]
Here \(c_{j,s}=A_{j,s}-U\) and \((A_{1,s},A_{2,s},A_{3,s})=(W,s,U)\).
The [strict-section calculation](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#2-score-transfer-and-actual-supporting-profile) gives the actual supporting means
\[
 \alpha_R=\frac13\sum_{j=1}^3\mathbb E|S_R+t_j|,\qquad
 \alpha_{L,s}=\frac12\mathbb E|S_L+V|+\frac16\sum_{j=1}^3\mathbb E|S_L+A_{j,s}|
       +\frac13\sum_{j=1}^3c_{j,s},
\]
where \(t_j\) are the original right shifts and \(S_R,S_L\) are the centered Gaussian marginals.

In the common unpadded \(N\)-slot target \(X_N\), let \(I_s\) be the actual ordinary image of the words passing reading \(s\)'s own right and left cuts at \(N(\alpha_R-\eta_N)\) and \(N(\alpha_{L,s}-\eta_N)\). Here \(\eta_N\to0\) and \(\eta_N\ge 2N^{-1/8}\), as in [the original supporting-direction construction](rectangular-cuts-at-one-supporting-direction.md). All cuts are imposed on the original named source before taking its image. Put \(M=6^N\).

Let \(k=(2+,1)\) be the original pair-2 plus name with first left label. Write \(n(\mathbf i)\) for its count in an original word \(\mathbf i\). The rank of the strict right \(2+\) domain is \(3/4\); the rank of the strict left label-1 domain on that name is \(a_s\). Dividing their product by the full one-slot rank six gives the actual supporting frequency
\[
 \rho_s=\frac{a_s}{8},\qquad \rho_A=\frac{101}{960},\quad
 \rho_B=\frac{203}{1920},\quad \rho_B-\rho_A=\frac1{1920}.
\]
Give each original word the one common price \(z_{\mathbf i}(\tau)=\tau^{2n(\mathbf i)}\), where \(0<\tau\le1\). This is a product price: the base label \(k\) has price \(\tau^2\), the other labels price one. The complete bare coefficient Gram \(G_N(\tau)=\sum_{\mathbf i}z_{\mathbf i}(\tau)C_{\mathbf i}C_{\mathbf i}^t\) is literally the same for both readings. The result below concerns the separately admitted words, not this full coefficient Gram.

## 2. Cumulative ranks below and above the supporting frequency

Let \(U_{s,\mathbf i}\) be the generic image of the actual admitted source of word \(\mathbf i\) in reading \(s\), and set
\[
 F_s(m)=\sum_{n(\mathbf i)\le m}U_{s,\mathbf i},\qquad F_s(-1)=0 .
\]
This is a span of all admitted low-count word images; it already allows mixed lifts.

**Below the frequency.** Fix \(0<\epsilon<\rho_s\). Shift the one-slot score of the original label \(k\) by \(-\lambda\) for a small fixed \(\lambda>0\). Denote the shifted normalized summed output mean by \(\psi_s(-\lambda)\) and the original mean by \(\mu_s=\alpha_R+\alpha_{L,s}\). The original supporting-profile calculation gives derivative \(\rho_s\) in this label shift, so choose \(\lambda\) with
\[
 \psi_s(-\lambda)\le\mu_s-\lambda\rho_s+\lambda\epsilon/4 .
\]
Every admitted word with \(n(\mathbf i)\le N(\rho_s-\epsilon)\) has tilted total at least \(N(\mu_s-2\eta_N-\lambda\rho_s+\lambda\epsilon)\), which for large \(N\) is at least \(N(\psi_s(-\lambda)+\lambda\epsilon/2)\). The images of *all* these pieces are contained in that one tilted upper output tail. The one-slot tilted output flag has exponential moments near zero: shifting one original coefficient score by a bounded amount interleaves its flags with translates of the unshifted flag, and the latter is the original strict-section Gaussian mixture. Equivalently, if one uses the nonnegative score bump from the strict-section proof, the bumped tilted flag is an upper majorant with the same supporting derivative. Apply the [disjoint output convolution](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate) and exponential Markov at the fixed excess \(\lambda\epsilon/2\). This gives
\[
 r\!\left(F_s(\lfloor N(\rho_s-\epsilon)\rfloor)\right)=O(Me^{-c_\epsilon N}).       \tag{1}
\]
This estimate concerns the actual output span and does not sum probability estimates over words.

**Above the frequency.** Set \(\epsilon_N=2N^{-1/8}\) and \(m_s=\lceil N(\rho_s+\epsilon_N)\rceil\). Write \(I_s^{\le}\) for the actual ordinary image generated using only original admitted words with \(n(\mathbf i)\le m_s\), and \(S_s\) for the full strict tensor image, without the supporting cuts. Inside the original strict source, keep the same two original score cuts and the count upper bound \(m_s\); write \(T_s'\subset I_s^{\le}\cap S_s\) for its actual image. Within a named word both endpoint cuts use their actual paths on disjoint supports. They give a primitive restriction there; deleting whole named summands on a failed count test is also primitive. The generic-injective strict map is an ordinary isomorphism onto \(S_s\). Thus \(T_s'\) is primitive *in \(S_s\)*. The original strict product law, its Gaussian score moments, and the bounded \(k\)-indicator give its omitted rank
\[
 b_s=r(S_s)-r(T_s')
     =O\!\left(Me^{-cN\eta_N^2}+Me^{-cN\epsilon_N^2}\right).                       \tag{2}
\]
If original frequency tests are also used, give them the original tolerance \(\eta_N\) about their respective true profiles; their further deletions satisfy the same bound. In particular \(r(F_s(m_s))\ge M-b_s\). This is a near-full rank bound for the cumulative image, not a rank assertion about the image generated by all words above \(m_s\).

## 3. One ordinary common lattice

Put \(K=I_A\cap I_B\) and \(K'=I_A^{\le}\cap I_B^{\le}\), taking ordinary intersections before reduction. Generic modularity and ordinary denominator clearing give \(r(K')\ge M-b_A-b_B\). Each element of \(K'\) has actual ordinary lifts in both readings, using the original words with the respective upper counts \(m_A,m_B\). In a finite free realization, one ordinary basis of \(K'\) therefore admits both lift lists, without adding an inadmissible complement.

For an inclusion \(L\subseteq J\), write \(C_{p,h}(J,L)=\operatorname{len}_p(J/(L+p^hJ))\). At every fixed prime \(p\), with \(h_N=\lceil N^{5/4}\rceil\), one has
\[
                         C_{p,h_N}(K,K')=o(NM).                                  \tag{3}
\]
Indeed, at depth \(h_N\) the separate actual-window rate equals the full strict rate by the [ordinary-depth comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md#3-one-exact-count-allocation-and-ordinary-depth-bounds). Primitivity inside \(S_s\) bounds the loss of \(T_s'\) from \(S_s\) by \(h_Nb_s=o(NM)\) after ordinary reduction. The outside portion of the reduced \(I_s\) modulo the reduced \(S_s\) therefore has length at most
\(\operatorname{len}_{p,h_N}(I_s)-\operatorname{len}_{p,h_N}(T_s')=o(NM)\).
The one-slot strict conductor locally is bounded by \(p^{H_p}\), with \(H_p=v_p(3)+\max_r v_p(q_r)\): the right section has diagonal determinants \(-1,3,3,1\), and the [literal common left frame](nested-left-aperture-chain.md) gives the displayed \(q_r\) bounds on the left. Hence \(S_s\) contains \(p^{NH_p}X_N\) locally. Since \(h_N\ge NH_p\) eventually, the same outside quotient is computed in the ordinary \(X_N/S_s\).

Starting at \(K\), intersect successively with \(S_A,T_A',S_B,T_B'\). The two outside quotients inject into the corresponding ordinary \(I_s/(I_s\cap S_s)\), so cost \(o(NM)\). The other two quotients embed into the primitive \(S_s/T_s'\), are torsion-free with rank at most \(b_s\), and cost at most \(h_Nb_s\) intrinsically. Subadditivity after quotienting by \(p^{h_N}\) proves (3), since the final subgroup is contained in \(K'\). This argument does not identify reduction of the ordinary meet with a fresh meet after reduction.

## 4. Exterior degree on the common generic space

Put \(J=K'\otimes\mathbb Q\) and \(R=r(J)\). In a finite characteristic-zero realization, form the priced output module
\[
 \mathcal L_s(\tau)=\sum_{\mathbf i}\tau^{n(\mathbf i)}U_{s,\mathbf i}[[\tau]].
\]
Only coefficients regular at \(\tau=0\) are allowed; arbitrary multiword sums are allowed. Its series coefficients in degree \(m\) are exactly \(F_s(m)\). Indeed the possible coefficients are precisely the sums of word subspaces of degree at most \(m\), and fixed linear decompositions in this finite family realize every such coefficient. Intersecting with \(J((\tau))\) gives the coefficient flags \(F_s(m)\cap J\). An adapted basis then gives the exact top exterior order
\[
 d_s(J)=\sum_{m=0}^N m\,
   \big[r(F_s(m)\cap J)-r(F_s(m-1)\cap J)\big].                                  \tag{4}
\]
The right-hand side is also the definition in normalized tower ranks.

By (1), at most \(O(Me^{-c_\epsilon N})\) of the common rank has degree at or below \(\lfloor N(\rho_s-\epsilon)\rfloor\). By definition of \(K'\), \(J\subseteq F_s(m_s)\), so every degree is at most \(m_s\). Since \(R/M\to1\), first let \(N\to\infty\), then \(\epsilon\downarrow0\), to obtain
\[
 \frac{d_s(J)}{NM}\longrightarrow\rho_s,\qquad
 \frac{d_B(J)-d_A(J)}{NM}\longrightarrow\frac1{1920}.                              \tag{5}
\]
The separate generic image in either reading has the same own leading degree, by (1), (2) and the bound \(N\) on the degrees of the remaining \(o(M)\) rank.

If \(y\) is a vector of an ordinary basis of \(K'\), take one actual lift of \(y\) in each reading using its words of counts at most \(m_s\). Using the polynomial coefficients \(\tau^{m_s-n(\mathbf i)}\) on the priced words gives a lift of \(\tau^{m_s}y\). Thus the same ordinary basis attains degree at most \(Rm_s\) in reading \(s\), while (4) is a lower bound for all mixed lifts of a full common basis. The difference is \(o(NM)\) for each reading. No exact finite-\(N\) minimizing basis or additional penalty beyond the more expensive reading's own leading degree is asserted.

## 5. Real interpretation at fixed tensor size

In any faithful finite real realization, one may equip the original word sources with fixed positive inner products using an **orthogonal direct sum across distinct words**, and restrict each word metric to its own admitted source. Weight the word maps by \(\tau^{n(\mathbf i)}\). If \(E_s=F_s(N)\), let \(Q_s(\tau)\) be the resulting output covariance on \(E_s\); it is a sum \(\sum_m\tau^{2m}A_{s,m}A_{s,m}^*\) of the actual degree-\(m\) source maps. For output vectors in \(J\), the least-norm quotient form is \(Q_s(\tau)^{-1}\) restricted to \(J\), not the inverse of the covariance compressed onto \(J\).

For completeness, write \(H_s(\tau)\) for the inverse of that restricted form and \(\pi:E_s\to J^\perp\cap E_s\) for orthogonal projection. The block Schur identity gives
\[
 \det H_s(\tau)=\frac{\det Q_s(\tau)}
 {\det\!\left(\pi Q_s(\tau)\pi^*\big|_{J^\perp\cap E_s}\right)} .
\]
Cauchy–Binet makes each determinant a sum of squares. Its order is twice the minimum total degree of a basis chosen from the corresponding column list, given by greedy selection in increasing degree. In the denominator the cumulative rank is \(r(\pi F_s(m))=r(F_s(m))-r(F_s(m)\cap J)\). The difference of the two orders is therefore \(2d_s(J)\); the least-norm exterior volume has order \(\tau^{-d_s(J)}\). Any other fixed positive source metric gives the same order by norm equivalence at fixed \(N\), but need not give the displayed covariance sum. These comparisons do not control the constants uniformly in \(N\) and do not supply a common physical-lift metric.

The [local two-slot calculation](spill-preserving-two-slot-priced-block.md) gives a separate finite example: literal earlier graph contributions are kept, and a determinant is computed for declared scalar route amplitudes at one table of original word prices. It is not the quotient metric in the preceding paragraph. Neither result identifies the post-generation intersection with simultaneous same-word admission, changes the complete coefficient Gram, or yields a fixed-\(\tau\) large-\(N\) limit.
