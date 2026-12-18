# Both split orientations on all three edges of a literal physical-bit star

This extends the [two-adjacent-edge chart](two-orientations-literal-adjacent.md) to the entire three-edge star on \(xy,xz,xw\), keeping both split coordinates and both biases on every edge. It preserves each physical bit grade on every row; the flags that change are the named quarter singletons. All their independent coordinate-bit carries and all bit joints are covered. The proof uses **two** common-coordinate populations: a small one does not change any own-edge singleton covariance and specifically repairs the disjoint *adjacent-edge* comparisons; a second controls own-edge covariances. Here “disjoint adjacent” means opposite common-bit values, not edges with disjoint sites.

## Certified parameters

Retain \(p=1-\frac38\log _2 3\), \(\Delta=p(5p-2)\), and the notation of the adjacent chart. Let \(s=.0048,\ t=.0186,\ v=.0304\) be exact rationals and take \(a,b,c>0\). Set
\[
\begin{split}
 q&=sa+tb,\\
 G&=6(sa^2+tb^2)-16q^2,\qquad W=G+6vc^2-16v^2c^2,\\
 A&=2p+3a-8q,\quad B=2p+3b-8q,\quad C=2p+(3-8v)c,\\
 X&=tB^2,\quad Y=vC^2,\quad P=(2sA^2+tB^2)/3 .
\end{split}
\]
Use the solution in the radius-\(10^{-6}\) box about \((.11967442,.24339374,.13150497)\) of
\[
              X=Y=2\Delta+2W,\qquad P=\Delta+G.
\]
The [standalone checker](../../computations/check_two_orientations_literal_three_star.py) proves existence by a rational contraction, using the exact entropy interval, with derivative bound \(1/100\) and center movement \(<10^{-7}\). It certifies the actual positive rank-order lane \(0<A,B,C<8p\) and \(f^2=2p-4p^2-W>0\).

## Physical ledger

Index the three edges by \(i=(x,y_i)\), with \(y_1,y_2,y_3=y,z,w\). The base ledger has 40,000 rows, 2,500 on each original physical word, with six scalar \(D\) axes, first the three \(D_{ix}\), then the three \(D_{iy_i}\). In each family of mass below, the count per source and per target kind is the mass times the base rank.

* Both common-coordinate families move \(x\) from \(-\) to \(+\) with all outer bits \(+\). On their two targets put the opposite vectors \(\pm 2r\) in the \(D_{ix}\)'s and zero in the other axes, where \(r=(+1,+1,+1)\) with one sign reversed. Rotate the minority index uniformly in each family; the source score is zero on all the axes. There are 192 triads of mass population \(s\) and 744 of population \(t\).
* For each outer coordinate \(y_i\), use its own family of mass \(v\), with \(D_{iy_i}=\pm2\) on the two targets and zero on source, all other axes zero. The source has all outer bits \(-\), and the target changes only \(y_i\) to \(+\). Keep \(x=+\) for the \(y,z\) families and \(x=-\) for the \(w\) family. The two \(x=+\) source families use a combined 2,432 rows of their physical cell, and each target family uses 2,432 rows in its own cell.
* The shared families have covariance \(-8(s+t)/3\) between each pair of distinct \(D_{ix}\) axes. Cancel it on the unused rows by placing \(8(s+t)n/3\) rows in opposite pairs of \(\pm(1,1,1,0,0,0)\), where \(n=40,000\). Then allocate \(n(1/4-32(s+t)/3)\) single-axis \(\pm1\) rows for each \(D_{ix}\) and \(n(1/4-8v)\) for each \(D_{iy_i}\); this gives variance \(1/4\) in every axis. Place opposite pairs within the same full physical cells and use zeros for the rest. The exact ledger checks all cell capacities, mean zero in each physical cell, and the full \(I_6/4\) covariance.

The collective scalar \(E_i\) uses source/target scores \(2a,-a,-a\) and \(2b,-b,-b\) on the two common populations, and \(2c,-c,-c\) on its own outer family. It has raw score zero elsewhere. Add \(4qB_x+4vc B_{y_i}\); then all bits and all six \(D\)'s pair zero with \(E_i\). The \(E_i\) have variance \(W\) and pairwise covariance \(G\), since different outer families are disjoint and only the common bit projection overlaps. Use independent scalar unit sign fills \(F_i\); thus the full displayed rank is \(8n\). Both split orientations are the original \(N\pm D\) formulas, with centers \(B_x+B_{y_i}/2\) and \(B_{y_i}+B_x/2\), and the same raw singleton formula as in the adjacent chart:
\[
    U_i^{\sigma,\tau,\mathrm{raw}}
    =p(B_x+B_{y_i})+2p(\sigma D_{ix}+\tau D_{iy_i})+E_i+\sigma\tau f F_i.
\]

## Shear selections and exact comparisons

On each triad for a moved coordinate, use the original elementary shear \(j\mapsto j+i_{\rm low}\), with high and low defined by its own signed \(D\) term. The shared-triad target orientation of \(U_i^{\sigma,\tau}\) is \(\sigma r_i\); on its private outer packets it is \(\tau\). The two target grades differ by \(8p\), with source-minus-low gap \(A,B,C\) in the common \(s\), common \(t\), and private \(v\) families, respectively.

* In the common family \(s\), shear **all four** singleton marks of the minority edge and none of the majority edges. Within an edge no pair loses a comparison. For different edges, same-\(x\) orientations either disagree or have equal shear status. At opposite \(x\) sign the pair has the same orientation and unequal statuses exactly when one edge is the minority, giving loss \(2sA^2/3\).
* In the common family \(t\), distribute equally, for every minority index, all eight choices of \((r'_1,r'_2,r'_3)\in\{\pm1\}^3\). Shear only the label with \(\tau=r'_i\) in each fixed-\(\sigma\) group of edge \(i\). There are 31 triads per joint choice. Own same-\(\sigma\) distinct pairs therefore lose \(tB^2\). For any cross-edge pair, statuses differ on half the selector choices. The chance of matching orientations is \(1/3\) at equal \(\sigma\) and \(2/3\) at opposite \(\sigma\), giving losses \(tB^2/6\) and \(tB^2/3\), respectively.
* For an outer-private packet shear \(\sigma=+\) in each \(\tau\)-group of that edge, so own same-\(\tau\) distinct pairs lose \(vC^2\). Each other bare edge singleton is constant on this three-row block and its carry can only raise a target grade relative to the source. Thus those comparisons are unchanged.

Every applied shear preserves the relevant split grades and all bit grades as filtrations, exactly as in the two-edge proof: the moving bit rises, its other bit is fixed, and the only nonzero change in a split residual has absolute value 2 where the center rises by 2. In the *other* split orientation the coefficient of the moved bit is \(1/2\) and the residual is constant there. Every actual independent spectator bit is constant on the tested singleton's own triads, so carries literally add its unchanged grade. For cross-edge comparisons on a private triad they may add a nonnegative jump; this preserves the same raw comparison. In particular the shear correction table holds identically for all carried labels. In the common population the local permutations and unit pivots are the same checked rank-three permutations as in the adjacent proof, independently of the sign pattern. The \(s\) and \(t\) selector-frequency formulas are independently checked on every ordered pair of the twelve singleton names.

Then every unequal same-edge singleton pair has covariance \(K=2p-4p^2\), since both possible one-sign-change losses \(X,Y\) equal \(2\Delta+2W\), and the double-change pair has no loss. Different edges at opposite \(\sigma\) also pair by \(K\), because their raw value \(p^2+G\) loses exactly \(P=\Delta+G\). At the same \(\sigma\) the value is the uniform \(M=p^2+G-tB^2/6\). Each single-axis or split comparison is unchanged from its raw score and in particular all intended fine and merged comparisons in *both* orientations hold.

The exact table census verifies all **111** marks, 6,216 unordered pairs, and 229 contingency classes with zero conflicts, including 1,229 comparable and 145 independent checks. Every comparison uses the same physical sixteen-letter table and named bit cuts. The result is finite and all-prime for these marked rank packets. It does not include standalone parities or their carries, arbitrary alphabet change, disjoint edge sites in the *same* chart (the adjacent note supplies a separate matching), or all six edges.

## Direct native consequence

The moved-bit argument in the adjacent chart now tests all four sites in the unshifted homogeneous root lift: each site has a family with strictly positive same-orientation loss that disappears for positive slope and a singleton–bit cut that gains rank for negative slope. For \(x\) the smoothing family supplies these packet comparisons and charge mass \(t\); for each outer site its corresponding private family supplies mass \(v\). Thus all actual marks retain the stated residue ranks only if all four slopes are zero in that fixed comparable root frame. The same two sign-sensitive packet Smith factors \(R_N/(z^{\max(0,\pm t_k)})\) give normalized base-depth-one charge
\(\log(\ell)[t|t_x|+v(|t_y|+|t_z|+|t_w|)]/N\); here the first \(t\) denotes the population mass. This is neither an obstruction to other native lifts nor a full precision/price theorem.
