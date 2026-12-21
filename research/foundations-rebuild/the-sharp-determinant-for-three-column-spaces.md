# The sharp determinant for three column spaces

AP-007.23f · Persistent · Paper proof

## 1. Statement

In the two-ended geometry of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), take **three** signed physical scores $X_g$, allowing unrelated frames on both ends, with no restriction on amplitude. Let
$$
 B=[B_1\ B_2\ B_3],\qquad B_g:\mathbf Q^{n_g}\longrightarrow\mathbf Q^m
$$
be jointly surjective, with any dimensions. Give the columns of $B_g$ the common score $X_g+\beta_g$. Use $J,\phi_p,f_p$ for the geometric, individual local and expected local volumes of the whole matrix. Use the same sample throughout a local calculation, scalar price $-v_p$, and natural logarithms. Write $F^\star(d)=\sup_{\beta\in\mathbf R^3}(d\cdot\beta-F(\beta))$. Let $P$ be the convex hull of the vectors of three counts of columns in a basis of $B$.

**Theorem.** For every $d\in P$,
$$
 \boxed{\quad
 2\sum_p\log p\ \big(\mathbf E\phi_p^\star(d)-J^\star(d)\big)
 \ \le\
 \inf_{z_1,z_2,z_3>0}
 \left(\log\det\left(\sum_g z_g B_g B_g^t\right)-d\cdot\log z\right).
 \quad}                                                               \tag{1}
$$
This includes the ordinary comparison with $J(\beta)-f_p(\beta)$ on the left at every $d\in\partial J(\beta)$, by the supporting inequality. For integral $B$ every local difference is nonnegative, so any subset of primes is allowed. For rational $B$ keep at least the denominator primes. In particular at differentiable shifts the real determinant also bounds the full ordered prime lengths of [23e](the-prime-loss-of-a-whole-flag.md), with its row normalization.

There are only three **shifts** and three **prices** in (1). Section 5 gives a family of individual price bounds. The theorem permits arbitrary vector columns and arbitrarily many overlapping rows. The three scores need not admit a common scalar law.

A rational splitting of the coefficient spaces alone would give an incorrect proof. Its denominators could differ at every summand, and its real basis change need not be orthogonal. We use a single ordered rational filtration. Integral bases adapted to it give an inequality at all primes. The order also makes the real metric correction have the required sign.

## 2. The rational pieces

Split off the kernels in the three sources, one dimension at a time, as pieces with zero output. Identify each remaining source with its image $S_g$. The elementary three-subspace decomposition over $\mathbf Q$ has these other pieces.

* A line covered by all three groups.
* A line covered by two groups.
* A plane covered by three distinct lines, one in each group.
* A line covered by one group.

Each listed covering uses one source column per participating group. To see the decomposition, project onto the triple intersection by any retraction. This preserves the three subspaces, so splits off the common part. Next project onto $S_1\cap S_2$ by a retraction vanishing on $S_3$, possible since the triple intersection is zero. This also preserves all three subspaces. Do the same for the two remaining pairs. All line parts can be split into individual lines.

Now all pair intersections vanish. The kernel $D$ of addition from $S_1\oplus S_2\oplus S_3$ injects into every coordinate by projection. Take a basis of $D$ and complete its projections to bases of the three subspaces. The only relations are the displayed ones from $D$, on disjoint triples of columns. Each gives a plane of the indicated form. The other basis vectors give private lines.

Write $J_b$ for the geometric volume of a piece. The trivial valuation permits arbitrary rational row operations and invertible rational changes within a group of identical inputs by [AP-006.14c](../intrinsic-comparison/volumes-of-linear-systems.md). Thus
$$
                          J=\sum_b J_b                                \tag{2}
$$
as functions of all three shifts. A kernel column contributes zero. Choose shifts where all pieces are differentiable and where no deterministic pair difference is tied. This holds almost everywhere by convexity. Write $a_{bg}=\partial_g J_b$ on the participating groups, including the zero weight on a kernel column. Then $d_g=\sum_b a_{bg}$.

## 3. One order for all three sources

We claim the pieces can be ordered so that **within every group** its successive column weights $a_{bg}$ are nondecreasing. Order the types as kernels, triple lines, pair lines, planes, private lines.

First compare pieces at a common group $g$, the other two groups being $h,k$. At a fixed threshold write $U_g,U_h,U_k$ for the cuts. Increase the shift at $g$, changing $U_g$ to $U'_g\supseteq U_g$. For a triple line, a pair line with $h$, a plane and a private line the respective increments of image rank are
$$
 r(U'_g+W)-r(U_g+W),\qquad
 W=U_h+U_k,\quad U_h,\quad U_h\cap U_k,\quad 0 .
$$
For the plane, the kernel of the three-column map on the cuts is a copy of $U_g\cap U_h\cap U_k$ by its unique scalar relation, giving the formula by modularity. The increment increases as $W$ decreases. Integrate over thresholds and take the derivative. This orders the types, with the same argument for a pair line with $k$.

For the pair lines put $q_{ij}=a_{\{i,j\},i}$, so $q_{ji}=1-q_{ij}$. By the pair law of [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) and the two-chain volume formula,
$$
 q_{ij}=\Phi((\mu_i-\mu_j)/s_{ij}),\qquad
 \mu_i=\mathbf E X_i+\beta_i,\quad
 s_{ij}=\|(X_i-\mathbf E X_i)-(X_j-\mathbf E X_j)\|_2 ,
$$
using only each pair's own chart. Here $\Phi$ is the standard normal distribution function, with the deterministic convention at zero distance. The $s_{ij}$ obey the triangle inequalities by the [flag metric](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting).

Order the three pair types by the strict comparisons at their shared groups, choosing any linear extension. Indeed a directed cycle, after reversing the cyclic naming if necessary, would say that every two of
$$
 x_{12}=(\mu_1-\mu_2)/s_{12},\quad
 x_{23}=(\mu_2-\mu_3)/s_{23},\quad
 x_{31}=(\mu_3-\mu_1)/s_{31}
$$
have strictly positive sum, since $\Phi(-x)=1-\Phi(x)$. One can first add the same small positive number to all three distances, preserving strict comparisons and triangle inequalities. But $\sum s_{ij}x_{ij}=0$ in cyclic notation. Exactly one $x$ would have to be negative, and its magnitude would be smaller than each positive one. The triangle inequality on its coefficient makes the sum strictly positive, a contradiction. This proves the claim.

## 4. Integral flags and the real determinant

Assume first $B$ integral. In each source and in the target take the rational flag of prefix sums of pieces in the order just found. A basis of the standard integral lattice can be taken adapted to each flag, since the intersection with any rational subspace is primitive and the successive quotients are free. Let $T_g,T_0$ be the resulting unimodular basis matrices in the sources and target,
$$
                     B'_g=T_0^{-1} B_g T_g .
$$
Order all columns by pieces. This gives a block upper triangular matrix with diagonal blocks $D_b$ integral and rationally of the same type as in §2. There need be no integral direct sum decomposition. At each prime the source changes preserve identical inputs and the target change costs zero. The [triangular inequality](../intrinsic-comparison/volumes-of-linear-systems.md#2-removing-the-standard-columns) gives, on each sample for all shifts,
$$
                  \phi_p\ \ge\ \sum_b\phi_{p,b},
$$
where the terms on the right use $D_b$. For geometric volumes (2) holds with these same blocks. Since the $a_b$ are supported by the same shift,
$$
 \mathbf E\phi_p^\star(d)-J^\star(d)
   \le \sum_b\left(\mathbf E\phi_{p,b}^\star(a_b)-J_b^\star(a_b)\right).       \tag{3}
$$
Indeed the supremum of the sum is at most the sum of the suprema, with equality geometrically. The use of a common sample involves no independence assumption.

Write $j$ for the position of a column in its group, $a_{gj}$ for its weight. To include individual prices take $Z_g=\operatorname{diag}(z_{g1},\ldots,z_{g n_g})$ positive. Use reverse elimination on its transformed metric,
$$
 G_g=T_g^{-1}Z_g T_g^{-t}
       =R_g\operatorname{diag}(t_{g1},\ldots,t_{g n_g})R_g^t,
 \qquad R_g\ \text{upper unitriangular}.
$$
Thus the trailing principal determinant starting at $j$ is
$$
          \Delta_{gj}=\prod_{k\ge j} t_{gk}.
$$
The matrix with blocks $B'_g R_g$ is still upper triangular by pieces with **the same diagonal blocks**, since each piece contains at most one column of each group. In Cauchy–Binet keep just those choices selecting in each piece as many columns as its number of rows. These minors factor. With $t_b$ the prices on piece $b$,
$$
 \log\det\left(\sum_g B_g Z_g B_g^t\right)
          \ge\sum_b\log\det(D_b\operatorname{diag}(t_b)D_b^t).
$$
Empty determinants are one. Apply the sharp [row and corank-one comparison](raising-the-endpoints-of-arbitrary-word-frames.md#1-statement) to the diagonal blocks in (3). For a plane use the complementary row with missing-column multiplicities $1-a_{bg}$, as in [22f §4](the-all-prime-two-ended-comparison-on-a-line.md#4-every-multiplicity-and-every-prime). This proves, with $\mathcal D(d)$ denoting the left side of (1),
$$
 \begin{split}
 \mathcal D(d)
 &\le \log\det\left(\sum_g B_g Z_g B_g^t\right)
                   -\sum_{g,j}a_{gj}\log t_{gj}\\
 &= \log\det\left(\sum_g B_g Z_g B_g^t\right)
          -\sum_{g,j}(a_{gj}-a_{g,j-1})\log\Delta_{gj},\qquad a_{g0}=0 .
 \end{split}                                                           \tag{4}
$$
In fact **subtract also** $\sum_{b\ {\rm pair}}H_{\rm Sh}(a_b)$ on the right. For a pair of unit coefficients the [two-input equality](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word) and sample domination give zero conjugate loss, using countable dense shifts and continuity. For coefficients $c_i$ the loss is then $\sum a_i v_p(c_i)$ by translation. The two-column logarithmic sum bound contributes the stated entropy in addition to $2\sum a_i\log|c_i|$.

For $Z_g=z_g I$, Cauchy–Binet on the last $n_g-j+1$ rows of $T_g^{-1}$ gives $\Delta_{gj}\ge z_g^{n_g-j+1}$ since some integral minor is nonzero. All differences in (4) are nonnegative by §3. Summing gives (1) at the indicated gradients.

To pass to all $d\in P$, use [23e §5](the-prime-loss-of-a-whole-flag.md#5-conjugates-and-ties) on the **three** shifts. The support function used there is that of $P$, by repeating a group's shift on its columns. For each finite prime set the admissible subset of each geometric subdifferential is closed convex, since $J^\star$ is affine there. It contains every limit of gradients from our full-measure set approaching that shift. These limits span the subdifferential by closed convex hull. Every relative interior point of $P$ has a supporting shift since $J$ differs by a bounded amount from the support function. Radial limits give the boundary. Exhaust the primes by nonnegativity. Finally clearing a common denominator changes both sides by the same row term by the product formula. This proves (1).

## 5. An individual price consequence

At the shifts of §2 form $P_{gj}$, the column basis polytope of the last $n_g-j+1$ rows of $T_g^{-1}$. This depends only on the prefix subspace of the flag just before position $j$, since these rows span its annihilator. For every choice
$$
          u_g\in\sum_{j=1}^{n_g}(a_{gj}-a_{g,j-1})P_{gj}
$$
one has $\sum_k u_{gk}=d_g$ and
$$
 \mathcal D(d)+\sum_{b\ {\rm pair}}H_{\rm Sh}(a_b)
 \ \le\
 \log\det\left(\sum_g B_g Z_g B_g^t\right)
                    -\sum_{g,k}u_{gk}\log z_{gk}.                       \tag{5}
$$
Indeed every basis monomial of that suffix occurs in $\Delta_{gj}$ with a positive integer coefficient. Thus $\log\Delta_{gj}$ dominates the support function of $P_{gj}$ at $\log z_g$. Apply (4), again with common denominator clearing if necessary.

This controls the **three-shift** loss, in particular the ordinary loss at those shifts. It does not assert that every subgradient for independent shifts within the groups is in the displayed sum, or give the individual conjugate comparison at such a subgradient. The distinction can already be seen in a scalar frame. Take $B_1=[(1,1)^t,(1,-1)^t]$, $B_2=e_1$, $B_3=e_2$, with three independent identically distributed continuous Gaussian scores. Both group-one pieces are pair lines of weight $1/2$, so the displayed sum gives only $(1/2,1/2)$. Breaking the tie in favor of its first column gives it multiplicity $2/3$, since it enters unless both other groups are higher. Here the independent scalar calculation still gives the sharp comparison. The restriction is in this filtration argument.
