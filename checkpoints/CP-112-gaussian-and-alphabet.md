# CP-112. Gaussian arithmetic, alphabet obstruction and periodic relations

15 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-111-column-degree.md) · [Sources](../references.md#cp-112)

Starting main and D head e8710d25c9f22eb239cc63b37c5fb747f46bec22. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

**Decision.** Preserve the balanced Gaussian construction and its integral marks for arithmetic. Retire the original unbalanced correlations as candidates for unrestricted relabeling. A common model would have to pass two different tests, one on the ranks even before arithmetic, the other on losses over all primes.

## 1. Why the old chart cannot work globally

[CP112-X](../research/intrinsic-comparison/alphabet-obstruction.md) proves an obstruction on two four-letter blocks. The first row and first column of the four-by-four grid give orthogonal Gaussian readings for quarter events. Both fit inside one half of a three-class partition. If all permutations were available, the old chart would pair each event with that partition just as strongly as it pairs the event with itself. This exceeds the squared norm available in the partition. A second proof uses only binary quarter-event partitions. Both use a superadditivity inequality for correlations proved from rank on intersections. No joint splitting of the three flags is presumed.

This is a counterexample to extension of the **specified** chart. The replacement in CP112-X §4 keeps the balanced directions and changes the residual vectors for unbalanced partitions. It respects the chain laws on four letters and passes a larger family of necessary projection tests. Extending it to all permutations of products remains open.

## 2. What is proved for the Gaussian inequality

[CP112-G](../research/intrinsic-comparison/gaussian-packets.md) gives the all-prime bound on original replicated Gaussian sums. On one packet use complementary middle cuts on all three arms, any number of further cuts on one side on one arm and on the opposite side on a second arm. Their sides can switch together according to a shared scalar Gaussian. The third arm retains its middle cut. There may be arbitrarily many independent packets and arbitrary scalar matrices connecting the rows. The number of original noncommuting blocks inside one such sum is unrestricted.

The key is to transport the basis on just one half by the actual unimodular graph of the third mark. The opposite-side cuts survive in that basis. This preserves the primitive lattice, gives an elementary entropy coefficient below $0.052$ and halves the residual entropy charge. The large real metric of the old determinant calculation is unnecessary. The same cells give a degree, ordered weighted bounds, residue ranks, all Smith data, two-site values and the normalized positive-weight Witt reading, with restriction and independent replication. This advances beyond replacement lattices and taking signs before summing, subject to the precise restrictions in §1 there.

[CP112-M](../research/intrinsic-comparison/modulus-stability.md) allows all three thresholds to move, without imposing the opposite-side rule, and permits angular perturbation of amplitudes. For example, on three rows at standardized distance at most $1/50$ from the middles on the original rays, every terminating column list of entries of absolute value at most two passes the original test simultaneously up to modulus 5040. A single modulus 5040 controls depths $4,2,1,1$ at $2,3,5,7$ respectively. The proof bounds changes of the entire vector of rank increments and transports the entropy allowance. The certified radius tends to zero as the modulus grows.

## 3. Application on those same labels

[CP112-A](../research/intrinsic-comparison/gaussian-periods.md) calculates the integral group of a six-column periodic relation on the three cuts. The lattice identification works over the polynomial ring before integral specialization. An opposite pair of cuts selects the multiplicity of the polynomial quotient, and the third diagonal direction makes the two polynomial entries interact by subtraction. The calculation gives a mean growth law along simultaneous increases in period and replication. For the shift minus $a$ relation it gives all primary lengths and a two-sided estimate for the log order contributed by primes occurring for the first time, including composite periods. The scalar primitive-divisor assertion is classical. This is a complete application to periodic integral systems. It does not settle the analytic period or Frobenius estimates.

## 4. What would settle the main obligations?

For any initial list add integer columns one by one. At each step compare the lattice just generated with the primitive lattice in the new rational span. The target is to pay the **sum** of those losses, measured modulo any one integer including composite moduli, with the same entropy allowance independent of the integer. [CP111-R (3)](../research/intrinsic-comparison/replicated-degree.md) gives the exact formula. By [CP111-D](../research/intrinsic-comparison/column-degree.md) and CP111-R it would give a single degree with exact cuts, finite total derived losses and independent replication on the harmonic chart. [CP111-P](../research/intrinsic-comparison/priority-rays.md) identifies the corresponding two-site tests.

A full solution of that estimate on the old chart alone could never give the requested global foundation by §1. The ranks must also be realized compatibly on all finite alphabets, with the correct pair laws, supports, integral maps and homogeneity. The general scored comparison, full local spaces and unrestricted tensor identification are additional obligations. None follows from the mere existence of the corrected four-letter vectors.

## Verification

Run from the repository root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python3 computations/CP-112/check.py | diff -u computations/CP-112/output.txt -
~~~

[Source](../computations/CP-112/check.py) and [output](../computations/CP-112/output.txt). The run constructed seven contingency transports and checked the exact constants, 65 integral splittings through six sign factors, 54 periodic Smith lists in original coordinates, 216 composite reductions, the index-two displaced example and 1,180 primitive products for $2\le a\le11$, $3\le N\le120$. The tests verify finite calculations separately from the analytic implications. They cannot establish an unrestricted extension.

## Next steps

1. Test the corrected four-letter laws on a common sixteen-letter action. Require actual ranks of sums and intersections as well as Gaussian covariance, beginning with both pairs of independent coordinates and their mixed permutations.
2. Bound the fixed-modulus error of the displaced part independently of the modulus. Start with three positive thresholds on a common signed ray, retaining the nonunit five-factor example, then test the six-row cycle.
3. On surviving labels require the full scored law and local completion. Use the integral period relations as controls before moving to general analytic windows and the other application targets in the [plan](../MASTER_PLAN.md).
