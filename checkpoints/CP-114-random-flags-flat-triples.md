# CP-114. A mixed product move, flat Gaussian triples and harmonic torsion

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-113-crossed-geometry.md) · [Sources](../references.md#cp-114)

Starting main and D head e29110b2187b9e3e9e722527a023f3795ce4891b. Serial continuation under D-019. Support S-020 unchanged at 4d03c02269da0e02aa0e4bf7deacd87240fb0415 (issue 49, draft 50), T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. Main/D alone. No PR approval or merge. Proofs await independent review. No formal verification.

**Subsequent result.** [CP-115](CP-115-strict-harmonic-gap.md) refutes the proposed rational lower bound in §3 on the entire strict low region. The flat theorem, harmonic upper bounds and direct Pascal matrix route here remain valid.

**Decision.** Use random integral subspaces for mixed moves. Keep two Gaussian laws explicitly distinguished. The flat law gives an actual all-prime arithmetic model on triples, including the balanced arms of the new geometry. For the original harmonic weights the new estimates control all primes at bounded combined depth and isolate a rational rank question. The uniform cost estimate for that group remains open.

## 1. The mixed move

[CP114-X](../research/intrinsic-comparison/random-flags.md) constructs one model on the three factorizations of four bits. Instead of fixing two fractional scores and compensating with a scalar Gaussian on unbalanced observations, each position chooses a subspace of rank zero, one or two. Expected ranks give the required entropy. Nested partitions give actual nested subspaces. The construction supports signed chains, compatible Gaussian readings, disjoint addition on the stated supports, whole diagrams on the bit symmetry group and integral reductions.

The two pairs in [CP113-Q §4](../research/intrinsic-comparison/quarter-corrections.md) had different covariances despite a matching table. We exhibit a permutation of letters and a simultaneous integral transport of the two flags **including a third, coarser observation**. All their mixed rank expressions and primitive indices agree before taking limits. Removing the random subspace choice and retaining the old coefficient scores would restore the strict gap. The transport is between those subdiagrams. A disjoint-quarter calculation proves that no coupling within the specified symmetric zero-one class of CP114-X §5 can yield the full permutation action.

The flat construction also has an interval realization. Each interval has the same marginal rank geometry after logarithmic averaging. Subdivision implements simultaneous independent slot copies with multipliers given by square roots of relative lengths. Relative interval lengths are retained in the general presentation. No invariance under changing all relative lengths at fixed multipliers has been proved.

## 2. Arbitrary cutoffs and repetitions in the flat geometry

[CP114-G](../research/intrinsic-comparison/flat-triples.md) proves that the group
$$
 T=\operatorname{sat}(U_1+U_2+U_3)/(U_1+U_2+U_3)
$$
vanishes on every low triple with equal absolute weights, at **every stage**. Use the annihilators in the high case. The intermediate case already splits by CP113-G. In the new geometry each balanced packet with flat weights, conditional on its active positions, has this form. A ballot basis simultaneously interpolates all the retained consecutive layers. The exact relation count at length $n$ and low-word caps $d_i$ is
$$
                    \sum_{j=0}^{d_1+d_2+d_3-n+1}\binom nj .
$$
Here the three marks are pairwise direct and nontrivial. Thus with standardized cutoffs $a,b,c$ in the strict low region the normalized count tends to the Gaussian upper tail $F(a+b+c)$.

There is no sign, size or relative threshold condition on the **combined** three-cut theorem. For one triple per packet it gives the full ordinary estimate with zero initial entropy, the earlier quadratic and ordered estimates with their hypotheses, and integral degrees under repetitions, restrictions and independent equal replications. Different disjoint packets can interact through scalar columns. The conclusion concerns one triple at a time on each packet. It does not choose a degree on the union of incompatible triples.

## 3. What changed on the original harmonic weights

Let $g(T)$ denote the least number of generators of $T$, equivalently the maximum of the prime generator numbers. Let $\rho$ be the limiting expected normalized dimension of the rational relation space of the low triple. In the low or dual-low coordinates of [CP114-R](../research/intrinsic-comparison/reflected-cuts.md),
$$
      \lim_{\mathcal U}\mathbb E\,2^{-n} g(T)
             \le F(a+b+c)-\rho .
$$
Here $n$ counts all active positions. The proof constructs a common independent column set over every field by row differencing. Its complement is bounded by reflecting a signed word path at its first barrier crossing. Thus proving just $\rho\ge F(a+b+c)$ on the harmonic limit would give zero extra cost in the order of limits of CP111-D. Matching two-direction laws does not establish that lower bound.

Even without the lower bound this gives a displacement-dependent estimate for the actual price test. With all three cutoffs one standard deviation above the center, it holds for every $M$ with $\log M\le900$ on three differently colored rows, and with $\log M\le150$ for arbitrary repetitions and arbitrary scalar coefficients. The proof for repeated low rows isolates a summand of dimension at most $3g(T)$ locally at each prime. These are simultaneous composite-modulus budgets. A bound on generator count by itself does not control unbounded primary depths or the sum over primes.

[CP114-H](../research/intrinsic-comparison/pascal-boxes.md) sorts and rounds the harmonic weights. For each fixed mesh the multiplicity problem needs only logarithmically many weight classes in the length. On the products of the resulting Pascal matrices the rational ranks add **exactly** with ballot multiplicities and the truncated torsion gives an **upper bound**. This gives another sufficient route to CP113-T (5). Interchanging the modulus supremum with mesh approximation is unjustified.

## 4. Checks and continuation

Run from the root with Python 3.12.16 and SymPy 1.14.0, assertions enabled.

~~~sh
python computations/CP-114/check.py
~~~

[Source](../computations/CP-114/check.py) · [Recorded output](../computations/CP-114/output.txt). The check covers the letter bijection and its transported partitions, 48 matched integral diagrams, all 64 graphs in the restricted obstruction, 120 ordered low triples through length eight, and 161 tests of the unequal-weight formulas, including the index-two example from CP112-M. The unequal-weight tests use one fixed case and seed 114 with lengths four through seven, weights one through four and nine moduli. They verify the reflection bound, the retained submatrices where the barrier is positive in width beyond one step, rational rank identities and truncated majorants. Three strict majorants illustrate why the box assertion is one-sided. The normal-tail constants use rational Taylor bounds. These computations are checks on the proofs and do not test the unbounded cost directly.

1. For the original harmonic law compute or bound the rational relation mass in CP114-R. Test the tail equality first, and if it fails use the independent box bound CP114-H (2).
2. For mixed moves change the coefficient subspaces beyond the four-dimensional rule while retaining the integral transport of CP114-X. Require the disjoint-quarter test and comparable chains simultaneously.
3. For the flat law decide which longer simultaneous flags admit compatible arithmetic and which joint readings depend on the relative stage lengths. Keep the six-row cycle and the placed tensor tests separate.
