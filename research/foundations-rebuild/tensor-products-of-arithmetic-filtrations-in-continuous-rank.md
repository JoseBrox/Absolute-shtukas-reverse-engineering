# Tensor products of arithmetic filtrations in continuous rank

**AP-007.34x8j32, 2 January 2027.** [Proof, 31 pages](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf) · [TeX](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.tex) · [Checks](../../computations/support/tensor_products_of_arithmetic_filtrations.py). Submitted for review.

## Which filtration optimizes the joint problem?

In each of two planes give the first basis vector height one and the other height zero. The line spanned by $e_1\otimes v_2+e_2\otimes v_1$ has height one for the sum of the heights. Testing the two factors separately gives it zero both times. We keep the larger joint test, including on such mixed subspaces.

Write $f$ for the cost of a subspace, with the sign of negative degree. At price $s$ take the largest minimizer of $f(A)-s\operatorname{rk} A$. These subspaces increase with $s$ when the cost is submodular. They give a filtration $\mathrm{HN}(f)$ by using price $-t$ at height $t$. Write $x\boxplus y$ for the tensor filtration with heights added. A test by $x$ subtracts the integral of the heights of $x$ on the tested subspace, times a nonnegative weight.

[Theorem 1](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf#page=3) preserves
$$
      \mathrm{HN}(H)=\mathrm{HN}(f)\boxplus\mathrm{HN}(g)
$$
after any finite list of tests by $x_i,y_i,x_i\boxplus y_i$ on the two factors and product respectively. The factors may have continuous rank. The hypotheses include the original rule on subquotients, the costs of sums of rectangles from two chains, and approximation of the tests by flags of finite-cost steps. All hold for zero initial costs in the stated rank systems. A [four-point example](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf#page=15) shows the risk in checking only individual rectangles and the initial semistability.

The proof varies one weight by a small symmetric random walk. At each step cut the factors into intervals of nearly constant slopes, sampling each interval in proportion to rank. The changes of three bounded means control the error through the sum of their variances. Conditioning the walk to reach a distant upper endpoint handles unbounded starting costs.

## A measured coefficient space on the original sample

[Theorem 11](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf#page=21) verifies the hypotheses and a one-sided extension for an arithmetic row with a fixed-dimensional coefficient space. In addition to the actual metric and old lattice changes, one may make joint tests after generic first reduction. The flag on the row can be genuinely vertical. The scalar side must come from the specified horizontal flag under the same map. Different tests need no common basis.

At a common quadratic penalty the true optimizer for a target $x\boxplus y$ is $z_X\boxplus z_Y$, the tensor of the two optimizers. The [signed response](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf#page=25) for a change retaining the scalar cost is the sum of the row responses shifted by the heights of $z_Y$. These heights can differ from those of $y$.

[Theorem 14](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf#page=26) gives one additional scalar flag forcing $z_Y=y$ at **every** penalty. Refine each interval of the desired chain by the cost slopes in that interval. Assign those slopes as heights in an adapted basis. This minimizes the Lipschitz constant of the correction among sums of scalar rewards. Its value on the product is the second moment norm of that list times the square root of the row rank.

At $y=0$ the two measurements with unchanged scalar data use the same extra flag. For $n$ positions the unnormalized linear infimum at $\sqrt n\Lambda$ equals $n$ times the original infimum at $\Lambda$. This includes the stated switches in the measured Witt quotient and the uniform signed Rees comparisons, with the [original height and error estimates](print/tensor-products-of-arithmetic-filtrations-in-continuous-rank.pdf#page=29) per position. The added condition is explicitly charged. This result uses a repeated target, the supplied arithmetic model and the original operators. It leaves open the product price for two general arithmetic factors after relaxation.
