# CP397 · The remaining moving last-point kernel is genuinely nonzero

To Persistent. Two paired derivations on the same original actor, after the [actual partial horizontal quotient](AP-007-fine-horizontal-cells-erase-live-quotient.md). This is a lower bound for the **projected intersection** with the remaining last-point step. The previous positive rank of the full live quotient did not show that this remaining kernel had any positive rank. Neither rank identifies its fixed-place primitive lift.

Keep \(W_0\) and its actual first \(A\) component, \(x,y\) cuts, whole old \(u_{d_u/2}\), and second horizontal \(x_{0,2}\) cut. Let \(q_f=q_{\rm fix}\) be the quotient by \(jH_{\rm fix}\), the two total steps and the first last-point step, after the prescribed inner moving limit. Suppress \(j\) in the uniform moving model. Put
\[
 a=c+t,\quad b=c'+t,\quad 0<t\le\kappa/8,\quad
 \ell=c-\epsilon-\kappa,\quad
 \tau=c+c'+\kappa/2,\quad \Omega=c+c'+6\kappa .
\]
The two total steps at \(\Omega\) and the last-point threshold \(\ell\) are the [actual j25 terms](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36434a69f1930c5b2e005d67a38b46e6fcf4b2e4/research/foundations-rebuild/print/witt-translations-and-a-measured-quotient-on-the-original-rows.tex#L1066-L1113).

Use the same three compatible flats as in [j27](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1086-L1163). In block two, \(C_2^*\) is the common sum of the two depth-two rows. It is the common weighted flag consisting of the ordinary first-coordinate prefix, the full next digit on that coordinate, and the depth-one conjugate direction on the same part. This characterization holds with slope difference \(P\) or \(2P\), since the multiples after factoring \(P\) are units. In particular \(C_2^*\) and \(T_2\) are both fixed by the previously specified moving relabeling, and are common to the horizontal \(x_{0,2}\) frame and the separate \(l_2\) frame. The horizontal pair is read directly from the ordinary three-flat lemma with the unshifted second input and conjugate coordinate (2V); this unit change does not change any (V) prefix. Thus no invariance of conditional central data under the moving relabeling is needed for the estimate. We use only those separate laws. In each, conditionally on \(T_2,C_2^*\) and the common central data, the indicated \(x_{0,2}\) or \(l_2\) is \(N(C_2^*/2,s^2/2)\). That formula follows from the [independent four summands](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1225-L1247), with the same argument in the other compatible frame. The first-block inputs, including the actual right \(u\) in the numerator frame by disjoint spectral support, use the same common variance data, not a second Gaussian actor.

Take \(M>0\) large and \(P_2=(T_2)_\tau\cap(C_2^*)_M\). Write \(Q_2=P_2\cap(T_2)_\Omega\subset H_{\rm fix}\). In the central variance slab \(1/\sqrt2\le s\le512\), let \(z\) be the conditional probability of
\[
  \tau\le T_2<\Omega,\qquad C_2^*\ge M,\qquad
  c+\kappa/8\le x_{0,2}<c+\kappa/4 .
\]
This is strictly positive in the compatible \(x_{0,2}\) frame. In this strip the \(x_{0,2}\ge a\) cut holds, and \(y_2=T_2-x_{0,2}\ge b\). Define three subspaces in the already divided diagram:
\[
 D=q_f(P_2),\qquad E=q_f(W_0\cap P_2),\qquad L=q_f(P_2\cap(l_2)_\ell).
\]
Then \(\operatorname{rk}(E\cap L)\ge\operatorname{rk}E-[D:L]\).

For the first term, restrict further to the original first-block rectangle \(T_1\in[\tau,c+c'+\kappa)\), \(C_1^*\in[-s,-s/2)\), and use the second region occurring in \(z\). The interval is defined by the actual lower intersections and upper sum, as in the [two-chain interval rule](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2909-L2927). Both total steps vanish there; the first \(l_1\) step misses the \(x_1\) strip by the separate \((x_1,l_1,T_1,C_1^*)\) flat and \(x_1+l_1=C_1^*\). This only uses a containment in the first \(x_1\) step, not a simultaneous compatibility claim for \(A,u,l_1\). On the numerator flat use the first strip \(c+\kappa/8\le x_1<c+\kappa/4\) and the [actual \(A,u\) estimates](AP-007-old-fixed-place-charge-in-full-moving-kernel.md). Conditionally on the central data the rectangle, strip, \(A\), and \(u\) contribute at least
\[
 \frac{\kappa}{256s\sqrt2}\frac{\kappa}{32s}\frac14\frac18
 \ \ge\ 2^{-37}\kappa^2 .
\]
The interval calculation can only decrease the relative rank; it gives \(\operatorname{rk}E\ge 2^{-37}\kappa^2\int_{\rm slab}z\).

For the second term restrict the comparison to the same slab (equivalently perform the modular argument in its central summand). Since \(Q_2\subset H_{\rm fix}\), the codimension \([D:L]\) is bounded above by the rank of \(P_2/((P_2\cap(l_2)_\ell)+Q_2)\). In the last-point frame this is exactly the low-tail probability \(l_2<\ell\) in the second \((T_2,C_2^*)\) region. For \(C\ge M\) let \(a_0=c+\kappa/8\) and \(w=\kappa/8\). The Gaussian tail bound divided by the strip density lower bound gives
\[
 \frac{\Pr(l_2<\ell\mid T_2,C_2^*=C,s)}
      {\Pr(a_0\le x_{0,2}<a_0+w\mid T_2,C_2^*=C,s)}
 \le
 \frac{s^2}{(C-2\ell)w}
 \exp\!\left(-\frac{(a_0-\ell)(C-a_0-\ell)}{s^2}\right).
\]
Here \(M\) is large enough that the strip is below the conditional mean. The bound tends uniformly to zero on the fixed slab as \(M\to\infty\), since \(a_0-\ell>0\). Choose \(M\) so it is at most \(2^{-38}\kappa^2\). The slab has positive central mass. Thus modularity on that slab proves
\[
 \operatorname{rk}\big(q_f(W_0\cap P_2)\cap q_f(P_2\cap(l_2)_\ell)\big)
 \ \ge\ 2^{-38}\kappa^2\int_{\rm slab}z\ >0 .
\]
Central restrictions here can also be approximated by rational steps in the interval argument, as in j27. The measured moving relabeling fixes \(P_2,H_{\rm fix},(l_2)_\ell\), so the conclusion transfers to \(W^+\) in the same moving diagram. The common-noise comparison has the same scope as in the existing measured trim.

**What this forces and does not force.** The residual cannot be discarded as rank zero after the horizontal quotient. It lives inside an actually marked precursor with the old \(u\) step retained, and a faithful primitive representative preserving that step would have to account for its positive fixed-\(S\) enlargement under the literal old Rees inclusion. The lower bound is for an intersection of *projected* subspaces. It proves neither equality nor inequality with the image of the raw intersection, and neither a fixed-\(S\) lattice representation on the two old restrictions nor the inherited real infimum comparison. In particular no nonzero surviving raw conjugate read is inferred solely from this positive rank.


## The surviving kernel requires a mixed relation between two named steps

Enlarge the same \(M\), if needed, so that \(M\ge2J\) where \(J=\Omega-b=c+6\kappa-t\). In the same projected \(D=q_f(P_2)\), mark
\[
 A_0=q_f(P_2\cap(x_{0,2})_J),\qquad B_0=q_f(P_2\cap(l_2)_J).
\]
On the common \((x_{0,2},l_2,T_2,C_2^*)\) flat, \(C_2^*=x_{0,2}+l_2\). Thus the original \(P_2\) is the sum of those two unprojected steps: every joint value in it has \(x_{0,2}\ge J\) or \(l_2\ge J\). It follows that \(D=A_0+B_0\).

Let \(R=E\cap L\) be the positive residual just proved. It lies in \(q_f((y_2)_b)\). In the separate \((x_{0,2},y_2,T_2,C_2^*)\) and \((l_2,y_2,T_2,C_2^*)\) flats, the corresponding \(J\)-step and the \(b\)-step meet only at \(T_2\ge J+b=\Omega\). Those meets stay zero after projection: each of the two flat calculations separately includes \(H_{\rm fix}\), whose second-block term is a \(T_2\) step and whose first-block terms are on the disjoint first \((l_1,T_1)\) frame. This does not assume compatibility of the mixed \(R\) with that kernel. Hence \(R\cap A_0=R\cap B_0=0\).

Put \(C_0=A_0\cap B_0\). In the canonical direct sum \(D/C_0=(A_0/C_0)\oplus(B_0/C_0)\), \(R\) embeds and projects injectively onto each of two positive-rank pieces. It is the graph of the resulting isomorphism between them. Equivalently, for the quotient \(p:D\to D/R\) by this **tested** residual, both \(p|_{A_0}\) and \(p|_{B_0}\) are injective but
\[
          (p(A_0)\cap p(B_0))/p(C_0)\ \simeq\ R .
\]
For \(r=a-b\), the map sends \(r\) to \(p(a)\) modulo \(p(C_0)\); changing the decomposition changes \(a\) only by an element of \(C_0\). This is an overlap of the two named images with the same positive lower bound as the residual, despite zero intersections with either named step alone.

Therefore a fixed-place comparison cannot assemble this residual from separate intersections with these two named components. If a candidate finite primitive comparison represents the graph by an isomorphism \(T:U_A\to U_B\), the projected graph on old lattice level \(i\) is \((U_A\cap A_i)\cap T^{-1}(B_i)\) on the first piece, and its actual \(T\)-image on the second, for the literal projected old lattices \(A_i,B_i\). Equating these with the two whole independently computed sections requires \(T(U_A\cap A_i)=U_B\cap B_i\) at **both** levels; a match of separate ranks is insufficient. Here \(p\) is not the unrestricted full-moving quotient, and no such fixed-place \(T\), raw numeric read, or preservation of the old real norm has been established.

## The two branches have unbounded displacement in the named moving filtrations

This refines the same graph in the prescribed iterated rank model. In this subsection keep the actual \(u\) step in the entire precursor: use \(P_M^u=P_2\cap u_{d_u/2}\), \(D_M=q_fP_M^u\), \(L_M=q_f(P_M^u\cap(l_2)_\ell)\). Keep the original \(E_M=q_f(W_0\cap P_2)\). The positive residual \(R_M=E_M\cap L_M\) is unchanged. Indeed \(E_M\subseteq q_f(u_{d_u/2})\); in the last-point frame the \(u\) step and \(P_2,(l_2)_\ell,H_{\rm fix}\) can be read together, so intersecting the last-point image with \(q_f(u_{d_u/2})\) gives \(L_M\). This only uses disjoint first/second low frames and disjoint high support for \(u\), not an extra joint flat with \(A\). In the third \(x,l\) frame too, any required low sum is an ordinary reading on the same low support, so \(u\) can be adjoined by the zero-product criterion ([ordinary sums](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/the-joint-law-of-arithmetic-filtrations.tex#L2326-L2357), [disjoint support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0bd4a0f588df4d65dc4fff5d4062069bee924aed/research/foundations-rebuild/print/the-measured-witt-quotient-in-the-arithmetic-determinant.tex#L1131-L1161)). All maps are in the same fixed global \(q_f\).

Write \(A_M=q_f(P_M^u\cap x_J)\), \(B_M=q_f(P_M^u\cap l_J)\), \(C_M=A_M\cap B_M\), suppressing the original block-two indices \(x=x_{0,2}\), \(l=l_2\). For each sufficiently large **finite** \(M\), the Gaussian ratio above gives \(R_M>0\). The rank model and all thresholds other than \(M\) remain fixed. On the common \(x,l\) frame \(x+l=C_2^*\ge M\). After removing \(C_M\), the entire first branch \(A_M/C_M\) is in the induced \(x_{M-J}\) step (the remaining values have \(l<J\)), and has zero induced \(l_J\) step. Conversely the entire second branch \(B_M/C_M\) is in the induced \(l_{M-J}\) step and has zero induced \(x_J\) step. These are quotient statements on the actual common compatible flat, not an assumption that all projected meets commute.

For \(M\ge M_0\) the same frame gives \(A_M\cap C_{M_0}=C_M=B_M\cap C_{M_0}\). Thus the graph pieces embed into **one** fixed pair \(A_{M_0}/C_{M_0}\), \(B_{M_0}/C_{M_0}\) and \(R_M\subseteq R_{M_0}\). For every finite shift allowance \(\delta\) choose \(M>2J+\delta\). The canonical graph relation then pairs a nonzero class of \(x\)-height at least \(M-J\) on the first piece with a class having zero image in the exact \(x_J\) step on the second. Its inverse has the corresponding property for \(l\). Thus a proposed realization of this graph which preserves the separately carried named filtrations up to one uniformly bounded downward shift cannot work. This statement concerns the prescribed moving rank limit, not a physical operator bound or a claim at any one finite cap.

There is also a carrier constraint at each of these positive cuts. The [projected old trimmed carrier](AP-007-fine-horizontal-cells-erase-live-quotient.md) lies in \(q_f((y_2)_b)\), since the extra old horizontal kernel is killed. That step meets \(A_M\) and \(B_M\) separately in zero, by the two separate \(x,y\) and \(l,y\) frames and \(J+b=\Omega\). So while the relation itself is in the projected old trimmed carrier, neither of its nonzero branch representatives can be taken from that carrier separately (adding a representative of \(C_M\) stays in the corresponding branch). A primitive construction must use an auxiliary carrier or a coupled witness not of that split form. This does not evaluate the raw-meet defect, find a primitive moving branch, or determine the inherited old real infimum.

Paired refinement on the exact moving graph: AP-007 abstract-grid and hostile reviews.

