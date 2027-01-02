# The exact tensor product law for finite systems after relaxation

**AP-007.34x8j41, 2 January 2027.** [Proof, 43 pages](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf) · [TeX](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.tex) · [Checks](../../computations/support/tensor_products_after_relaxation.py). Independently reviewed and accepted within the stated arithmetic rank model. [Edition audit](../../mailbox/AP-007-34x8j41-independent-audit.md).

## Can minimizing the degree change the cost of a tensor product?

In the [arithmetic rank space of j21](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L2439-L2487), the cost $\phi(T)$ is the least limiting value of the negative arithmetic degree divided by $m!$ among representatives of $T$. A change of vanishing rank can change the limiting cost. Even if the two factors have minimizing representatives, a better representative might couple all the entries of their product.

Call a subspace **free** here if its cost is zero. A finite system uses a fixed finite collection of linear equations whose coefficients have logarithmic Weil height $O(m!)$, free input constraints, and projection to any designated output rows. Different equations in one system may use the same sample sites.

[Theorem 1](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=2) gives the product law for a finite system $T$ on $r$ rows and **any independent subspace** $U$ on $p$ rows of finite cost. Write $t,u$ for their ranks. In the array of $rp$ rows let $Y$ impose $T$ down each column and $Z$ impose $U$ along each row. Then
$$
\begin{aligned}
 \phi(Y\cap Z)&=u\phi(T)+t\phi(U),\\
 \phi(Y+Z)&=(p-u)\phi(T)+(r-t)\phi(U).
\end{aligned}
$$
This includes systems with arbitrarily many equations, of fixed size before the factorial limit. It also holds if $T$ can be enclosed from inside and outside by such systems with rank gap tending to zero.

For two independent decreasing filtrations $x,y$ suppose $x$ takes only finitely many steps of this kind and $y$ has finite integrated cost. In $x\boxplus y$ add the heights on the two chains. Write $\mu_x,\mu_y$ for the measures whose upper tails are the ranks, and $\mathcal F(x)=\int\phi(x_s)\,ds$. The [cost at a threshold](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=42) satisfies
$$
 \phi((x\boxplus y)_s)=\int\phi(x_{s-v})\,d\mu_y(v)+\int\phi(y_{s-v})\,d\mu_x(v)
$$
almost everywhere, and $\mathcal F(x\boxplus y)=p\mathcal F(x)+r\mathcal F(y)$. If $x$ has height one on $T$ and zero on the quotient, the first integral is $\mu_y([s-1,s))\phi(T)$.

## Four ingredients of the proof

* For [intersections](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=12) estimate how much can be saved by enlarging a representative on a small part of an independent sample. Sort many independent copies by sums and intersections to bound the savings on an arbitrary part. Evaluate formal solutions of the equations using a growing space of monomials in their actual coefficients.
* [Invariant graphs](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=15) give scalar endomorphisms of a row. The price of a subspace over this field is the height of its list of maximal minors. The heights recover [nonarchimedean absolute values](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=23) on countable subfields, with the product formula. These absolute values describe the limiting height. They have no asserted identification with particular primes of the number field.
* The [possible loss on the sum](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=33) is unchanged by invertible scalar changes and by adding a linear combination of free maps from one block to another. To control cancellation, compare a weighted output with all its formal coefficients before evaluation. The two bounds have ratio at most the ratio of the dimensions of consecutive coefficient spaces.
* [Rational matrices on many copies](print/the-exact-tensor-product-law-for-finite-systems-after-relaxation.pdf#page=35) reduce an equation to a relation admitting lifts on almost all of the chosen output rows. The rank obstruction converges to a maximum on invariant free subspaces. One nonzero column in such a subspace gives a common denominator for the lifts. Keeping all lifts avoids choosing a free section. The remaining rank error is controlled on copies of a fixed kernel.

The argument starts with the simultaneous determinant model and its product rule on defining representatives. It leaves open two arbitrary finite-cost subspaces with no control of their presentations. The program checks finite examples by exact arithmetic.
