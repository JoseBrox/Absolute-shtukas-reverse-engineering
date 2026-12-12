# A second construction from the statement bundle

The starting specification is [Alpöge’s statement bundle](https://alpo.ge/statements_only.tar.gz), SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`. In particular the rational target in `AbcInequalityRationals.lean` concerns a coprime sum $a+b=c$ and a height controlled by the product of the distinct primes of $abc$. This is a separate attempt at a definition from that specification. No definition or proof is attributed to the statement archive. The results are proposed for review.

## The construction in brief

Take $z=a/c$. A finite cover gives all its inverse images as a set with arithmetic symmetries. Over each prime there are two lattices of functions on the set. One consists of integral functions, the other of functions pairing integrally with them by trace. The difference between the lattices measures ramification. We retain the local Frobenius shifts and use the ordinary Euclidean length on the functions at infinity.

1. [SC1](finite.md) defines the finite permutation model and bounds the degree of every quotient. In rank one a tame ramified prime can pay at most once.
2. [SC2](kummer.md) tests adjoining roots of $z$ and $1-z$. On explicit iterated rational points even the best global line can fall short of the height by nearly one third.
3. [SC3](central.md) passes to $Y^2=X^3+1$, divides a point on this curve by $N$ and adjoins one more root. Translations in this cover need not commute. The resulting block of functions sees all three boundary points simultaneously. After taking a determinant and descending, its degree differs from the reduced radical plus the normalized field discriminant by at most $h(z)/N+O(\log(2N))$, with explicit constants in (12).
4. [SC4](rigidity.md) gives the exact transverse minimum for a three-point derivative up to an additive half. An interval-wide replacement is rigid up to the sharp growth scale $\log H\asymp\sqrt L$.
5. [SC5](permutations.md) allows arbitrary permutations of the labels. For subquadratic root growth, a field of bounded degree shared by the fibers forces affine splitting, even if the field changes with the interval.
6. [SC6](approximation.md) derives the exact Ridout target conditional on the specified effective Subspace proposition, with a smaller sufficient constant. It proves the elementary quadratic Roth case and gives a moving-lattice test for the last exceptional point.

**Open.** We need an independent lower bound on this degree in terms of $h(z)$. The last section of SC3 computes exactly how a geometric lattice can lose repeated prime factors on passing to the normalized arithmetic lattice.

[Checkpoint SC01](../../../checkpoints/CP-SC01-finite-permutation.md) · [Checkpoint SC02](../../../checkpoints/CP-SC02-interval-rigidity.md) · [Checkpoint SC03](../../../checkpoints/CP-SC03-effective-approximation.md) · [Experiment index](../README.md)
