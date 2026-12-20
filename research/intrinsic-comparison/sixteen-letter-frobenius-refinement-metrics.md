# Coefficient norms on a common refinement of the original marked faces

Keep the original e002/f033 H42 of [the exact finite comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1a102b3aa64b8bd848038a04d94a465dea536cde/research/intrinsic-comparison/sixteen-letter-coherent-refinements.md) unchanged. The retained old span \(L_c\) has rank39, the old killed block has basis \(E_2,E_3,E_4\), and the actual new full-hull C bad read forces \(E_2\) fixed, not \(E_3,E_4\). The rank40 coherent kernels are \(K_{s,t}=\langle E_3+sE_2,E_4+tE_2\rangle\), with common section image \(L=L_c+\mathbb ZE_2\). The literal full-hull P,C and old side marks lie in \(L\); the whole joint Q, which requires rank42, is NOT among the marks at this rank40 comparison. We keep the original literal physical masks, which put these three bad labels in the same joint fine cell.

## 1. What the released Frobenius norm says and what a comparison must add

The primary [December 11 release](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L329-L343) defines the norm of the coefficients in the given based legs. Its [Theorem A.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L412) is an inequality between the functionals and the norm of that given array, not an equality defining the inner product on a new labelled carrier. The [December 14 theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L197-L238) gives its simultaneous statement for integral *placed tensors*, retaining that coefficient Frobenius norm. The [zero fill used there](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L2483-L2489) preserves the norm because distinct assignments occupy disjoint coordinate support. It is not a rule that arbitrary same-label histograms, integer shears, or quotient minimizations preserve the norm. These theorems do determine the Frobenius metric for an actual supplied based array realization. The question below is whether all of the indicated actual CP123 tests determine that realization's quotient metric on the unseen common refinement. They do not.

## 2. Two genuine integral realizations of one finite marked diagram

Let \(f_0,\dots,f_4\) be distinct ordinary orthonormal coefficient coordinates within the one joint bad cell. Take the following two primitive integral linear realizations:
\[
J_a(E_2)=J_b(E_2)=f_0+f_1,\qquad
J_a(E_3)=J_b(E_3)=f_2+f_3,\qquad
J_a(E_4)=f_3+f_4,\quad J_b(E_4)=f_1+f_4.
\]
Use the SAME pair of disjoint orthonormal coefficient slots for every other literal partner basis vector in both realizations, preserving each one's prescribed cell, and ordinary orthonormal root entry coordinates. Projection onto rows \(f_0,f_2,f_4\) and the first coefficient of each other pair is an integral left inverse, identical in both realizations. Thus both realize all fixed labels and integral submodule/arrow relations faithfully, also after any scalar reduction and tensor products. In fact the two recipes agree literally on \(L\), hence on all native one-active-factor P,C and old-side restrictions. They need not agree on the full mixed row where one of the spectator slots may range outside \(L\); no such equality is assumed. The literal fine projectors are orthogonal since the altered coefficient support lies in one actual cell. Use the same realization in all three partner factors, making the original cyclic permutation an isometry. This is a pair of honest ordinary array norms with an explicit placement; neither is asserted to be the missing unique release-to-CP123 source dictionary. Integral extensions to the ambient coefficient space, when wanted, can be obtained by composing the original arrows with the displayed projections/embeddings; the full arrays of these extensions need not be the same in both realizations.

Their true (unrescaled) Frobenius Gram matrices on \((E_2,E_3,E_4)\) are
\[
B_a=\begin{pmatrix}2&0&0\\0&2&1\\0&1&2\end{pmatrix},
\qquad B_b=\begin{pmatrix}2&0&1\\0&2&0\\1&0&2\end{pmatrix}.
\]
Both have the same eigenvalues \(1,2,3\), determinant six, and every literal partner coordinate has the same length \(\sqrt2\) in both. The Gram on \(L_c\) is \(2I\) and orthogonal to this ordered block; the two compared realizations therefore have the same coarse q39 quotient, all true old marked restrictions, and the same ordinary ambient volume. No arbitrary rescaling of the released height is used.

Test now the two original rank40 sections given by \(K_{+1,0}\) and \(K_{-1,0}\). Each q40 has the original same labelled \(q(E_2)\). The determinant of the restricted Gram on either killed basis \(E_3\pm E_2,E_4\) is 7 for \(a\) and for \(b\); combined Gram det is 6. The Schur complement gives \(\|q(E_2)\|^2=6/7\) in both metrics for each of the two branches. The chosen section lift \(E_2\) has norm squared 2 throughout, so both full labelled quotient metrics and both actual section excesses agree for these observed branches: the unique local section distortion is \(\lambda^2=7/3\), all other singular values one. The entire two branch product quotient metrics are equal as well.

Their exact common primitive q41 refinement kills \(E_4\): the primitive intersection of the displayed kernels is \(\mathbb Z E_4\). The inherited quotient Gram on \(E_2,E_3\) instead is
\[
\overline B_a=\operatorname{diag}(2,3/2),\qquad
\overline B_b=\operatorname{diag}(3/2,2).
\]
These even have the same covolume and spectrum though not the same labelled positive form. In particular no isometry fixing the labelled refinement map for \(E_2\) identifies the two. On the literal original P-column \(u_0=B'_0{}^H-A_0{}^L\) of the common top, put the literal \(E_2\) in both inactive spectators. This is a tensor in the actual first summand of \(P(1)+C(2)+2P(3)\), not a newly created observable, and its raw coefficient array is identical for the two realizations. Since \(\|u_0\|^2=4\), the common q41 norm squared is \(4\cdot 2^2=16\) in \(a\) and \(4\cdot(3/2)^2=9\) in \(b\); the gap in log norm is \(\log(4/3)\). In each of the two tested q40 branches the norm instead agrees, squared \(4(6/7)^2\). These tensor quotient calculations are exact: the orthogonal complement to the total kernel of a product quotient is the tensor of the local orthogonal kernel complements, and the original top P is orthogonal to the killed block. This is the norm on the image of the same original tensor, not a resaturation or an independently fitted height.

The operator and section distinction can be made sharp. For \(a\) the rank40 coordinate graph \((s,t)=(0,0)\) is lossless. For \(b\), orthogonality to both killed generators demands \(s=0,t=-1/2\), so no integral q40 graph is lossless, although the alternative rank41 kernel \(\langle E_3\rangle\) is genuinely lossless. The **particular** common q41 refinement of the two observed graphs must kill \(E_4\); no lossless integral section exists with that prescribed kernel in either realization. In \(a\) its unique orthogonal lift sends \(E_3\) to \(E_3-\tfrac12 E_4\), violating integrality; in \(b\) it sends \(E_2\) to \(E_2-\tfrac12 E_4\), already violating the actual forced E2 lift (and integrality). Thus for a lossless integral common refinement of the two observed q40 branches one must go to q42 (zero kernel); this does not exclude other lossless local q40/q41 choices that are not common refinements of those two kernels. Nonproduct integral Hilbert sections cannot avoid this orthogonality criterion; an isometric section is uniquely the orthogonal one, and tensoring the implicated nonintegral/incorrect local lift with unchanged visible spectators certifies the same defect.

## 3. Exact sufficient missing measurements, formulated invariantly

For a Hilbert quotient \(V\to W\), the dual norm of \(W^*\) is the restricted dual norm on the actual pullback subspace in \(V^*\). Thus prescribed downstream quotient norms determine the form on one finer carrier \(V\) (among positive forms) exactly when the rank-one squares of their labelled pulled-back covectors span \(\operatorname{Sym}^2(V^*)\). More precisely, given a consistent positive completion, this spanning is equivalent to uniqueness: its failure is a nonzero symmetric form vanishing on all observed squares; a sufficiently small signed perturbation preserves positive definiteness and the observed norms. This criterion applies to the asserted norm observations alone. Additional source information can of course remove ambiguity.

On the variable two-plane of q41 \(E_4\), the dual reading for \((s,0)\) is along \((1,-s)\). Thus three distinct labelled slopes determine the whole restricted dual Gram, and two do not; the example still fails despite the additional scalar and spectral calibrations above. On the full three-dimensional variable block \(E_2,E_3,E_4\), the six exact graphs \((0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1)\) give the six coefficients of the polynomial \(P_{22}-2sP_{23}-2tP_{24}+s^2P_{33}+2stP_{34}+t^2P_{44}\); the six labelled dual norm values recover the Gram by inversion. In these examples the old span is orthogonal to the variable block, so the corresponding absolute quotient norms give precisely those values by reciprocation. Without that block condition, a single primal coordinate norm does not ordinarily give the corresponding dual norm; use the full labelled quotient forms or directly measured dual norms. If a source comparison gives the real labelled coefficient map on the entire carrier with compatible quotient and restriction maps, no additional fitting or probe is needed. The missing step is identifying and verifying that map on the same marked diagrams, not improving the released theorem. No conclusion about source heights on arbitrary CP123 rows or the full sixteen-letter comparison is drawn.

[Exact determinant and norm replay](../../computations/sixteen-letter-frobenius-refinement.js).

## 4. A fixed rational source-shaped metric with a sharp q40/q41 cost plateau

Use a third primitive coefficient realization, keeping the very same visible \(E_2=f_0+f_1\) and old \(L_c\), and set
\[
E_3=-f_1+f_2,\qquad E_4=-f_2+f_3.
\]
The three columns give the standard \(A_3\) Cartan Gram
\(\begin{pmatrix}2&-1&0\\-1&2&-1\\0&-1&2\end{pmatrix}\).
This is a primitive sublattice (an integral coefficient minor is one) of the standard coefficient lattice in four rows. Its saturation has the one linear relation \(x_0-x_1-x_2-x_3=0\); no unit coordinate lies in it. Thus the least nonzero Frobenius squared norm on this block is 2. Compared with disjoint-coordinate-pair realizations it agrees literally on all specified visible native marks and on each tag's squared length, but not on the ambient determinant. All masks and products still commute as before.

There is no nontrivial integral orthogonal direct-sum splitting of this block. In any such splitting each of the three norm-squared-two generators lies wholly in one summand: otherwise its squared norm is at least \(2+2\). The nonzero adjacent scalar products put the three generators into the same summand. Any coherent integral orthogonal refinement with kernel \(K\subset K_c\) would yield an integral orthogonal direct-sum splitting of this variable block, since the identical old \(L_c\) lies in its orthogonal complement. Consequently losslessness requires \(K=0\); killing the entire block is inadmissible because the actual mixed C lift must retain \(E_2\). Thus this fixed rational array metric genuinely forces q42 for **any** lossless coherent integral refinement, not only the common refinement of two tested kernels. For a factored product quotient an orthogonal lift is the product of the local orthogonal lifts, so an arbitrary nonproduct section cannot circumvent its uniqueness.

The local cost is also sharp even below q42. The inverse Cartan Gram is
\(\tfrac14\begin{pmatrix}3&2&1\\2&4&2\\1&2&3\end{pmatrix}\).
At q40 the section distortion is
\[
\lambda^2=1+t^2+\tfrac12(2s+t-1)^2\ \ge\ 3/2,
\]
with equality exactly \(t=0,s=0,1\). At q41 any primitive coherent section is the retraction \(r(v)=\psi(v)k\) onto its primitive killed vector \(k\), with \(\psi(k)=1,\ \psi(E_2)=0\), \(\psi|_{L_c}=0\), and integer \(\psi\). In the block \(\psi=(0,a,b)\). There is at most one nonunit local distortion and its square is \(\|k\|_G^2\|\psi\|_{G^*}^2\): decompose \(\psi\) orthogonally into its evaluation on the unit vector parallel to \(k\) and its restriction on \(k^\perp\). Since \(\|k\|^2\ge2\) and
\[
\|\psi\|_{G^*}^2=\tfrac14(4a^2+4ab+3b^2)=\tfrac14((2a+b)^2+2b^2)\ge3/4
\]
for any nonzero integral \((a,b)\) (if \(|b|=1\), the first square is at least one), the same lower \(3/2\) is sharp at q41 as well, attained by coordinate killing \(E_4\). Thus the minimum local log section excess is \(\frac12\log(3/2)\) at both ranks, and vanishes only at q42. This is a declared true Frobenius realization, not a proof that the released source picked this candidate.

If extra *actual* source maps made each of these individual tied tag lines an orthogonal coordinate summand, these countermodels would of course be excluded. Such a proof must on the same marks identify the disjoint coordinate support; neither current literal endpoint cut separates the three tags, and the released norm theorem alone does not establish that identification. Adding new cuts which actually separate tied bad tags is a strengthening of the marked diagram, not an inference from its existing physical cuts.


## 5. Real refinement bookkeeping uses the restriction of the intermediate section

For coherent sections \(s_c=s_f\circ i_c\), with \(i_c=q_f s_c\) and all quotients/restrictions metrized from one common form, ordinary log volume satisfies
\[
D(s_c)=D(i_c)+D\big(s_f|_{i_c(W_c)}\big).
\]
The codomain for \(i_c\) and domain for the last restriction carry the same inherited metric. This is simply multiplicativity of top volume between the common dimension, and does not replace the last term by the full volume of \(s_f\) on the larger \(W_f\). In the \(a,b\) pair above the common q41 coordinate section lifting \(E_2,E_3\) has full \(D=\tfrac12\log(4/3)\) in both, as do the other directions by identity. The two indicated q40 direct comparisons have \(D=\tfrac12\log(7/3)\) throughout. However the common old direction entering q41 is the labelled \(E_2\):
* For \(a\), the intermediate \(i_c\) has \(D=\tfrac12\log(7/3)\) and its following restricted q41 section is lossless (all q41 excess lies on \(E_3\)).
* For \(b\), the intermediate \(i_c\) has \(D=\tfrac12\log(7/4)\) and its following restricted q41 section costs \(\tfrac12\log(4/3)\) (the excess is on the actual marked \(E_2\) image).

Thus equal raw and quotient covolumes and total direct section degrees at all these objects still do not identify the real term carried through the intermediate marked arrow. At dyadic depth one the two integral graph kernels for \(s=\pm1,t=0\) even reduce to the same module, and at higher dyadic depth their extra fixed-depth intersection length is the already-established \(\min(h,v_\pi(2))\); this finite coincidence is independent of the two different exact real refinement norms.
