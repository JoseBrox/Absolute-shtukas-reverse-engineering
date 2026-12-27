# CP-397: two compatible paths whose joint gluing fails

Keep the already published [all-(2,1) CP-397 square](global-projected-word-metric.md) of determinant of absolute value 15, with the original [common-grade tied/zero stage](tag-mixed-global-grade-record.md). Use its 168 raw axes and their declared orthonormal metric, and keep the six ordered tags at every site. Every observation below is a union of literal two-positive pair-word cuts on that fixed source, not a reconstruction of the source after a deletion.

## What must be checked on an overlap

Let two observers of one fixed source have a common marked observation \(U\). Give every real observer its quotient of the same source norm. After fixing \(U\), subtract its unique minimum-norm lift; the residual reads act on the real kernel of \(U\) with the restricted form. If their joint real map is onto the product of the residual targets, the joint quotient equals the sum of the two residual quotients exactly when their cross covariance on that kernel is zero. Indeed the joint quotient form is the inverse of the block covariance, while the sum of the marginal forms is the inverse of its block diagonal. In the original targets this tests \(Q_{A\cup B}=Q_A+Q_B-Q_U\).

At a finite cap, fix any common record in the actual reduced image and subtract any one source lift of it. Exact arithmetic gluing holds for all matching local records precisely when the joint residual image on the **actual reduced kernel** of \(U\) is the product of its two residual images. This does not substitute the reduction of a saturated real kernel. The metric and arithmetic tests are separate, even when the sections from either side agree on the same common horizontal subdiagram.

## The two fixed paths

Write the original square target in physical order \(01,12,23,30\) as
\[
  Y=(2X_0+X_1,\ 2X_1+X_2,\ 2X_2+X_3,\ 2X_3+X_0),
\]
where each \(X_s\) is the aggregate of its six ordered tags. Take the connected paths
\[
 A=(01,12,23),\qquad B=(01,23,30),\qquad U=(01,23).
\]
The two paths literally share both displayed pair words; no labels are identified by an abstract change of basis. The original source has 24 source, 72 tied, 48 free, and 24 killed axes. Each source generator has squared length 4 per tag; an unobserved free coefficient can be zero. Thus the aggregate real source energy is \((2/3)\sum_s X_s^2\).

Fix \(a=Y_{01}\), \(b=Y_{23}\). The unique real minimizing source aggregate of \(U\) is
\[
  X_*=(2a,a,2b,b)/5,\qquad Q_U=2(a^2+b^2)/15.
\]
Both paths induce this same real quotient on the literal overlap. Put \(c=2(a+b)/5\), \(u=Y_{12}-c\), and \(v=Y_{30}-c\). On the common fibre write
\[
 X-X_*=(k,-2k,l,-2l),\qquad (u,v)=(-4k+l,k-4l).
\]
The inherited real energy of this difference is \(10(k^2+l^2)/3\). Accordingly the least-real extension of \(A\) uses \((k,l)=(-4,1)u/17\), and that of \(B\) uses \((k,l)=(1,-4)v/17\).

These are also actual arithmetic observer sections over \(R=\mathbf Z_{(3)}\) and its reductions modulo \(3^h\), because the denominators 5 and 17 are units there. They are induced by actual aggregate source formulas, and every aggregate value can be supplied on a fixed original ordered tag of its site. Both restrict through \(U\) to \(k=l=0\) with the same full marked output \(MX_*\). Thus they commute with the prime-depth maps and literally agree on the common horizontal subdiagram. The real metric here is the **observer quotient**; this does not assert that a full minimum raw vector obtained by equal splitting over six tags is integral at 3.

## Two exact failures of arbitrary gluing

At these caps, the joint residual is present exactly when \(4u+v\in3R\): substituting \(l=u+4k\) gives \(4u+v=-15k\). The individual residual images are full. The pre-frozen merged raw target \((2,1,2,2)\) has common \(U=(2,2)\); its \(A\) and \(B\) path records are both attained by actual integral sources, but the merged target does not lift modulo 3. Equivalently its original closing residue \(8Y_{01}-4Y_{12}+2Y_{23}-Y_{30}=14\) is nonzero modulo 3. This is a joint residue failure, not a nonzero second-cap obstruction after first-cap passage.

For the real forms the covariance on the actual inherited vertical metric is
\[
   \frac3{10}\begin{pmatrix}17&-8\\-8&17\end{pmatrix}.
\]
Thus the full conditional quotient and the proposed additive conditional quotient are respectively
\[
  Q_{A\cup B}-Q_U=\frac{2(17u^2+16uv+17v^2)}{135},
  \qquad
  Q_A+Q_B-2Q_U=\frac{10(u^2+v^2)}{51}.
\]
Their sharp conditional ratios are \(17/25\) and \(17/9\), attained at opposite and equal signed residuals. Both extrema occur on the pre-frozen actual integer lifts: \(X=(1,-2,-1,2)\) gives \(Y=(0,-5,0,5)\) with residual \((-5,5)\); \(X=(1,0,1,0)\) gives \(Y=(2,1,2,1)\) with residual \((-3/5,-3/5)\). On the first mark the full and proposed glued squared energies are \(20/3\) and \(500/51\). On the second they are \(4/3\) and \(308/255\), with gap \(32/255\). Hence neither agreeing overlap metric nor simultaneous local section determines an additive full metric, even on a jointly attained integer mark.

The [exact replay](../../computations/support/cp397-determinant-fifteen-overlap-gluing.js) reconstructs the original tagged columns and literal word unions, enumerates the square and both actual path images at \(3,9,27\), and verifies every local section at those caps. The [receipt](../../computations/support/cp397-determinant-fifteen-overlap-gluing-output.txt) also gives the two held energy checks from the original recurrence, independently of Gram inversion. This is a fixed-chart gluing test, not a universal metric claim or an identification of the original physical carrier with a separate model.

The [companion determinant-seven comparison](cp397-orthogonal-gluing-on-a-literal-overlap.md) includes one simultaneous positive glue and a control where the arithmetic still glues but the real norm does not.
