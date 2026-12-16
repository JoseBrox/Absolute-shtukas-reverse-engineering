# CP-120. Persistent original losses at all primes and an integral replacement with finite local costs

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [CP-119](CP-119-rational-and-primary-ranks.md) · [Sources](../references.md#cp-120)

Starting main and D head a8aa47cf3252d03342ef1226d9a38684b1000336. Serial work by Main/D. Support S-020 CP-S18 at 34ca5f277db074f30787729f53ee217f60adce68, CP-S17 at 4d03c02269da0e02aa0e4bf7deacd87240fb0415, T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. No PR approval or merge. New proofs await independent review. No formal verification.

## 1. Decision on the original letters

**It is still open whether the original harmonic rational kernel agrees with all infinite-depth kernels.** We can now prove positive loss relative to dimension counting at every prime, for every balanced triple, uniformly in the depth after the packet limit. [CP120-R](../research/intrinsic-comparison/radial-loss.md) gives
$$
      r_{p,\infty}\ \ge\ c(a_1,a_2,a_3)/\log p,\qquad c(a_1,a_2,a_3)>0.
$$
This uses the original plane letters. For any infinitesimal normalized weights it holds with the infimum over fixed depths of the corresponding lower limits. At equal input masses $1/3$ the harmonic bounds are as follows.

| Prime | Strict lower bound on $r_{p,\infty}$ |
| --- | ---: |
| 2 | 0.0185 |
| 3 | 0.0109 |
| 5 | 0.0073 |
| 7 | 0.0060 |

The mechanism is conditioning on a common radius. Round to $k$ phases at $p$ and use CP119-H to replace them by $k$ flat groups. On the rational chain decomposition of this auxiliary packet, the change in total input mass above a radial cutoff forces order $k^{-1/2}$ relations. Rounding costs only order $(\log p)/k$. This gives the theorem by balancing the two errors. The degree weights of the groups can be arbitrary.

In particular the CP115-B condition quantified over all coefficient triples fails in **every positive characteristic**. If the rational harmonic kernel vanishes at balance, then every single prime has infinite cost in depth and the squarefree costs alone are also unbounded. If instead finite price holds, the equal-cut rational kernel must exceed $1.85\%$ of the ambient dimension, the infinite-depth readings must all equal it, and the remaining series in [CP119-P](../research/intrinsic-comparison/persistent-loss.md) must still fit the budget. The table gives lower bounds, not distinct values. The finite computations of CP-119 do not decide among these possibilities.

**Extension to all thresholds.** [CP120-R2](../research/intrinsic-comparison/radial-merging.md) proves that at every prime the infinite-depth kernel exceeds the dimension count **exactly when all pair sums of thresholds are positive**. Otherwise an opposite pair fills and rational and primary readings agree with zero cost. In the strict region, finding just one triple at which the rational kernel reaches the dimension count would now settle the negative direction at every prime for that triple. The proof merges rational chains in stages on bounded-ratio representatives of the phase laws. The same strict criterion holds over the rationals for bounded-ratio arrays. More generally, a zero total rational kernel requires vanishing variance in every fixed-ratio window, a condition satisfied by harmonic weights.

## 2. A route that does not require resolving that dichotomy

**Change the local flags and keep the arithmetic on the resulting integral lattices.** The original model and its replacement have the same normal one-color scores and opposite pair ranks. They differ already in three-color residue ranks. We can now prove the desired rational and infinite-depth equality on the replacement for every fixed scalar presentation on a common packet, including the projected fourth cut, all repetitions and arbitrary shifts. It also holds after the finite primitive operations below.

1. [CP120-S](../research/intrinsic-comparison/shift-flags.md) constructs integral matrices by adding forward shifts in different coordinates of a finite box to the identity. To each shift is attached a permutation of the score labels. Ordering by one box coordinate makes its shift visible as a leading unit on almost every quotient. Different orders expose different correlations on the same integral data. These correlations close any polygon of gradient lengths. The resulting subspace formula is proved over every field for **any finite number of colors**.
2. [CP120-V](../research/intrinsic-comparison/shift-prices.md) computes the determinant maximum at a prime by a minimum over a lattice in the scalar row space, regardless of the growing packet dimension. A selection of scalar columns along each rank path gives one common transport for the entire ordered comparison. Different occurrences of a color may carry unrelated regradings. The proof bounds the sum of the primewise suprema, which is stronger than bounding one common interleaving. It retains the coefficient $1/2$ of row entropy and subtracts half the column entropy.
3. [CP120-U](../research/intrinsic-comparison/shift-universality.md) proves that a single finite modulus realizes the whole limiting cost for a fixed scalar description **uniformly in its thresholds**. A discrete argument on the vertices of the scalar rank regions controls real masses. A separate congruence argument recovers the primitive lattices of expressions involving intersections and projections. It makes the ranks and truncated indices independent of the chosen realization satisfying the subspace formula. This conclusion is about limiting prices. It gives no uniform bound on the untruncated finite-stage determinants.
4. [CP120-X](../research/intrinsic-comparison/shift-products.md) allows many independent interacting packets with one unrestricted packet and a flag plus two other fixed steps on each further packet. The ordered theorem holds for columns on individual packets with arbitrary scalar mixing. The ordinary theorem also treats products in one row whose sections at each level of the distinguished packet are nested products of the other steps. It gives one degree with exact cuts, and at most half the initial binary entropy in the quadratic comparison. The proof lifts homomorphisms from the small line and plane diagrams at each prime, so the bounds concern the actual tensor lattices.
5. [CP120-A](../research/intrinsic-comparison/direction-price.md) computes a nonzero price. For two-dimensional primitive columns with separate colors the paid length at a prime power is exactly the excess mass in the heaviest congruence class of projective directions above an explicit threshold. The slopes $0,12,30$ at masses $7/10,6/10,5/10$ give the total $(11\log2+9\log3+2\log5)/10$. Every further layer after the second is zero. This supplies a complete example from a noncommuting Gaussian input to a finite arithmetic answer.

A useful distinction is that agreement at infinite depth does not imply equality of residue ranks. The last example retains genuine arithmetic. On the other hand, at three balanced cuts on the new letters there is no limiting torsion at all.

## 3. What is common and what remains separate

The ordered comparison, primitive heights and exact cuts use the same coefficient arrays and actual matrix determinant prices. The rank proof is internal. It does not import an arithmetic tensor existence theorem. The construction addresses the ordered tests in the Alpöge, Anonymous and Claude programme and the allocation and numerical questions studied with Ulam.ai. It realizes the two-site placed tests in the arithmetic tensor language. The coefficient letters are monomials in an integral truncated ring. Its positive power substitutions lift Frobenius at each prime. [CP120-U §§4–5](../research/intrinsic-comparison/shift-universality.md) proves invariance under the specified substitutions on units and under their ordinary powers. It also identifies the recovered coefficient maps at every positive weight in the separate Witt quotients of CP108-W. The ring substitution and the divided external Witt map have distinct definitions.

Whole-packet independent refinements with arbitrary normalized nonnegative amplitudes are compatible in the harmonic version, as are simultaneous color permutations, restrictions and disjoint tensoring. A self-dual version is available. These statements do not identify physically exposing arbitrary pieces of a refinement with working only with its total score. Nor do they construct maps for all changes of the underlying finite alphabets. In particular a pairwise opposition law by itself does not fix a mixed-product obstruction of the kind found in CP112-X or CP114-X.

**Removal tests.** Removing CP119-H removes the all-prime transfer for the old letters. None of the replacement theorems requires CP119-H. The matrix shift proof uses CP115-D's associated graded argument and the maximum strategy of CP117-R with a new polygon calculation. CP120-V needs the rank formula and the scalar slope and allocation arguments, without selecting a norm on the expanding tensor that pays a full determinant. CP120-U uses the fixed-precision order of CP111-D. Without the type $D$ decompositions of CP106-D and the frame estimate of CP116-P, the single-packet results remain. Without CP108-W the integral matrices and their arithmetic still work but the positive-weight Witt identification is missing.

## 4. Verification

Run the following command at the repository root with Python 3.12.16 and assertions enabled.

~~~sh
python3 computations/CP-120/check.py
~~~

[Source](../computations/CP-120/check.py) and [recorded output](../computations/CP-120/output.txt). The run passed with the standard library only.

* The radial estimates use rational upper and lower bounds on the normal quantile, angles and gamma integrals. The program uses Machin's identity, the positive series for the logarithm with geometric remainder, bisection and Taylor bounds with the first omitted sign. The table rounds the certified lower bounds down further.
* A direct elimination computes 36 quotient-score tables for integral flag matrices of dimension 500 at four primes. The test uses three selected directions as a small finite sublist of the construction. It checks every interior pivot inequality and the mean-square estimate.
* Eighty deterministic scalar paths over the fields of two and three elements test the selection lemma against every subspace in dimension three. They include 89 fractional interval entries.
* For 144 small two-row examples a second calculation enumerates candidate scalar lattices in triangular coordinates and uses determinant gcds. It matches the projective class formula including the displayed example.

The chain merging in CP120-R2 is an analytic proof. Check the two containments through the successive rational splittings and the conditional displacement estimate (4) in particular. The exact checks test the estimates and some delicate finite steps. The tensor limits, variational identity, lattice recovery and product argument are mathematical proofs requiring independent scrutiny. In particular review the local lattice minimum in CP120-V §2, the jump at a tight subspace in §3, the two precisions in CP120-U §3 and the homomorphism lift in CP120-X §2.

## 5. Next steps

1. On the original harmonic letters seek an upper bound below $0.0185$ for the rational kernel or even one finite primary reading at the balanced point. A strict separation from the persistent binary lower bound is sufficient. Alternatively prove agreement and bound the series. Do not equate any finite experiment or one-sided bound with the unknown limit.
2. Develop the replacement as the constructive route. Prove an ordered comparison for **two independently unrestricted packets**. The first target is a scalar lattice minimum with both packet dimensions eliminated, retaining a common transport for all primes. The inputs may first use one packet per column. Then allow arbitrary interacting sums before thresholding.
3. Construct the actual compatible mixed-alphabet maps. Test disjoint quarters, the nested paths, the six-row cycle and the crossing prices before claiming unrestricted placements or transferring end-to-end external applications.
