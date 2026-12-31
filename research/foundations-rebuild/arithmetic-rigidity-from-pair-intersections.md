# Arithmetic rigidity from pair intersections

**AP-007.34x8j13, 31 December 2026.** [Paper, 39 pages](print/arithmetic-rigidity-from-pair-intersections.pdf) · [TeX](print/arithmetic-rigidity-from-pair-intersections.tex) · [Exact calculations](../../computations/support/rigidity_from_pair_intersections.py). Author proof, pending independent review.

Can one recover several arithmetic tensor factors from subspaces given on a single lattice? The [preceding paper](an-integral-degree-for-arbitrarily-many-directions.md) built explicit tensor models with a compatible degree. Here the input is one Euclidean lattice of covolume one. There is no prescribed algebra action, tensor decomposition or integral splitting of the pairs.

There are two results. [Theorem 2](print/arithmetic-rigidity-from-pair-intersections.pdf#page=7) recovers the arithmetic of systems of equations, under a slope condition. [Theorems 23 and 24](print/arithmetic-rigidity-from-pair-intersections.pdf#page=29) give a sharp upper bound and an equality criterion for mixed determinants directly on the original marks, with no slope assumption.

## Inferring the factors

A mark is a rational subspace of half the ambient dimension $D$. Its height is the log covolume of its primitive lattice divided by $D$. In each family, every two marks are complementary over the rationals. A lattice is semistable if every primitive sublattice has covolume at least one.

Suppose the ambient lattices are semistable, the number of families is fixed, and each family has a growing number of marks. Assume each mean height tends to $(\log 2)/8$ and that across any two families the mean dimension of intersection is at least $(1/4-o(1))D$. Then on any fixed number of uniformly sampled distinct names per family, the arithmetic of the original marks converges to that of the tensor product of the [finite Clifford models of the limiting degree](an-integral-degree-for-arbitrarily-many-directions.md#one-degree-under-enlargement).

In [one calculation](print/arithmetic-rigidity-from-pair-intersections.pdf#page=4), use four marks in each of two families. In each, use the first two as axes, the third as diagonal and read the fourth as a graph. Extend the resulting graph operator by zero on the second axis. The difference of these operators in the reference of rank 64 has kernel fraction $3/8$, kernel covolume $11664$ and 40 nonzero elementary divisors, all units. Computing that volume requires the angle between two subspaces in the same kernel.

## What converges

For family $a$ with $Q_a$ marks and mean height $\bar h_a$, set

$$
 e_a=4\bar h_a-\log\sqrt2+\frac1{2(Q_a-1)} .
$$

Sum the $e_a$ and the positive shortfalls of each mean cross intersection fraction from $1/4$, obtaining $\epsilon$. Normalize all statistics by the rank of one ambient row, separately in each realization. For a fixed system of equations the expected errors in dimensions and in the full signed elementary-divisor tables are $O(\epsilon)$. The expected errors in primitive heights and in the logarithms of nonzero singular values, tested against Lipschitz functions, are $O(\sqrt\epsilon+\epsilon)$. Both orders are attained.

For the finite tables, count exponents at least $j$ and at most $-j$ separately for every prime $p$ and $j\ge1$. Sum the absolute errors with weights $\log p$. The estimate allows the primes to move. [Corollaries 3 and 4](print/arithmetic-rigidity-from-pair-intersections.pdf#page=8) treat congruences with witnesses at every depth and subsequent maps between two actual, possibly unsaturated images. [Corollary 14](print/arithmetic-rigidity-from-pair-intersections.pdf#page=18) compares the literal congruence images on a common summand.

The same bounds are uniform over equations chosen **after** the tuple is seen. With a fixed list of words in the projections, count all rows, including witnesses, as $n$. Let $L$ be the sum for the scalar matrices of the log denominator indices and the positive logarithms of their singular values. The finite estimate costs $C(n+L)\epsilon$. The real estimate adds $Cn\sqrt\epsilon$ at identity row metrics. The paper also treats arbitrary positive definite row metrics and controlled negative slopes.

## How one comparison serves all equations

Near the minimum, reflections in distinct marks nearly anticommute within a family. The cross intersection bound forces approximate commutation across families. [Sections 5–7](print/arithmetic-rigidity-from-pair-intersections.pdf#page=10) turn the errors in a fixed integral multiplication table into maps of small rank using the lattice volume identity. Their common kernel carries an exact algebra action.

At each prime, two enlargements with coprime polar determinants give an integral matrix algebra after bounded replication and unramified extension. At infinity one intertwining isomorphism has small total logarithmic distortion. [Sections 9–13](print/arithmetic-rigidity-from-pair-intersections.pdf#page=16) then split off a summand common to the original space and the exact subspace locally. Only the small remaining summands pay for the scalar entries. Global coarea bounds the positive finite indices and the very small real singular values together.

[Slope control matters](print/arithmetic-rigidity-from-pair-intersections.pdf#page=27). A triangular deformation of two copies splits every pair integrally and approaches the optimal volumes, yet on **every** ordered quadruple a polynomial relation that vanishes in the reference has rank a quarter of the total.

## A sharp upper bound for any number of families

Use $b=2l$ columns of named marks, with any repetitions and changes of family. Take a real $l$ by $b$ matrix $A$, let $B$ insert the primitive bases, and assume $L_A=(A\otimes I_D)B$ is invertible. Give each family a target squared cosine $\rho$ in $[1/4,1/2]$. Within the family the pair error is twice the normalized log index plus the mean excess of $-\tfrac12\log(1-x)$ over its tangent at $\rho$, evaluated on the squared principal cosines $x$. Across families it is the trace of the product of the two orthogonal projections minus the dimension of intersection, divided by $D$. Let $\Delta_*$ be the largest sum of incident errors at a name.

For families with at least three names the result is

$$
 \frac2D\log|\det L_A|\le
  \inf_{z>0}\left[\log\det(A\operatorname{diag}(z)A^t)-\frac12\sum_j\log z_j\right]
    -l\log 2+C b\Delta_* .
$$

The constant is absolute. For a single family one may use the largest individual error. The error vanishes at the exact finite minima and on their limiting models with their respective angles. The proof retains the fourth-order remainder in the cubic interpolation of the logarithm. It controls mixing between families while the second moment cancels the first-order changes in the individual heights.

At zero error equality holds exactly when the following scalar reflections approach a full exchange of pairs. Project onto the row space of $A\operatorname{diag}(\sqrt z)$ by $P(z)$ and use $I-2P(z)$. In the closure there must be a reflection which, in orthonormal bases within each set of repeated names, exchanges pairs of basis vectors bearing distinct names in the same family. The [stability estimate](print/arithmetic-rigidity-from-pair-intersections.pdf#page=37) controls squared distance to partial exchanges and the number of unmatched dimensions. [Two examples](print/arithmetic-rigidity-from-pair-intersections.pdf#page=38) show why the closure matters and why mixing two different families can be strict.

The claims require the stated pair measurements on the lattice being studied. They do not identify a separate original sixteen-letter chart or establish extremality for an external arithmetic source.
