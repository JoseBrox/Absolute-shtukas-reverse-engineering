# CP-118. Small primes obstruct variance balance. Crossings test the remaining arithmetic

16 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Master plan](../MASTER_PLAN.md) · [Chapter 66](../manuscript/66-adelic-bodies.md) · [Previous checkpoint](CP-117-harmonic-projection.md) · [Sources](../references.md#cp-118)

Starting main and D head b7a8103a0985a4290571d5ad05059b3da0ba1f63. Serial work by Main/D. [Support's S-020 handoff CP-S18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/mailbox/replies/S-020-CP-S18.md) at 34ca5f277db074f30787729f53ee217f60adce68, issue 51 and draft PR 52. CP-S17 at 4d03c02269da0e02aa0e4bf7deacd87240fb0415, T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. No PR approval or merge. The new results require independent review. No formal verification.

## 1. Decision on the variance problem

**The proposed all-characteristics theorem is false.** [CP118-V](../research/intrinsic-comparison/prime-balance.md) treats every finite normalized list of nonnegative weights and every complete auxiliary flag over every extension of $\mathbf F_2$ or $\mathbf F_3$. In the notation of [CP115-B](../research/intrinsic-comparison/flag-balance.md),
$$
      \|T_1+T_2+T_3\|_2\ge
      \rho_p-\sqrt{8(1-\rho_p^2)},\qquad
      \rho_p^2=\frac{2(p-1)}{(p+1)\log p}.
$$
The lower bound exceeds $0.427$ at two and $0.106$ at three. The three equal coefficients in the question just multiply this by a fixed positive number. These are bounds on standard deviation, to be squared for variance.

The mechanism is Frobenius. The flat obstruction survives on a whole geometric progression of powers of the residue characteristic. A common shift of that progression approximates arbitrary weights with sufficiently small mean square error for the two small primes. We give both a deduction from CP117-F and a separate proof with a finite symmetric-power identity. The latter uses no external tensor existence theorem or general tilting classification.

**Independent rank test.** [CP118-R](../research/intrinsic-comparison/collective-loss.md) compares cuts directly on the same words without any auxiliary flag. With finite cutoffs and total Gaussian input mass at most one, the normalized three-cut relation dimension stays strictly positive in both characteristics for **any** infinitesimal normalized weights. At the balanced point the excess is greater than $0.012$ in characteristic two. The proof in each characteristic spends a small tail of the rounded relation space and bounds all losses by joint Gaussian probabilities. This refutes the rank conclusion of CP117-R on the harmonic packet even with a one-dimensional scalar target. Both new arguments can use the elementary proof of the single-progression identity. Neither deduces a rank theorem from the mere failure of a sufficient condition.

This is compatible with CP117-F. A single large factor disappears in the uniform phase approximations, while many factors jointly retain relations. The rank comparison here concerns **three** cuts. The [projected fourth cut](../research/intrinsic-comparison/harmonic-projection.md) has its own kernel. Its all-modulus inequality remains open. Even for three cuts, torsion counts the difference from the rational kernel. If the rational rank is maximal at the balanced point, the cost is positive. If the cost is zero there, the rational kernel must have mass at least $0.012$. Neither alternative has been established. The unconditional bound through $\log M=24$ for the fourth cut is unchanged.

## 2. Audit of the Serious Integers proposal

Credit goes to [artuskg/serious-integers-public at 409f91f](https://github.com/artuskg/serious-integers-public/tree/409f91fc2a2aef60c1a58abe2122811afc4a897c) for the crossing question, seven-class construction, finite-place filter and the application sources. [Support CP-S18](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/34ca5f277db074f30787729f53ee217f60adce68/checkpoints/CP-S18-serious-integers.md) developed the improvements labeled CP-S18 below. I checked the arguments against the indicated original files and project definitions, and integrated the eight attributed notes with clarifications. The conclusions carrying CP118 IDs are Main/D additions. The grades assess usefulness to this programme. A means a direct foundation test, B a substantial restricted method or application, C a comparison or diagnostic.

| Material | Grade | Decision and boundary |
|---|---|---|
| [Crossing price, W](../research/intrinsic-comparison/serious-crossed-wires.md) | A | Adopt. With the stated plane operations every full paired binary diagonal on the 3 by 4 rectangle costs exactly $10\log 2$. The [external jet](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/wave-24/crossed_wires/audit.md) gives the smaller lower bound $(5/4)\log 70$ with much more restricted operations. |
| [Finite-place prices, FP](../research/intrinsic-comparison/serious-finite-places.md) | A | Adopt the equivalence with a sum of local rates and the wire rigidity theorem. The general code argument explicitly uses the OpenAI Gaussian cut theorem. The height axiom is an assumption when used. |
| [Quadratic descent, X](../research/intrinsic-comparison/serious-quadratic-descent.md) and [integral jets, J](../research/intrinsic-comparison/serious-integral-jets.md) | B+ | Adopt for fixed sites. Support reduces the extra cost from four copies to two and works simultaneously at all odd places for Laurent degeneration. The asymptotic rate is unchanged. |
| [Growth, SP](../research/intrinsic-comparison/serious-sum-product.md) | B | Adopt the capped iteration, counterexample to the old budget, exact trimming criterion and restricted certificates. The general decomposition from additive failure is missing. |
| [Field counts, CF](../research/intrinsic-comparison/serious-embedded-fields.md) | B+ | Adopt the embedded-field formulas and the implications conditional on the support bound. Retain the degree cost of counting several directions. |
| [Recurrences and polynomial values, R](../research/intrinsic-comparison/serious-recurrence-and-values.md) | B | Adopt as scoped implications. Keep EffectiveSubspace, the chart solver where used, and the log-pair Vojta and geometric hypotheses in R7 explicit. |
| [ERH comparison and Artin tests, E](../research/intrinsic-comparison/serious-erh-and-poles.md) | C for B649, B+ for the grid | Keep B649 as provenance. The substantive open-strip input is external. Adopt the conditional signed-order test with top-field ERH and the explicit formula. |

**Why the first two matter together.** The plane construction has to tolerate movement of labels and contraction at auxiliary points, yet control integral perturbations at all finite places. W and FP give tests on the same placed coefficient arrays. The crossing law can be saturated even when a particular integral conversion fails. These are constraints on a candidate theory. They do not construct one. [CP105-P](../research/intrinsic-comparison/hall-crossing-obstruction.md) concerns failure of a proposed expression for the price. It does not contradict this value forced by the plane laws.

### Checks and refinements

1. **Translated wires.** For W the $R^d$ copies have $R^{d-1}$ long wires per direction. Grouping in transverse cubes of side $\sqrt R$ costs $O(R^{d-1/2})$. Fixing the short line counts leaves the required entropy because the number of records is subexponential in a transverse cube's volume. On each pair slice the two variables depend on different single coordinates. The count product follows even at coincident geometric points, where separate registers are essential. I found no justification for general three-way factors and make no such extension. [CP118-X §3](../research/intrinsic-comparison/dyadic-crossing.md) extends the single-place lower bound to arbitrary integral lifts of pair interactions using only W and FP §3, eliminating the extra code theorem in this case.
2. **Prices and torsion.** The [source filter](https://github.com/artuskg/serious-integers-public/blob/409f91fc2a2aef60c1a58abe2122811afc4a897c/attacks/lean_direct/ModulusRigid_W1_Filter.lean) needs the specified depth growing with the power. FP re-expands the retained error terms and gets the binary entropy root without charging the error price. Padding the exponent gives common powers for any finite list of places. I expanded the binary-to-general tag step to compare the bounded loss of truncating alphabets with the saving linear in the power. The direct wire argument and the median formula do not need the code theorem. For the latter one must first remove the free cokernel. [CP118-M](../research/intrinsic-comparison/one-modulus.md) replaces the medians by a single integer approximant of exponentially small relative rank. The discounted precision is a lower bound at every power, with supremum exactly the required price. This makes a strict excess a one-sided test and applies to the actual remainders in CP117-D.
3. **Fixed sites.** I checked the Walsh signs, the equal multiplication actions including singular quadratic algebras, the parity identities and extraction of degree 15. In the formal construction the nonconstant normalized coefficients have order at least $-14$, and exponents above the diagonal gain at least $21e-20e=e$. Truncation of the four maps is legitimate through the constant term. The exact central layer uses the separate triangular charts. In the small residue case the norm of $1+\sqrt3$ over $\mathbf F_5$ is $3$, so the next quadratic extension is necessary for that choice. [CP118-X §§1–2, 4](../research/intrinsic-comparison/dyadic-crossing.md) gives an obstruction **modulo four** for exact four-copy maps to sizes $A\ge9,B\ge7$, including $10,7$, and a descent construction on trees. The obstruction does not rule out rational maps or integral Laurent maps. Integral coefficient operations on free labels have the scope of [CP110-B §2](../research/intrinsic-comparison/planar-obstruction.md). A coefficient limit by itself makes no claim about a marked lattice or an Archimedean norm.
4. **Applications.** The two predecessor inputs in the sum-product descent may have different sizes. The radical and ordinary class counts overlap precisely in the cyclotomic case. In the solvable stabilizer calculation a minimal normal subgroup acts without fixed vectors and has order prime to $p$, even when the stabilizer order is divisible by $p$. In the recurrence statement the height named affineHeight on a vector is projective, which matters for shortening. The phase cutoff uses a one-sided return, and the polynomial residue predicate permits declaring all levels bad. For E the finite-order check at the boundary is needed before using the projected order. [CP118-A](../research/intrinsic-comparison/serious-refinements.md) improves the leading piece allowance fourfold in SP4, permits more abelian directions on the same ramification support, gives an arbitrary finite frame version of R1, and recovers the local signed order measures from rational samples. None supplies the missing global arithmetic inputs.

## 3. Verification

From the repository root, with Python 3.12.16 and assertions enabled, run

~~~sh
python -B computations/CP-118/check.py
python -B computations/CP-S18/check.py
python -B computations/CP-117/check.py
~~~

The first two use the standard library, the last also uses SymPy 1.14.0. [CP-118 source](../computations/CP-118/check.py) and [output](../computations/CP-118/output.txt) check the two Frobenius matrices, rational bounds on the constants, all 11,440 possible seven-element pivot sets in two implementations, 420 invariant-factor calculations by minors, and 7,056 equalizer contractions by weight. The matrix and pivot certificates are finite parts of the proofs. The last two tests are examples. [Support's checks](../computations/CP-S18/check.py) reproduced [the recorded output](../computations/CP-S18/output.txt), including the order-25 case, formal moments and 4,096 line-count tests. CP-117 also reproduced its [output](../computations/CP-117/output.txt).

On a separate checkout of the above Serious Integers pin the equivalent reproduction commands for the three source checks I reran are

~~~sh
cd attacks/wave-24/crossed_wires
python -B -O symbolic.py
python -B -O jets.py
python -B -O descent.py
~~~

The identities and both 4,900-coordinate checks passed, as did the old eight-copy descent and its negative controls. These source scripts use explicit errors. Support's other three script runs remain its report. No third-party archive was copied into the project. This is a paper audit with specified finite checks. No independent Lean replay, full verification of external theorem chains, or general proof of the announced conjectures is claimed.

## 4. Ordered continuation

1. Determine the rational three-cut kernel at the balanced point, first against the explicit binary lower bound, then compare actual prime excesses. The common subspace minimum over all residue fields is refuted. Keep the characteristic-zero problem separate.
2. Apply CP118-M to the projected fourth cut and the remaining ordinary charges after scalar descent. Prove a bound on the discounted precision for every fixed test or find a certified excess. A positive first-depth contribution alone is insufficient to disprove an allowance.
3. Require joint integral transports on interactions and mixed alphabet moves, retaining the ordered and quarter-event tests. Use W, FP and CP118-X as separate constraints on the same labels. The unrestricted intrinsic comparison and end-to-end arithmetic applications still require construction.
