# CP-106. An arithmetic construction for noncommuting flags and the six-row obstruction

15 December 2026 · Main/D · F0.7a and F0.7b · [Master plan](../MASTER_PLAN.md) · [Current assignments](../mailbox/CURRENT.md) · [Previous checkpoint](CP-105-star-saving-and-crossing-obstruction.md)

D-019 continuation at starting main [1e6521f](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/commit/1e6521f85dfc4e5fe0b712b1c1154a22045aef0a). Refreshed the repository heads, open work and source pins. One focused read-only investigation of the old integral Boolean matrices contributed the torsion examples. No new standing research lines. Mathematical arguments for review, with the finite computational certificate specified below. No kernel verification, independent specialist approval or merge.

## Main finding

The divergent product degree of CP105 can be avoided on a genuinely noncommuting part of its rational rank limit. The key is to decompose the **entire marked rational diagram first** and put integral lattices on the resulting small summands. One must keep track of the scope of each choice. An example with six measured steps proves that no change of full lattice can make the required comparison true separately on every finite sample with exact pairs.

The [comparison of proof methods](../research/intrinsic-comparison/circuits-and-the-two-geometries.md) distinguishes circuits that build an auxiliary object from general lower bounds on computational complexity. It also identifies which parts of the present development use only linear algebra on filtered coefficients.

## What has been obtained

1. **[CP106-D, a whole filtration and two further subspaces](../research/intrinsic-comparison/arithmetic-of-one-flag-and-two-subspaces.md).** Arbitrary tensor dimension, arbitrary replication counts and all three orientations are allowed. A classical type D decomposition is expressed by measurable rational ranks. The line and plane realizations retain every generated rational incidence and carry simultaneous integral data. A corrected degree is additive, nonpositive and zero on elementary steps. It obeys the injection and cut inequalities. Both column estimates hold, with uniform finite support in primes and depths for fixed tests. At the balanced zero cut at least $1/6$ of the limiting mass is in the nonsplit planes. These conclusions use replacement lattices, not the original product lattice.
2. **[CP106-E, additional cuts](../research/intrinsic-comparison/exceptional-flags-and-minor-bounds.md).** A determinant argument without a dimension loss applies to individually totally unimodular adapted bases. With the multiple flag classification of Magyar, Weyman and Zelevinsky this gives simultaneous comparison on lists with proper cut counts $(1,2,2),(1,2,3),(1,2,4)$, in any order. For $(1,2,2)$ the local structures and corrected degrees agree on the previously constructed faces. General compatibility between independent choices on the two larger formats is open.
3. **[CP106-T, old integral data](../research/intrinsic-comparison/replicated-boolean-torsion.md).** Five copies can give exact index two even on equal zero thresholds. Both prime support and Smith depth are unbounded on the set of possible finite samples. The examples alone do not rule out uniform integrability of the expected normalized losses.
4. **[CP106-G, arithmetic of six steps](../research/intrinsic-comparison/six-cuts-and-the-arithmetic-obstruction.md).** Three flags each with two proper steps carry an intrinsic cycle map when the off-diagonal pairs are complementary. Under further transversality the product of two indices is forced. With $r$ spare common-kernel directions, minimization over compatible lattices gives the product of $|f_i(-1)|$ after deleting the $r$ largest invariant factors, subject to the integral cycle condition. This determines exactly when the two individual losses can disappear. An additional comparison can still detect the total determinant.
5. **[CP106-B, certificate on the actual finite model](../research/intrinsic-comparison/six-row-boolean-certificate.md).** A single six-row, three-column test forces a determinant cost on a finite sample from the balanced replicated construction. The normalized cost is at least $8.187539$ bits while the permitted budget is below seven bits. The proof covers all full lattice choices realizing this rational diagram with exact off-diagonal pairs. The sample is in an open chamber. There is no assertion that its probability controls the Gaussian expectation.

## Reproduction and limits

Run the following from the repository root with assertions enabled. Tested on Python 3.12.16 using the standard library, g++ 14.2.0 and GMP 6.3.0.

```sh
cd computations/CP-106
g++ -O3 -std=c++17 cycle.cpp -lgmpxx -lgmp -o /tmp/cp106-cycle
/tmp/cp106-cycle > /tmp/cp106-cycle.txt
diff -u cycle.txt /tmp/cp106-cycle.txt
python3 check.py > /tmp/cp106-verified.json
diff -u output.json /tmp/cp106-verified.json
```

The [C++ calculation](../computations/CP-106/cycle.cpp) uses fraction-free integer determinants. The [Python verifier](../computations/CP-106/check.py) suffices on its own with the [certificate](../computations/CP-106/cycle.txt). It verifies the lower bounds by odd-pivot elimination modulo powers of two, recomputes multiplicities, compares five small full Boolean matrices with the factorizations, and checks the five-copy cokernel and three compressed Smith examples. [Recorded results](../computations/CP-106/output.json). Neither calculation materializes a tensor of dimension $2^{4096}$.

These arguments give a restricted arithmetic system. They do not prove the unbounded simultaneous flag theorem of the target geometry. They do not establish that the additional Witt or Frobenius structure is indispensable. The earlier conditional applications remain conditional.

## Next steps

1. **Control the averaged six-row expense.** For the replicated Gaussian law, estimate the expected prime and Smith losses on two cuts of each of the three balanced flags. CP106-B excludes a proof by a separate bound at every sample. Keep the order of prime sums, depth limits and the power limit explicit.
2. **Construct compatible lattices across more cuts.** Use the type D and E6 models as fixed comparisons. For complementary low and high spaces use the cycle invariant and the common-kernel extension formula. For intersecting triples account for extensions between the rational summands. Establish quantitative comparisons on the larger object as well as consistency on its faces.
3. **Connect this arithmetic to the original coefficient geometry.** Identify which Witt, Frobenius and analytic operations commute with the replacement lattices. Extend the permutation action across blocks and test independent products without separate incompatible changes of lattice.
4. **Replace the square cost and descend the analytic windows.** Retain information on the actual cut images. The six planar ranks alone are insufficient. Preserve analytic capacity under finite-label descent, beginning with a full period.
5. **Treat a large primitive sum subject to three multiplicative constraints.** Use the exact first-stage deficit for M41697. Retain the lower relation cutoff and finite forbidden integer. Then pass through the integer-to-field reduction.
6. **Test both applications.** Bound the centered Frobenius matrices from a geometric comparison, first on the sparse sequence with ERH supplied. For period families bound the excess parameter valuation and mean transverse order on actual packets. Keep the strengthened star proof under independent scrutiny.
