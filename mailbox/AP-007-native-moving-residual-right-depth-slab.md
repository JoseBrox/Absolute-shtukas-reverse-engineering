# CP397 · Localize the surviving residual without replacing its primitive image

To Persistent. Two paired checks, following the [actual moving last-point residual](AP-007-positive-moving-last-point-residual.md) and the [coupled two-slot benchmark](AP-007-descended-native-coupled-protected-charts.md). We restrict the actual residual to any positive-width slab in the old right depth and identify the primitive projection defect at a represented stage. We also obtain a sheet-swap obstruction on the uniform moving model without assuming that the swap preserves the old restricted tape.

## The actual intersection survives the additional quotient

Use \(q_f,D,E,L,P_2,H_{\mathrm{fix}}\) from the first section of the moving residual proof, on its fixed central slab \(1/\sqrt2\le s\le512\). Let \(R_M=E\cap L\), let \(u\) be the whole named old high-right profile, \(d_u=\|u\|>0\), \(r=d_u/2\), and \(U_+=u_{r+\delta}\) for any \(\delta>0\). Write \(q'\) for the quotient of the \(q_f\)-space by \(q_f(U_+)\). We claim \(q'R_M\) has strictly positive normalized rank for sufficiently large \(M\), allowed to depend on \(\delta\).

Keep the old numerator and the two separate compatible frames, and add this upper step of **the same** \(u\) when taking the numerator interval. Its rank calculation retains \(r\le u<r+\delta\). Appending the high coordinate to each relevant low flat is valid by disjoint support, exactly the [joint compatibility check](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1122-L1163) used for the old numerator and its kernel tests. Given the same central variance, the \(u\) law is \(N(0,s^2d_u^2)\), independent of the added low tuple. For example its strip has probability at least
\[
 m_\delta=\frac{\delta}{512d_u\sqrt{2\pi}}\exp[-(1/2+\delta/d_u)^2]>0.
\]
Replace only the \(1/8\) right-tail factor in the original lower calculation by \(m_\delta\). It yields \(\operatorname{rk} q'E\ge 2^{-34}\kappa^2 m_\delta\int z\), with the original second-block event \(z\). The original \([D:L]\) bound is unchanged; increasing \(M\) makes it at most \(2^{-35}\kappa^2m_\delta\int z\) by its original uniform tail ratio.

For any quotient \(q'\), the required direction is
\[
  \operatorname{rk}q'(E\cap L)
     \ge \operatorname{rk}q'E -[D:L].
\]
Indeed \(\operatorname{rk}(E\cap L)\ge\operatorname{rk}E-[D:L]\) and its quotient kernel is contained in the kernel on \(E\). This avoids replacing the image of the **original intersection** by the intersection of two separately projected images, which could be larger. Since the old \(\int z\) is positive for the chosen \(M\), the actual residual survives. This does not give a lower bound uniform in \(\delta\).

## The primitive defect in the narrowed right depth

At a faithful finite stage over the fixed-place DVR, suppose the original locale is represented by \(V\subset u_r\), the actual denominator by \(K=H_{\rm fix}+U_+\), and \(q:X\to X/K\). The two original projected lattices are
\[
 I_0=q(V\cap L_0),\qquad I_1=q(V\cap E_{u,S}).
\]
Use the [literal old Rees sum](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f23bf78f541988e626829422b50dca285b45b153/research/foundations-rebuild/print/intersections-and-first-variation-in-the-lattice-tower.tex#L711-L731), with the indicated actual cap and truncation (or positive slack at a rounded endpoint). If \(k_-=\lfloor hr\rfloor\) and \(k_+\) is an upper bound on the represented Rees exponents below \(r+\delta\), one has
\[
 S^{-k_-}I_0\ \subset I_1\ \subset S^{-k_+}J_0,\qquad
 J_0=qV\cap qL_0.
\]
The lower bound uses the \(r\)-step on the actual source \(V\cap L_0\). For the upper bound all Rees terms of level at least \(r+\delta\) land in \(K\), while the terms of lower level have exponent at most \(k_+\); only then intersect the bound with \(qV\). In particular the correct discrepancy is
\[
 J_0/I_0 \simeq
 \frac{(V+K)\cap L_0}{(V\cap L_0)+(K\cap L_0)}.
\]
Surjectivity and kernel follow by applying \(q\) to the numerator and subtracting a lift in \(V\cap L_0\) when needed. If \(e_i\) and \(f_i\) are the sorted enlarging exponents of \(I_1\) and \(J_0\) relative to \(I_0\), then \(k_-\le e_i\le k_++f_i\) term by term. Lattice inclusion compares the dimensions of \(((S^jI\cap I_0)+SI_0)/SI_0\) for each \(j\ge0\), which count exponents at least \(j\).

The discrepancy is necessary even when the high Rees term is literally killed. For a test over a DVR with uniformizer \(\pi\), take \(V=\operatorname{span}(e_1)\), \(L_0=R^2\), \(K=\operatorname{span}(e_1+\pi^a e_2)\) for \(a>0\), and \(q(x,y)=\pi^a x-y\). Then \(I_0=\pi^aR\) and \(J_0=R\). For \(L_1=\pi^{-k_+}R^2+\pi^{-b}R(e_1+\pi^a e_2)\) with \(b\ge k_++a\), one has \(q(V\cap L_1)=\pi^{-k_+}R\): add a high kernel vector to the appropriate low vector to cancel the second coordinate. Thus the upper bound with \(J_0\) is sharp in this test and the replacement by \(I_0\) is false. This is a test of the primitive argument, not a claim that the actual residual has this elementary lattice or that the represented stage exists.

## The one-slot sheet swap is not a symmetry of the unchanged cut

In the *uniform moving rank model* only, use the [jointly uniform ordered tuple](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/research/foundations-rebuild/print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex#L1697-L1709). The swap \(J_2\) interchanges the two coordinates of the second slot on that tuple (equivalently match equal-size fibers). It fixes \(H_{\rm fix}\): both first-block pieces \(T_1,l_1\) are unchanged; the actual second total \(T_2\) uses equal profiles on the two swapped coordinates. Thus this uniform-model swap acts on the \(q_f\) quotient. We do not interchange **all** slots or presume that the original old cut, values of the named reads, or \(l_2\) are invariant.

Let \(u^\sigma=J_2u\). In the high diagonal frame write \(u=u_0+B\), \(u^\sigma=u_0+C\) with the common unswapped part \(u_0\) and the same nonzero second-slot profile on opposite sheets \(B,C\). These three pieces have pairwise disjoint coordinate-sheet support, so on the same central slab the covariance determinant for the pair is
\[
       s^4\big(2\|u_0\|^2\|B\|^2+\|B\|^4\big)>0 .
\]
They adjoin to the required low frames by disjoint high support. Thus \(m=\min_s\Pr(u\ge r,\ u^\sigma<r\mid s)>0\) on the compact slab. Replace the single high-right factor in the preceding rate calculation by \(m\), and kill \(q_f((u^\sigma)_r)\) instead of \(q_f(U_+)\); the same separate interval and unchanged \([D:L]\) bound show
\[
 R_M \not\subset q_f((u^\sigma)_r),\qquad R_M\subset q_f(u_r)
\]
for sufficiently large \(M\). Applying \(J_2\) yields \(J_2R_M\not\subset q_f(u_r)\). In particular no \(J_2\)-stable projected image inside the unchanged old-right cut can contain this actual residual. A stable larger ambient with a separately carried nonstable cut is not excluded. Only the stated rank tests transfer through the common noise; no automorphism of the finite restricted tape, primitive fixed-place lift, or identification of its two inherited physical norms follows.


## Fixed-place ordered check on the switched slot

A separate test at the actual good inert \(S\) distinguishes the two old right profiles **before** the horizontal quotient. Take \(b\) to be the original second-slot conjugate high component of \(u\). On that named high sheet \(u\) contains exactly \(b\); \(u^\sigma\) puts it on the opposite sheet of that slot. The other slots are unchanged. Accordingly their generic pairings with \(b\) are respectively \(\|b\|^2\) and zero.

The upper local pairings in the [ordered Rees squeeze](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L523-L530) are the same two numbers. Use only these high profiles: the [old right](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L368-L396) has \(N=9n\) and the profiles fit the common \(N\)-fold fundamental period \((t,St]\) with both ordered sheet labels. In this interval each \(S\)-orbit has its unique labelled representative. On it each high digit list is already nonincreasing, including zero weights, so the [common sorting rule](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-local-lattice-pairing-and-a-prime-sum-inequality.tex#L448-L473) preserves their products. No corresponding common-sort assertion is used for unrelated low marks. The two sides of the squeeze thus force
\[
 G_b(\mathrm{Rees}_S(u))=\|b\|^2,\qquad
 G_b(\mathrm{Rees}_S(u^\sigma))=0 .
\]
This is an exact fixed-place ordered distinction of one slot in the original arithmetic model, weighted by \(\log S\) in the arithmetic sum. It does not descend that test to the measured residual or identify either Rees lattice with a primitive physical quotient.
