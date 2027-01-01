# The joint law of arithmetic filtrations

**AP-007.34x8j20, 31 December 2026.** [Paper, 44 pages](print/the-joint-law-of-arithmetic-filtrations.pdf) · [TeX](print/the-joint-law-of-arithmetic-filtrations.tex) · [Exact checks](../../computations/support/joint_law_of_arithmetic_filtrations.py). [Independent edition audit](../../mailbox/AP-007-34x8j20-exact-edition-audit.md). The references to Lean identify the source results used. The new theorems are not formalized.

For two independent bits $A,B$, each pair in $A,B,A+B\bmod 2$ is independent. The information in each pair is the same. In the geometry of filtrations, each pair has an ordinary joint normal law in the construction by means of slopes. But the three pairwise sums, formed by doubling a midpoint in the space of filtrations, agree. No three jointly distributed real random variables could satisfy both properties.

This is why the order of the argument matters. We prove which joint laws can be used, construct the operations on the original subspaces and then apply the laws separately where they hold.

## From equations to Gaussian laws

Use decreasing filtrations in a module of real rank one, with the rank of the step at $a$ giving the probability of a height at least $a$. The starting filtrations come from real coefficients at finitely many sites and finite permutations of the words. Close under nonnegative multiples, Harder–Narasimhan fibres on the projective line and limits in the filtration metric. These are the centered points.

- [Sections 4–8](print/the-joint-law-of-arithmetic-filtrations.pdf#page=9) prove a joint normal law for any compatible list, conditional on the invariant subspaces that have invariant complements. Compatibility means that the steps distribute under sums and intersections. To recover the conditional variance in the original module, count how often independent placements of the same threshold are passed. The two opposite counts give complementary subspaces even when some variances vanish.
- [Sections 9–12](print/the-joint-law-of-arithmetic-filtrations.pdf#page=17) decompose the whole system of equations into measurable families, preserving the linear maps and the Harder–Narasimhan fibres at both new and old marks. A further passage to models with exact products preserves the centered cone. The paper gives the possible losses on other equations.
- [Section 13](print/the-joint-law-of-arithmetic-filtrations.pdf#page=25) bounds the pairing of the information of two finite variables by their Shannon mutual information, gives a lower bound and proves data processing. Equality holds for two homomorphisms out of a uniform finite group. Equality for arbitrary pairs remains open.

## The Witt action and the prime

[Sections 14–19](print/the-joint-law-of-arithmetic-filtrations.pdf#page=28) recover the same spectral parts in the normalized components. The scale change must be made on the initial profiles throughout a construction. Dividing the final heights alone generally changes the marks. At coordinate $u$ on the circle, the isometry for a translation by $s$ carries a Witt scalar graph with coefficient $\chi$ to the graph at $u+s\bmod 1$ with coefficient $F^{\lfloor u+s\rfloor}\chi$. Thus one turn acts by Witt Frobenius $F$ at every depth.

For ordinary linear readings on one uniform tuple, the covariance matrix in a component is the matrix of the original pairings times a single variable $\Lambda$, the conditional variance of the normalized bit. [Section 20](print/the-joint-law-of-arithmetic-filtrations.pdf#page=36) represents the events of $\Lambda$ by the same complementary subspaces globally and at every finite place, including the full tower of primitive reductions. In an adelic model $0\le\Lambda\le 2^{18}$ and its mean is one. In the construction by means of slopes $\Lambda=1$.

## How much of the space of distributions survives?

In one block let $x$ read the lowest $d$ digits of $X$, let $y$ read all $n$ digits of $Y$, and let $l$ read the lowest $d$ digits of $X+p^{d-1}Y$. The two residues are jointly uniform. Use weight of norm one per digit. The two sums $T=x+y$ and $C=x+l$ belong to three distinct compatible lists. In the list containing $x,y$ the contrast $x-C/2$ is normal of conditional variance $\Lambda/2$ and independent of $(T,C)$ given the component.

[Sections 21–23](print/the-joint-law-of-arithmetic-filtrations.pdf#page=38) restrict all three lists to the same rectangle of values of $T,C$. This bounds the image of the subspace of distributions of order zero modulo the actual sum discarded by the Witt pairing. An inequality on subquotients multiplies the bounds across blocks, without assuming products for arbitrary equations. One prescribed pair of grid entries works for all stages, all blocks and all origins.

For ratio $q$, with $\Lambda=1$, the surviving rank for $b$ blocks of depths $d_i$ lies between

$$
 \prod_i \frac{1}{2^{18}q^2\sqrt{n d_i}}
 \quad\text{and}\quad
 \prod_i \frac{1}{q^2\sqrt{n d_i}}.
$$

In the local jet duality proof one can replace $p\ge q^{10b}\mathfrak h$ by $p\ge\mathfrak h(1+\sqrt{\log(128q)})$ in this normalization, with the other source parameters unchanged. Section 23 gives the version for arbitrary adelic models and states the stronger separation for a polynomial with nonzero value. This improvement concerns that local proof. It makes no claim that every other use of a large auxiliary prime can be removed.

The last row still uses the actual prime-dependent scalar $p^{d-1}$. A global lift with its arithmetic cost requires the comparison of the original marked maps.
