# The inherited least-real section after the intrinsic CP139 repair

The intrinsic output repair for the actual CP139 positive triangle permits the inherited least-real section at \(2\), compatibly at all depths. It does **not** make that section locally integral at every prime: the failure is at \(3\), on old primitive images in the two- and three-positive sectors. On the full repaired integral output of the one fixed coefficient copy, the maximal sublattice on which the least-real section is integral has quotient \((\mathbb Z/9)^2\oplus(\mathbb Z/3)^4\). Neither the old ordinary image nor its arbitrary integral splitting loses these targets.

## 1. The actual source metric and named blocks

Use the actual CP139 \(L=2\) positive parity edges \(12,13,23\), with site \(4\) kept and one fixed original coefficient-spectator coordinate, exactly as in the [intrinsic cap repair][repair]. Let \(X\) be the external direct sum of the three named raw edge sources, \(\alpha:X\to Y\) their sum in the sixteen-axis bit target, and \(I=\alpha(X)\) the true integral image before saturation. Keep the existing two critical reads \(s_b\), \(b=0,1\), and the actual repaired output \(I/p^h I\), not the raw ambient image at \(2\).

Use the [declared CP139 bit-word dot product][dot], previously used on this exact triangle with site \(4\) kept in [the marked gauge control, §4][control]. On the three actual summands of \(X\) use the restrictions of that form and their Hilbert external direct sum. This is the ordinary source norm from those three included metric spaces, not a dot product that declares every raw generator unit. On the fixed spectator coordinate, any common tensor factor of its squared length scales all energies by the same positive constant, so it has no effect on a minimizing section. No coefficient-copy amplifications, cross-edge metric parameters, or C7 placement prices enter this calculation.

For a fixed bit \(b\) at site \(4\), let \(k\) count the positive bits among \(1,2,3\). The [actual word columns][atlas] in one named edge are the high/high singleton words and the pair sums in the mixed fiber. Any two different such columns **in that edge** have disjoint support in its bit-word basis. Thus each raw singleton has squared norm \(1\), each raw pair has squared norm \(2\), and the raw source Gram is diagonal in the original names after the one common spectator factor. Different edges are separate source summands even if their outputs agree. The two \(b\) slices and the four \(k\) sectors are orthogonal; this follows from their literal supports, not from a Smith basis.

Write \(L_{\mathbb R}(u)\) for the unique least squared source norm lift under \(\alpha\) of the real vector \(u\). We determine it on each original block. There is no source at \(k=0\). At \(k=1\) the three pair columns are independent over \(\mathbb R\), so the real lift is the original unique tuple \(x_{12}=s_b-u_3,\ x_{13}=s_b-u_2,\ x_{23}=s_b-u_1\). These are integral formulas on the repaired intrinsic coordinates; no division by \(2\) is used on an ambient residue. At \(k=3\) the three distinct named singleton offers all have the same output \(t\), and their real least lift is \((t/3,t/3,t/3)\).

## 2. The actual middle-sector calculation

Write the three target rows at \(k=2\) in order \(12,13,23\) as coordinates \(u_1,u_2,u_3\) of their literal two-positive words. Their ordinary singleton columns are the high/high generators on edges \(12,13,23\), respectively. The other three raw columns are pair sums: edge \(12\) gives the sum of rows \(13,23\), edge \(13\) the sum of rows \(12,23\), and edge \(23\) the sum of rows \(12,13\). If the pair columns are written in row-pair order \(12,13,23\) relative to these three **row indices**, their incidence is a three-by-three matrix \(M\) with columns \(e_i+e_j\), \(i<j\). This notation does not exchange the physical edge names.

Thus the synthesis is \(A=[I_3\mid M]\), with true source Gram \(G=\operatorname{diag}(I_3,2I_3)\). The normal equations give the least lift
\[
 G^{-1}A^t(AG^{-1}A^t)^{-1}u,\qquad
 AG^{-1}A^t=\frac{3I_3+J_3}{2},
\]
where \(J_3\) is the all-one matrix. Since \(((3I_3+J_3)/2)^{-1}=(2/3)I_3-(1/9)J_3\), if \(s=u_1+u_2+u_3\), the actual singleton and pair coefficients are
\[
     a_i=\frac{6u_i-s}{9},\qquad
     b_{ij}=\frac{3(u_i+u_j)-s}{9}.                                  \tag{1}
\]
In particular \(2b_{ij}=a_i+a_j\). As a kernel-side check, the old three relations “pair minus its two actual singleton columns” have Gram \(3I_3+J_3\). Its determinant has a factor \(2\), but the actual right side of the normal equations yields (1), with no dyadic denominator. This illustrates why inspecting a generic kernel Gram index does not by itself identify the obstruction for this particular section.

The same old primitive singleton output \(u=(1,0,0)\), with zero in the other blocks, has normal coefficients \((5,-1,-1)/9\) on the singleton names and \((2,2,-1)/9\) on the respective pair names. Its exact required denominator at \(3\) is \(9\), although it has an actual ordinary unit lift. On the old \(k=3\) unit output the required denominator is \(3\). Taking the opposite singleton target in the other bit-\(4\) slice does not cancel the first witness: the two lifts are separate on the two original source slices. These are failures of integrality for the actual least-real lift, not failures to lift by some ordinary source vector.

## 3. Exact domain and independence from the dyadic carry

At \(3\), the pair conditions in (1) follow from singleton integrality since \(2\) is a unit. The singleton conditions are equivalent to
\[
  u_1\equiv u_2\equiv u_3\equiv c\pmod3,\qquad
  u_1+u_2+u_3\equiv 6c\pmod9.                                      \tag{2}
\]
The right-hand side is independent of the representative of \(c\bmod3\). In fact subtracting any two singleton numerators forces the first conditions, and then one numerator is enough for the final condition. Conversely (2) makes all three singleton numerators divisible by \(9\), hence all six coefficients are \(3\)-local. Equivalently the domain is the kernel of \(u\mapsto(u_2-u_1\bmod3,\ u_2+u_3-5u_1\bmod9)\). This map is onto: \(e_2\) and \(e_3\) map to \((1,1)\) and \((0,1)\). Hence the relative \(k=2\) quotient is \(\mathbb Z/3\oplus\mathbb Z/9\). The \(k=3\) condition is simply \(t\equiv0\pmod3\).

All coefficients are local-integral away from \(3\) on the full integral intrinsic output \(I\). Indeed \(k=1\) uses the unchanged integral \(s_b\) formulas and \(k=2,3\) have only odd \(3\)-power denominators; the pair formula must be used directly at \(2\) rather than dividing a reduced singleton sum by \(2\). At \(p=2\), particularly, the actual least-real section defines a \(\mathbb Z_{(2)}\)-linear splitting of \(I\otimes\mathbb Z_{(2)}\) into the local source and hence gives cap-compatible right inverses on \(I/2^h I\) under actual reduction. It can replace the arbitrary singleton splitting in the repaired product with the **same** stable integral kernel factor at \(2\). This does not identify \(I/2^h I\) with the old ambient image or rederive the intrinsic carry count.

Combining the two original bit-\(4\) slices gives the maximal global integral domain \(I_{\min}=\{u\in I:L_{\mathbb R}(u)\in X\}\), characterized by (2) on each \(k=2\) block and divisibility by \(3\) on each \(k=3\) block. It has index \(3^8\) in \(I\) and
\[
    I/I_{\min}\simeq(\mathbb Z/9)^2\oplus(\mathbb Z/3)^4 .
\]
Equivalently the loss of the reduction of this particular domain inside \(I/3^h I\) has length \(2\min(h,2)+4\min(h,1)\). This is an ordinary reduction of the maximal least-section domain; the original true integral raw image remains unchanged. The result uses one fixed bit-dot direct sum, not an assertion that the integral cap repair determines a metric or that C7 charges measure Euclidean lift cost. In particular no positive real cost separation over the dense \(p\)-local lifts is asserted.

The standalone exact replay reconstructs all physical word columns, checks all named Gram entries, solves the full normal equations on the fourteen actual intrinsic basis outputs, and checks the full residue criterion and group-size certificate at \(3\). All formulas retain both original bit-\(4\) slices on the stated one fixed coefficient copy.

[atlas]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/63fc0dd8ca7c7db86e36ea0a1acf5a5a4e9034d7/research/intrinsic-comparison/cyclotomic-balanced-bit-atlas.md#L47-L59
[dot]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/63fc0dd8ca7c7db86e36ea0a1acf5a5a4e9034d7/research/intrinsic-comparison/marked-root-forms-incidence-and-relative-square.md#L13-L17
[control]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/63fc0dd8ca7c7db86e36ea0a1acf5a5a4e9034d7/research/intrinsic-comparison/marked-gauge-height-obstruction.md#L41-L49
[repair]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/63fc0dd8ca7c7db86e36ea0a1acf5a5a4e9034d7/research/foundations-bridges/minimal-intrinsic-cap-repair-for-the-cp139-pull.md#L5-L27

[Standalone exact checker](../../computations/support/the-inherited-least-real-section-after-the-cp139-repair.py) · [Expected output](../../computations/support/the-inherited-least-real-section-after-the-cp139-repair-output.txt). Independent exact controls reconstruct the 24 original columns, solve the full rational section on the 14 named intrinsic basis elements, and exhaust the 729 residue classes in the three-coordinate block modulo nine. The proof uses the fixed declared bit-dot external metric only.
