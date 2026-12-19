# Finite arithmetic controls and an unbounded generated-word obstruction

This note distinguishes two arithmetic statements on the [balanced integral product](sixteen-letter-balanced-product.md). A fixed scalar map on basic marked cuts has uniform estimates over the rational discrete grids. By contrast, even words formed only by sums and intersections of the positive cuts can have unbounded index. Both statements concern the same integral carrier.

## Fixed maps on the native positive product lists

Fix an integer matrix $B=(b_{ij})$ with $m$ output rows and $n$ inputs. In a covered list (one triangle with two independent spectators, or two complementary triangles), let input $j$ range over a basic positive cut or an intersection of such cuts, including the intrinsic discrete-quotient cuts on the chosen rational grid. Consider the actual map
\[
  \bigoplus_j I_j\ \longrightarrow\ L^m,\qquad
  (x_j)_j\longmapsto(\sum_j b_{ij}x_j)_i .
\]
In each primitive product cell choose standard bases for the planes with three lines and their tensor products. Each input is then one of a fixed finite set of marked subspaces: a coordinate span, a unit line in one plane, or a product of such cuts between independent factors. The grid cuts only select whole type cells. Consequently the restriction of the map is an integral matrix in a finite menu $\mathcal M_B$, independent of the rational thresholds, the number of replica copies, and the padding. This is a decomposition of the map itself, not just of its source and target dimensions.

For an element $M\in\mathcal M_B$ with nonzero Smith entries $d_1,\dots,d_r$, the image length modulo $p^a$ is
\[
   \sum_{i=1}^r (a-\operatorname{ord}_p d_i)_+ .
\]
In particular the loss from $ar$ is at most $\sum_i\operatorname{ord}_p d_i$. Put $c_p=\max_{M\in\mathcal M_B}\operatorname{ord}_p(\prod_i d_i)$, with empty product one. Then only finitely many $c_p$ are nonzero and the normalized sum of losses weighted by $\log p$ is bounded by $\sum_p c_p\log p$. This also bounds the loss if the grid cut selections vary from one prime to another while $B$ stays fixed. The same reasoning gives a bound for the normalized log covolumes in the finite real comparison: local primitive changes of basis and their inverses come from finitely many fixed block matrices, and the real line and product bases used by the maps are from a finite menu. The product and replica decompositions are direct sums, so after normalization the bounds do not grow with multiplicities. This is not a degree theory for unrestricted generated expressions.

In the special case of a one-row inclusion sum, with each nonzero coefficient $+1$ or $-1$, the image is saturated. On a product of two marked planes its elementary columns are chosen from the nine vectors
\[
 \{e_1,e_2,e_1+e_2\}\otimes\{e_1,e_2,e_1+e_2\}.
\]
All square minors of this $4$-by-$9$ dictionary are $0,\pm1$, as checked by the [exact replay](../../computations/check_sixteen_letter_arithmetic_words.js). The smaller cells give the corresponding one-plane or scalar dictionaries. Column repetitions and signs do not alter this criterion. It applies to the stated basic inputs, not to arbitrary iterated sums and intersections used as inputs.

## An index $n$ from positive words for every integer $n\ge1$

Fix two complementary triangles and write $P_{ij}=A_i\cap B_j$ for the corresponding positive intersections. On a product of two marked planes take the usual basis $a,b,c,d$ so $P_{11}=\mathbf Za,\ P_{12}=\mathbf Zb,\ P_{21}=\mathbf Zc,\ P_{22}=\mathbf Zd$, and the third mark in each factor is the sum line. Put
\[
 \begin{split}
 X&=P_{11}+P_{12}=\langle a,b\rangle,\\
 Y&=P_{31}+P_{12}=\langle a+c,b\rangle,\\
 D&=(P_{33}+P_{11}+P_{22})\cap(P_{12}+P_{21})=\mathbf Z(b+c).
 \end{split}
\]
Starting at $Q_0=P_{11}$, form the positive words
\[
 R_{n+1}=(Q_n+D)\cap Y,\qquad Q_{n+1}=(R_{n+1}+P_{21})\cap X .
\]
Inductively $R_{n+1}=\mathbf Z(a+(n+1)b+c)$ and $Q_{n+1}=\mathbf Z(a+(n+1)b)$: in the first meet the $a$- and $c$-coefficients must agree, and in the second the $c$-coefficient must vanish. Now
\[
 H_n=(Q_n+P_{31})\cap(P_{12}+P_{21})=\mathbf Z(nb-c).
\]
Each step so far uses unit pivots; the displayed solves remain valid after base change to every $\mathbf Z/p^h$. But the raw sum $H_n+P_{21}$ has index $n$ in $\langle b,c\rangle$, with nonzero Smith entries $1,n$. On all other product types the same words lie in a scalar lattice or in the lattice of zero, whole space and three primitive lines; there is no index loss there. In the verified balanced model the product-plane cells have rank mass $1/36$, with four dimensions per cell. The exact normalized loss of image length at $p^h$ is therefore
\[
   \frac{\min(h,\operatorname{ord}_p n)}{144},
\]
and the normalized total log index is $(\log n)/144$. In particular there is no uniform bound over all such generated words on this fixed carrier, even though no coefficients beyond those implicit in sums and intersections were supplied.

This does not contradict a required *fixed-word* comparison. It shows that a bound claimed uniformly over generated operations must account for the expression or constrain the allowable operations. The signed, unbalanced and global arithmetic degree problems remain open.
