# New consequences beyond the statement-only release

These are **conditional implications** of explicitly named announced assertions. They are separate from the [41 announced targets](../consequences/README.md) and from the [alternative proofs between announced targets](../consequences/announced-implications.md). Nothing in this directory is an unconditional proof of absolute shtukas or any announced conjecture. If the reconstructed theory proves the relevant input assertions, these deductions become available. "New" means absent as an explicit target in the supplied archive, not necessarily novel in the mathematical literature.

The 41 filenames and their Statement declarations were checked directly in the supplied statement-only archive. Its SHA-256 was 8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796. We do not redistribute the archive or claim that this inventory exhausts every public discussion of the announcement. Ratings are qualitative assessments of mathematical importance, not proof confidence.

## A. Project-developed deductions (novelty candidates, not priority claims)

These are the three specific conditional results independently developed in this project. The exact quantitative/algorithmic forms below were not identified as published implications in the targeted search. This is not a claim that no earlier work exists.

| ID | Additional consequence | Importance | Input | Proof record |
| --- | --- | ---: | --- | --- |
| NC1 | Effective nondegenerate S-unit equations in arbitrary length | 9/10 | EffectiveSubspace | [Full deduction](effective-toric-mordell-lang.md#nc1-effective-solution-of-every-s-unit-equation) |
| NC2 | Effective toric Mordell–Lang; explicit lattice cosets for fixed-base exponential equations | 9/10 | EffectiveSubspace via NC1 | [Full deduction](effective-toric-mordell-lang.md#nc2-effective-mordelllang-for-algebraic-tori-and-exponential-diophantine-equations) |
| NC4 | Explicit binomial injections with coefficient 5, uniform for bounded field degree and discriminant | 8/10 | FourTermEquation | [Full deduction](polynomial-injections.md) |

**Prior work and precise contribution.** For NC1, finiteness of nondegenerate solutions and induction on exceptional subspaces are classical. The effective version here uses the particular bounded-height exceptional relation in the announced EffectiveSubspace, giving a terminating recursion for all lengths and all finite sets of places. Compare Bajpai–Bennett, [*Effective S-unit equations beyond three terms: Newman's conjecture*](https://doi.org/10.4064/aa230725-14-9), Acta Arith. 214 (2024), 421–458, for effective results in restricted configurations. NC2 adds a computable coset and lattice description to the classical qualitative toric Mordell–Lang theorem of Laurent, via NC1 and exact multiplicative-group arithmetic.

For NC4, the existence of polynomial injections over every number field conditional on Bombieri–Lang is already [Poonen (2010)](https://doi.org/10.4064/aa145-2-2), Theorem 1.1 and its corollary; his Remark 1.7 credits Cornelissen (1999) for the rational binomial implication from four-variable abc. The candidate contribution here is only the stronger, explicit family $X^N+5Y^N$ for all sufficiently large prime $N$, with a computable common threshold for fields of bounded degree and discriminant. We have not verified literature priority for that strengthening.

## B. Already-known consequences of the announced hypotheses

These ten results are attributable to earlier literature or standard deductions, even when a self-contained proof or a specific explicit constant was worked out here.

| ID | Additional consequence | Importance | Input | Proof record |
| --- | --- | ---: | --- | --- |
| NC3a | Effective Fermat–Catalan finiteness uniformly in all hyperbolic signatures | 9/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3a-an-explicit-finite-search-for-fermatcatalan) |
| NC3b | Effective weak Hall conjecture | 8/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3b-weak-hall-conjecture-with-effective-constants-without-a-coprimality-assumption) |
| NC3c | Effective Pillai gap conjecture | 8/10 | Rational abc | [Full deduction](abc-diophantine.md#nc3c-effective-pillai-conjecture-on-gaps-between-distinct-perfect-powers) |
| NC5 | Logarithmically many non-Wieferich primes for every integer base $a\ge2$ | 8/10 | Rational abc | [Direct proof](non-wieferich.md) |
| NC6 | Artin primitive-root conjecture; uniform asymptotic, least prime bound and bounded gaps of consecutive primes with a prescribed primitive root | 10/10 | ERH | [Literature deductions](artin-and-analytic.md#nc6-artins-primitive-root-conjecture-bounded-gaps-and-least-prime) |
| NC7 | Morton–Silverman uniform boundedness and dynamical Lang for polynomials over each fixed number field | 9/10 | Vojta via generalized abc | [Proof of reduction and theorem application](arithmetic-dynamics.md#nc7-polynomial-uniform-boundedness-and-dynamical-lang) |
| NC8 | Squarefree-value densities and asymptotically one distinct quadratic field per polynomial input | 9/10 | Rational abc | [Literature deductions](squarefree-values.md) |
| NC9 | Decidability of MSO/omega-regular algebraic model checking of fixed linear and affine number-field orbits | 8/10 | SkolemZeroSet | [Direct algorithm and proof](linear-model-checking.md) |
| NC11 | RH in the critical strip for every finite-image Artin L-function | 9/10 | ERH + ArtinHolomorphy | [Direct proof](artin-and-analytic.md#nc11-critical-strip-rh-for-every-finite-image-artin-l-function) |
| NC12 | Eventual primitive prime divisors in polynomial orbits, with valuation one under the unramified-backward-orbit hypothesis | 8/10 | Number-field abc | [Literature deduction](arithmetic-dynamics.md#nc12-primitive-divisors-in-polynomial-orbits) |

**Attribution.** NC3a–c are classical consequences of abc, discussed in [Waldschmidt's survey](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PerfectPowers.pdf); the explicit symbolic constants are our specialization of the released bound. NC5 is Silverman's 1988 consequence of abc. NC6 is due to Hooley, Fan–Pollack and Pollack; NC7 to Looper; NC8 to Granville and Poonen. NC9 was explicitly established conditionally on a Skolem oracle by [Luca, Ouaknine and Worrell (2022)](https://doi.org/10.1007/978-3-031-15839-1_1), Corollary 6 and Theorem 7, also covering complex-algebraic systems. Our integer tensor encoding is a direct instantiation of that known result. NC11 is standard Artin factorization. NC12 follows from Gratton–Nguyen–Tucker. Precise citations are in the individual notes.

## C. Already-noted implication in a recent preprint (provisional)

| ID | Additional consequence | Importance | Input | Proof record |
| --- | --- | ---: | --- | --- |
| NC10 | Diophantine definability of the integers and negative Hilbert's tenth problem over every quadratic number field | 10/10 | Number-field abc + recent Pasten–Vidaux theorem and its inputs, not independently audited | [Precise reduction and caveat](hilbert-tenth-quadratic.md) |

NC10 is explicitly stated in the cited Pasten–Vidaux preprint. It is not a project discovery, and the underlying recent results still need independent audit.

## Proof status

The direct arguments (NC1–NC5, NC9 and NC11) are written as conditional mathematical deductions; NC6–NC8 and NC12 apply established published theorems with their hypotheses spelled out. None of these 13 conclusions requires an additional unproved conjecture beyond the named announced input, subject to the usual interpretation of the Lean statements. NC10 is separately provisional. None has been independently reviewed or Lean-verified here. The proof status and provenance are separate: a direct proof can rederive a known implication, and a candidate-original conditional implication does not prove its input conjecture.

For other pre-existing exploratory applications see [GAPr](../consequences/greedy-primes.md) and the [explicit Diophantine integers programme](../consequences/diophantine-integers.md); these remain separate partial projects.
