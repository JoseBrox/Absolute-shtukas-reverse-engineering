# A four-tag improvement to the graphical K4 row-price upper bound

For graphical scalar columns in the complete K4 positive parity sheet, there is a uniform total raw bound
$$
             \frac{6\log2+\tfrac14\log12}{16}
$$
per target dimension. This improves the general totally unimodular bound $(7/16)\log2$ when the active parity directions span the effective graphical coefficient lattice. No optimality claim is made. It allows arbitrary coordinate pins **whose scalar directions lie inside that active lattice**. Whole-state coefficients can also be contracted first; they pin a common graphical root partition at every physical word, and the remaining graphically represented directions span their effective target. If arbitrary extra coordinate pins bring in new scalar directions outside the active span, use the general TU bound instead: a basis of a proper active component need not project as a one-entry column in a global tag basis. This limitation is essential to the counting proof.

Let $K$ be the active graphical root lattice of rank $r$. Work component by component if its scalar graph is disconnected. In occupancy three the actual relations modulo the coordinate pins form exactly the image of the diagonal
$$
                        \Phi:K\longrightarrow\bigoplus_{i=0}^3 K/P_i,
$$
where $P_i$ is the scalar lattice pinned at vacancy $i$. For a coefficient on edge $jk$, both other vacancy coordinates are pinned on that coefficient, so its physical move is exactly this diagonal. Since the edge coefficients generate $K$, their images generate the whole diagonal. Each $P_i$ is a root partition lattice, given by a union of graphical scalar directions, so passing through these pins does not add other torsion.

In each connected scalar component, choose one coefficient vertex as the common reference. Its root difference basis maps into each quotient $K/P_i$ by sending a vertex to its tag-difference from the reference tag. Thus the vacancy matrix has at most one entry $1$ in each of four row colors in every column. Let $u\le r$ be its rank and choose any nonzero maximal $u$-minor. Order its selected row color sizes as $k\le l\le l_3\le l_4$. In expanding first along the smallest color and then along the next, the row supports within each color are disjoint. The first stage therefore has at most $(u/k)^k$ choices and the second at most $((u-k)/l)^l$, by AM–GM on row support counts; factors for zero size are one. The remaining matrix is two-colored with at most one $1$ per color in each column. After flipping one row color its minors are integral incidence minors, hence zero or units (peel a column of size at most one, or use the dependence from vanishing column sums). This proves the claimed bound on each maximal determinant provided
$$
                  (u/k)^k ((u-k)/l)^l\le 12^{u/4}.
$$
Put $x=k/u$, $y=l/u$. Sorted counts give $x\le1/4$ and $y\le(1-x)/3$. For fixed $x$, the function $y\log((1-x)/y)$ increases up to $y=(1-x)/e$, so it is bounded on this range by $(1-x)\log3/3$. The sum $x\log(1/x)+(1-x)\log3/3$ increases up to $x=1/4$: its derivative there is $\log4-1-\log3/3>0$, for instance using $e<11/4$ and $3(11/4)^3<64$. Its value at $1/4$ is $\log12/4$. Thus the vacancy saturation index is at most $12^{u/4}$, and its log cost is at most $r\log12/4$.

The prior TU determinant-expansion proof still gives combined cost at most $6r\log2$ in occupancies one and two: with $s$ the sum of scalar edge ranks there are at most $\min(4r,s)$ moves in the first and $6r-s$ after pins in the second. The other occupancies only have coordinate pins. Add these and divide by $16r$. This is an upper bound on the **total logarithmic** nonunit Smith charge, hence on every tail, not an assertion of prime/depth tightness under increasing row count.

**Checks.** The [exact checker](../../computations/graphical_k4_vacancy_upper.py) verifies actual occupancy-three Smith charges and the tag-diagonal presentation on random complete six-edge graphical matrices, and on modular tuple partitions with explicit nontrivial vacancy groups, using two exact Smith implementations.
