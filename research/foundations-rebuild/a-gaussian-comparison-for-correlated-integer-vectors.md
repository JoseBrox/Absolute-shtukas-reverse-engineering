# A Gaussian comparison for correlated integer vectors

**AP-007.34x8j36a, 2 January 2027.** [Paper, 14 pages](print/a-gaussian-comparison-for-correlated-integer-vectors.pdf) · [TeX](print/a-gaussian-comparison-for-correlated-integer-vectors.tex) · [Finite checks](../../computations/support/gaussian_coupling_by_triangles.py). Submitted for review.

## A difference of two lattice Gaussians

Take three random vectors in $\mathbf Z^e$. Suppose that all six directed differences have one finite law $p$, supported in the ball of radius $\sigma/16$ about zero. This holds for three independent copies of any vector of diameter at most $\sigma/16$. It also holds for some laws without any mass at zero.

[Theorem 1](print/a-gaussian-comparison-for-correlated-integer-vectors.pdf#page=2) constructs two vectors $F,G$ with the same marginal law proportional to $\exp(-|f|^2/(2\sigma^2))$ and $F-G$ of law $p$. Their joint mass is symmetric in the two endpoints. The sum of absolute first differences of the law of $(F,F-G)$ in each coordinate of $F$ is $O(1/\sigma)$ with an absolute constant.

At each vertex choose a triangle of the three observations pointing into the Gaussian. Correct the two edges meeting this vertex and make the opposite correction on the third edge. The other vertex totals are undisturbed. Correct the resulting errors in the signed difference totals by symmetric weights on each family of parallel edges. The remaining marginal error contracts. This works even for repeated vertices and very rare differences.

## One joint height bound is enough

Use [the arithmetic model and the profiles of j36](arithmetic-height-from-a-single-gaussian-family.md). On factor $a$ let $D_a$ be the sum of the integrals of the digit weights against $d\mu$ and set $D=\sum_a D_a$. Use at most $h$ digits with weights bounded by $A(\mu/t)^\lambda$ on $0<\mu\le t$ and compact support there. Fix an eligible prime $Q$.

[Theorem 3](print/a-gaussian-comparison-for-correlated-integer-vectors.pdf#page=6) assumes a joint Gaussian bound $D\log\sigma+B+o(1)$ for the regularized height at penalties growing faster than $(\log\sigma)^{3/2}$. Let $V$ be any full joint reading in the given rank-$e$ product of orders. Choose $c_a\ge1$ such that $\sum_a |v_a-w_a|^2/c_a^2\le1$ for any two possible values $v,w$ of $V$ in the given bases. Then its integrated height satisfies

$$
 \Phi(P_V(g))\le\sum_a D_a\log c_a+2B+C_{Q,\lambda}\,e A t h^2 .
$$

The dimension enters the error only linearly. One may take all $c_a$ equal to the diameter with a lower cutoff of two. Independent groups may use their own diameters. We retain all correlations of the target and use a single right filtration for both ordered comparisons. Different shift depths may end inside the same block.

For [the original CP397 cut](print/a-gaussian-comparison-for-correlated-integer-vectors.pdf#page=13), the matching upper bound would follow from a joint estimate on **any** number $M_k$ between one and $2^{16n}$ of Gaussian integers with the original profile $w_k$ on each and $B_k=O(M_k S^2 k^2)$. No splitting of the joint price into individual prices is required. The upper bound on the Gaussian side remains to be established. This result leaves the obstruction for the old signed pair intact.

Only finite identities have been checked computationally. No new Lean certification.
