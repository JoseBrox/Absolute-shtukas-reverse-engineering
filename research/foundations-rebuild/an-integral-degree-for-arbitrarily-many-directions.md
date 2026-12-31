# An integral degree for arbitrarily many directions

**AP-007.34x8j12, 31 December 2026.** [Paper, 25 pages](print/an-integral-degree-for-arbitrarily-many-directions.pdf) · [TeX](print/an-integral-degree-for-arbitrarily-many-directions.tex) · [Exact calculations](../../computations/support/integral_clifford_marks.py). Author proof, pending independent review.

How small can the volumes of many complementary subspaces be on one integral lattice? For $q$ named half-dimensional subspaces in a Euclidean lattice of covolume one, assume every two are complementary over the rationals. A *mark* is one of these subspaces. Its height is the log covolume of its primitive lattice divided by the **ambient** dimension. The smallest possible average height, allowing the dimension to vary, is

$$
                    \frac18\log\frac{2(q-1)}q .
$$

Equality requires every pair to split the lattice integrally, and every principal angle between distinct marks to have squared cosine $(q-2)/(2(q-1))$. This follows by multiplying the pair volume identities, bounding the mean squared cosine by the trace of the sum of projections, and applying Jensen's inequality. The [first two theorems](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=2) determine the metric in graph coordinates.

## A lattice in every size

Three directions give the [three-mark plane](a-product-degree-on-independent-four-letter-blocks.md). For four, the fourth graph at equality must satisfy $T^2-T+I=0$. This recovers the Eisenstein integers and, in the smallest dimension, exactly the reference form of [CP109-G §4](../intrinsic-comparison/four-directions.md).

For $q=m+2$ the [general construction](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=5) uses the integral Clifford algebra with $e_i^2=1$ and $e_i e_j+e_j e_i=1$ for $i\ne j$. The axes are its even and odd parts. The other marks are the graphs of left multiplication by the $e_i$ from even to odd. Every pair splits integrally because each $e_i$ and each $e_i-e_j$ for $i\ne j$ squares to one.

The integral symmetries force the inner product up to scale and imply nonnegative normalized log covolumes on every primitive sublattice, also on independent products. The derived rational row spaces are exactly the right submodules for the even algebra. The [degree](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=8) is minus normalized log covolume in the indicated metric. It has the exact product, image-index and Jacobian laws and allows arbitrary positive definite row covariances.

## One degree under enlargement

The finite minimum changes with $q$. [Theorem 6](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=9) calculates the change for every derived relation by a compression of an orthogonal complex structure. The primitive lattices of the old relations replicate integrally. Their normalized prime indices stay unchanged. The heights increase to a limit that is independent of every later enlargement.

[Proposition 8](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=12) realizes the limit on a finite lattice of twice the initial rank. Each single mark now has height $(\log 2)/8$, the least common value for such Euclidean models with unbounded numbers of directions. The reflections through the marks anticommute. The reference heights here are positive. CP109-G also describes a separate correction assigning zero to individual steps.

## Mixed determinants

Let $A$ have $l$ rows and put one mark on each of its $2l$ columns. A mark may come from any one of the factors, with full spaces in the others. Let $B$ insert the primitive bases in the common product lattice of rank $D$, and assume $L=(A\otimes I_D)B$ is invertible. [Theorem 9](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=13) and [Corollary 16](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=22) give the sharp bound

$$
 \frac2D\log|\det L|\le
  \inf_{z_i>0}\left[\log\det(A\operatorname{diag}(z)A^t)
                       -\tfrac12\sum_i\log z_i\right]-l\log2 .
$$

A positive operator density turns the determinant into a logarithmic integral. Only three trace moments are needed to bound it by a cubic polynomial. This extends the [comparison on independent triples](a-mixed-prime-invisible-to-every-scalar-minor.md).

[Sections 10–12](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=15) prove a second comparison for arbitrary ranks using the individual heights and pair overlaps. On products, a predicate may be an increasing Boolean function of memberships, choosing one mark in each used factor. Its height is the sum of the half heights times the individual influences. The elementary bound holds for every such predicate on up to eight factors and up to 36 factors in the finite three-mark model, with unlimited columns and arbitrary changes of support. It includes the seven original subspaces of CP109-G together.

[Theorem 15](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=21) gives a sharp test for requiring the elementary bound on all these predicates individually in one common Euclidean metric. Put $c_q^2=2(q-1)/q$, $c_\infty^2=2$, and $Z=\sum_j(\log c_{q_j})\varepsilon_j$ for independent fair signs. The requirement holds exactly when $\mathbf E(Z-x)_+\le \log(1+e^{-x})$ for all real $x$. This is convex order against the standard logistic distribution. The first failing numbers of factors for $3,4,\infty$ directions are respectively $146,73,25$. The first threshold is due to the [Euler team calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/263bbdf4850a3ffd0cc1b02820d9c27eaffd8ef1/mailbox/AP-007-34x8j12-mixtures-independent-check.md). These are thresholds for one-row feasibility with the enlarged list of elementary predicates. The joint comparison for arbitrary row metrics is stronger.

## The same four inner marks at two and seven

[Section 14](print/an-integral-degree-for-arbitrarily-many-directions.pdf#page=23) uses the actual four inner marks of CP109-G3. Two integer matrices of sizes 16 and 32 each allow the only possible nonunit Smith entries to be $2^h$ and $2^h7^k$, with arbitrary $h,k\ge0$. In the larger construction all twelve pair indices on the two sides are one. More generally, for integral $T$ with $T,T-I$ unimodular, the cokernel $X/b(T)X$ occurs for every integer polynomial $b$. The proof eliminates the axes and diagonal to give a tensor product over $\mathbf Z[t]$.

These are actual image indices. The [deficit of the scalar comparison](a-rank-comparison-for-systems-of-flags.md) is a different quantity. Matrix size 16 here does not identify a separate sixteen-letter construction.
