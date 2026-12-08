# 51 — Geometric logarithmic motions, spanning trees and the interpolation defect

**Status:** exact unconditional integral and Hermitian comparison for the logarithmic motion lattice of an arbitrary marked projective-line configuration over a number field. This is a new structured higher-rank test beyond finite étale trace maps, specializing to NF1–2. The required arithmetic lower slopes are not established. Track F0.5c/F0.6. Independent review pending. No conjectural height inequality is used in the lattice theorem.

## GM1. The actual motion lattice

Let $a_1,\ldots,a_m\in K$ be distinct finite marked coordinates, $m\ge3$, with distinguished mark at infinity. Work modulo translation, taking $a_1=0$ after subtraction. Write
$$V=K^m/K\mathbf1,\quad x=(a_i)\bmod\mathbf1,\quad \mathfrak g=(a_i-a_j:i<j).$$
The ideal is fractional and need not be principal. Put $D_{ij}=\operatorname{rad}((a_i-a_j)\mathfrak g^{-1})$. The following integral logarithmic motion lattice requires the simultaneous pairwise conditions on the actual infinitesimal motion $y$, not a set of independent prime derivatives:
$$L=\{y\in V:(y_i-y_j)/(a_i-a_j)\in D_{ij}^{-1}\text{ for all }i<j\}.$$
Equip it at infinity with the independently specified Hermitian metric
$$\|y\|_\sigma^2=\sum_{i<j}\left|\frac{y_i-y_j}{\sigma(a_i-a_j)}\right|^2$$
(the expression is in the complexified translation quotient at $\sigma$). It is positive definite there since vanishing differences imply translation. Let
$$T_{\rm mot}=L/\mathcal O_K x$$
with its orthogonal quotient metric. This removes the Euler motion, which is infinitesimal scaling. Translation and common affine scaling of the marked coordinates induce canonical isometries of these lattices. The construction imposes every geometric cycle relation on the logarithmic differences. In the case $m=3$ these are precisely the relaxed additive relation of NF1, and removing the diagonal logarithmic evaluations is exactly the same quotient.

## GM2. A maximum spanning tree computes the integral lattice

Fix a finite prime $v$, put $g_v=\operatorname{ord}_v\mathfrak g$ and
$$e_{ij}=\operatorname{ord}_v(a_i-a_j)-g_v,\qquad k_{ij}=(e_{ij}-1)_+.$$
All $e_{ij}$ are nonnegative and at least one is zero. They satisfy $e_{ij}\ge\min(e_{ih},e_{hj})$ for all triples of indices; the same holds for $k_{ij}$. Represent a motion by $y_1=0$, so $L_v$ is a full lattice in $K_v^{m-1}$.

**Theorem GM2.** Choose any maximum-weight spanning tree $\mathcal S_v$ of the complete graph, with weights $e_{ij}$. Then the conditions defining $L_v$ are equivalent to the $m-1$ conditions
$$\operatorname{ord}_v(y_i-y_j)\ge g_v+k_{ij}\qquad(ij\in\mathcal S_v).$$
In the translation-coordinate frame $y_1=0$, the determinant of its actual lattice has valuation
$$(m-1)g_v+\sum_{ij\in\mathcal S_v}k_{ij}.$$

**Proof.** For any edge of the complete graph, every edge on its tree path has weight at least that edge's weight. Otherwise replacing a strictly smaller path edge by the chosen edge would increase the tree weight. Applying the monotone truncation $e\mapsto(e-1)_+$ preserves this property. Along the path the ultrametric inequality for the sum of motion differences then implies the omitted congruence. Conversely the full congruences imply the tree congruences. The map from the $m-1$ translation coordinates to the oriented tree differences is unimodular: solve by adding differences along paths from the root, or remove leaves inductively. The diagonal lattice in those coordinates has the asserted determinant. It is full; in particular $L$ is projective over the Dedekind base. Finally $x$ belongs to $L$, and the Euler line is saturated, since for an edge with $e_{ij}=0$ the condition on $\lambda x$ forces $\operatorname{ord}_v\lambda\ge0$. This also proves that the quotient is projective of rank $m-2$. ∎

For every integer level $l\ge1$, the equivalence classes of $e_{ij}\ge l$ form a partition into clusters (including singleton clusters). Write $b_l$ for the number of classes at that level. All are proper clusters since some edge has weight zero. The maximum tree restricts to a spanning tree within each cluster, by the path property just proved. Consequently
$$\sum_{\mathcal S_v}e_{ij}=\sum_{l\ge1}(m-b_l),\qquad
\sum_{\mathcal S_v}k_{ij}=\sum_{l\ge2}(m-b_l).$$
The one-layer modification therefore removes exactly $m-b_1$ units of lattice depth, not the full depth. This is the reduced *collision rank*, between one and $m-2$ at a bad prime and zero at a good prime. For three omitted points it is just the indicator of bad reduction.

## GM3. The spanning-tree height and exact degree

For each spanning tree $\mathcal S$ of the complete graph put
$$w_{\mathcal S}=\prod_{ij\in\mathcal S}(a_i-a_j),$$
using any fixed orientation of the edges. Define the Euclidean projective height $h_{\rm tree,2}$ of the vector $(w_{\mathcal S}^{-1})_{\mathcal S}$, with ordinary finite model height and Euclidean norm at infinity. This height is affine-invariant by the product formula. Define
$$r_{\rm tree}=[K:\mathbb Q]^{-1}\sum_{v<\infty}(m-b_1(v))\log Nv.$$

**Theorem GM3.** In the specified metric,
$$\boxed{\widehat{\deg}_{\rm norm}T_{\rm mot}=r_{\rm tree}-h_{\rm tree,2}+\tfrac12\log\binom m2.}$$
Tensoring by the inverse different adds exactly $(m-2)d_K$ to this degree.

**Proof.** At an embedding, in the coordinates $y_1=0$ the metric matrix is $B^*\operatorname{diag}(|a_i-a_j|^{-2})B$, where $B$ is the oriented complete-graph incidence matrix with the column for vertex 1 omitted. By Cauchy–Binet its determinant is $\sum_\mathcal S|w_\mathcal S|^{-2}$: a choice of $m-1$ rows has determinant zero unless it is a spanning tree, and then has determinant $\pm1$, as in GM2. Thus the determinant metric in this frame has norm the square root of that sum. The Euler vector has length $\sqrt{\binom m2}$, since every edge logarithmic evaluation equals one.

At a finite prime the maximum valuation of a tree product is $(m-1)g_v+\sum_{\mathcal S_v}e_{ij}$. The determinant lattice valuation of GM2 differs from it by precisely $m-b_1(v)$. Combining the finite degree and Archimedean determinant norm gives $\widehat{\deg}L=r_{\rm tree}-h_{\rm tree,2}$. The Euler line has degree $-\frac12\log\binom m2$ (its lattice is $\mathcal O_K x$), so subtracting it proves the formula. The tensor-product determinant identity proves the assertion about the different. ∎

For $m=3$ the reciprocal tree products are projectively the three differences: multiply them all by the product of those differences. Hence GM3 is NF2, with the same Euclidean metric. For larger $m$ the height is a different, actual projective height, not silently replaced by the cotangent height.

It does control the latter. At a place use deficits $\Delta_{ij}$ and $A_v$ of CT1. The mean log coordinate of the tree vector is obtained by averaging over all spanning trees; every edge has inclusion frequency $(m-1)/\binom m2$ by symmetry. Its subtraction does not change the global height by the product formula. In the maximum-norm height of the tree vector the resulting local contribution is
$$\max_{\mathcal S}\sum_{ij\in\mathcal S}\Delta_{ij}-(m-1)A_v.$$
For ultrametric distances, layer-cake summation over threshold partitions gives for a cluster of size $b$ its integrand contribution $(b-1)(1-b/m)$, whereas the contribution to $A_v$ is $b(b-1)/(m(m-1))$. Their ratio for $b\ge2$ is $(m-1)(m-b)/b\ge1$, because $b\le m-1$. At an infinite place the single-linkage surrogate of CT1 changes each log edge distance by at most $\log(m-1)$. The maximum-minus-mean expression for trees changes by at most $(m-1)\log(m-1)$, and $A_v$ by at most $\log(m-1)$. The Euclidean height is at least the maximum-norm height. Therefore
$$h_{\rm tree,2}\ge h_{\rm diff}-m\log(m-1).$$
A genuinely independent nonnegative lower degree bound for this quotient with different would imply a multi-marked height bound, but generally with collision-rank and rank-weighted discriminant budgets. Indeed $r_{\rm tree}\le(m-2)r_K(B)$. This is neither a proof of that lower degree nor a claim that the determinant alone gives sharp coefficient one for all configurations.

## GM4. Exact defect of polynomial logarithmic interpolation

There is a second, more geometric comparison at every finite place. Choose a generator of $\mathfrak g_v$, scale the translated coordinates by it, and call the integral coordinates $z_i$ with $z_1=0$. Consider the untruncated motion lattice
$$L_{\rm full}=\{y_1=0:\operatorname{ord}_v(y_i-y_j)\ge e_{ij}\}$$
in the normalized frame. The polynomial interpolation lattice $L_{\rm poly}$ is the image of the coefficient module $\mathcal O_v^{m-1}$ under evaluation of the polynomials $\sum_{j=1}^{m-1}b_j Z^j$ at the $z_i$. Polynomial differences are divisible by the coordinate differences, so $L_{\rm poly}\subset L_{\rm full}$. These are the evaluated elementary power vector fields tangent to the braid arrangement, before and after saturation. No freeness theorem about logarithmic sheaves is needed.

The determinant of the polynomial evaluation matrix is the Vandermonde product of all pairwise differences (delete the constant column and the row at $z_1=0$ from the usual Vandermonde matrix). Thus
$$\operatorname{length}(L_{\rm full}/L_{\rm poly})
=\sum_{i<j}e_{ij}-\max_\mathcal S\sum_{ij\in\mathcal S}e_{ij}
=\sum_{l\ge1}\sum_{\text{level }l\text{ clusters }C}\binom{|C|-1}{2}.$$
The last equality follows from the count of all internal edges and tree edges at each level. It vanishes exactly when all proper nontrivial clusters have size two. Truncating the lattice as in GM2 adds the independent one-layer correction $m-b_1$. These identities quantify precisely why ordinary polynomial tangent interpolation on the hyperplane arrangement does not automatically control all the logarithmic motions at a multi-collision: saturation has a full-depth defect when three or more marks approach one another.

For example, over a characteristic-zero DVR with parameter $t$, use $(z_i)=(0,t^k,2t^k+t^{k+1},1)$ for $k>1$ and velocity $t(dz_i/dt)$. Its pairwise log differences are integral: every rational difference $f$ in the DVR has $tf'/f$ integral. But the interpolating polynomial's coefficient vector need not be integral. Its second Newton divided difference at the first three points has a pole of order $k-1$, because the slopes between $0,t^k$ and $t^k,2t^k+t^{k+1}$ are $k$ and $k+t/(1+t)$ respectively, and their difference is divided by $2t^k+t^{k+1}$. Integral polynomials have integral Newton divided differences at integral nodes by polynomial division. This shows why simply pulling the power-field comparison back along a logarithmic family with coincident marks fails.

The motion lattice provides a concrete geometric target beyond optimizing trace or character maps. Its missing ingredient is a quotient-slope estimate or another weight-changing comparison controlling the actual saturation defects at all places. The determinant identity is not that estimate. In particular a generic differential of a characteristic-zero curve with logarithmic poles supplies an integral motion in $L_{\rm full}$, not automatically in the smaller polynomial interpolation lattice. One cannot import the geometric derivative as a nonzero arithmetic derivation on a number field.

## Verification

[check_log_motion.py](../computations/check_log_motion.py) was executed using exact arithmetic (Python with SymPy 1.14.0). It verified 300 local tree/cluster index instances, including independent enumeration of maximum trees in small rank, and 45 exact Gram determinant identities. These are finite checks of the combinatorial and linear-algebraic formulas, not of a global degree inequality.

**Subsequent correction:** the hypothesized blanket nonnegative or almost-nonnegative degree/minimum quotient slope for this entire higher-rank motion lattice is false, by the parallel-pair example in [Chapter 55](55-parallel-motion-counterexample.md). GM1–4 remain valid; no such uniform theorem can be used as the missing input. The rank-one arithmetic comparison and original GP remain open.
