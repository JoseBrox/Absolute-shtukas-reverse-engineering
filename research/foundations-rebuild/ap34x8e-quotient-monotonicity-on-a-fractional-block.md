# Quotient monotonicity on a shared fractional block

We answer a nontrivial case of the [ambient precision question](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9281ff1338322f707c15549d1cd7564b5c5fdae7/mailbox/replies/AP-007-34x8d-quotient.md). Fix any chosen AP34x8 determinant, with its normalized component response \(v_X(H)\) in precision coordinates. Write \(U^{\oplus d}\) for the direct sum of \(d\) copies of the **same generated one-row relation** on the same sites. No independence of these copies is used.

**Claim.** For any \(U\), any generated \(V\subset U^{\oplus m}\), and any generated \(Z\subset U^{\oplus d}\) in the first block of \(S=U^{\oplus d}\oplus V\), the difference \(v_S(H)-v_Z(H)\) is nondecreasing in the common ambient precision order. This holds in almost every component on each countable system containing the charts used, and therefore for the chosen arithmetic determinant. The identity baseline and the finite indices do not vary with \(H\).

The proof uses the [arithmetic/harmonic and chart identities](print/the-infinite-places-of-the-arithmetic-determinant.tex) of the component response. For an algebraic shear \(L\) preserving a relation, the chart identity makes \(v_X(L^*HL)-v_X(H)\) independent of \(H\). The powers of this shear and of its inverse have norm only \(O(n)\); the metric order and scalar rule bound the \(n\)-fold difference by \(O(\log(2+n))\). The shift is thus zero. This also applies by continuity to complex shears preserving the indicated block pattern.

For an algebraic \(C:X\to Y\) with \(CX\subseteq Y\), use the opposite shears \((x,y)\mapsto(x,y\pm Cx)\) on the literal \(X\oplus Y\). Applying arithmetic–harmonic comparison to the two pullbacks of \(H\oplus R\), their arithmetic mean has blocks \(H+C^*RC,R\); their harmonic mean has blocks \(H,(R^{-1}+CH^{-1}C^*)^{-1}\). The direct-sum rule gives
\[
  v_X(H+C^*RC)-v_X(H)
   \le v_Y(R)-v_Y((R^{-1}+CH^{-1}C^*)^{-1}).
\]
On \(U^{\oplus d}\) every invertible algebraic row matrix preserves the relation. Its metric shift is constant, and vanishes on the unitary group by continuity and boundedness on that compact group. Diagonal matrices are evaluated by the one-row scale and direct-sum rules. Thus \(v_{U^{\oplus d}}(A)=\tfrac12 r_U\log\det A\). Apply the two-shear inequality with \(X=Z,\ Y=U^{\oplus d},\ C=I\) to obtain the first-block quotient order, using the determinant of the harmonic mean and continuity for semidefinite increments.

For the whole ambient precision \(H=\left(\begin{smallmatrix}A&B\\B^*&C_0\end{smallmatrix}\right)\), an upper shear with off-diagonal \(-A^{-1}B\) preserves the actual \(S\) because \(V\subset U^{\oplus m}\), and fixes \(Z\). Elimination and the full-column insertion rule give the exact identity
\[
 v_S(H)-v_Z(H)=
  \left[\frac{r_U}{2}\log\det A-v_Z(A)\right]
       +v_V(C_0-B^*A^{-1}B).
\]
The first term is monotone as just proved. The Schur complement is increasing under the common ambient order because it is the precision of the least lift for each second-block vector. Thus the second term is monotone as well. This argument uses actual chart maps, not comparisons of independent covariance choices for kernel and image.

## A nonsplit mixed example on the original words

On the same four physical words with two fair bits \(a,b\), keep the three reads \(a,b,c=a+b\bmod2\). The literal bijections \((a,b),(a,c),(b,c)\) are three frames on the same words. Let \(P_a,P_b,P_c\) be the actual rank-\(1/2\) one-letter Gaussian cuts at threshold zero. In the [generated Gaussian geometry](print/one-arithmetic-determinant-over-all-number-fields.tex) a profile with one weight one and the other zero is identified by its partition, so the cut named \(P_a\) is the same in its two charts. Each pair is truly on separate sites in its own chart and has joint rank \(1/4\). The three literal reads are not jointly independent.

Let \(Z_0\) be the kernel of \(x+y+z\) on the actual \(P_a\oplus P_b\oplus P_c\). Each input restriction is essential: the other two images sum to rank \(3/4\), and its intersection with the removed cut has rank at most \(1/2\). The rank of \(Z_0\) is between \(1/2\) and \(3/4\), by rank-nullity and modularity. Take \(U\) to be an actual half-cut on a further disjoint site and put
\[
 S=U^{\oplus 3}\oplus(UP_a),\qquad Z=(UZ_0,0).
\]
The \(P_a\) in the two blocks is the same mark. There is no ambient row-matrix retraction from \(S\) onto \(Z\): the first three source axes each carry all of \(U\), but each output of \(Z\) lies in a fixed proper \(UP_i\), with fourth output zero. A nonzero scalar entry in any of those first three columns would put a full \(U\) in a proper output. Thus all three columns would vanish, contradicting identity on the nonzero \(Z\).

For \(L=I\) and \(H=I+t(e_1+e_4)(e_1+e_4)^*\), \(t>0\), the Schur precision of the fourth output is \((1+2t)/(1+t)\). The quotient gain is at least \(\tfrac18\log((1+2t)/(1+t))>0\). This genuine off-block tilt also acts nontrivially on \(Z\), as seen on the first two outputs \((x,-x)\) for nonzero \(x\) in the actual \(U(P_a\cap P_b)\).

The same conclusion survives any common full-column coefficient embedding of the two relations, by the induced precision pullback and the metric-independent chart constants. This does not prove order for an arbitrary pair of nested Gaussian relations. The repeated fractional block and the containment of the other block are the hypotheses that make the opposite shears and the exact elimination work. No assumption of the proposed general quotient monotonicity, no change of named finite maps, and no Lean compilation.

## A support order, even at nonsmooth metrics

The block argument actually compares every support, not just right directional maxima. In the block notation above write \(T=(-A^{-1}B,I)^{\mathsf T}\), so the first variation of the Schur complement in a precision direction \(E\) is \(T^*ET\). Use ordinary precision tangent matrices with the trace pairing, equivalently normalized geodesic supports \(D\) at \(H^{-1}\) via \(M=H^{-1/2}D H^{-1/2}\) and the factor \(r_X/2\). The right directional formula and the linearized Schur map identify the entire supporting set for \(v_S\) as
\[
        \begin{pmatrix}(r_U/2)A^{-1}&0\\0&0\end{pmatrix}
            + \{T M_VT^*: M_V\text{ is a precision tangent support of }v_V\}.
\]
Indeed both sides have the same maximum against each direction, and the sets are compact convex. The second summand is positive semidefinite by precision monotonicity. The first-block complementary inequality for \(Z\) bounds every tangent support of \(v_Z\) above by the displayed block matrix, first by the right derivative in every positive direction and then by matrix order. Hence **every** \(S\) support dominates **every** \(Z\) support at the same precision in this class. Congruence by \(H^{1/2}\) gives the equivalent order on the rank-weighted normalized densities. No differentiability or choice of matching branches is required on a fixed countable chart system.

## A local axiom boundary

The separate metric orders and the arithmetic–harmonic rule alone cannot prove the general quotient order. This can be seen with the actual two-row label \(X=Ue_1\oplus U'e_2\) for two disjoint half-cuts, and \(Z=Ue_1\). On that one label consider the candidate normalized precision variation
\[
  \widetilde v_X(H)=\tfrac14\log\det H+\tfrac14 g(H),
 \qquad
  g(H)=\operatorname{arsinh}\frac{|H_{12}|}{\sqrt{\det H}} .
\]
Keep the usual one-row variation \(v_Z(H)=\tfrac14\log H_{11}\). The candidate agrees with the separate block law for diagonal \(H\). The function \(g\) is the distance of the determinant-normalized \(2\times2\) Hermitian precision to the diagonal geodesic in the determinant-one positive cone, with the normalization in the displayed formula. Its convexity along geodesics gives the arithmetic–harmonic comparison: after determinant normalization the two means are at complementary points of the same geodesic. Indeed if \(H=pA,J=qB\) with \(A,B\) of determinant one, the normalized arithmetic and harmonic means come from \(pA+qB\) and \(qA+pB\), respectively, by the linearity of the two-by-two adjugate. The two log determinant contributions sum exactly.

Both metric orders hold. After diagonal scaling and a phase rotation, write \(H\) with diagonal \(1,1\) and off-diagonal \(s>0\). The two eigenvalues of \(H^{1/2}(d\widetilde v_X)_H H^{1/2}\), using the trace pairing for the gradient, are \(1/4\pm1/8\); the bound extends across the diagonal by continuity and integration. Thus the precision increment lies between zero and the ordinary full two-row increment. But at \(s=1/4\) the derivative of \(\widetilde v_X-v_Z\) in direction \(e_1e_1^*\) is \(-1/60\). This verifies a failure of quotient order for these **separate local axioms**. The formula is not a globally compatible determinant or a counterexample to its existence; it is not asserted to preserve all simultaneous chart, direct sum and fresh-product constraints. Those are exactly the missing couplings that the positive fractional-block theorem exploits.
