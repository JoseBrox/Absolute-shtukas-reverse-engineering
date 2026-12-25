# The cost of adding compensated cuts on a fixed original section

**AP27CL.** On the original AP27CK terminal-coordinate carrier, adding any finite number of admissibly compensated true readings merely restricts one ordinary integral six-tag section. The increase in raw missing length is given by the four attained extrema, not the number of cuts. On this same section the source-counting determinant admits a quantitative mixed correction in any fixed positive realization: the cost of the new source quotient differs from that of the three separately counted physical modes by at most \(\tfrac12\log(12/11)\) times the number of removed \(A,K\) directions. No physical change of chart is declared orthogonal. The pure paid lane has an exact real Jacobian and a separate exact clipped prime index with the same literal witness.

## 1. One actual carrier and arbitrarily many compensated readings

Use the [actual compensated readings and fixed spectator product](four-supporting-windows-on-one-terminal-carrier.md#1-four-actual-supported-readings-and-their-unchanged-spectators) of AP27CK §§1–3 and both original W summed-score cutoffs at fixed \(N\ge20\) and fixed \(\eta_N\) as in CK. Keep its actual positive primitive spectator product \(G\), right \(2+\) fillers, left1 fillers, full target embedding \(\mathcal E\), and fixed residual \(\tau({\bf X})\in[3s/4,5s/4]\) on those right fillers. Put \(g=r(G)>0\). Use any finite collection in CK's small closed rectangle \(|a-a_0|,|t-t_0|\le\delta\), not just CK's four readings. For every such point solve CK (2) for the actual \(u\). Its proof uses only the displayed endpoint bounds and \(\partial_u L<-3/5\), and works on the whole rectangle. Each genuine right quantile point lies in W's original box and takes its own original W left compensators. Thus the original maximal-filler argument, same residual \(\tau\), left slack, fixed outer contraction and same-frame variable-endpoint splits in CK apply to every finite family in this rectangle. In particular no new score law, cutoff or spectator is imposed as the family grows.

Take any baseline nonempty finite family \(\Theta_0\) in the rectangle and then add any finite number of these actual readings. For the enlarged family \(\Theta\supset\Theta_0\), use CK's notation
\[
 A=P(a_--\tau),\qquad K=P(t_--\tau)\cap R(a_++\tau),\qquad V=Q(t_++\tau),
\]
and superscript \(0\) for the analogous baseline components. Write \(M_\Theta=A\oplus K\oplus V\), \(L_\Theta=A\oplus3K\oplus V\) in the full fixed physical carrier \(X_G\). The image in the fixed ambient pure target is \(\mathcal E L_\Theta\), and \(M_\Theta\) is its primitive closure. The [original terminal-carrier proof](four-supporting-windows-on-one-terminal-carrier.md#2-exact-common-pure-image-and-explicit-ordinary-section) identifies the fresh finite-depth image on that target using actual reduction, not a saturation.

All three inclusions \(A\subseteq A^0,\ K\subseteq K^0,\ V\subseteq V^0\) are literal primitive inclusions. The first is a nested \(S_1\) cut, the middle is two nested restrictions in the single earlier \(1,3\) frame, and the last is a nested true terminal \(1,2\) cut. In particular the \(K\) inclusion is not obtained by intersecting separately chosen complements. Before and after ordinary reduction each inclusion splits by its original same-frame subbands, with the variable endpoint justified as in CK §2. Their complements need not be orthogonal for any metric below. The one full original section already fixed on \(L_0=L_{\Theta_0}\) is
\[
\begin{gathered}
 J_0(x+3k+v)=q_A x+q_K k+q_V v,\\
 q_A=(1,0,-2,0,1,0)^t,\;\ q_K=(0,-1,0,0,1,0)^t,\;\ q_V=(0,0,0,0,0,1)^t.
\end{gathered}
 \tag{1}
\]
As always attach the same original filler/left1 tags to all six components. Because every enlarged component is literally contained in its original component, the CK section for \(\Theta\) is \(J_0|_{L_\Theta}\), on the same integral source rows. There is no new coordinate basis, lift at a paid residue, or compensating target dilation.

## 2. Exact incremental depth loss and the endpoint bound

Let \(d_A,d_K,d_V\) be the ranks removed from the three baseline components, and \(d=d_A+d_K+d_V\), in the CK rank normalization. The new image is primitive **relative to** \(L_0\), since a split ordinary inclusion \(K\subseteq K^0\) gives the isomorphism \(3K^0/3K\simeq K^0/K\), and similarly without 3 on the other components. For the loss in their **ambiently reduced** actual images the answer is different. At depth \(p^h\),
\[
 \operatorname{length}\big((L_0)_h/(L_\Theta)_h\big)
  =h(d_A+d_V)+\bigl(h-\min(h,v_p(3))\bigr)d_K.                    \tag{2}
\]
Every term uses the same initial physical output and marks. This follows by reducing the baseline split into \(A^0, K^0,V^0\) and the literal three inclusions inside it. In the paid mode a primitive axis contributes \((h-v_p(3))_+\) rather than \(h\) visible digits. Formula (2) measures loss of previously present ambient residues, not torsion of \(L_0/L_\Theta\). The difference from \(hd\), weighted by \(\log p\), is exactly \(d_K\log3\) after summing primes, even at depth one. Equivalently the actually original quotient lattice \(L_0/L_\Theta\) has relative index \(3^{d_K}\) in \(M_0/M_\Theta\) when the rank is an actual finite dimension. This assertion follows also directly: \(L_0\cap M_\Theta=L_\Theta\) by primitivity of \(K\) in \(K^0\), and in the quotient inclusion the three coordinates are \(A^0/A,\ 3(K^0/K),\ V^0/V\). In the CK rank system the same index statement means the corresponding depth length and log charge, not an integer power with a noninteger exponent.

For explicit uniformity denote the changes in attained extrema by
\[
 \ell_a=a_-^0-a_-,\quad u_a=a_+-a_+^0,\quad
 \ell_t=t_-^0-t_-,\quad u_t=t_+-t_+^0,\qquad
 e=\ell_a+u_a+\ell_t+u_t.
\]
Let \(f_\sigma\) be the centered normal density of variance \(\sigma^2\), and take the expectation over the original right filler law restricted to \(F^{\boxtimes(N-1)}\); the independent left factor is included in \(g\). Then at the generic point, and for each rank unit of the primitive finite-depth components separately,
\[
\begin{aligned}
 d_A &= g\,\mathbb E\int_{a_--\tau}^{a_-^0-\tau} f_\sigma(v)\,dv,\\
 d_K &= g\,\mathbb E\left(\int_{a_+^0+\tau}^{a_++\tau} f_\sigma(v)\,dv+
                            \int_{t_--\tau}^{t_-^0-\tau}f_\sigma(v)\,dv\right),\\
 d_V &= g\,\mathbb E\int_{t_+^0+\tau}^{t_++\tau} f_\sigma(v)\,dv .
\end{aligned}                                                    \tag{3}
\]
Each line is computed in just the one actual opposite pair for its own mode; \(\tau\) is independent of the active factor and need not be constant. The same-frame grid argument of CK §2 passes the exact primitive grade lengths to these integrals. There is no joint law of the incompatible pairs. Since all levels here lie within \([-5\sigma/4,5\sigma/4]\), as follows from the [original W parameter bounds](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles) and the small box and residual in CK,
\[
  \frac{g\phi(5/4)}{\sigma}\, e\ \le d\le\frac{2g}{5\sigma}\,e ,
   \qquad d_K\le\frac{2g}{5\sigma}(u_a+\ell_t).                    \tag{4}
\]
The bound and exact formula telescope over successively added readings. For example, extending a baseline in the two paid directions \(u_a,\ell_t\) alone incurs no first \(3\) digit, but incurs positive higher-depth and every non-3 prime loss when either endpoint moves. Extremal gaps give the complete dependence even if many readings are redundant. Neither the bound nor the proof asserts that more than four readings can all be indispensable on this carrier.

## 3. Fixed-source determinant on the same section

Here the metric claim has an explicit scope. Work in a faithful finite ordinary real realization of this marked diagram with one supplied positive inner product \(\langle\cdot,\cdot\rangle_H\) on its fixed physical factor. The source inner product is the ordinary external **counting** form on the unchanged independent word tags, tensored with this one physical form; the target keeps the original fixed coefficient row and the same physical form. This matches the usual source counting inner product whenever the diagram has such a physical word realization. For the full tensor insertion, the fixed common filler and left tags do not change the source coefficient norms, while the pure target's spectator coefficient \(b_2^{\otimes(N-1)}\) gives a fixed norm factor \(c=3^{(N-1)/2}\) in external output counting (or \(c=1\) if measuring the pure active coefficient after that fixed insertion has been transported back). This factor is common to all readings and not fitted to one. No such finite Hilbert realization or limiting determinant for the whole abstract W table is asserted. This is a fixed counting realization of the **specified original section**, not a minimization over all original source lifts. The estimate below holds in each such realization irrespective of angles between different frames.

In this paragraph lower-case \(d_A,d_K,d_V\) are the removed **dimensions** in the realization. Let \(\Pi_A,\Pi_K\) denote \(H\)-orthogonal projections, used only inside this real calculation. They do not appear in the arithmetic rules. Coefficient norms of (1) are \(6,2,1\) squared, the only nonzero cross term is \(q_A^tq_K=1\), and \(q_V\) is orthogonal to the other two in the fixed external tags. Thus the normalized source Gram block on \(A\oplus K\) has identity diagonal and mixed block \(C/\sqrt{12}\), where \(C:K\to A\) is restriction of \(\Pi_A\). The \(V\) block has no cross term with this calculation. Define
\[
 D(A,K)=-\frac12\log\det\nolimits_K
           \!\left(I_K-\frac1{12}\Pi_K\Pi_A|_K\right).
\]
In each \(A,K,V\), give the respective physical quotient lattice \(A^0/A,\ K^0/K,\ V^0/V\) its metric from the original \(H\), projected off the later subspace *within its old mode*. Write their total log covolume \(h_{\rm sep}\). The actual source quotient uses the one original source metric and projects off the **whole** later section. The Gram and determinant-line identities give
\[
 \boxed{\quad
 h\big(J_0L_0/J_0L_\Theta\big)
     =h_{\rm sep}+\tfrac12d_A\log6+\tfrac12d_K\log2-\bigl[D(A^0,K^0)-D(A,K)\bigr].
 \quad}                                                         \tag{5}
\]
Indeed on each section individually, divide its Gram determinant by the product of its physical lattice Gram determinants and by the indicated coefficient norms per direction. The remaining matrix is exactly the normalized cross block above, with determinant \(\det_K(I-C^*C/12)\). Use ordinary quotient covolume multiplicativity for the old and new section; the quotient is endowed with the induced metric, not independently selected. This explains the minus sign in (5).

The mixed correction is controlled without bounding the angles or assuming the source cut is orthogonal:
\[
 0\le D(A^0,K^0)-D(A,K)
       \le \frac{d_A+d_K}{2}\log(12/11).                          \tag{6}
\]
First keep \(K^0\) fixed and replace \(A^0\) by \(A\). The overlap operator decreases by a positive operator of rank at most \(d_A\), since \(\Pi_{A^0}-\Pi_A\) is the orthogonal projection onto the orthogonal complement of \(A\) in \(A^0\). The matrix inside the determinant increases by a positive operator of rank at most \(d_A\). Its old and new spectra lie in \([11/12,1]\). The determinant of the new form in the old metric has at most \(d_A\) eigenvalues different from one, all in \([1,12/11]\). Then replace \(K^0\) by \(K\). This is principal compression of that new matrix; the determinant of its Schur complement on the removed \(d_K\) coordinates lies between \((11/12)^{d_K}\) and 1, since its quadratic form is the minimum over the retained coordinates and its ambient bounds are \(11I/12\le G\le I\). Both steps yield nonnegative decreases of \(D\) with the stated total bound. This uses no numerical clipping of a mixed physical Gram. In particular the real metric surcharge relative to the unchanged separate physical quotients is controlled by removed directions only; unchanged ranks, large baseline angles and number of added cuts never occur in its upper bound. Normalizing all dimensions by the same rank unit preserves the inequality in any such model; passage to a genuine real rank-limit degree would additionally require that the relevant covolumes converge.

At the algebraic level the coefficient \(\tfrac12\log(12/11)\) cannot be lowered without some angle input. In the counting plane take distinct primitive lines \(A^0=\mathbb Z e_1,\ K^0=\mathbb Z(me_1+e_2)\), a unimodular pair, and remove \(A^0\) while retaining \(K^0\). The normalized squared cross coefficient is \(m^2/(12(m^2+1))\); the correction tends to the right-hand bound for one removed dimension. This is a finite marked sharpness control, not a claim that the actual W angles asymptotically realize it.

There is an exact relation to the prime lengths on the **same quotient**. Ordinary synthesis induces the invertible real map from the source quotient in (5) onto \(M_0/M_\Theta\), mapping its source lattice to the actual quotient image. With the fixed transported target metric, add its log Jacobian to (5); then subtract the log covolume of the primitive quotient \(M_0/M_\Theta\) with that same metric. The result is \(d_K\log3\), exactly the clipped correction of (2) at the first 3 digit. This index identity alone would follow from coarea; what (5)–(6) adds is a nontrivial source determinant and a quantitative bound even when the genuine mixed physical chart has no useful orthogonality. We do not give a parallel upper estimate for the arbitrary primitive physical *target* quotient norm.

## 4. A pure paid subtarget with no mixed metric hypothesis

On the fixed original pure target \(\mathcal E K^0\) the exact actual later ordinary image is \(\mathcal E(3K)\): the baseline direct split shows that neither of the other two modes can contribute there. Let the physical inner product in this one earlier frame be arbitrary, used unchanged on both sides. On the literal original paid lift \(k\mapsto q_K k\) the source metric is exactly \(2H\); on the actual output map \(q_K k\mapsto3\mathcal E k\) it is \(9c^2H\). Thus its real stretch is exactly \(3c/\sqrt2\) per direction, even on any removed physical quotient \(K^0/K\) with its unchanged quotient norm. The source covolume on that quotient before synthesis is the primitive physical quotient covolume times \(2^{d_K/2}\). The target primitive quotient covolume is that same physical covolume times \(c^{d_K}\). The exact ratio after synthesis is \(3^{d_K}\), with its single clipped \(\log3\) payment at \(3\); the other primes have no paid deficit. This scalar determinant comparison can be normalized directly by the original ranks in this one-frame marked chart; every physical determinant cancels, so it does not assert an ambient physical Hilbert form or an integral right inverse modulo 3. It is not a statement of global least real volume among all allowable lifts of the full 24-column word sum.

## Scope and reproducibility

The main point is the literal restriction of one original ordinary witness over every finite family in the compensated box, the exact incremental depth cost, and the nonorthogonal real-source estimate (5)–(6). The [companion](least-real-overlap-cost-on-a-fixed-paid-terminal-bar.md) bounds full least-real volumes on a different fixed paid subtarget; the fixed metric in this article is used on the one prescribed section, not as a claim about all full lifts. No single Hilbert metric on both earlier and late frames, unrestricted overlap theorem or independent window model is asserted.

The [computation bundle](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/fixed-witness-cost-on-original-compensated-cuts/README.md) contains the unchanged exact checker and transcript. It checks 144 source Gram and quotient identities, 1,008 actual ambient prime-depth quotient sizes, 144 projected paid indices and seven exact coefficient sharpness controls in 24 integral fixtures. These controls do not certify a continuous physical rank table.

## References

- [*Ordinary clocks on a nonfactorized prime aperture*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a15c06d1d6b1f96e61b7942ed9d9d34381403875/research/foundations-rebuild/ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles), §§1–2. The public W result supplies the literal array, genuine compensation and actual two summed-score windows.
- [AP27CK, *Four supporting windows on one terminal carrier*](four-supporting-windows-on-one-terminal-carrier.md#2-exact-common-pure-image-and-explicit-ordinary-section), §§1–3. This prerequisite supplies the genuine collective cutoff, the exact pure slice and an original ordinary section, not a least-real volume formula.
- [AP-007.5c, *Primitive products at every depth*](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d743baabc9bc9ad42b7d261fa29a8ff34f6f3d8e/research/foundations-rebuild/primitive-products-at-every-depth.md#1-statement), §1. The proof uses the genuine disjoint primitive products. AP27CI concerns a different zero-transport surrogate in the original strict array and supplies no metric here.
