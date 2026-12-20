# Exact moving frames on a common entropy partition

One further step of the released degree argument transfers on the [common Gaussian partition family](rational-abc-correlated-gaussian-polyhedral-transfer.md). For the actual moving-frame coefficient spaces, the permitted polynomials on each atom are precisely the multiples of a product of linear forms. This gives the source's good-reduction comparison with **zero error** on this family and the same exact regularized output flag at every nonzero direction. It does not show that the moving input flags used in the full rational abc construction admit one common partition.

A [binary-shear example in the actual caller](rational-abc-binary-shear-obstruction-to-a-common-partition.md) shows that separately valid pair partitions can fail to extend to three translated flags, even with the stated label-coupling bound. The common partition is a real additional hypothesis.

## The actual coefficient space

Use the frame type and coefficient subspace of [M91655](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M91655.lean#L13-L32). The invertible frame matrices have pairwise nonproportional first rows. For frame \(v\), let \(\ell_v,m_v\) be the two row linear forms. In homogeneous degree \(e-1\), the actual basis from [M75980](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M75980.lean#L22-L39) consists of \(\ell_v^j m_v^{e-1-j}\). This is a basis over every field when the frame is invertible.

Assume all the input integer-grid flags are split on the same actual finite partition. On atom \(\gamma\), let \(Z_{v\gamma}\in[-R_v,R_v]\) be the integer value of input \(v\). Put \(m=\sum_v R_v\), \(q_{v\gamma}=R_v-Z_{v\gamma}\), and \(q_\gamma=\sum_v q_{v\gamma}\). The source step in coefficient \(j\) is the original cut at \(R_v-j\), so on this atom the initial range \(j<q_{v\gamma}\) is forbidden. This means divisibility by \(\ell_v^{q_{v\gamma}}\), including when the required order is at least \(e\) and there is no nonzero coefficient vector. Since the first rows are pairwise nonproportional, simultaneous divisibility is by their product. The atom's coefficient space is exactly
\[
  \left(\prod_v\ell_v^{q_{v\gamma}}\right)K[X,Y]_{e-1-q_\gamma},
\]
with a negative-degree space interpreted as zero. This uses the literal source coefficient subspaces, not a jet model with different indexing or a factorial rescaling.

## The native reduction test

For the integral determinant-one input the [original coefficient matrix](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M24916.lean#L21-L59) uses the truncated inverse chart; its forbidden rows are exactly those just described. In every admitted residue frame, the first-row directions remain pairwise nonproportional by the frame type. The preceding calculation therefore gives equal kernel dimensions \(\max(0,e-q_\gamma)\) in characteristic zero and in the residue field, on the same atoms. The [actual reduction inclusion](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40518.lean#L44-L59) and equality of rank give equality of the source subobjects. In particular there is no formal residue rank drop at an **admitted** prime. This is the rank assertion needed by the norm and error portion of [M69642's good-reduction clause](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69642.lean#L101-L116) on the present split domain.

At a transverse nonzero direction the product of the linear forms is nonzero. Evaluation gives the whole atom exactly when \(e\ge q_\gamma+1\). With the source choice \(e=(m-\lceil a\rceil+1)_+\), this is exactly the upper step at \(a\) of the pointwise sum flag \(Y_\gamma=\sum_v Z_{v\gamma}\). Its reduction is the same step on the same reduced atoms, so the distance in the transverse part of the good-reduction comparison is zero.

A collision of first-row directions modulo \(p\) is a boundary, not a counterexample to the admitted comparison. In the formal reduced coefficient matrix alone, coincident linear forms require the maximum of their orders instead of the sum. For example, take first rows \((1,0),(1,p^a)\) and on a rank-half atom impose order one at each. At degree one the forbidden rows can be taken as \((1,0),(1,-p^a)\); the formal residue rank loss is \(1/2\), whereas the valued shift loss is \(a/2\). There is no admitted residue frame of this kind at that prime. The source convention for its error there must not be confused with the rank of the formally reduced matrix.

## The regularized node and one tangent test

Unlike the raw transverse evaluation, which has a guard, the source regularization \(\texttt{w977455}\) in M91655 forms translates and then takes a polynomial multiplication preimage. Put \(b=\min(e,2m+1)\). If \(b\le q_\gamma\), the coefficient space on the atom is zero; multiplication by the nonzero product of the \(\ell_v^{2R_v}\) has zero preimage of zero. If \(b>q_\gamma\), the translated spaces span all multiples of \(\prod_v\ell_v^{q_{v\gamma}}\) in the target degree: products of homogeneous monomials of two fixed degrees span every homogeneous monomial of their sum degree. The large multiplier \(\prod_v\ell_v^{2R_v}\) is already divisible by the required product, so its preimage is the whole coefficient space. Since \(q_\gamma\le2m\), this condition is exactly \(e>q_\gamma\).

Thus the actual regularized bundle is constant on each retained atom, in each coefficient degree. Its evaluation is the same sum flag \(Y\) at **every nonzero direction**, including nontransverse directions; the raw guarded output is not being redefined. This gives the node comparison with zero defect on the same split marks.

For the source tangent test \(\texttt{w002778}\) in [M69642](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69642.lean#L117-L122), additionally take the bounded integer test flag \(z'\) on the same partition and keep the original regular-direction hypotheses. The constant bundle jet on a retained atom has \(R'+Z'_\gamma\) permitted rows out of \(2R'\). Subtracting \(R'\) rows and integrating the original upper steps against this count gives \(\mathbb E[YZ']\); the source centering term then gives \(\operatorname{Cov}(Y,Z')\). The [actual centered finite pairing](rational-abc-finite-real-power-column-comparison.md) evaluates the other side at the same valuation scale, so this tangent comparison is equality with zero error on the stated domain.

## The covered multi-frame score combinations

Keep the original frame and direction hypotheses of [M69642](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M69642.lean#L86-L108). Use the same common partition for all bounded integer input flags; take the local points in the source correction term to be actual centered \(L^2\) points of this same Gaussian model. Substitute the restricted degree \(d_{\mathrm{split}}\) in the score expressions, not the degree chosen by the unrestricted existence theorem.

Write \(Y=\sum_v Z_v\) for the actual transverse output, \(C_v=\operatorname{Cov}(Y,Z_v)\), \(h=\operatorname{ht}(p)\), and \(L_v=\log|u_v(p)|\) for the original first-row evaluations. The [exact finite pairing](rational-abc-one-gaussian-model-borel-pairing.md) makes the local terms linear in \(Y\), while the split degree is zero on the one-row steps. The source correction terms therefore cancel exactly across the input and output flags. The finite scores are \(L_v C_v\), and \(\sum_v C_v=\operatorname{Var}Y\). Thus the actual gap in the first estimate in \(\texttt{w801447}\) is
\[
 h\operatorname{Var}Y-\sum_v L_v C_v=\sum_v(h-L_v)C_v.
\]
If there are \(k\) frames of radius \(R\), then \(|C_v|\le kR^2\) by Cauchy–Schwarz and \(0\le L_v\le h+\log(2H)\) by the original coefficient bound. Consequently the gap is at most \(kR^2\sum_v(h-L_v)_+ + k^2R^2\log(2H)\); each individual score is at most \(h\,\sigma_Y\sigma_v+kR^2\log(2H)\). In the distinguished identity frame, the [exact power term](rational-abc-finite-real-power-column-comparison.md) instead gives \(h C_v\) plus its nonnegative remainder, so this frame drops out of the deficit sum in the third estimate. These bounds suffice for the three displayed source inequalities on this restricted family.

The same cancellation in the original four-frame clause \(\texttt{w246758}\) at \((1,-1)\) leaves
\[
 \log c\,(\operatorname{Cov}(Z_3,Y)-\operatorname{Var}Z_3)
 -\log(c/b)\operatorname{Cov}(Z_3,Z_1)+\mathcal E ,
\]
where \(Y=\sum_{v=0}^3 Z_v\) and \(\mathcal E\) is the explicit nonnegative power remainder. Since \(c/b\le2\), the excess over \(\log c\,\sigma_3\sigma_Y\) is bounded by \(R_0R_1\log2+R_1\log(2R_0+1)\), sufficient for the source error at the stated radii. All moving-frame guards are retained. The original callers still require these estimates for moving translates and auxiliary flags not proved to lie in a common split family; none of these restricted estimates supplies the full consumer M12451.


## Integral comparison at every coefficient degree

On the same common partition, fix an atom with \(q_v=R_v-Z_v\), and set \(q=\sum_v q_v\). In the actual integral coefficient diagram, let \(C_e\) consist of the inverse-chart rows \(0\le j<q_v\) in each frame (rows with \(j\ge e\) are zero). In the augmented coefficient map, the allowed-coordinate summands supply unit columns. Clearing those rows leaves exactly \(C_e\), together with the split unit factors. This identifies the local valued comparison in [M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L63-L72) with the atom-weighted lengths of these matrices.

At a prime \(p\), write \(k_0\le\cdots\le k_{q-1}\) for the Smith valuations of \(C_q\). The nonzero Smith factors of \(C_e\) have valuations exactly the first \(\min(e,q)\) terms of this list, and
\[
  \sum_{i<q}k_i=\sum_{v<w} q_vq_w\,v_p\!\det(\ell_v,\ell_w).
\]
Here the determinant takes the two coefficient rows, and its valuation is unchanged by its sign. In particular the defect from full rational-rank image in \(C_e\bmod p^h\) is \(\sum_{i<\min(e,q)}\min(h,k_i)\). These statements concern integral lengths, not just ranks over residue fields.

**Proof.** Extend to the discrete valuation ring \(\mathbb Z_{(p)}[T]_{(p)}\), which preserves Smith valuations. The common determinant-one shear sending \((a_v,b_v)\) to \((a_v+b_vT,b_v)\) makes every first coefficient a unit. Write \(a,b,c,d\) for the entries of a frame after this change and set \(\tau=-b/a\). The chart applied to a dehomogenized polynomial \(f\) of degree less than \(e\) is
\[
 (a-cs)^{e-1}f\!\left(\tau+\frac{s}{a(a-cs)}\right).
\]
Thus its first \(q_v\) coefficients differ from the Hasse jet at \(\tau_v\) by a triangular invertible change in that block, with diagonal \(a^{e-1-2j}\). For \(e=q\), the monic Newton basis with entries
\[
 (t-\tau_v)^j\prod_{w<v}(t-\tau_w)^{q_w},\qquad 0\le j<q_v,
\]
gives a block triangular jet matrix of determinant, up to sign, \(\prod_{v<w}(\tau_w-\tau_v)^{q_vq_w}\). Since the \(a_v\) are units, this gives the stated valuation. For \(e>q\), monic division by \(\prod_v(t-\tau_v)^{q_v}\) splits off the extra integral kernel.

For the early degrees, diagonalize the same jet map \(J\) simultaneously in the degree filtration. Start with \(f_0=1\), whose jet is primitive when \(q>0\). Suppose the monic polynomials \(f_i\) of successive degrees have images \(p^{k_i}e_i\) in a target basis, for \(i\le j\), with nondecreasing valuations. Multiplication by \(t\) acts integrally on the entire jet tuple (on the block at \(\tau_v\) it has diagonal \(\tau_v\) and subdiagonal \(1\)). Hence \(J(tf_j)\) is divisible by \(p^{k_j}\). Subtract integral multiples of the earlier \(f_i\) to clear their coordinates, then choose a primitive pivot in the unused target summand. Until degree \(q\) the resulting jet is nonzero by the determinant calculation. The next pivot valuation is at least \(k_j\), and the new polynomial is again monic. This one basis respects all initial degree spaces, proving the assertion. The case \(q=0\) is empty.

For example, for two frames with first rows \((1,0)\), \((1,-p^a)\) and multiplicities \((2,2)\), the valuations at \(e=3\) are \(0,0,r\), where \(r=\min(2a,a+v_p(2))\); at \(e=4\) the final valuation is \(4a-r\). Indeed, after clearing the first two unit rows, the degree-three matrix has entries \(p^{2a}\) and \(2p^a\) in the remaining column; the degree-four residual block has determinant \(p^{4a}\). This also illustrates why formal collision in residue cannot recover the complete valuation list. When first rows collide modulo \(p\), the official residue-frame error has no admitted frame there; it is not the valued length computed above. No nonsplit comparison is asserted.

The reductions, node and tangent statements here use genuine source declarations. The larger rational abc consumer also requires moving translates and auxiliary test flags, which are not proved to share these partitions, as well as other uniform estimates. Consequently this is not a proof of the whole constant-2000 package or of the auxiliary existence theorem M12451. The mathematical source audit was independently checked; it is not a new Lean kernel replay.
