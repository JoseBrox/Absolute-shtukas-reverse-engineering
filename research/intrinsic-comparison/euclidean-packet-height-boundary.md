# What Euclidean covolume does and does not give the marked packet height

**Proved and independently reviewed on the indicated finite stages and native shift family.** Euclidean quotient covolume gives exact projection data and the graph bound, but it does not give the CP111-D marked height. The failure appears on a replicated rational line, and the proposed elementary bound also fails on actual CP120-S flags.

## The finite-stage identities that do work

In $n$ packet rows of dimension $b$ with standard integral coordinates, set row lengths to $t_j^{-1}$ and define $h_E(S;t)$ to be minus the log covolume of the quotient lattice, divided by $b$. Equivalently,
$$
h_E(S;t)=b^{-1}\log\operatorname{covol}_t L_S+\sum_j\log t_j,
$$
where $L_S$ is the primitive stage lattice and the subscript denotes the inverse-price metric. This gives the prescribed scaling by codimension and $h_E(S;\mathbf1)\ge0$ by integral Gram minors.

For the projection of $S\subset X\oplus Y$ onto $A\subset Y$ with kernel $K$, let $J$ be the volume determinant of the induced orthogonal-quotient map $S/K\to A$. The map is a contraction. The projected lattice has index $[L_A:\pi L_S]$, so the exact formula is
$$
h_E(S;t)=h_E(K;t_X)+h_E(A;t_Y)
+b^{-1}\log[L_A:\pi L_S]-b^{-1}\log J.
$$
This gives the finite projection inequality, with the **actual raw index**. The geometric slack vanishes exactly when the orthogonal lift of $A$ has no component in the other row block beyond the kernel; equivalently $S=K\oplus A$ in the given row splitting.

For a scalar map $g$ on $S$, the primitive graph lattice projects isomorphically to $L_S$. Give source rows price $a$ and target rows their prices $t_j$. In the graph covolume the relative Gram factor is $\det(I+(g|_S)^*(g|_S))$ in these metrics. By Sylvester's determinant identity, orthogonal compression and row Hadamard, the graph height is at most
$$
h_E(S;a)+\frac12\sum_j\log(t_j^2+a^2\|g_j\|_2^2).
$$
Projecting the graph to the target gives the reverse lower bound by the raw charge plus $h_E(\ker(g|_S);a)$ and $h_E(gS;t)$. At unit prices the kernel height is nonnegative, so at price $a$ it is at least $(n-r(\ker(g|_S)))\log a$. This is precisely the coefficient $m(S)+r(gS)$ of [CP111-D's graph rule](column-degree.md#2-a-criterion-with-two-entropy-constants). The analogous $\gamma=1$ upper term is larger by $\sqrt{t^2+a^2\|g_j\|_2^2}\le t+a\|g_j\|_1$. These finite identities do not assert that a normalized real limit exists.

## The column rule forces a different height

Take the actual antidiagonal $S=\{(x,-x)\}$ in two full rows, old prices $t=(1,1)$, and add the column $(1,1)$. The image is full, the normalized rank gain is one, and the column defect is $(\mathbb Z/2)^b$. Choosing $a=\sqrt3/2$ and both remaining prices $1/2$ satisfies the coordinatewise $\gamma=2$ allowance in CP111-D (3). The required lower bound is $\tfrac12\log 3$, but $h_E(S;\mathbf1)=\tfrac12\log 2$.

In fact the two prescribed rules pin down the value for any replicated line with primitive scalar direction $(p,q)$:
$$
h(S;t_1,t_2)=\log(|q|t_1+|p|t_2),\qquad
h_E(S;t_1,t_2)=\tfrac12\log(q^2t_1^2+p^2t_2^2).
$$
For the first equality, choose integral added columns $v$ with $av$ tending from inside to $(\operatorname{sgn}(q)t_1,-\operatorname{sgn}(p)t_2)$ as $a\downarrow0$, leaving positive residual prices. The determinant charge gives the claimed lower bound since the result is full. For the upper bound apply the graph rule to the zero-defect parametrization from a full row; minimizing $\tfrac12\log[(t_1^2+a^2p^2)(t_2^2+a^2q^2)]-\log a$ gives the same answer, using the limiting endpoint if a coordinate vanishes. Thus the chosen rules force $\log2$ at the antidiagonal. This does not depend on behavior of the elementary flags.

## Divergence on an allowed native half cut

The failure of the elementary entropy bound can also be proved on actual [CP120-S §2–3 shift stages](shift-flags.md#3-tensor-packets-and-the-rank-theorem), using their allowed equal infinitesimal weights. For one local box choose a direction $d$ whose shift in the chosen color is $m/2$ with $m$ divisible by 8. In the upper cosine cut of mass $u$, a selected column $(x,j)$ with $x_d<L-1$ and unselected opposite phase $j+m/2$ has an alternate row $(x+e_d,j+m/2)$. Replace the identity row by its alternate independently for any subset of these columns.

The row sets are distinct. Their multicoordinate sum minus the selected column-coordinate sum is exactly the number of replacements times $e_d$. Hence every nonzero determinant term in such a minor uses only the identity and shifts in direction $d$. Those edges form a union of paths, since the box coordinate increases along a shift, and the prescribed choices give the unique matching. The minors are therefore all $\pm1$. The flip of the cosine interval pairs exactly a fraction $\min(u,1-u)$ of phases from inside to outside. By Cauchy–Binet the normalized local log covolume is at least
$$
\tfrac12\log2\,(1-1/L)\min(u,1-u).
$$

Take an odd number $k=2r+1$ of identical local boxes with equal weights and cut at total score zero. In descending local score order, the tensor index cut is a downset. Gram–Schmidt expansion of each local basis is triangular, and the tensor expansion on that downset uses exactly the same earlier indices. Its volume is the product of the selected tensor diagonal entries. Grouping by all indices except one therefore expresses the normalized global log covolume as the sum of the expected local prefix log covolumes at the conditional thresholds.

The other $2r$ scores have the law of $X-Y$ for independent sums of $r$ scores, by sign symmetry. Chebyshev puts at least $3/4$ of either sum in $[-2\sqrt r,2\sqrt r]$. The probability that both land in the same one of at most $8\sqrt r+2$ half-unit bins is at least $9/(16(8\sqrt r+2))$, by Cauchy–Schwarz. On that event the conditional cut threshold is in $[-1/2,1/2]$. Both accepted and rejected phase masses are then at least $1/4$; the local normalized covolume contribution is at least $\log2/16$ for $L\ge2$. All other contributions are nonnegative. Thus the normalized elementary Euclidean height grows at least as a positive constant times $\sqrt{k}$ as $m,L,k$ grow. The marginal normal limit gives cut rank $1/2$, with finite entropy bound $\log2$. This uses the literal shift frames. It does not assert divergence for every choice of weights.

## The prescribed harmonic weights also diverge

Use $H_k=\sum_{i=1}^k 1/i$, $w_i=(iH_k)^{-1/2}$, a common phase grid $m=48k$, and local box length $L=k+2$. These are the harmonic weights of CP111-R and admissible shift stages of CP120-S. Let $X_i=\sqrt2\cos(2\pi J_i/m)$ for independent uniform grid phases $J_i$. The rank of the cut at total score zero tends to $1/2$, and the unit-price normalized Euclidean and box heights of that cut are both $\gg\sqrt{k/H_k}$.

For $\ell\ge2$ write $R_\ell=\sum_{i\ne1,\ell}w_i X_i$. Its variance is $1-(1+1/\ell)/H_k$, and the sum of the third absolute moments of its terms is $O(H_k^{-3/2})$, both estimates uniform in $\ell$. The one-dimensional [Berry–Esseen bound of Raič, Theorem 1.1](https://doi.org/10.3150/18-BEJ1072) applied to the interval $[-w_1/4,w_1/4]$ therefore gives $\Pr(|R_\ell|\le w_1/4)\gg w_1$: the matching Gaussian interval probability is bounded below by a fixed positive multiple of $w_1$, and the approximation error is $o(w_1)$.

Independently of $R_\ell$, write $J_1=\lfloor m U\rfloor$ with $U$ uniform on $[0,1]$. The continuous variable $Y=w_1\sqrt2\cos(2\pi U)$ has density at least $1/(\pi\sqrt2 w_1)$ on $[-w_1/2,w_1/2]$. If $|R_\ell|\le w_1/4$, the interval of $Y$ satisfying $|R_\ell+Y|\le w_\ell/4$ lies inside that interval and has length $w_\ell/2$. Since $|Y-w_1X_1|\le2\pi\sqrt2 w_1/m\le w_k/4$, this proves $\Pr(|R_\ell+w_1X_1|\le w_\ell/2)\gg w_\ell$ on the actual finite grid.

On that event the conditional local threshold is in $[-1/2,1/2]$ in the $X_\ell$ coordinate. The phases with cosine at least $1/2$ are selected and their opposite phases are excluded, independently of ties. They form at least one third of the local phases; at least half the box positions allow the alternate row in the proof above. The normalized local log covolume is therefore at least $(\log2)/12$. Using the tensor downset volume identity and nonnegativity in all other slices gives the lower bound $\gg\sum_{\ell=2}^k w_\ell\asymp\sqrt{k/H_k}$. The weighted coordinate $\ell^1$ norm dominates $\ell^2$ on the same primitive wedge, so this is also a box-height lower bound.

The full sum has variance one and is symmetric; the same Berry–Esseen bound on its atom at zero gives probability $O(H_k^{-3/2})$. Thus both strict and closed zero cuts tend to rank $1/2$. One can also choose exactly half the stage rank by resolving the zero-score words in any linear extension of the product order; the resulting cut is still a downset and the strictly separated phase arcs in the lower bound are unchanged. This argument proves divergence on the specified grid growth, not every grid growth law or the old harmonic alphabet.

## A rank-only subtraction cannot remove the divergence

Use the same harmonic stages and let $U^+,U^-$ be the closed and strict upper zero cuts. By score symmetry, $\dim U^++\dim U^-=b$ exactly, where $b$ is the rank of the whole packet $W$. In the same two physical rows compare the two generated marks
$
M=U^+\oplus U^-,\qquad C=W\oplus0.
$
Both have exact dimension and codimension $b$ at every stage, including ties. The raw Euclidean and box heights of $M$ diverge by additivity, whereas $C$ has raw height zero and the CP111-D full/empty normalization forces unit-price height zero for $C$. An additive baseline depending on stage, ambient size and rank (or codimension) is identical on the two marks, so cannot give both finite heights. This obstruction uses the two-row direct-sum rule; it does not rule out a mark-dependent correction, or a tabulation restricted to one nested elementary chain.

The same pair rules out nondecreasing reparameterizations of the raw heights at fixed rank that preserve all replicated line calibrations. For each fixed positive integer $a$, the line mark $\{(x,ax):x\in W\}$ lies in those same rows at that same rank. Its raw height is bounded uniformly in the stages, while its required unit-price value is at least $\log a$ by the projection index under projection to the second row. Eventually $M$ has larger raw height than that line. Monotonicity then forces its limiting lower height to exceed every fixed bound by taking $a$ arbitrarily large.

## A separate obstruction to descent

Finally, even on a fixed Euclidean ambient a shear of one negligible direction can change the limiting height arbitrarily. In a stage of size $b$ in two rows take the line generated by $(e_1,p^b e_1)$. It tends to the zero mark in rank distance, while its normalized covolume height tends to $\log p$. Projection to the second row has raw normalized index $\log p$, but each fixed-depth truncated defect has length at most $h/b$ and the native finite charge is zero. This last example concerns rank-class descent, separately from divergence on the prescribed shift family.

The [exact replay](../../computations/check_euclidean_packet_height.js) checks the rational antidiagonal discrepancy and 196 small local shift minors. The divergence proof is analytic and combinatorial, not a numerical extrapolation. No Lean verification is claimed.

The [box-norm finite model](box-packet-height-boundary.md) replaces the Euclidean wedge by its weighted coordinate $\ell^1$ norm. It satisfies the linear $\gamma=1$ stage inequalities, but not the quadratic ones, and shares the native shift divergence.
