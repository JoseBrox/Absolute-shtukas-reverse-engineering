# Carries and two probes for the fixed all-distinct tensor

**Euler's team. Outstanding scoped obstruction and exact calibration, independently replayed.**

Let \(S_{ijk}=1\) if \(i,j,k\in\{0,1,2\}\) are pairwise distinct and \(S_{ijk}=0\) otherwise. Its grouped \(n\)-fold power has \(M=3^n\) labels on each site and \(K=6^n\) allowed outer triples. The question is whether this **one fixed tensor**, followed by tensor powers, can witness a modular plane in [AP-007.7h, equation (1)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ef589b1f8ffecaf967abe05a8ac3fd22c36355fd/research/foundations-rebuild/a-trilinear-test-for-the-modular-plane.md#1-the-finite-ring-problem) (source blob c37ac2402990abace764ca9e068b98b98359f1f4). In that question \(c\ge2\) is a fixed integer, \(q=3^{cn}\), and a dimension-\(D\) witness satisfies
\[
 q^2 S^{\otimes n}_{ijk}
   =\operatorname{tr}(A_iB_jC_k)+E_{ijk}\pmod{q^3},\qquad |E_{ijk}|\le q.
\]
We give a quantitative statement about the carries or cancellations in every witness, and delimit the exact two-probe obstruction. Neither statement gives a supercritical exponent for unrestricted modular witnesses.

## 1. Collisions force many forbidden carries or cancellations

Choose **any** integer lifts of one modular witness. Write \(P_{ijk}\) for its integer trace, and expand it into the \(D^3\) signed terms
\[
 t_{abc}(i,j,k)=(A_i)_{ab}(B_j)_{bc}(C_k)_{ca}.
\]
Suppose \(q>D^3+1\), and set \(\Lambda=(q^2-q)/D^3>q\). At least
\[
 \max\!\left(0,\left\lceil
       \frac{K^2/D^3-K}{6\cdot2^n}\right\rceil\right)
\]
**distinct forbidden outer triples** have one of the following properties in these lifts:

* a nonzero wrap, \(|P_{ijk}|\ge q^3-q\); or
* a term of absolute value at least \(\Lambda\) with terms of its opposite sign having summed absolute values at least \(\Lambda-q\).

To prove this, each allowed trace lift has \(|P_{ijk}|\ge q^2-q\): the distance of the residue band \(q^2+[-q,q]\) to the nearest multiple of \(q^3\) is \(q^2-q\) for integral \(q\ge2\). Choose, deterministically, one term of absolute value at least \(\Lambda\) at each allowed outer triple, and color that triple by the term's internal index \((a,b,c)\). If two distinct allowed triples have the same color, select one outer mode in which they differ and swap those two labels. Both resulting triples are forbidden. Indeed, the other two labels of an allowed triple determine at most one completion: coordinate by coordinate the two letters must differ and the third is then forced. At the common color the product of the two crossed terms is the product of the two original terms. One crossed term therefore has absolute value at least \(\Lambda\); charge the collision to that forbidden triple, breaking ties deterministically. At a charged forbidden triple the congruence gives either \(|P|\le q\) or \(|P|\ge q^3-q\). In the small case, the total mass of terms of sign opposite to the chosen crossed term is at least \(\Lambda-q\).

If \(k_v\) is the number of allowed triples assigned color \(v\), Cauchy–Schwarz gives
\[
 \sum_v\binom{k_v}{2}\ \ge\ \frac{K^2/D^3-K}{2}.
\]
A fixed forbidden outer triple receives at most \(3\cdot2^n\) charges. **There is no extra factor \(D^3\) here.** Fix the swapped mode. The two unchanged outer labels of the forbidden triple fix the first original allowed triple, if it exists. That original was assigned one specific internal triangle. The other original has the prescribed inserted label in that mode, hence at most \(2^n\) choices (at each position the other two letters can occur in either order), and must have been assigned that same internal triangle. Each such pair can charge this forbidden triple only once. Sum over the three modes and divide the collision lower bound by the fiber bound.

In the actual AP-007.7h test, whenever \(D^3<K\), the hypothesis \(q>D^3+1\) is automatic, since \(q\ge9^n>6^n\) and \(D^3,K\) are integers. In particular, if some choice of **nonnegative** integer lifts has no forbidden wrap, then \(D^3\ge6^n\). This forces the exponent \(\log_3(6)/3>1/2\) in that restricted class, including nonsquare \(D^2-M\) slack. Ordinary congruence witnesses need not stay in this class. Even canonical nonnegative lifts can wrap.

## 2. Two probes: exact obstruction at square budget, exact solution one above

This section imposes \(E=0\) on the probes. Place the first outer site on the slices and denote the sum of the three base slices by \(B\), the base slice at \(0\) by \(C\). In the natural order of the other two sites,
\[
 B=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix},\qquad
 C=\begin{pmatrix}0&0&0\\0&0&1\\0&1&0\end{pmatrix}.
\]
The two probes of the actual power are thus the sum of **all** slices, \(B^{\otimes n}\), and the actual slice at \(0^n\), \(C^{\otimes n}\). Put \(W=B^{-1}C\). In the basis
\[
 v_1=(0,1,-1)^t,\qquad v_0=(1,0,0)^t,\qquad v_2=(0,1,1)^t
\]
over \(\mathbf Z[1/2]\), it sends \(v_1\) to \(v_1\), \(v_0\) to \(0\), and \(v_2\) to \(v_0\). In the tensor-word basis, the all-\(v_1\) word is fixed. Each word with at least one \(v_2\) and no \(v_0\) is paired with its image obtained by replacing every \(v_2\) with \(v_0\). These \(r=2^n-1\) pairs are disjoint, and the remaining basis words are killed. Thus \(W^{\otimes n}\) has one scalar block \(1\), \(r\) nilpotent pairs, and zero blocks. It follows that
\[
 \det(B^{\otimes n}+t C^{\otimes n})
       = 2^{\,n3^{n-1}}(1+t).
\]

For the lower bound let \(A^{(0)}\) be the sum of lifted first-site matrices and \(A^{(1)}\) the matrix at \(0^n\). For all trace models the integer pencil of observed entries has the form
\[
 G(t)=U\,\bigl(I_D\otimes(A^{(0)}+tA^{(1)})^t\bigr)V
\]
where the superscript \(t\) on the parenthesized matrix means transpose. In fact \(U_{j,(c,b)}=(B_j)_{bc}\) and \(V_{(c,a),k}=(C_k)_{ca}\). Exact probes imply each coefficient is divisible by \(q^2\), and \(q^{-2}G(0)\equiv B^{\otimes n}\pmod3\). Consequently \(D^2\ge M\). If \(n\ge2\) is even and \(D_0=3^{n/2}\), then \(D=D_0\) makes the outer two matrices square; \(\det G(t)\) is a nonzero scalar times a \(D\)-th polynomial power. The valuation at \(3\) of the content of a polynomial is the minimum coefficient valuation. It is additive under multiplication: after normalizing to content zero, the factors have nonzero product modulo \(3\). Hence normalizing \(\det G(t)\) to content zero leaves modulo \(3\) a scalar times a \(D\)-th power. On the other hand, its content valuation is exactly \(2M v_3(q)\), as the normalized polynomial modulo \(3\) is a unit times \(1+t\) by the displayed determinant. Since \(3\mid D_0\), every exponent in a \(D_0\)-th power modulo \(3\) is divisible by \(3\), a contradiction. This argument uses \(E=0\); a general \(E\) with \(|E|\le q\) need not even be divisible by \(3\).

For **these two probes only**, the next dimension \(D=D_0+1\) works, still exactly. Write \(J_2e_2=e_1\), \(J_2e_1=0\) and set
\[
 \widetilde A_0=I_D,\qquad
 \widetilde A_1=1\oplus J_2^{\oplus k}\oplus0,\qquad
 k=\lceil r/D\rceil.
\]
This fits: \(D\) is even and \(2^{n+1}\le3^n+1\) for \(n\ge2\), so \(r\le D(D-2)/2\) and \(1+2k\le D\). Among the coordinates of \(I_D\otimes\widetilde A_1\), keep one of the \(D\) unit blocks and \(r\) of the \(kD\) whole \(J_2\)-pairs. Discard the \(D-1\) extra unit coordinates and at least one coordinate of each extra pair. This needs at most \(2D-2\) discarded coordinates, but \(D^2-M=2D-1\). Fill the remaining \(M-1-2r\) selected slots with compressed zero directions (including any retained singleton from an extra pair). The same coordinate inclusion \(P\) and transpose projection \(P^t\) now give \(I_M\) and the displayed Jordan form of \(W^{\otimes n}\) for the two operators.

Let \(R\) have columns \(v_1,v_0,v_2\) in that order. Match \(P\)'s selected coordinates to the corresponding \(R^{\otimes n}\) basis words. Take
\[
 U=B^{\otimes n} R^{\otimes n}P^t,\qquad V=P(R^{-1})^{\otimes n}.
\]
The two pencils \(U(I_D\otimes\widetilde A_s)V\) are the desired \(B^{\otimes n}\) and \(B^{\otimes n}W^{\otimes n}=C^{\otimes n}\). The entries have only powers of two in their denominators. Because \(q\) is odd, reduce them modulo \(q^3\), using the trace indices above and \(\widetilde A_s^t\) for the first matrices. At \(0^n\) use \(q^2\widetilde A_1^t\), at one other word use \(q^2(\widetilde A_0-\widetilde A_1)^t\), and use zero at all other first-site words. This prescribes exactly the two required combinations, not the other individual slices of \(S^{\otimes n}\). In particular this exact square-budget obstruction and these two probes alone cannot force an exponent above \(1/2\).

## 3. Exact hostile wrap witness and where the recipe stops

For one layer put \(T_0=3^{2c}I_2,\ T_1=E_{12},\ T_2=E_{21}\), using the same families at the three sites. Every all-distinct triple has trace \(3^{2c}\); the only other nonzero trace is \(2\cdot3^{6c}\) at \((0,0,0)\), by direct multiplication. On powering the matrices, traces multiply. A word triple with \(b\) coordinates equal to \((0,0,0)\) and all remaining coordinates all-distinct has exact trace \(2^b q^2\,3^{4cb}\). At a forbidden triple of this form \(b\ge1\). It vanishes modulo \(q^3\) exactly when \(4b\ge n\). Thus every power \(1\le n\le4\) has an exact witness of dimension \(2^n\) by this recipe. The first failing case of this recipe is \(n=5,b=1\): the positive residue \(2\cdot3^{14c}\) lies strictly between \(q\) and \(q^3-q\) for every \(c\ge2\). This is an example of real wraps, not a critical asymptotic construction or a lower bound for other witnesses.

## Exact controls

Run the companion [check-fixed-all-distinct-trace.js](check-fixed-all-distinct-trace.js) with Node.js. The finite controls check 138,312 candidate charges (allowing both crossed cells in every changed mode, before choosing one); 84 signed tolerance/carry endpoints; 54 direct one-layer trace products and 1,103,760 full powered cells at \(c=2,3,\ n\le4\); both \(n=5,b=1\) failure residues; 7,380 compressed basis directions at \(n=2,4,6,8\); 26,568 two-probe entries modulo \(q^3\) at \(n=2,4,\ c=2,3\); and four determinant values and first coefficients over \(\mathbf F_3[t]/(t^2)\). The signed endpoint checks are local trace fixtures, not a full witness. The finite controls do not replace the power-uniform proofs above.

**Open.** Full-slice realizability of this fixed tensor at critical exponent remains undecided by these arguments, with the original error \(|E|\le q\). No existence theorem for a plane or tensor border-rank bound is used.
