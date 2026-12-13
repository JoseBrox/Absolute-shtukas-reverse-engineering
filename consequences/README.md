# Consequences and target catalogue

This directory separates conditional deductions from the unconditional foundational work in the [manuscript](../manuscript/README.md). All announced results are **research hypotheses**, unless an independent proof is given. The 41 statement filenames below are an inventory of intended mathematical targets, not a proof audit or a claim that one implies another. Exact constants, quantifiers and formal semantics must be checked for each new deduction.

## Scope of this catalogue

The 41-file inventory below is the original announced list. The [announced implications](announced-implications.md) note contains alternative proofs of already announced conclusions; genuinely additional conditional consequences have their own [directory and proof ledger](../new-consequences/README.md). The exploratory Diophantine-integer note retains its partial status.

## Developed notes

| Note | Result |
| --- | --- |
| [Height deductions](height-deductions.md) | Vojta-to-abc via a Fermat cover; explicit S-unit equation bound from effective Subspace |
| [Analytic deductions](analytic.md) | Artin holomorphy + ERH and Dedekind quotients |
| [Announced implications](announced-implications.md) | Complete Artin-to-both-Dedekind and FourTerm-to-rational-injection deductions; both outputs already announced |
| [Skolem from Vojta](skolem-from-vojta.md) | AI3–AI4: two independent conditional derivations of general Skolem decidability and the full zero-set algorithm from effective truncated Vojta or effective Subspace |
| [Local growth and positivity from Vojta](skolem-local-growth-from-vojta.md) | AI5–AI7: effective all-order local growth, simple and restricted repeated-root positivity, toric coset and S-unit algorithms on EV alone; [external Jacobian audit](../checkpoints/CP-S09-skolem-and-local-growth-audit.md) |
| [Diophantine integers](diophantine-integers.md) | Explicit split-sextic height constant and outer quartic template |
| [Polynomial values](polynomial-values.md) | Precise distinct-value and packing targets |

## Target ledger (41 files)

The filenames omit the extension .lean. Priority and dependency IDs refer to the [master plan](../MASTER_PLAN.md).

### Diophantine inequalities and approximation

| File | Intended target | Track |
| --- | --- | --- |
| AbcInequalityRationals | Explicit rational abc, positive coprime triples | D1 |
| AbcInequalityFields | Number-field abc with discriminant dependence | D1 |
| AbcInequalityRelative | Fixed relative degree and all-degree radical/discriminant bounds | D1 |
| SzpiroConjecture | Elliptic discriminant versus conductor | D1 |
| SzpiroConjectureSharp | Sharper elliptic height and local-invariant inequalities | D1 |
| EffectiveRoth | Effective rational/algebraic approximation threshold | D2 |
| EffectiveRidout | Effective non-Archimedean approximation | D2 |
| EffectiveSubspace | Effective threshold and small-height exceptional hyperplane | D2 |
| VojtaConjecture | Bounded-degree sharp height inequality, explicit and all-degree variants | D4 |
| FourTermEquation | Height control for nondegenerate four-term power equations of exponent at least 7, excluding 8 | A2 |

### Curves, abelian varieties and moduli

| File | Intended target | Track |
| --- | --- | --- |
| SharpMordellConjecture | Intrinsic cotangent/marked-disc heights versus conductor | D3 |
| EffectiveMordell | Effective heights on curves of genus at least two | D4 |
| EffectiveMordellSharp | Explicit plane/superelliptic bounds and all-degree Mordell/Siegel variants | D4 |
| MordellPlaneCurves | Effective bounds for points on plane curves | D4 |
| UniformMordellCount | Uniform rational-point counts in genus and field degree | D4 |
| UniformMordellCountSharp | Sharper counts and complexity control for curves with many points | D4 |
| EffectiveShafarevich | Effective models for prescribed good reduction | D4 |
| ShafarevichVarieties | Effective/finiteness results in higher dimensions, under stated hypotheses | D4 |
| BogomolovMiyaokaYau | Arithmetic differential-geometric inequalities | D3 |
| BombieriLangConjecture | Non-density and logarithmic/hyperbolic variants | D4 |
| BombieriLangHeights | Effective rational-point height bounds with specified hypotheses | D4 |
| BombieriLangHypersurface | Complexity of exceptional hypersurface/closed loci | D4 |
| UniformBombieriLang | Uniform exceptional-locus and counting bounds | D4 |
| EffectiveFaltings | Effective bounds off positive-dimensional abelian cosets | D4 |
| EffectiveFaltingsCosets | Effective coset descriptions in abelian varieties | D4 |
| HeightConjecture | Higher-dimensional arithmetic height inequalities | D3 |
| LangSilvermanConjecture | Lower canonical heights, regulators and small-height points | D3 |
| TorsionConjecture | Uniform abelian torsion and a CM-field variant | D6 |
| SerreUniformityQuestion | Explicit uniform mod-prime Galois images of non-CM elliptic curves | D6 |

### Special subvarieties, fields and L-functions

| File | Intended target | Track |
| --- | --- | --- |
| ZilberPinkConjecture | Effective unlikely intersections in pure/mixed Shimura settings | D6 |
| ZilberPinkHeights | Heights and effective models of special/optimal subvarieties | D6 |
| ClassGroupsAndFields | Class-group torsion, field-counting, discriminant multiplicity, upper-bound Malle variants | D6 |
| ArtinHolomorphy | Entire continuation for nontrivial irreducible Artin L-functions | D5 |
| DedekindConjecture | Dedekind zeta quotients and compositum version | D5 |
| ExtendedRiemannHypothesis | Dedekind zeta RH for number fields | D5 |

### Discrete, combinatorial and decision problems

| File | Intended target | Track |
| --- | --- | --- |
| ErdosSzemeredi | Near-optimal sum-product; three-set and higher-fold versions over number fields | A2 |
| PolynomialValues | Sparsity of bounded-below binary polynomial values; sector packing | A2 |
| FueterPolyaConjecture | Uniqueness of Cantor pairing; restrictions on integer/rational pairings; rational injections | A2 |
| FueterPolyaExplicit | Explicit odd exponents for rational polynomial injection | A2 |
| SkolemProblem | Decidability and computable zero descriptions for linear recurrences; [AI3–AI4](skolem-from-vojta.md) establish the qualitative algorithmic content conditionally, not the announced explicit cutoffs | A1 |
| SkolemPositivity | [AI5–AI6](skolem-local-growth-from-vojta.md) give conditional simple positivity and ultimate positivity and a restricted repeated-root extension; no full repeated-root or announced quantitative cutoff claim | A1 |

For orientation, standard implications of appropriately formulated abc include Hall-type bounds and Fermat–Catalan finiteness; Vojta connects with Roth, Mordell, Siegel and Bombieri–Lang; effective height bounds lead to algorithms through Northcott enumeration. These are not claims of new independent proofs. Full Malle asymptotics, BSD, general motivic RH, and twin primes are not targets established by this ledger.

## How to add a consequence

Give the exact input statement, hypotheses and normalization; then a complete deduction, or clearly identify the missing implication. Record the master-plan ID and update the status ledger. A large constant may establish effectivity without computational feasibility. A result from an assumed theorem cannot be cited as an unconditional foundation for that theorem.
