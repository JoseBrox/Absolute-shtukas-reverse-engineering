# One opposite for a growing sum of prime indices

**AP-007.34x8j40, 2 January 2027.** [Paper, 28 pages](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf) · [TeX](print/one-opposite-for-a-growing-sum-of-prime-indices.tex) · [Finite checks](../../computations/support/one_opposite_for_a_growing_sum.py). Independently reviewed and accepted within the stated arithmetic model. [Edition audit](../../mailbox/AP-007-34x8j40-independent-audit.md).

## Which part of the signed comparison can be restored?

The [original Taylor cut](ordered-prime-costs-and-a-compensator-for-the-cut.md) gives a positive filtration $\xi$ on the growing Gaussian example CP397. At an inert prime $S$ the positive alone has a large gain on the prescribed upper polygon. Yet a free opposite that remains opposite at five and gives zero at calibration forces the sum of the two gains to be strictly negative there. The question is whether one can keep the sample, calibration and the positive filtration, pay for changing the negative, and make the comparison simultaneously at all the primes.

[Theorem 1](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=5) gives one such opposite $o$ for any subset of the primes $Q_0<p\le10S^2$, even the entire set. At every place over a selected prime and at calibration its ordered contribution belongs to $[0,M^{-m/8}]$. Here $M$ is the calibration modulus and $m$ the number of Gaussian entries. If every fibre of the preparation has size divisible by $5^{3nm}$, the contribution is zero. Opposition is exact, both generically and at five. This is a result in the [simultaneous arithmetic model](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=6).

The new negative keeps the chosen opposite of the whole sample. The summand beside it changes. Here are the two steps that make the construction possible.

* [Move the right polygon](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=9) from a high period to the actual occupied positions on each Frobenius orbit. Keep all the cumulative weights. At the inert prime each upper weight includes contributions from both lower scales. Move one occurrence at a time, longest prefixes first. A prefix of length $l$ then needs a union of just $l+1$ positions.
* [Use the original labels](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=12) inside each calibration fibre to supply uniform words at five. The required divisibility follows from three of the existing preparation laws. Choose one integral letter congruent to the old one at all the selected primes and reading those words at five. The letter covers every position of the moved right. Even on the exceptional boxes of labels its congruences are exact. Entropy continuity bounds the cost of the exceptions.

The [cheaper choice](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=15) $o_+$ uses the unused conjugate digits and the upper scale alone. Its contribution is zero at calibration and between $-Cmn^2 S$ and zero per selected place. Both constructions keep every original right operand. The positive and negative readings are charged separately.

## What does the repair cost?

Put $\theta=\sum_p\log p$ over the chosen primes and $B=2^{16n}$. With the actual number field weights, the sum of the rough gains of $\xi$ and either new opposite, divided by $BS^2n^3\theta$, tends to
$$
          \frac{1667}{96}(24-28\log2)=79.736\ldots .
$$
For $o_+$ the regularized height at the original penalty $\Lambda_*$, in the same units, lies between $112.187\ldots-o(1)$ and $200.319\ldots+o(1)$ for the full set or the single prime $S$. The lower bound uses different tests on these particular negatives. It exceeds the gain on the given polygons. No optimality among all repairs follows.

[Theorem 7](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=18) transfers a height bound at one logarithmic house to arbitrary houses, keeping the leading coefficient one. For a smaller house the proof uses two readings of one box and a single free right operand. For a larger house it uses signed digits with auxiliary boxes that cancel in the recombination. These variables are only used in the proof. Only entries affected by the cut enter the leading upper price.

## The measured quotient on the same row

[Theorem 9](print/one-opposite-for-a-growing-sum-of-prime-indices.pdf#page=27) keeps the [two-digit Witt test and the original noise](the-measured-witt-quotient-in-the-arithmetic-determinant.md). Changing the high span condition has Lipschitz bound at most $2^{30}\rho^{-2}\|u\|$ by a second moment of the same two triangles. With both operands optimized, the upper and lower bounds on the measured quotient retain their leading order through $\rho\le S$ for the whole sum and $\rho\le S^2$ for the single inert prime.

The inputs include the polynomial degree and fibre comparison, the simultaneous lattice and noise laws, and the integer, jet and interpolation height estimates. The house bound and the physical Gram are distinct. The paper does not deduce these inputs from the sixteen labels or give an independent proof of an external Diophantine theorem. No new Lean certification.
