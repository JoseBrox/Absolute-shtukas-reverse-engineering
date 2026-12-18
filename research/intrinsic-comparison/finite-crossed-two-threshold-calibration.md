# Exact finite 2×2 calibration for both complementary crossed comparisons

This is a finite integral calibration **beyond covariance**, on a stated coarse literal-bit conditional scaffold. It is not an assertion of equality at the same thresholds in the limiting Gaussian geometry. It retains all the chart tests of the chosen finite baseline by exact conjugacy, and it repairs every entry of a genuine two-level intersection table on each side. This first example uses one commuting reused private register and two cyclic phases; it needs no arbitrary scalar relabeling after the comparisons are evaluated.

## Scaffold and arithmetic pair controls

On each physical bit give its two coordinate levels ordinary scores $\{-1,1\}$ of equal rank; e.g. each level has rank two. On the active parity edge condition on the sum $s=a+b\in\{-2,0,2\}$ of its two bit levels. Its free parity score is $s/2\pm1/2$, with its two score halves of equal rank in every $s$ fibre. For $s=0$ there are two equally ranked physical coordinate cells, carrying the two opposite contrast labels. Take the low half of the free parity score to be the **graph of the identity between these cells**, in their equal-sized coordinate bases. In $s=\pm2$ there is one physical cell, and choose its coordinate half. Thus against any union of contrast cells the free parity half has the minimum intersection, with every augmented sum primitive over $\mathbf Z$ (direct from the graph in two cells; in one cell use the coordinate split). The dimension and the same normalized fixed-depth image lengths therefore hold over every residue characteristic. For the ordinary three-class mark on the other edge, use the diagonal part $a_0+b_0/2+z$, where $a_0$ is the source endpoint’s bit, $b_0$ the outside endpoint’s bit, and private $z\in\{-1/2,1/2\}$ has equal ranks. This is a coarse discretization of its ordinary scalar score; other baseline chart tests and marks may be retained unchanged by the full chart conjugacy. We make no assertion of exact Gaussian marginal distributions at this grid.

For the source singleton $U$ reuse the same private register of sixteen equal coordinate ranks with ordinary scalar values
$$
    H=\pm(0.054,0.165,0.279,0.402,0.539,0.701,0.915,1.293)
$$
in increasing order. These are fixed rational coarse labels. The source's physical score on the two inside bits is $p(a+a_0)$, with $p=1-(3/8)\log_2 3$. The selected complementary bit adds $b$ if it is on the active parity edge (the **low** comparison) and $b_0$ if not (the **high** comparison). Both source readings use the same $H$. The relevant interval $0.405639<p<0.405640$ is certified by the rational log series in the checker, and no indicator decisions below can change anywhere on that interval.

In the target matching use one phase on **both** crossing edges. Its action on $H$ is translation by $k\bmod16$ when the local contrast $a-b$ is positive and the identity otherwise. The two translations commute on the **same** Gaussian-style private rank register; leaving all physical bit cells fixed, conjugate the entire target chart by their product. This is one integral ambient permutation preserving all shared masks, every chart test in the target, and the untouched charts' tests. In an active-edge comparison, undoing the other edge's shift merely reindexes the uniform private rank $\ell$, even conditional on the other edge's literal bit cells. The only effective term is therefore $H_{\ell+k\mathbf1_{a>b}\bmod16}$ on the active edge. For the opposite complementary bit the same low/high computation applies by permuting the two crossing edges; no new private scalar or phase is selected.

## Two actual levels in each flag

Use $X$ thresholds $-93/200,243/200$ and $Y$ thresholds $-1/4,3/4$, with cuts taking values at most the threshold. For each choice of $s,a_0,b_0,z,\ell$, let $m\in\{1,2\}$ be the number of physical cells in its active $s$ fibre and let $n$ count the cells where the $X$ threshold is met after undoing the phase. Let $w\in\{0,1/2,1\}$ be the conditional $Y$-cut mass, obtained by counting which of $a_0+b_0/2+z+s/2\pm1/2$ meet the $Y$ threshold. The primitive graph/coordinate intersections have mass $(n/m+w-1)_+$. Sum $m$ times this number over the literal conditions and divide by $4\cdot4\cdot2\cdot16=512$.

The [exact Fraction checker](../../computations/check_crossed_two_thresholds.py) verifies the following unnormalized counts (each table is in row-major threshold order):
$$
\begin{array}{c|cc}
 &\mathrm{low}&\mathrm{high}\\
 k=2&(136,172,234,653/2)&(137,173,234,327)\\
 k=4&(136,172,234,653/2)&(135,171,234,326)
\end{array}
$$
Use two equal-size direct-sum copies of the **whole** geometry with phases $2$ and $4$. Their differences cancel exactly at all four pairs, giving the common normalized table
$$
                  \begin{pmatrix}17/64&43/128\\117/256&653/1024\end{pmatrix}.
$$
The thresholds of each flag give different actual subspaces: in particular the common table has strictly positive difference in both rows and both columns. Marginals are equal in the physical low/high comparisons by construction (the source score is unchanged, the target charts are conjugated, and both target marginals have the same coarse ordinary and parity data). The primitive graph and coordinate checks on every conditioned block show all pair sums for these two levels are primitive. Their two-step double flags therefore split integrally and have the same declared scalar-array arithmetic for these levels, including all primes and depths and the full Smith price of any fixed test in these two flags. This is a finite coarse comparison, not a claim that the same thresholds match after arbitrary further Gaussian refinement.

## General finite calibration search principle

On any fixed finite scaffold, the conditioned flag intersection table of a coordinate phase can be certified by integer subset counts and the primitive pair-sum controls. If one tests several chosen entries, form the vector of their low-minus-high counts. A direct sum of whole model copies preserves all within-chart readings (and their literal overlaps). It matches the chosen entries exactly if and only if the origin is in the rational convex hull of the difference vectors of the permitted finite candidates, assuming the same base readouts and normalization. This is just a finite linear program, with rational weights converted to numbers of tensor-amplified copies. The example above provides an explicit interior cancellation between two opposite nonzero vectors and matches a complete nontrivial 2×2 table rather than a single aggregate moment. It makes the next refinement question precise: one must find feasible convex hulls on progressively richer, genuinely Gaussian grids, and control a consistent limiting type. Feasibility on a single coarse grid does not imply that property.
