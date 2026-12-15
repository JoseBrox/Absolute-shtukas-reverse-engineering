# CP-113. Crossing four-letter factorizations and three moving Gaussian cuts

15 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-112-gaussian-and-alphabet.md) · [Sources](../references.md#cp-113)

Starting main and D head 260c4304e72d4c86ac4fbb250841528222e226ec. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

**Decision.** Keep the common lattice as a working model for crossing factorizations. Its scalar correlations alone cannot be adjusted into a full permutation action. On the arithmetic side, isolate and bound the torsion of a single interval incidence matrix before trying to control every column sequence separately.

## 1. What works on sixteen letters

[CP113-X](../research/intrinsic-comparison/sixteen-letters.md) puts all three ways to pair four bits onto one integral lattice. In each pairing we use every partition on both factors, with the corrected parameters of CP112-X. Permuting and flipping the bits acts on whole diagrams. A second version uses fifteen factorizations if we omit three-class factor partitions. The groups have orders 384 and 1920 respectively. Joint ranks, compatible chain pairings, disjoint products in the stated domains, primitive reductions and simultaneous replication of the whole alphabet use the same coefficient objects. A sorting argument recovers the full harmonic rank and fixed-modulus tests within each frame. It controls arbitrary finite diagrams there, including ones with no simultaneous splitting.

[CP113-Q](../research/intrinsic-comparison/quarter-corrections.md) shows why even the revised correlations require care. Within this coefficient model, disjoint quarter events alone force the same-factor correlation down to at most $1/3$. A second parameter choice passes all single-factor pair equivalences, including the three-class marks separately. It works on the fifteen-frame domain without those marks. Adding them back breaks a required nested pairing. We prove that no scalar choice of the stated form can pass both tests together.

A shorter obstruction uses **products**. Two pairs of partitions have identical contingency tables and hence are carried into one another by permuting the sixteen letters. The integral part predicts a covariance gap
$$
          \frac{\log 2-H_{\rm bin}(1/4)}{2}>0 .
$$
Symmetry forces their scalar corrections to agree. Thus the product rule for mixed frames must change if full relabeling is sought. This is a failure of the explicit mixed readings. It says nothing against the general existence problem. The fifteen-frame single-factor correction and the three-frame all-partition chart are **different** systems.

## 2. What works at all primes

[CP113-G](../research/intrinsic-comparison/moving-arms.md) allows arbitrarily many cuts on **all three** balanced Gaussian arms in a packet, with a common amplitude vector. After the allowed conditioning and assignment of roles require
$$
                         \alpha+\beta\le0\le\beta+\gamma
$$
for every triple of cutoffs on the three lists. For instance the middle list can cross zero, and every cutoff on every list can be nonzero. Disjoint packets can interact through arbitrary integral scalar columns.

A simultaneous integral decomposition reduces the problem to lines and planes. On products, all initial quotient forms are coordinates or differences of two coordinates. Expanding one determinant in its output rows proves the ordinary price test **with zero starting entropy**. This uses all actual prime costs at each stage. The quadratic and ordered estimates of CP112-G also hold on these templates with their stated assumptions. The decomposition, not an estimate of volumes of the original high-dimensional cuts, is what eliminates the divergent cost.

## 3. What remains with arbitrary thresholds

[CP113-T](../research/intrinsic-comparison/three-cut-cost.md) fixes one cut on each arm of one packet, with repetitions allowed and arbitrary integer columns. In the two regions left over from §2 take the three low marks, dualizing in the high region. The finite group
$$
       T=\operatorname{sat}(U_1+U_2+U_3)/(U_1+U_2+U_3)
$$
measures the entire extra cost. The full log index is exactly the split log index plus $k\log|T|$. The scalar prefix spans determine $k$, bounded by the least color multiplicity. In particular every order with $k=0$ passes at all primes. Two short lists actually detect this group.

For three differently colored rows, **all thresholds, all integer entries and every single modulus through 307** pass the ordinary CP111-R (3) test. The high region admits arbitrary row repetitions in this conclusion. A fixed-modulus proof is needed in addition to the full index identity. The estimate includes composite moduli with one common budget. The local neighborhood of CP112-M with varying amplitude vectors and larger fixed moduli remains useful.

In the notation of CP113-T §4 a sufficient all-prime target is
$$
   \sup_M\lim_{\mathcal U}\mathbb E\, b_0^{-1}\log|T/MT|
                     \le\sum_{j=1}^3 H_{\rm bin}(r(U_j)).
$$
Set $T=0$ on split regions and take actual averaged ranks on the right before repetitions. Opposite bases on two arms turn the third into a Boolean incidence matrix restricted to the remaining rows. Controlling all its nonzero Smith entries at the indicated order of limits would settle the ordinary test on every repeated three-cut list in this packet setting. The estimate is open. It would still leave several cuts per arm in the unsplit regions, changing amplitudes, mixed-frame arithmetic and the six-row cycle to address.

## 4. Verification and continuation

Run from the repository root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python computations/CP-113/chart.py
python computations/CP-113/indices.py
~~~

[Exact output](../computations/CP-113/output.txt) · [Chart code](../computations/CP-113/chart.py) · [Index code](../computations/CP-113/indices.py).

The first computation exhausts 19,600 single-factor ordered pairs up to 55 table types, using polynomial interpolation proved sufficient in CP113-Q. It also checks descriptions and refinement constraints on 643 and 732 distinct product partitions, and verifies the product witness by a separate calculation of the intersections over two elements. The second reproduces the index-two incidence example, checks a sheared moving-chain diagram at twelve integral price choices and compares 164 full index calculations with the formula in §3, including $k=2$. It checks the truncated bounds on their stated cases at nine moduli. Inputs and seed 113 are in the code. These last tests are finite controls. They do not prove a Gaussian limit or a prime-tail estimate.

1. For the rank problem retain the product witness and change the construction of the mixed pairings. Require table invariance and comparable paths before claiming a permutation action.
2. For the arithmetic problem bound the single group above in the harmonic limit, or find a fixed-modulus violation of an actual price test. Test the six-row cycle separately.
3. On any enlarged common domain prove the ordered comparisons and placed and Witt compatibilities. The current frame transfer concerns ranks and fixed-modulus readings. No unrestricted tensor or field comparison has been obtained.
