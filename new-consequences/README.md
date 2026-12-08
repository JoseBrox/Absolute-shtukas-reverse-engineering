# New consequences beyond the statement-only release

These are **conditional implications** of explicitly named announced assertions. They are separate from the [41 announced targets](../consequences/README.md) and from the [alternative proofs between announced targets](../consequences/announced-implications.md). Nothing in this directory is an unconditional proof of absolute shtukas or any announced conjecture. If the reconstructed theory proves the relevant input assertions, these deductions become available. "New" means absent as an explicit target in the supplied archive, not necessarily novel in the mathematical literature.

The 41 filenames and their Statement declarations were checked directly in the supplied statement-only archive. Its SHA-256 was 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796. We do not redistribute the archive or claim that this inventory exhausts every public discussion of the announcement. Ratings are qualitative assessments of mathematical importance, not proof confidence.

| ID | Additional consequence | Importance | Input | Proof record |
| --- | --- | ---: | --- | --- |
| NC1 | Effective nondegenerate S-unit equations in arbitrary length | 9/10 | EffectiveSubspace | [Full deduction](effective-toric-mordell-lang.md#nc1-effective-solution-of-every-s-unit-equation) |
| NC2 | Effective toric Mordell–Lang; explicit lattice cosets for fixed-base exponential equations | 9/10 | EffectiveSubspace via NC1 | [Full deduction](effective-toric-mordell-lang.md#nc2-effective-mordelllang-for-algebraic-tori-and-exponential-diophantine-equations) |
| NC3a | Effective Fermat–Catalan finiteness uniformly in all hyperbolic signatures | 9/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3a-an-explicit-finite-search-for-fermatcatalan) |
| NC3b | Effective weak Hall conjecture | 8/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3b-weak-hall-conjecture-with-effective-constants-without-a-coprimality-assumption) |
| NC3c | Effective Pillai gap conjecture | 8/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3c-effective-pillai-conjecture-on-gaps-between-distinct-perfect-powers) |
| NC4 | Polynomial injections over all number fields, uniform for bounded degree and discriminant | 8/10 | FourTermEquation | [Full deduction](polynomial-injections.md) |

| NC5 | Logarithmically many non-Wieferich primes for every integer base $a\ge2$ | 8/10 | Rational abc | [Direct proof](non-wieferich.md) |
| NC6 | Artin primitive-root conjecture; uniform asymptotic, least prime bound and bounded gaps of consecutive primes with a prescribed primitive root | 10/10 | ERH | [Literature deductions](artin-and-analytic.md#nc6-artins-primitive-root-conjecture-bounded-gaps-and-least-prime) |
| NC7 | Morton–Silverman uniform boundedness and dynamical Lang for polynomials over each fixed number field | 9/10 | Vojta via generalized abc | [Proof of reduction and theorem application](arithmetic-dynamics.md#nc7-polynomial-uniform-boundedness-and-dynamical-lang) |
| NC8 | Squarefree-value densities and asymptotically one distinct quadratic field per polynomial input | 9/10 | Rational abc | [Literature deductions](squarefree-values.md) |
| NC9 | Decidability of MSO/omega-regular algebraic model checking of fixed linear and affine number-field orbits | 8/10 | SkolemZeroSet | [Direct algorithm and proof](linear-model-checking.md) |
| NC11 | RH in the critical strip for every finite-image Artin L-function | 9/10 | ERH + ArtinHolomorphy | [Direct proof](artin-and-analytic.md#nc11-critical-strip-rh-for-every-finite-image-artin-l-function) |
| NC12 | Eventual primitive prime divisors in polynomial orbits, with valuation one under the unramified-backward-orbit hypothesis | 8/10 | Number-field abc | [Literature deduction](arithmetic-dynamics.md#nc12-primitive-divisors-in-polynomial-orbits) |

The direct deductions (NC1–NC5, NC9 and NC11) include the mathematical arguments, not just proposed proof sketches. NC6–NC8 and NC12 apply established published results; their reductions and hypotheses are spelled out, while the cited deep theorems are not independently reproved. None requires an extra unproved conjecture beyond the named announced input, subject to the usual interpretation of the Lean statements. These notes have not yet been independently reviewed or Lean-verified.

## Provisional, preprint-dependent consequence

| ID | Additional consequence | Importance | Input | Proof record |
| --- | --- | ---: | --- | --- |
| NC10 | Diophantine definability of the integers and negative Hilbert's tenth problem over every quadratic number field | 10/10 | Number-field abc + recent Pasten–Vidaux theorem and its inputs, not independently audited | [Precise reduction and caveat](hilbert-tenth-quadratic.md) |

For other pre-existing exploratory applications see [GAPr](../consequences/greedy-primes.md) and the [explicit Diophantine integers programme](../consequences/diophantine-integers.md); these remain separate partial projects.
