# Exact computations

Run from the repository root with Python 3 (standard library only):

~~~sh
python3 computations/check_gluing.py
~~~

Expected output:

~~~text
Verified 17 exact cyclotomic gluing indices.
~~~

The script constructs the actual residue matrix in integral monomial bases, computes its determinant using fraction-free Bareiss elimination, and compares it to Theorem C3c. The cases use primes 2, 3 and 5, with several layers and thicknesses; matrices of dimension greater than 60 are skipped. This is a finite independent check of the proof's formula, not a proof of the formula or of a major conjecture. Executed locally before the initial commit. No external dependencies, secrets, or network access are required.

## Active matching and word-support checks

Run these checks from the repository root with Python 3.10 or later.
The active-packet replays use SymPy (tested with 1.14.0); the pure-graph
check needs only the standard library.

~~~sh
python3 computations/check_four_site_parity_graph_receiver.py
python3 computations/check_four_star_incidence_descent.py
python3 computations/check_carried_star_spectator_descent.py
python3 computations/check_common_active_filtered_comparison.py
python3 computations/check_multiphase_active_atlas.py
python3 computations/check_multiphase_mixed_intersection.py
python3 computations/check_multiphase_projection_records.py
python3 computations/check_rotating_quarter_common_record.py
python3 computations/check_tag_mixed_global_grade_record.py
python3 computations/check_global_projected_word_metric.py
python3 computations/check_marked_product_physical_bridge.py
python3 computations/check_multi_grade_selective_window.py
~~~

The CP-391 command also runs the CP-390 descriptor checker and the CP-283
mirrored-ledger replay. The CP-393 command checks 2,796 chart-stage
source-copy lifts against the old marks and the certified score intervals. The neutral spectator cuts have their own replay
because they and the active shared-source comparison use different
physical placements. These are exact checks of named matrices, cut
shapes, selected finite receivers and grade ordering, not a simultaneous
calibration of all old mixed flags. See the [Lean certificate index](formal/README.md)
for independent formal checks of selected identities.

## Third-digit and cubic arithmetic checks

Run `python3 computations/check_third_digit_graded_receiver.py` (SymPy)
for integer ghost identities, exact finite monic clocks and the two
triadic residue lanes. Run `python3 computations/check_real_cubic_two_deletion_places.py`
(standard library) for the real cubic fixture, its exact local orders,
its rational frame bounds and the supplied-integer height gate. The
uniform cubic count is proved in the research note, not by the replay.

For the all-digit mark and the packet sensor, also run
`python3 computations/check_all_digit_native_mark_sparsity.py` and
`python3 computations/check_window_sensor_chart_assignment.py`. The latter
replays the CP-391 placement and needs SymPy. Neither test checks an
analytic window limit.

For clipped dyadic records and the higher packet counts, run
`python3 computations/check_dyadic_filtered_linear_supplement.py` and
`python3 computations/check_window_packet_multiset_cutoff.py`. The latter
replays the CP-391 placement and needs SymPy.

For the finite scalar lift and the positive projection examples, run
`python3 computations/check_periodic_scalar_tag_lift.py` and
`python3 computations/check_regular_positive_projection_condition.py`.
The latter replays the CP-391 placement and needs SymPy.

For the uncompressed finite sensor run python3 computations/check_uncompressed_j1_seed_conversion.py; it uses SymPy and the verified CP-391 placement. It does not check the analytic sector limit.

For the triadic lift and the same-fibre height comparison run the CP-399 scripts check_triadic_coherent_scalar_lift.py and check_same_fibre_255_260_gates.py in this directory. The finite controls check the particular tag lanes and supplied fixtures, not a global lift or source height theorem.

For CP-400, run `check_source_deleted_aggregate_clocks.py`, `check_unequal_phase_paired_receiver.py`, and `check_native_real_dyadic_slice.py` from this directory. They verify the named arity, caps, and supplied real branch.

For CP-401 the upper two-word, three-way unequal phase, graphic, and real segment scripts replay the named finite controls. Their arguments and precise scope are in the corresponding linked research notes.

For CP-402, run the three-word upper charge, typed three-way return, normalized fixed-word swap, and Native 255 witness scripts. The source scripts check small structural controls, not evaluation of the proof-selected integer.

For CP-403, `check_upper_four_word_cycle_prime.py` compares the actual upper and pre-anchor profiles, exact Smith forms, modular image witnesses and the carried/frozen cut.

See the [formal inventory and replay instructions](formal/README.md#cp-400403-formal-supplements) for the nine CP-400–403 Lean supplements.

For CP-404 the full six-chord and complementary-operand scripts replay the actual marked incidence and the product precision controls on the named observations.

For CP-405, run the full-six reflection checker, the eligible normalized transport product checkers, and the triadic weight-zero Beal checker. These test actual stage profiles, finite named masks and displayed arithmetic; they do not compile or replace the source theorem.

For CP-406, run the middle-wall mixed-reflection, finite-only normalized product and saturation, and order-four triadic Beal scripts. These are exact checks of the named controls, not proofs of a global completion or a source theorem.

## Arithmetic differential checks

Run `python3 computations/check_arithmetic_differentials.py`. An equivalent local Python calculation was executed on the full specified range: 6,856 ordered primitive triples with $3\le c\le150$, including 6,792 explicit two-coordinate congruence-kernel enumerations for modulus at most 32. The saturation factor was at most 7 in that range (attained at $(1,127,128)$). This is finite evidence for the elementary identities, not evidence that the desired asymptotic slope bound holds. Exact rational arithmetic also checked the two numerical Laurent-series bounds in ELL1, $99/3136$ and $1521/43904$, against $1/16$.

## Prime-dependent cyclotomic jets

Run `python3 computations/check_prime_jets.py` (Python 3.8 or later). Executed locally, with the following exact output:

```text
CJ1: 34419 coefficients and 1203 critical-order congruences.
CJ3–4: 3043 primitive triples and 13511 prime axes; exact cancellation in every case.
```

The first loop forms prime-power products using ordinary binomial coefficients, including three distinct integral multipliers, and checks all jets through at least order 64 for $1\le n\le160$, including every critical order. The second evaluates the actual additive lifts on each prime axis for all ordered positive primitive triples with $2\le c\le100$, checks the prescribed transverse residues, adjusts each lift, and constructs the CRT combination in exact rational arithmetic. These checks complement the general proofs in Chapter 20; they do not prove an asymptotic height estimate.

## Full mixed first-layer jet lattice

Run `python3 computations/check_mixed_jets.py` (Python 3.8+). Executed locally, with output:

```text
30 triples; 1090 nonconstant monomials; exact modular lattice and base-coset checks passed.
```

The range is $2\le c\le40$, $1\le a\le b$, $\gcd(a,b)=1$, and $R\le70$. The script constructs the actual pair-product generators and certifies integer lattice equality by inclusion and modular rank at every possible index prime. It also checks the explicit base affine coset. An initial direct HNF calculation timed out; the completed modular test replaces that method, not the general proof. No asymptotic conjecture is tested by this calculation.

## Exact odd Dirichlet character window certificate

Run `python3 computations/check_chi4_window.py` (standard library). Executed locally, with output:

```text
Exact certificate: mass < 23/20; chi_4 form > (2/25)||f||^2 for nonzero tests of support length <= 4/5.
```

This checks the explicit rational lower digamma symbol, constant bounds and Riemann-sum mass estimate in WC4. The classical formula and analytic norm argument are proved in Chapter 28. No floating-point estimates or zeros of L-functions are used. For the subsequent general finite-parameter matrix implementation and executed tests, see Chapter 33 and the general certified Artin window routines below.

## Higher-layer and coherent Witt defect checks

Run `python3 computations/check_higher_witt.py`. The exact computation checked 77 higher-layer index instances, 5,376 odd-prime carry valuations and congruences, and 3,303 balanced Archimedean inequalities. The ranges are given in the script. These use modular elimination and integer arithmetic; no inference to sharp abc is made.


## General certified Artin window routines

[certify_window.py](certify_window.py) implements the finite-matrix lower and polynomial-trial upper bounds of Chapters 28 and 33. Python 3 standard library only; run normally (not with assertions disabled). All arithmetic used for the certificate is rational. No zeros of L-functions are inputs.

The default example is the odd Dirichlet character modulo four at length 1. Executed commands from the repository root:

~~~sh
python3 computations/certify_window.py --upper
python3 computations/certify_window.py --data computations/chi5i.json --bits 120 --m 18 --cells 180 --Y 12 --target 1/100
python3 computations/certify_window.py --data computations/zeta_short.json --bits 100 --m 12 --cells 100 --Y 32 --target 1/100
~~~

All three printed CERTIFIED lower bound > 1/100. The first, using the default trial polynomial 1-x^2 in the scaled interval, printed the outward hundredth enclosure -11/10, 41/20 for its trial Rayleigh quotient. This gives a valid upper bound on the lowest eigenvalue, not a lower bound on it. The exact operator-error bounds printed by the three lower routines were respectively

~~~text
3049666411933873081690337/316912650057057350374175801344
23053802246685074418260299744503/41538374868278621028243970633760768
949177471389369754258839/1267650600228229401496703205376
~~~

### Input schema and limits

A JSON file supplies positive rational support length L (use rational strings), positive integer conductor, nonnegative integers d_plus, d_minus, trivial, and a traces array. Each trace entry is [p,j,re_lower,re_upper,im_lower,im_upper] for the actual trace on inertia invariants at prime p and power j, with rational endpoints (integer or rational string). Supply every p^j with j log p < L, including zero traces at ramified primes. These are **assumed certified input data**: the script checks cutoff coverage, but does not calculate the Galois groups or independently verify the conductor and traces. The chi5i and zeta_short files are elementary known examples. Optional trial is a list of [real,imag] rational coefficients of a polynomial in x=2t/L, starting at constant degree, whose value at both endpoints is zero and which is not identically zero.

The lower routine takes a plateau beta, a frequency cutoff Y, numbers of cells and polynomial degree parameter m, working interval precision bits, digamma terms and gamma-n (Euler constant enclosure length). A successful certificate proves the strict target bound over the full form domain. "No lower certificate" does not imply a negative direction. Increasing the cutoff, polynomial order and precision may be needed. The upper routine similarly accepts --upper-Y, --upper-cells and --order. These are finite-parameter implementations: Chapter 33 proves existence of suitable refinements for strict bounds, but no automatic optimized global dovetailing is supplied. Very long windows can be impractical because the elementary prime enumeration and exact rational matrices grow rapidly. This is not a proof of positivity for all windows.

## Twisted relative Habiro stages

Run `python3 computations/check_twisted_stages.py` with Python 3 (standard library). The executed local calculation used ordinary integer cyclotomic residue matrices, fraction-free determinants, Hensel lifting in the cubic ring and DVR elimination modulo powers of 5 or 7. Output:

```text
m,p,base index exponent,twisted cubic exponent: 5 5 1 3
m,p,base index exponent,twisted cubic exponent: 7 7 1 3
m,p,base index exponent,twisted cubic exponent: 25 5 6 18
m,p,base index exponent,twisted cubic exponent: 35 5 7 21
m,p,base index exponent,twisted cubic exponent: 35 7 5 15
Nonconstant overlap verified: alpha -> 2*alpha^2 modulo 5.
```

This checks TH2 in five actual stage/prime cases and the nonconstant overlap of TH5. The general proof is independent of the computation. No absolute trace or conjectural inequality is asserted.

## Hilbert-atlas parameters and worked genus-two constants

`python3 computations/moduli_hilbert_parameters.py` prints the exact log-tricanonical Hilbert parameters. The executed output (g,n,D,N,r,b_r,p(r)) is:

```text
0 3 6 6 16 74613 97
1 0 3 2 3 10 9
2 0 9 7 35 26978328 314
2 1 12 10 65 828931106355 779
3 0 15 12 103 6166523522157180 1543
```

Use `--genus` and `--omitted` for another stable marking type. The rank-equation specification is in UA1; this generator does not materialize the full Hilbert Grassmannian or the stable locus. The exact coarse arithmetic inequalities of UA2 were separately executed (`python3 computations/check_genus_two_constants.py`). The family estimate rests on the analytic proof, not sampling complex parameters.

## Physical-space spectral bound example

Run `python3 computations/check_shift_bound.py`. Exact executed output:

```text
Exact lower bound: 57361/433000 > 1/8 for chi_43 at L=3/2.
```

This certifies the elementary constant, log, exponential and square-root inequalities in SE4 with rational arithmetic, after an initial stricter coarse bound for log(22/7) failed and was corrected to 573/500. The analytic estimate is proved in SE1–4. No inference to unrestricted positivity is made.

## Low-degree atlas and first-stage ramified graph

Run `python3 computations/check_low_degree_atlas.py`. Executed output:

```text
s=0: multiplication ranks 8, 17, 26; I2 dim=19, I3 dim=94, dim(V1 I2)=94; extra cubic generators=0
s=1/16: multiplication ranks 8, 17, 26; I2 dim=19, I3 dim=94, dim(V1 I2)=94; extra cubic generators=0
s=-1/24: multiplication ranks 8, 17, 26; I2 dim=19, I3 dim=94, dim(V1 I2)=94; extra cubic generators=0
```

This constructs actual rational coefficient matrices and verifies kernel relations by substitution. It is not a computation of the universal stable locus. Run `python3 computations/check_ramified_gluing.py`. Executed output:

```text
150 exact Frobenius rank checks.
p=3, e=6: Tor dimension 4; nontrivial wild action on both parities verified.
p=5, e=20: Tor dimension 16; nontrivial wild action on both parities verified.
p=7, e=42: Tor dimension 36; nontrivial wild action on both parities verified.
p=11, e=110: Tor dimension 100; nontrivial wild action on both parities verified.
```

The latter checks the explicit finite residue matrix and cyclotomic wild action; the general Tor formula is proved in Chapter 41. Both scripts use only Python standard-library exact arithmetic. The imported parallel-branch scripts and original execution reports are indexed in the [parallel archive](../checkpoints/F0-5c-parallel-research.md); the complete imported suite has not been independently rerun.

## All-order mirror stencils

Run `python3 computations/check_mirror_stencils.py`. Exact executed output:

```text
20200 exact Stirling denominator checks.
23 exact normalized mirror-stencil congruences, including orders above p.
```

The first loop verifies the block-count identity and denominator bound through n=100 at four primes. The second computes actual mirror coefficients and products modulo the required prime powers through degree 11, then compares the normalized quotient with its Hasse derivative. This does not certify analytic continuation or an adelic capacity gain. The general proof is in Chapter 42.

## Divided outer mirror stencils

`python3 computations/check_outer_stencils.py` was executed: `8970 exact divided-shift checks, including orders divisible by p.` This verifies the divided-shift formula on polynomial test functions; the residue-character and continuation proofs are in Chapter 45. It does not check the global inequality. The new imported `check_dense_mixing.py` accompanies A6; its original execution is recorded there and has not been independently rerun.

## Cluster and higher q-Witt tests

`python3 computations/check_cluster_transfer.py` was executed: `215266 exact proper-cluster partition inequalities.` `python3 computations/check_higher_qwitt_graph.py` was executed for five primes and fifteen Eisenstein degrees, with 75 exact second-graph matrix rank checks and the five identities recovering a nonzero nilpotent class at e=p. Both use exact arithmetic. Neither tests a global positivity conjecture.

## Symbolic hyperelliptic chart and twist average

`python3 computations/check_symbolic_atlas.py` (requires SymPy) was actually executed in the rational polynomial ring in five variables. Output:

```text
degree 2: 36 monomials, 17 unit-pivot sections, 19 symbolic kernel relations verified
degree 3: 120 monomials, 26 unit-pivot sections, 94 symbolic kernel relations verified
```

This verifies relative multiplication identities rather than sampled ranks. `python3 computations/check_twist_average.py` uses standard-library rational arithmetic and printed `Exact averaged window lower bound > 5: 3569075616017/687205253120`. It certifies the average form at length 15 for characters modulo 65537, not any individual form. The analytic proofs are in Chapters 48–49.

The final imported B6 script `check_nonlinear_cubic.py` requires SymPy; its original execution is reported in the [B6 checkpoint](../checkpoints/F0-5c-B6-nonlinear-cubic-transport.md). The source was inspected for imports and external side effects before import. Its full original test suite has not been independently rerun in this integration.

## All-order divided-moment checks

`python3 computations/check_moment_stencils.py` (SymPy 1.14.0) was executed, giving `1595 pairwise distinct Hasse character classes` and `1098 exact divided-moment polynomial identities`. The first calculation uses modular factorization, the second integer moments and binomial expansion, including orders greater than p^2. The analytic proof is separate in Chapter 50. The initial rational-to-finite-field constructor failed and was corrected to modular coefficient arithmetic; a factor sorting deprecation warning is nonfatal.

## Geometric motion lattice and fixed-family test

`python3 computations/check_log_motion.py` (SymPy 1.14.0) was executed, giving `300 exact local tree-index and cluster checks; 45 exact metric determinant checks`. This tests tree sums against cluster counts, enumerates maximum trees in small cases, and checks exact weighted Gram determinants. Chapter 51 contains the mathematical proof. The explicit family in Chapter 52 has a separate exact factorization check; no global arithmetic assumption is tested.

## Stable log tangent and forgetful flags

Run `python3 computations/check_log_tangent_flags.py` with Python 3 (standard library). Executed locally:

```text
288 exact cluster-coordinate lattice and all-prefix reduction-rank checks passed.
```

The deterministic cases include four primes, six configuration sizes, ten random integer configurations per size/prime, and two nested collision cases per size/prime. Exact fractions and modular ranks compare the cluster-coordinate lattice with independently generated maximum-tree bases and the prefix projection ranks. This is not a test of the global slope inequality or a formal verification of moduli geometry.

## Nonadjacent q-Witt image budgets

`python3 computations/check_qwitt_refinement.py` (standard-library integer arithmetic) enumerates all residues of the bottom ghost summands in the small Eisenstein rings of QL2 and computes exact modular image lengths. Executed 35 complete residue-enumeration cases with p=2,3,5,7 and the explicitly bounded e,k ranges in the script. It checks the uniform bounds, monotone image index, and exact e<=p case; it does not compute the infinite tower or independently check the derived Tor transitions. Those are proved in Chapter 54.

## Parallel-pair motion counterexample

Run `python3 computations/check_parallel_motion.py`. Executed: `212 configurations; 1084 local image, determinant and collision-rank checks; exact Gram/dual norm identities verified.` Integer and exact rational tests compare local maximum-tree basis images and Gram/dual norms. The dyadic rank for odd N was corrected in the test; the proved determinant/conductor formula is for even N. The unbounded counterexample is proved in Chapter 55, not inferred from sampling.

## Ramified cofiber character and rational-iteration germs

`python3 computations/check_ramified_cofiber.py`: executed `178 exact cyclotomic quotient trace checks; four nontrivial wild actions modulo p.` The integral cyclotomic power-basis substitutions check the recovered quotient character; the cofiber-limit proof is separate. `python3 computations/check_iterative_capacity.py`: executed `20 exact integral iteration and functional-equation checks through degree 32.` Two independent truncation methods agree. This checks coefficients, not the global capacitary inequality.

## Compact-type boundary relation matrices

`python3 computations/check_compact_type_boundary.py` uses exact rational elimination. Executed:

```text
degree 1: rank 8, kernel 0
degree 2: rank 17, kernel 19
degree 3: rank 26, kernel 94
cubic multiples of quadrics: rank 93; extra cubic generators: 1
```

The actual glued log-tricanonical basis is described in BG2. This tests the reducible stable boundary curve, not a universal smoothing atlas or mass bound.

## GRH transfer mechanism checks

`python3 computations/check_cycle_transfer.py` was executed: 800 exact finite-field alternating-pairing checks, 30 sharp local valuation checks, 4500 exact rank-fraction bounds and 122 exact cyclic-translation covering checks. See [GT1–4](../research/grh-comparison/02-transferable-mechanisms.md). These do not test the original Lean proof, global arithmetic comparison or the full Hecke theorem.

`python3 computations/check_iteration_neutral.py` was executed: 36 exact iterated polynomial degree and leading coefficient checks. This corroborates the algebraic formula in NC1, not a numerical calculation of complex or nonarchimedean capacity.

`python3 computations/check_c05_audit.py` (SymPy 1.14) executed independently: matrix 20, moment 120, zero_exponent 60, depth 3131, gcd_budget 2072, monodromy 126. These are finite identities, not computations of regulators or a proof of a Hodge metric estimate. Full branch suite and AP23 determinants were not independently rerun.


## Recovered projection, inertia and smoothing checks

Executed:

~~~text
python3 computations/check_cofiber_inertia.py
178 exact relative trace-projection column checks; 4 full cyclic inertia H^1 determinants verified
python3 computations/check_separating_smoothing.py
t=0: ranks [8, 17, 26]; quadratic relations 19; cubic relations 94; cubic products of quadrics 93
t=1/2: ranks [8, 17, 26]; quadratic relations 19; cubic relations 94; cubic products of quadrics 94
t=1: ranks [8, 17, 26]; quadratic relations 19; cubic relations 94; cubic products of quadrics 94
t=2: ranks [8, 17, 26]; quadratic relations 19; cubic relations 94; cubic products of quadrics 94
~~~

Both use exact integer or rational arithmetic. The first is a cyclic field test of GT6/CI2, not a global Steinberg different computation or independent continuous cohomology computation. The second checks actual multiplication relations in the specified separating family, not the universal stable atlas. Proofs of the general statements are separate.

## CP-044 common comparison checks

Executed `python3 research/grh-comparison/check_common_comparison.py` with Python 3.13.5, SymPy 1.14.0, mpmath 1.3.0: 1,681 character, 3,288 CRT, 126 tame lattice, 84 cross-weight, 136 central homotopy and 353,660 divided-power range cases (358,975 exact cases); 56 high-precision numerical Fourier consistency checks. Script SHA-256 `e2528220ba093cb3b74e80589af286d39dfa17820abca9f4cc2be223747ab85f`. These are exact finite algebraic identities and noncertified numerical consistency tests, not computations of actual period rings or a proof of the global comparison. The analytic/local proofs and their dependencies are separately recorded in [CP-044](../checkpoints/CP-044-full-support-comparison.md).

## CP-045 collision and local comparison checks

Executed `python3 research/grh-comparison/check_collision_log_bk.py` with Python 3.13.5 and SymPy 1.14.0: 6,621 collision-divisor, 1,224 CRT, 124 ghost, 4 symbolic matrix, 72 BK matrix and 2,240 BK bound cases, total 10,285 exact cases. Script SHA-256 `a07bb7e3833a8098ba94f7cb2238ccb27bd29b2da5a573cde7df36dcc5477a80`. These are exact checks of rational models, finite-field analogues of ghosts, symbolic identities and synthetic Frobenius matrices, not computations of actual cohomology or period rings. See [CP-045](../checkpoints/CP-045-collision-relative-comparison.md) for proof dependencies and limitations.

## CP-047 modular jet and filtered descent checks

Executed python3 research/grh-comparison/check_modular_jet.py (Python 3.13.5, SymPy 1.14.0): 12 even weights 2..24, 708 expansion coefficients, 1,184 jet identities, 3,086 local cases, 384 normalized moment identities, 1,440 Bezout cases, 2,285 wild descent cases; 9,087 counted identities/cases excluding weight counter. SHA-256 a9279109761992abd8799b52cb0302e5b71852dcab6962751a802f9a8ee06849, Git blob a3f7b3a3b434cb7eb3c4a480345e39032896db4c. Exact finite polynomial and model computations only, not period-ring or regulator computations. See [CP-047](../checkpoints/CP-047-modular-detector-descent.md).

## CP-048 exact local addition and rational pole checks

Executed python3 research/relative-addition-geometry/check_relative_addition.py (Python 3.13.5, standard library). Odd defect cases 6464, deep dyadic 3048, shallow dyadic 3136, identically zero 4, explicit shallow family 87, cusp/interior pole models 357; total 13,096 exact cases. SHA-256 fa85b01755af121c17fa803a7b04bc82018e7577a508ec702dbc16b4f49ab130, Git blob fb050e8bb7cda859d0570eb80fe2543ad61bc667. These are ordinary finite integer/rational calculations, not a computation of Gestalten, arithmetic cohomology or period rings. See [CP-048](../checkpoints/CP-048-relative-addition-poles-marked-descent.md).

## CP-049 scalar and lattice checks

Executed python3 research/grh-comparison/check_boundary_lattices.py (Python 3.13.5, SymPy 1.14.0): normalization 20, finite labels 5080, torsion character 1280, high-power PD inequalities 5950, triangular models 99049, anisotropic models 360, Bernoulli congruences 1012, marked exponent bookkeeping 91880; total 204631 counted finite algebraic/model checks, not distinct cohomological verifications. SHA-256 ed3c8fdf04b4946301f0d641aceb69aaa93e0b7814ca2b11749f438498416264, Git blob 52543aff9de97171d642672ef4b2da1ecc3ba957; reran exact published ordering of the valuation loop. No actual period-ring/Galois computations. See [CP-049](../checkpoints/CP-049-cyclotomic-boundary-anisotropic-tate.md).

## CP-050 finite local Kummer algebra and translation checks

Executed python3 research/grh-comparison/check_mod_p_moments.py (Python 3.13.5, standard library). 136 shallow leading-unit cases, 248 deep-unit cases, 28 unit-scaling cases, 384 scalar threshold checks on those cases, 152 character-coefficient cases, 5328 finite translation-matrix norm entries; total 6276 counted exact checks. The truncated ring and valuation basis are documented in the script. SHA-256 bf3cc2abd21ccd5b399af91e7616b71f6be6de8920b0ad617b3c3ea004810b22; Git blob 30b6582cc7faae210872d6085b2f9ca41574a94c. Not computations of actual cohomology, period rings or log-prismatic transfers. See [CP-050](../checkpoints/CP-050-finite-moment-filtration-and-carrying.md).

## CP-051 pure-profile, projector and diagonal exponent checks

Executed the exact JavaScript run function in the ECMAScript tool isolate, using BigInt integer arithmetic; the stored script research/grh-comparison/check_pure_profile_projectors.js adds console output (no Node run claimed). Counts: stability 213120; spectral 375; profile 1458868; markedOrder 21546; projectors 9840; dyadicSaturation 128. Total 1703877 finite model checks. Git blob 14b1a5607e8855e8dde12fb2ed22039311b1e6a5. Reproduce using node on the script. These do not compute actual Galois or syntomic cohomology or verify the comparison theorems. See [CP-051](../checkpoints/CP-051-minimal-pure-carrying-syntomic-projector.md).

## CP-052 dyadic torsion, nonprimitive profiles and real minor certificates

Executed the exact JavaScript run function in the ECMAScript tool isolate with BigInt (no Node run claimed). Script research/grh-comparison/check_channel_switching.js, Git blob 61a05058ca46c9ee7192acda73b2090b7ab0e3ab. Counts: dyadicModel 240; dyadicWitness 12288; dyadicDenominator 30; signShear 168; profiles 121321; realMinorCertified 70. Total 134117 counted assertions; the real certificates use 529280 quadrant summands, not counted as assertions. Real minors are rigorously enclosed at 35 (r,Y) pairs by scaled-integer summation with an explicit infinite-tail bound. The remaining tests are finite matrix/profile models. No computation of actual Galois/prismatic cohomology or comparison theorem verification. See [CP-052](../checkpoints/CP-052-dyadic-torsion-channel-switching.md).

## CP-053 certified weight-four real quotient

Executed python3 research/grh-comparison/check_real_quotient.py locally, standard library. The rigorous compact-interval certificate covers ALL Y in [1,2] with 417 evaluated/209 certified covering subintervals (depths 7,8,9,10: 93,39,47,30). Outward scaled-integer enclosures at 2^-64, square cutoff 40 and analytic omitted tails; minimum certified determinant lower-bound numerator 12890024199453980 over 18446744073709551616. Git blob 5980729f70ef99f7c5ee49ecc32f86077faa8c3b; SHA-256 a1fb2a62122761a4db50c8003d7a0325defa910cb416850cccabc7a5991808f2. Executed file matches published code. Analytic proof for Y>=2 is in CB40. Not actual Galois/prismatic computation or Lean verification. See [CP-053](../checkpoints/CP-053-marked-arithmetic-quotient-real-rank.md).

## CP-054 analytic constants, divided powers and joint-order models

Executed the exact BigInt check function of research/grh-comparison/check_growing_rank_and_dwork.js in the ECMAScript tool isolate (no local Node run claimed). Output: gaussianConstants=4, tailConstants=7, ratioConstants=11, pdValuations=1050, wedgeOrders=240, bandDisjointness=60, total 1372. Git blob ceeedd4aeb74c5df67d254aab428f6790f5bd85a. Reproduce with node research/grh-comparison/check_growing_rank_and_dwork.js. The finite rational inequalities check explicit CB42 analytic constants/thresholds, factorial valuations, lattice models and window disjointness. They are not actual real regulator computation at huge weights, Galois or period-ring computation, or verification of comparison theorems. Specialist test suites not rerun. See [CP-054](../checkpoints/CP-054-growing-real-rank-vertical-periods.md).

## CP-055 all-weight real rank and cyclotomic/mixed budget

- Executed locally `python3 research/grh-comparison/check_real_rank_all.py`: 102 interval evaluations, 57 certified intervals, maximum depth 4, minimum lower numerator 1222868278906584966 over 2^64. Covers all r=4..15 and 1<=Y^2<=r, not merely rational samples. Git blob 8d60ed5cf6d52462969d8d571ec23ab139f4461a; SHA-256 45c156fdd23e6800c00a0a4c9dbae4d4685cd70fd85d4eaa964bc993ae0224ff.
- Executed locally `python3 research/grh-comparison/check_cyclotomic_mixed_budget.py`: 11917 cases (195 constants, 2372 weight labels, 593 measure compatibility, 8748 mixed models, 9 exact anchor residues). Git blob dd275282b4ab57971a9fce1ec33dfe4ed327d0d6; SHA-256 eb252416191f5dcebfe5e5205c92ae1f4d0d7c3a73103e73c5df855e46343056. Independently recomputed the two AP77 mod-81 polynomial certificates at p=3 (both exact order 10), with recipe and coefficients in CB48. Stored scripts match the executed files. No actual deep Galois/period cohomology, comparison-theorem verification or Lean proof. Specialist suites not rerun in full; A25's general splitting driver remains unexecuted. See [CP-055](../checkpoints/CP-055-all-weight-rank-cyclotomic-mixed-bounds.md).

## CP-056 Coleman order and dual compensation checks

Executed locally `python3 research/grh-comparison/check_coleman_dual.py` (Python 3.13.5, standard library), Git blob cc46faa4f9bef23bf6b289eb1e22a29761f61ea5, SHA-256 e2d8a33eadef47785c5d38cd02b6b2d9ae1c7369823a55c70b0f3bbfeb716c64. Counts: 210 scalar recurrence crosschecks, 567 negative anchors, 296 actual tame mod-p root-product tests, 500 higher scalar certificates on CB53, 360 Bernoulli crosschecks, 1472 marked rows and 5888 compensation models; total 9293. Raw order histogram at odd p<=101, positive even k<=40: {0:431,1:61,2:6,3:2}; all finite certified at precision four on CB53. Tame tests p<=31, even k<=4(p-1) independently compute nonzero mod-p cohomological reduction. No general joint/triple field computation, global Selmer computation, comparison-functor verification or Lean proof. Specialist checks not rerun as whole. See [CP-056](../checkpoints/CP-056-dual-reciprocity-coleman-abundance.md).

## CP-057 logistic transfer and compensation checks

Executed the exact BigInt run function in research/grh-comparison/check_logistic_compensation.js in the ECMAScript tool isolate (no separate Node execution claimed). Git blob 2af3ff9f6eb74d0aed8fbc56b908d50286f74413. Counts: transfer=1244, markedRows=4392, offGcd=24576, localMinimum=441, translation=1560, tameInvariant=48, mixedDepth=185, anchors=3, edge=150, windows=855; total 33454. Finite congruence transfer/coprimality/radical inequalities, marked reciprocity units and ideal minima, falling-factorial translation and invariant-top congruences, scalar anchor residues and elementary inequality checks. No asymptotic example search, actual general Galois/period cohomology, global Selmer computation, comparison-functor verification or Lean proof. Specialist suites not rerun as whole. See [CP-057](../checkpoints/CP-057-logistic-benchmarks-compensation-abundance.md).

## CP-058 actual finite tame Kummer tests and quotient order models

Executed the exact BigInt run function in research/grh-comparison/check_dual_bottom_irregularity.js in the ECMAScript tool isolate (no separate Node run claimed). Git blob dea4dc5b087a95a3d2f5ff43b4ab12fff929b599. Counts: uniformizerKummer=532, smoothedKummer=532, irregularBranch=532, truncatedWedge=297, mixedModel=800, branchCount=91, truncation=5187; total 7971. The first two sets are actual finite tame restricted Kummer products in the cyclotomic residue ring, with prime range through 43 and even weights through 4(p−1); they agree with the primitive tests including irregular pair (37,32). Remaining assertions are exact arithmetic/order/count models. No higher Iwasawa order, global Selmer, syntomic trace, comparison-functor computation or Lean verification. Specialist tests not rerun as whole. See [CP-058](../checkpoints/CP-058-geometric-dual-bottom-irregularity.md).

## CP-059 Selmer quotient, nonmatching and logification finite checks

Executed the exact BigInt run function in research/grh-comparison/check_selmer_mixed_logification.js in the ECMAScript tool isolate, with its console wrapper replaced by returned counts (no separate Node run claimed). Git blob d5156f08252561757bcb4e8d6e8e29203f8647e8. Counts: annihilator=12925, wedge=4320, exponent=44850, anchor=3, cyclic=908, unsmoothing=9261, dimension=351; total 72618. The first count checks finite annihilator subgroup quotients of (Z/8)^2; wedge checks exact integer marked orders in four-coordinate models; exponent checks A114's displayed elementary bound. The three anchor residues modulo p^2 at p=11,13,37, k=4 are 85,114,333 (orders 0,0,1). Other assertions are finite cyclic-group, truncation and rank identity checks. No actual global Selmer group, K2/partial K1, general local splitting-field, higher syntomic or comparison-functor calculation. A29/A30 restricted finite cohomology certificates are reported at their specialist scopes, not rerun here. See [CP-059](../checkpoints/CP-059-selmer-lifting-nonmatching-logification.md).

## CP-060 aggregate anchors and optimized scalar finite models

Executed the exact BigInt run function in research/grh-comparison/check_class_anchor_selmer.js in ECMAScript tool isolate (no separate Node run claimed). Git blob 1083ac0ed7294704a03c31c2be59ae1b06cbac74. Counts: cosetMass=542, anchor=542, altAnchor=542, classNumber=25, branchBudget=25, selmer=588, window=144; total 2408. Generalized Bernoulli anchors mod p^8 and exact fraction-free determinant valuations at the 25 odd primes through 101 agree; H_p=1 at 37,59,67,101, zero at other tested primes. Finite character-group tests check scalar optimized annihilator quotients, not actual global Selmer groups. No higher Galois or supported comparison-functor computation or Lean verification. Specialist tests not rerun as whole. See [CP-060](../checkpoints/CP-060-class-number-anchor-scalar-lifting.md).

For CP-407, run `check_equivariant_middle_free_record.py`, `check_common_quadratic_embedded_saturated.py`, `check_complementary_product_common_receiver.py`, and `check_beal_measured_c_order_three.py`. These replay the carried middle/upper controls, actual saturated dyadic product lanes, complementary observation counts and triadic source branch profiles respectively.

For CP-408, run `check_middle_free_record_symmetry_subgroups.py`, `check_carried_matched_product_receiver.py`, `check_carried_complementary_quarter.py`, and `check_beal_measured_c_order_four.py`. These check the complete physical subgroup catalogue, the exact dyadic mask gluing and quarter tests, and the selected order-four local source coefficient fixtures.

For CP-409, run `check_marked_cubic_selected_255.py` for exact small cubic CRT, real interval, clipped product and constant controls. It does not evaluate the proof-selected cutoff.

For CP-410, run `check_saha_marked_rees_graph.py` for direct finite graph counts, labelled minor selection, real CP403 cap tests, and an independent path-decoder comparison. It does not evaluate the abstract source ultralimit.

## Marked observers and the interval test

Run from the repository root with Python 3 or Node.js. These scripts use no third-party packages.

~~~sh
python3 research/astra63/check_B001_tagged_compensation.py
node research/astra63/check_B002_carried_frozen.js
node research/astra63/check_B002_physical_rows.js
node computations/check_saha_marked_interval_G004.js
node computations/check_packet_tensor_layers.js
~~~

The first replay checks 37,632 tagged fixtures, including 1,008 pair lifts. The next two replay physical row transport and the distinction between carried and frozen names. The interval replay checks the persistent dyadic defect and all 65,536 ordered binary depth-one pairs in the CP410 square. The tensor replay checks 48,400 pair/prime/depth cases for the two layer formulas. These are finite checks, not proofs of descent.

## Cubic open-box covering bound

Run `node computations/check_cp409_open_box_covering.js` from the repository root. This checks the exact rational margins in the [CP409 covering refinement](../research/intrinsic-comparison/cp409-open-box-covering.md), not the covering argument or the released selector's source cutoff.

## Exact CP410 defect sizes

Run `node computations/check_saha_marked_defect_index.js` from the repository root. It checks the 70 marked maximal minors and four binary depth-transition histograms, then compares the [arbitrary-cap defect formula](../research/intrinsic-comparison/saha-marked-interval-defect-index.md) against 504 direct modular profile-pair controls.

## Weighted packet tails

Run `node computations/check_packet_tensor_torsion_tails.js` from the repository root. It checks 4,096 one-prime cases of the [external tensor tail formulas](../research/intrinsic-comparison/packet-tensor-torsion-tails.md) with the factor $\log p$ cancelled, and exercises the examples that show why the input bounds matter.

## Exact lengths of torsion packet sequences

Run `node computations/check_packet_torsion_exactness.js` from the repository root. It tests 28,512 cyclic-by-cyclic depth configurations using their two Smith exponents, as a finite check of the [two truncated-length inequalities](../research/intrinsic-comparison/packet-torsion-mass-exactness.md#exactness-after-taking-all-fixed-layers).

## Tor-corrected packet index

Run `node computations/check_packet_virtual_index.js` from the repository root. It tests the [signed and unsigned index formulas](../research/intrinsic-comparison/packet-virtual-index.md) on 3,294 cyclic prime-power maps by explicit chain lifts, with the common factor $\log p$ cancelled.

## Native marked product charge

Run `node computations/check_marked_packet_index_bridge.js` from the repository root. It directly computes the truncated image lengths of the [two mixed-column maps and their product](../research/intrinsic-comparison/marked-packet-index-bridge.md) over the relevant powers of 2. At product size 16 it recovers the unnormalized defect lengths 11, 19, 21, 21.


## One-bit carried-product replay

Run `node computations/check_carried_product_one_bit.js` from the repository root. It verifies all 524,288 [normalized anchor-star profiles](../research/intrinsic-comparison/carried-product-one-bit-certification.md) and detects 690 false positives if the bit is forgotten.


## Tight marked flags

Run `node computations/check_packet_tight_marked_flags.js` from the repository root. It tests the [double-graded cell and overlap formulas](../research/intrinsic-comparison/packet-tight-marked-flags.md) on flags and quotient overlaps in a finite three-dimensional space.
The same script checks the [strict enlargement construction](../research/intrinsic-comparison/packet-strict-flag-tightening.md) on 1,024 small flag/kernel cases, preserving all 409,600 tested labeled meets.

## Finite charge on the marked L-shape

Run `node computations/check_marked_downset_index.js` from the repository root. It directly reduces the [non-coordinate marked maps](../research/intrinsic-comparison/marked-downset-index.md) modulo powers of 2 and checks the fixed-depth and graded-kernel boundaries.


## Carried phase-25 comparison

Run `node computations/check_carried_product_phase25.js` from the repository root. It checks the [four signed anchor combinations](../research/intrinsic-comparison/carried-product-phase25-interface.md) in the monic ring and verifies the exact phases appearing in the phase-23 and phase-25 comparison.


## Quotient-distributive repair

Run `node computations/check_packet_distributive_repair.js` from the repository root. It checks 816 literal meet/join comparisons on the [nondistributive stage fixture](../research/intrinsic-comparison/packet-quotient-distributive-strictification.md), distinguishing scalar truncation from the strict repair.

## Unknown reference labels and three complementary marks

Run `node computations/check_carried_unknown_reference_labels.js` for the [phase-25 label counts](../research/intrinsic-comparison/carried-product-unknown-reference-labels.md): it checks all 256 targets and 5,683,056 lower-bound witness pairs. Run `node computations/check_packet_three_complementary_marks.js` for the [three-arm graph correction](../research/intrinsic-comparison/packet-three-complementary-marks.md): it checks literal overlap failure under scalar truncation and its repair in three finite controls.


## Euclidean marked-height controls

Run `node computations/check_euclidean_packet_height.js` for the [Euclidean boundary](../research/intrinsic-comparison/euclidean-packet-height-boundary.md). It checks the rational antidiagonal discrepancy and 196 unit minors of finite local shift boxes.

## Finite box and graph-orbit controls

Run `node computations/check_box_packet_height.js` for the [linear versus quadratic box budget](../research/intrinsic-comparison/box-packet-height-boundary.md), and `node computations/check_packet_graph_orbit_repair.js` for 90,400 [split correction tests](../research/intrinsic-comparison/packet-graph-orbit-repair.md) and a graph–graph overlap failure.

## Mixed-depth CP391 seam

Run `node research/astra63/check_B003_G005_native_mixed_depth.js` and `node research/astra63/check_B003_G005_hostile.js` from the repository root for the two independent [common-kernel replays](../research/astra63/B-003-G-005-mixed-depth-carrier.md). The additional `node research/astra63/check_B003_G005_chart_seam.js` checks the chart-intersection and strict-support formulas on all local depths 0–2 at primes 2 and 3. These finite tests do not assert a global marked identification.

For the [three-view gluing test](../research/astra63/B-004-G-006-three-view-depth.md), run `node research/astra63/check_B004_G006_native_three_depth.js` for the direct finite images and `node research/astra63/check_B004_G006_hostile.js` for independent sumset checks, literal rechart controls and malformed overlaps.

Run `node computations/check_cp391_capped_section.js` for the [capped receiver](../research/intrinsic-comparison/cp391-capped-equivariant-section.md): the actual 168 rows, both rank-120 choices, the rank-144 joint choice, 12,096 site transport identities, 40,824 literal mask checks and signed first-depth failures at primes 2, 3 and 5.

Run `node computations/check_cp120_shared_frame_index.js` for the [basis-invariant inability to use a shared integral frame](../research/intrinsic-comparison/cp120-shared-frame-obstruction.md). It checks an exact index-eight local example and a certified residue-rank loss in a literal all-directions box; the growth result uses the proof, not an extrapolation from these controls.

Run `node computations/check_cp120_primepower_smith.js` for the [prime-power depth comparison](../research/intrinsic-comparison/cp120-primepower-smith-depth.md). The exact modular triangular solves reproduce 384 unit and 48 valuation-one factors in the full local (q=2) box, and the strict (q=3) block with 768 unit and 160 valuation-one factors.

For the [quadratic two-factor comparison](../research/astra63/B-005-G-007-quadratic-two-packet-price.md), run `node research/astra63/check_B005_G007_two_colors_each.js` and `node research/astra63/check_B005_G007_hostile.js`. They check the exact mixed determinant example, the common transport, and rank comparisons with the second factor fixed.

Run `node computations/check_sixteen_letter_parity_relabeling.js` for the [original sixteen-letter parity test](../research/intrinsic-comparison/sixteen-letter-parity-relabeling.md): all eight edge triples, 128 physical rechart checks and the finite Smith lengths in the graph and its relabeled target.

Run `node computations/check_sixteen_letter_three_profile_gauge.js` for the [three-profile arithmetic test](../research/intrinsic-comparison/sixteen-letter-three-profile-gauge.md): exact signed-pair and mixed-profile Smith comparisons in the rank-three part of the shared scalar register.

Run `node computations/check_sixteen_letter_controlled_transport.js` for the [controlled relabeling](../research/intrinsic-comparison/sixteen-letter-controlled-transport.md): the literal sixteen-word transformations, exact finite bit-parity histograms, and the Smith factors of one mixed row.

For the [three-one-step-flag entropy deduction](../research/astra63/B-006-G-008-three-flag-entropy-deduction.md), run `node research/astra63/check_B006_G008_three_subspaces.js` and `node research/astra63/check_B006_G008_hostile.js` for the finite triple types, exact ranks and arithmetic fixtures.

Run `node computations/check_sixteen_letter_symmetric_refill.js` for the [symmetric refill](../research/intrinsic-comparison/sixteen-letter-symmetric-refill.md): the outward interval checks of the conditional Gaussian score, repaired covariances, and two laws that still fail.

Run `node research/astra63/check_B007_G009_spectator_restriction.js` for the [balanced integral comparison](../research/astra63/B-007-G-009-balanced-spectator-restriction.md): the eight parity triples, the refined discrete levels, and the rank difference under restriction to both spectator cuts.

Run `node computations/check_sixteen_letter_arithmetic_words.js` for the [arithmetic controls](../research/intrinsic-comparison/sixteen-letter-balanced-arithmetic.md): exact one-row minor check and prime-power image sizes for the arbitrary-index words.

Run `node computations/check_sixteen_letter_balanced_product.js` for the [balanced integral product](../research/intrinsic-comparison/sixteen-letter-balanced-product.md): exact replay of all triangle–spectator and complementary-triangle type weights.

Run `node computations/check_sixteen_letter_plane_scalar_bound.js` for the empty/full obstruction for the basic block families, with all inactive sign records tested.

Run `node computations/check_sixteen_letter_plane_product.js` for the [mixed integral model](../research/intrinsic-comparison/sixteen-letter-plane-product.md): exact plane entries and codimension failures on the scalar entries.

Run `node computations/check_sixteen_letter_graded_exterior.js` for the triangle-subset inequality that extends the complementary-triangle obstruction to individual exterior degrees.

Run `node computations/check_sixteen_letter_complementary_triangles.js` for the [complementary-triangle obstruction](../research/intrinsic-comparison/sixteen-letter-complementary-triangle-obstruction.md): exact enumeration of graph edge sets and triangle relation spans avoiding a Hamiltonian cycle.

Run `node computations/check_sixteen_letter_exterior_atlas.js` for the [balanced exterior model](../research/intrinsic-comparison/sixteen-letter-exterior-balanced-model.md): the six-point labeling, all binary basis forests, exact unit tree determinants, both-spectator completions, and the rational type table for a refined quotient.

Run `node computations/check_sixteen_letter_reversed_quarter.js` for the [reversed quarter obstruction](../research/intrinsic-comparison/sixteen-letter-reversed-quarter-obstruction.md): physical transport, two simultaneous spectators, and the finite noncoordinate intersection witness.

Run `node computations/check_sixteen_letter_directed_signed_retractions.js` for the [simultaneous signed retractions](../research/intrinsic-comparison/sixteen-letter-directed-signed-retractions.md): physical-frame commutation and the unit polynomial restriction.

Run `node computations/check_sixteen_letter_reciprocal_signed_retractions.js` for the [reciprocal integral retractions](../research/intrinsic-comparison/sixteen-letter-reciprocal-signed-retractions.md): the two unit restrictions and the vanishing spaces of marked maps on a different summand.

Run `node computations/check_sixteen_letter_quarter_conditional_comparison.js` for the [conditional quarter comparison](../research/intrinsic-comparison/sixteen-letter-quarter-conditional-comparison.md): exact finite probabilities, both rooted transports, a strict Smith test and the fine-anchor limitations.

Run `node computations/check_sixteen_letter_expanded_mixed_retractions.js` for the [enlarged mixed summand](../research/intrinsic-comparison/sixteen-letter-expanded-mixed-retractions.md): balancing tests, the actual shear and both integral rank calculations.

Run `node computations/check_sixteen_letter_reciprocal_comb_retractions.js` for the [reciprocal comb retractions](../research/intrinsic-comparison/sixteen-letter-reciprocal-comb-retractions.md): eight actual marked arrows and both integral rank-36 restrictions.

Run `node computations/check_sixteen_letter_cross_summand_tensors.js` for the [tensor enlargement](../research/intrinsic-comparison/sixteen-letter-cross-summand-tensors.md): all four marked retractions, all 28 restriction ranks, and the localized binary obstruction to the smaller correction.

Run `node computations/check_sixteen_letter_calibrated_tensor_inclusion.js` for the [calibrated tensor inclusion](../research/intrinsic-comparison/sixteen-letter-calibrated-tensor-inclusion.md): distinct-hyperplane moments, a direct tensor-cut control, and the exact positive weights.

Run `node computations/check_sixteen_letter_seven_partner_summand.js` for the [seven partner isomorphisms](../research/intrinsic-comparison/sixteen-letter-seven-partner-summand.md): all four commuting retractions, 28 restriction ranks, and the exact reweight.

Run `node computations/check_sixteen_letter_two_complete_axes.js` for the [two-axis construction](../research/intrinsic-comparison/sixteen-letter-two-complete-axes.md): physical shear compositions, exact partner ranks, and the certified positive reweight.

The [reciprocal tensor-square construction](../research/intrinsic-comparison/sixteen-letter-reciprocal-tensor-retractions.md) has a portable Python/Node replay in `computations/reciprocal-tensor/`, with eight explicit integer arrows and two whole-restriction determinant tests.

Run `node computations/check_sixteen_letter_fourth_axis_complement.js` for the [eight complementary geometry signatures](../research/intrinsic-comparison/sixteen-letter-fourth-axis-complement.md): physical shear compositions, all 21 unit comparisons, and the exact positive weights.

The [reciprocal exterior restrictions](../research/intrinsic-comparison/sixteen-letter-reciprocal-exterior-cuts.md) have deterministic Node replays under `computations/reciprocal-exterior/`, for the integral nonzero-tail construction and the isolated zero-tail obstruction modulo three.

See the [pure tensor obstruction](../research/intrinsic-comparison/sixteen-letter-functorial-tensor-obstruction.md) and the three deterministic Node scripts in `computations/pure-tensor-obstruction/` for the coupled rank identities, square rows and characteristic checks.

Run `node computations/check_sixteen_letter_four_sign_cells.js` for the [four sign-cell comparison](../research/intrinsic-comparison/sixteen-letter-four-sign-cell-comparison.md): exact rational probabilities, the two rooted carries, and the double-negative Smith witness.

Run `node computations/check_sixteen_letter_reciprocal_coordinate_retractions.js` for the [reciprocal coordinate retractions](../research/intrinsic-comparison/sixteen-letter-reciprocal-coordinate-retractions.md): physical regular orbit, native marks, and unit partner bijections for three decorations and their duals.

Run `node computations/check_sixteen_letter_third_axis_preserved_mark.js` for the [third-axis preserved-mark obstruction](../research/intrinsic-comparison/sixteen-letter-third-axis-preserved-mark.md): exact ranks on the physical carried mark and on the fixed signed cut.

Run `node computations/check_sixteen_letter_four_cell_covariance.js` for the [four-cell covariance comparison](../research/intrinsic-comparison/sixteen-letter-four-cell-covariance.md): outward-rounded exact bounds on the signed-quartile covariance.

Run `node computations/check_sixteen_letter_third_axis_two_marks.js` for the two-mark third-axis obstruction. The isolated zero-tail exterior obstruction also has an exact rational replay in `computations/reciprocal-exterior/verify_zero_tail_rational.py`.

Run `node computations/check_sixteen_letter_four_cell_band_derivative.js` for the [positive interval of native quarter thresholds](../research/intrinsic-comparison/sixteen-letter-four-cell-native-band.md): exact outward derivative and hazard-ratio comparisons at the zero row.

Run `node computations/check_sixteen_letter_mixed_exterior_square.js` for the [mixed exterior square](../research/intrinsic-comparison/sixteen-letter-mixed-exterior-square.md): primitive marked arrows and the two exact projected determinants.

Run `node computations/check_sixteen_letter_mixed_exterior_completion.js` for the [completed mixed exterior summand](../research/intrinsic-comparison/sixteen-letter-mixed-exterior-completion.md): primitive kernel and cokernel interfaces and the two exact full rank-97 restrictions.

The [degree-one graph comparison](../research/intrinsic-comparison/sixteen-letter-reciprocal-graph-degree-one.md) has its exact Python verifier and 35 representative certificates in `computations/reciprocal-graph-degree-one/`.

The [degree-two graph comparison](../research/intrinsic-comparison/sixteen-letter-reciprocal-graph-degree-two.md) has its 63 positive certificates and the independent isolated binary test in `computations/reciprocal-graph-degree-two/`.

Run `node computations/reciprocal-graph-degree-two-paired/check.js` for the [paired degree-two completion](../research/intrinsic-comparison/sixteen-letter-reciprocal-graph-degree-two-completion.md): full primal and dual determinants and exact matching of the two regular-orbit classes.

The [coupled carried-mark calculation](../research/intrinsic-comparison/sixteen-letter-coupled-lower-mark-constraints.md) has separate rational and binary Node replays under `computations/coupled-lower-marks/`.

Run `node computations/check_sixteen_letter_zero_tail_arbitrary_retractions.js` for the arbitrary-map obstruction on the isolated exterior group, and `node computations/check_sixteen_letter_coordinate_exterior_graph_triangularity.js` for the primitive span tests in the grouped coordinate–exterior–graph theorem.
