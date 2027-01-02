# The arithmetic cost of an infinite tensor filtration

**AP-007.34x8j42, 2 January 2027.** [Proof, 33 pages](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf) · [TeX](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.tex) · [Checks](../../computations/support/infinite_tensor_filtrations.py). Independently reviewed and accepted within the stated arithmetic rank model. [Edition audit](../../mailbox/AP-007-34x8j42-independent-audit.md).

## What happens at a single threshold?

In the [arithmetic determinant model of j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L186-L354), let $\phi(T)$ be the minimum limiting negative arithmetic degree, divided by $m!$, among representatives of a subspace $T$ of the first rank ultraproduct. A filtration $x$ on $r$ rows is a decreasing left continuous chain of subspaces $x_s$ running from the whole space to zero. Its height measure $\mu_x$ has upper tails $\mu_x([s,\infty))=\rho(x_s)$, where $\rho$ is rank. Write $\Phi(x)=\int\phi(x_s)\,ds$ for its integrated cost.

Consider independent filtrations $x,y$ on $r,p$ rows with finite integrated costs. Independence means disjoint sets of sample sites. Their tensor filtration $x\boxplus y$ is formed by adding heights, including all ties at a threshold. Suppose that for almost every $s$, the step $x_s$ is given by a fixed finite system of linear equations with coefficients of logarithmic Weil height $O(m!)$, zero-cost input constraints and projection to specified rows. Each height may use its own system. For example apply a fixed invertible matrix with such entries to a continuous filtration of zero cost.

[Theorem 1](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf#page=2) gives
$$
\begin{aligned}
 \phi((x\boxplus y)_z)
   &=\int\phi(x_{z-v})\,d\mu_y(v)+\int\phi(y_{z-v})\,d\mu_x(v),\\
 \Phi(x\boxplus y)&=p\,\Phi(x)+r\,\Phi(y).
\end{aligned}
$$
The first identity holds almost everywhere in $z$. [Part V](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf#page=26) gives it also at every specified $z$ for which $x_{z-v}$ has a finite system for $\mu_y$-almost every $v$. In particular it holds **everywhere** if every first step has a finite system. It allows unbounded supports, singular measures and common atoms. Either integral at a specified threshold may be infinite.

## Why might a limit lose cost?

The [finite formula](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/0d7c1dc3f8f537b08223736722da7827d9925934/research/foundations-rebuild/print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.tex#L181-L298) assigns a price to a sum of rectangles. A narrow strip straddling a threshold has small rank. A change of small rank can save a large amount on the determinant. To bound that saving we need estimates uniform even on shrinking intervals of the second factor.

* [Polynomial solutions](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf#page=8) of a linear pencil approximate its evaluated kernel. The sum over degrees of the missing ranks is at most $2d(3+\log d)$ times the generic rank for $d\ge1$ independent parameters. This holds in either order. The proof counts the same coefficients first by the initial term and then by degree in one direction. An example in $t$ equations has total missing rank $dt$.
* [On an interval](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf#page=16) subtract the contribution of the slopes of the second cost, weighted by the ranks of the actual intersections with its minimizing flag. The remainder is nonnegative. At the lift of a first space $T$ it equals the second rank increment times $\phi(T)$. A two-sided estimate controls any saving as a function of the relative rank change, uniformly in the second interval. Using one average slope instead can give a negative remainder.
* [At a fixed threshold](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf#page=28) the lower bound keeps both nonnegative terms on each piece of the strip. To get the upper bound sample the two chains separately. When both sample points change at once, advance the first one before the second. The half-open intervals then assign every atom to the correct price. An example on seven nodes would charge 200 against a target of zero in the reverse order.

[Two separate lower bounds](print/the-arithmetic-cost-of-an-infinite-tensor-filtration.pdf#page=27) hold for arbitrary independent filtrations, with no presentations or cost bounds. Adding them in that generality remains open. The program tests the finite counts, slope estimates and sampling argument by exact arithmetic.
