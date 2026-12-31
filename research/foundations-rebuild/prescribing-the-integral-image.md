# Prescribing both the real minimum and the integer image

**AP-007.34x8j7, 31 December 2026.** [Paper, 23 pages](print/the-cost-of-prescribing-the-integral-image.pdf) · [TeX](print/the-cost-of-prescribing-the-integral-image.tex) · [Exact calculation](../../computations/support/prescribed_projection_image.py). [Independent audit passed](ap34x8j7-prescribed-image-audit.md).

Consider the equations $3w_1+4w_2=x$ and $5w_1=x$. The minimum of $w_1^2+w_2^2$ over real solutions is $x^2/25$ in either case. The first equation has integer solutions for every integer $x$. The second requires $5\mid x$. In the actual image coordinate $x=5z$ the second minimum becomes $z^2$.

This paper asks which equations give both a prescribed real minimum and a prescribed lattice of integer values, and how large their solution lattice must be.

## Why the number of equations changes

Take a positive definite rational form $R$ on $\mathbb Z^r$. Prescribe a finite-index sublattice $\Gamma=A\mathbb Z^r$, where $A$ is a basis matrix. In a system of integer equations on $(x,w)$ we want the least real value of $\|w\|^2$ to be $x^{\mathsf T}Rx$ and the integer values of $x$ admitting an integer lift to be exactly $\Gamma$.

The volume $H$ is the covolume of the integer solutions in $w$ at $x=0$. Write $\mathcal D(B)$ for the least common denominator of all minors of a matrix $B$. The number $\mathcal D(A^{\mathsf T}RA)$ always divides $H^2$. The [main theorem](print/the-cost-of-prescribing-the-integral-image.pdf#page=3) gives the **least uniform number of equations** for the upper bound

$$
H^2\le C\,\mathcal D(A^{\mathsf T}RA).
$$

Suppose $\mathbb Z^r/\Gamma$ needs at most $t$ generators, where $0\le t\le r$. Allow sufficiently many unit coordinates for $w$, bounded in terms of $r$ alone.

| Allowed prime divisors of the index | Least number of equations | Dependence of $C$ |
| --- | --- | --- |
| A fixed nonempty finite set $S$ | $r+\max(t,1+\min(r,2))$ | $r,S$ |
| Arbitrary primes | $r+\max(t+2,1+\min(r,t+2))$ | $r$ |

The restriction in the first row is only on the index. The entries of the metric may use any primes.

To see the source of the difference, project the lattice onto the prescribed directions. The fractional parts of pairings on these directions have to cancel against those in the perpendicular space. At a fixed prime one can absorb a bounded power of that prime in $C$. At varying primes the proof instead represents the remaining finite pairing, including its anisotropic part. The [last obstruction](print/the-cost-of-prescribing-the-integral-image.pdf#page=14) uses the product formula for Hasse invariants. When all directions are constrained one can force *every* prime available to a proposed constant to see a prescribed local form.

## The graph at two and seven

The [earlier midpoint construction](a-midpoint-on-the-original-walks.md) uses 16 midpoint equations per pair and a separate restriction on residues. Here the equations themselves must produce the graph. Use the same [two systems on 168 coordinates](joint-integral-observations.md) and retain the original correlations involving the kernels of the readings.

* [Theorem 11](print/the-cost-of-prescribing-the-integral-image.pdf#page=19) gives 261 endpoint equations and **24 midpoint equations** per pair, using 48 positions already required to have zero endpoint. For $N$ copies the counts multiply by $N$, allowing arbitrary coupling. The integer image is the prescribed graph at $M=2^v7^d$, $v\ge0$, $d\ge1$. The codimension of the graph over the rationals inside the joint support is eight, accounting for the eight additional directions at large depth.
* For every fixed admissible rational covariance all 24 are necessary at sufficiently large $M$. [Corollary 12](print/the-cost-of-prescribing-the-integral-image.pdf#page=21) proves necessity **already modulo seven** for an explicit graph and covariance and for a sequence approaching the sharp degree. The inverse form is a unit at seven on the 16-dimensional quotient and on the eight directions read by the graph. Projecting the lifted congruences perpendicular to the metric directions therefore forces eight independent vectors.
* For fixed $N$, the [full volume estimate](print/the-cost-of-prescribing-the-integral-image.pdf#page=19) is uniform in both the covariance and the modulus. For fixed covariance the covolume is bounded above and below by constants times $M^{8N}$. The volume at endpoint zero can be kept bounded. The [return count](print/the-cost-of-prescribing-the-integral-image.pdf#page=22) gives the same degree as before. Its asymptotic formula uses fixed equations as the walk length grows.

There is also a general test for a change that is zero on some directions. On the lattice $J$ of unchanged directions, twice any vector has an integral least split at one midpoint. Thus $2J\subseteq\Gamma$ is necessary. With enough zero endpoint positions [Proposition 8](print/the-cost-of-prescribing-the-integral-image.pdf#page=16) proves sufficiency. The stronger volume estimate in [Theorem 9](print/the-cost-of-prescribing-the-integral-image.pdf#page=17) assumes $J\subseteq\Gamma$, as holds for the two systems above.

## Reproducing the calculation

Run `python3 -B computations/support/prescribed_projection_image.py` from the repository root with assertions enabled. It imports the earlier [coordinate definitions](../../computations/support/cp397_midpoint.py) and [rational comparison](../../computations/support/cp397_simultaneous_lifts.py). The calculation was checked with Python 3.12.14 and SymPy 1.14.0. It normalizes the actual lattices separately at two and seven, verifies the two unit determinants at seven by exact arithmetic and checks small examples of the lower bounds. The general existence arguments are in the paper.

The graph and the original correlations are those of this particular pair of systems. The common comparison for all original signed maps remains open.
