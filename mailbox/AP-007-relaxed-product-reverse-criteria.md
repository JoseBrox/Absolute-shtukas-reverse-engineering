# AP-007 · Reverse criteria for relaxed products

Three certificates for the open reverse in [j21 §18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2676-L2765). They use the actual disjoint product representatives and keep the weighted physical index costs. They do not prove equality for arbitrary factors or exhibit strict loss.

Write $\phi(X)$ for j21’s minimum relaxed $f_0/h$ on the represented rank-completion class $X$. For finite-cost $A,B$, put
\[
  \Delta(A,B)=\rho(B)\phi(A)+\rho(A)\phi(B)-\phi(A\boxtimes B).
\]
The exact product identity on separate representatives gives $\Delta\ge0$, but does not restrict every competitor in the relaxed product to be a product representative. That is the distinction addressed below.

## Bounded-height scalar charts leave the defect unchanged

Let $C,D$ be full-column scalar charts over $K^\circ$ in the sense of j21: fixed arities, full columns, and the specified finite-stage entry heights and completion/inverse bounds $O(h)$. Use $C,D$ on their actual disjoint coordinate blocks. Then
\[
 (CA)\boxtimes(DB)=(C\otimes D)(A\boxtimes B)
\]
as the literal row/column system. For the reverse inclusion apply the two actual scalar left inverses on separate axes; taking combinations in one axis respects the other constraints. The two projection maps commute and each fixes the corresponding column/row system. Rank identities (compare through an intersection) give the same intertwining on the completion classes. The tensor chart still has fixed arity and bounded scaled height and is full-column.

Write $g(C,A)=\phi(CA)-\phi(A)$ for the signed cost correction supplied by j21’s [chart comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2676-L2743). The theorem computes that correction on any defining representative of the class, even though its statement concerns the relaxed minimum. Evaluate $g(C\otimes D,A\boxtimes B)$ on the original separated product representatives before and after the chart. The exact finite cost product gives
\[
  g(C\otimes D,A\boxtimes B)=\rho(B)g(C,A)+\rho(A)g(D,B).
\]
Consequently $\Delta(CA,DB)=\Delta(A,B)$, not just an upper bound for product competitors. This does not identify a superlinear-height chart with an admissible bounded chart.

For a concrete positive case, take two nonzero proper one-row Gaussian cuts of ranks $\alpha,\beta\in(0,1)$ on disjoint factors with fixed representatives. Their costs are bounded uniformly in $h$ (the single-row binary entropy bound), hence their relaxed costs are zero; nonnegativity and the product upper bound give zero relaxed cost for their product. Apply the primitive columns $(1,2^h)^t,(1,3^h)^t$. Their integral left inverses give no finite-place index, and their archimedean changes give costs $\alpha\log2,\beta\log3$. Both factors are nonordinary, of fractional rank and positive cost, yet the relaxed product is exactly $\alpha\beta(\log2+\log3)$ by the chart argument. The indicated scalar graph costs are not a proof of equality for all positive-cost factors.

## A fully visible complement on one factor

Suppose $B,B'$ are finite-cost named complements in their original $s$ rows in the completed rank lattice. They need not be exactly complementary at every finite stage. Retain the actual sum map $[1,1]$ on $B_h\oplus B_h'$. Choose integer physical caps $t_{v,h}$ with $\sum_v w_vt_{v,h}=O(h)$ and let $j$ be the limiting normalized weighted **actual capped addition index** (divide by $h$). The capped [rank-continuity and submodularity of j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2540-L2560) transfer this debit to arbitrary rank-near competitors, not just the chosen original representatives.

For a finite-cost $A$, the actual finite disjoint product with its primitive ray scales that same capped debit by $\rho(A_h)$: apply $1\otimes[1,1]$ and its **actual** image, as in [the one-leg image law](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ced540cac8e9d0f3466db02e7aa9fd5623c01649/research/foundations-rebuild/print/exact-products-on-the-original-gaussian-degree-family.tex#L957-L995). The generic meet/sum of the product subspaces are $0$ and $A^{\oplus s}$ in rank. Indeed the meet is the product with the actual factor meet, while the sum is included in the product with the factor sum; the rank identities force equality in the completion. Therefore the visible-debit inequality gives
\[
 \phi(A\boxtimes B)+\phi(A\boxtimes B')
 \ge s\phi(A)+\rho(A)j.
\]
Use additivity on the direct sum of the $s$ coordinate copies of $A$, and the product upper bound for the other factor, to conclude
\[
 \Delta(A,B)+\Delta(A,B')
 \le \rho(A)\,[\phi(B)+\phi(B')-j].
\]
In particular a fully priced named complement, with $j=\phi(B)+\phi(B')$, certifies equality on both legs for every finite-cost $A$. Neither the existence of the complement nor saturation of the visible index follows just from finite cost.

More generally, for a named pair let $W=B+B'$ and $K=B\cap B'$ in the rank lattice. The same application of one-leg index scaling and capped submodularity yields
\[
 \Delta(A,B)+\Delta(A,B')\le
 \Delta(A,W)+\Delta(A,K)+
 \rho(A)[\phi(B)+\phi(B')-\phi(W)-\phi(K)-j],
\]
provided all these costs are finite and $j$ uses the stated actual finite-stage addition index and budget. This is a defect transport bound, not a simultaneous two-axis capped product identity.

## Finite calibrated one-leg index trees

One can also certify equality without assuming a complementary partner. A finite tree on a factor is built from fixed-size integral maps $P_h$ at its nodes $X$, with total positive archimedean singular logarithms $o(h)$ and children represented by the actual stagewise kernel $K_h=X_h\cap\ker P_h$ in its input metric and the actual image $Y_h=P_hX_h$ in rank. A reduced torsion kernel is not substituted for $K_h$. At each node choose finitely supported integer physical caps $t_{v,h}$ of total weighted size $O(h)$, and let $j_X$ be the limiting weighted capped image index divided by $h$. This is a one-map debit. For a nested pair of representative subspaces, both the change of $t\rho(PX)$ and the change of the actual image length lie between zero and $t\,\Delta\rho(X)$; compare a nonnested pair through its intersection. Thus this debit descends to rank-equivalent representatives under the weighted cap budget. No control of the uncapped index at an arbitrary nearby representative is inferred.

The [source contraction and image/kernel estimate carried in j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a8e2d24ce1e0bcc9db31440ce49c433ba8be522/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L359-L368) gives
\[
 \phi(X)\ge\phi(K)+\phi(Y)+j_X .
\]
A sufficient calibration certificate on one defining original representative $A_h$ is $\lim f_0(A_h)/h\le\sum_X j_X+\sum_i\phi(A_i)$ with the leaf costs separately certified. The opposite inequality follows for all competing representatives by the node inequalities. More generally let its slack $s_A$ be the nonnegative difference between $\phi(A)$ and the sum of its node debits and leaf costs, and define $s_B$ likewise. Run the entire $A$-tree on the first leg of **any** rank-near product competitor, then run the $B$-tree on the second leg of each resulting first-factor leaf. The actual one-leg law gives the respective kernel/image classes, with the retained index scaled by the rank of the other factor before the step. Rank contraction transfers the classes to arbitrary competing representatives, and the capped continuity transfers the debit. No product ansatz for those competitors is used. Since ambient arities and the two trees are fixed, tensoring the archimedean bound by the other ambient arity still gives $o(h)$. Rank-nullity sums the leaf ranks to the original factor ranks, giving
\[
 \Delta(A,B)\le
 \rho(B)s_A+\rho(A)s_B+
             \sum_{\text{leaf pairs }(A_i,B_j)}\Delta(A_i,B_j).
\]
Thus calibrated trees and independently established leaf-pair reverse comparisons yield the reverse at the roots. Evaluate the successive maps with their own budgets. In particular this proof never adds two capped same-level indices on a common tensor and calls it an exact identity.

## Limits of the certificates

Vanishing rank defect by itself is not a bound on $f_0/h$ for individual representatives. For example, take one-row Gaussian cuts of rank $1/m$ and a primitive chart with column $(1,2^{m h_m})^t$ outside the bounded-height hypothesis. The exact finite added real cost divided by $h_m$ tends to $\log2$, yet the cut and transformed cut are both zero in the limiting rank class and have zero relaxed cost. This is a failure of representative-level control for that excluded chart, not strict loss in a relaxed product. The previously documented uncapped small-band index tails tell the same caution on the finite-place side.

The new statements are reverse **criteria** on checked bounded charts, visible complementary additions, or calibrated finite trees. The open problem is whether the original two arbitrary factors admit such controls, or whether one can find a strict loss with both factor minima independently pinned. No Lean replay is asserted.
