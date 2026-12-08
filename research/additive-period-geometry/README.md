# F0.5c-C — Exploratory absolute period geometry of additive relations

**Independent research track; not a new established foundation.** This branch is an exploratory alternative to the existing cyclotomic/Frobenius, Kummer saturation and capacitary investigations. It neither replaces them nor assumes their outstanding conclusions. No absolute category, arithmetic Milnor–Wood theorem, abc/Vojta proof or analytic continuation theorem is claimed. The initial arguments have been audited at their stated scope; see [AUDIT.md](AUDIT.md). Independent expert/kernel review and literature priority checks remain pending. The [handoff](HANDOFF.md) and [CP-C04](../../checkpoints/F0-5c-C04-multiplicity.md) record the current research target and the latest completed research round.

- Coordination: [issue #8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8).
- Starting main snapshot: `544c95c6a2b47caa61b8602619fb9f3bddf3c7e3`.
- Existing tracks: F0.5c/F0.6; an eventual connection with F0.8 is a separate open problem.
- [Project workflow](../../WORKFLOW.md), [agent instructions](../../AGENTS.md), [status vocabulary](../../manuscript/STATUS.md).

## The question in plain language

Prime factorization describes multiplication. It does not explain the strong constraints that an additive equation places on the prime factorizations of its terms. The proposed direction asks whether a relation such as $a+b=c$ has a geometry carrying compatible local periods, extension classes and arithmetic comparison operations. Absolute shtukas might organize the modifications and Frobenius transports of objects in that geometry; Habiro cohomology might be a coefficient realization, not the entire foundational mechanism.

This is a hypothesis, not a reconstruction of another author's unpublished definition. Scholze and Stefanich's Gestalten programme already investigates metrized multiplicative monoids and the possibility of recovering compatible addition. The distinction here is the **quantitative arithmetic comparison** required for a logarithmic slope bound. The objective is to derive it, not to stipulate it as part of the definition.

## Why a separate branch?

| Existing route | Exploratory route C |
| --- | --- |
| Cyclotomic Taylor jets, Witt/Frobenius defects and integral overlaps | Logarithmic periods of the additive relation, with analytic and motivic realizations |
| Positive Kummer codifferent sources, direct trace maps and their obstructions | Coupled extension/connection classes and genuinely weight-changing operations, not another optimization over the same linear maps |
| Adelic analytic leaves and capacity gains | A period comparison need not be the graph of one globally A-analytic primitive; any use of capacity must still meet its actual hypotheses |
| Classical spectral forms and trace benchmarks | Possible arithmetic multiplicity operations inspired by Stepanov and iterated correspondences; no bridge to L-functions has been proved |

The two positive local estimates do not identify a common rational comparison, and the obstruction to doing so is a central result of this initial note. Existing results on trace minima (TN2), coherent scalar defects (CD2) and primitive graph sizes (CA1–2) are mandatory benchmarks, not things to bypass by terminology.

## Results, with status

| ID | Result | Status |
| --- | --- | --- |
| AP1 | Every first-order associative polynomial addition deformation over Q is a polynomial coboundary; a nontrivial fixed one has at least full-height Archimedean logarithmic derivative cost in the specified ambient cross-ratio | Proved here (elementary); priority unverified |
| AP2 | Three local logarithmic flow channels on the pointed projective line have exact reduced-support positive finite cost (with a precise dyadic correction) and Archimedean cost at most logarithmic in the logarithmic height | Proved here (local estimates only); exact finite tests executed |
| AP3a | No individual channel can globalize as a nonzero rational functional with its uniform individual norm budget | Proved here (product-formula obstruction) |
| AP3b–c | A global rational map into a trivial split vector space has optimal total log norm equal to the original height; the exact joint AP2 budget is impossible by known exceptional abc triples | Proved here (elementary obstruction and application of Bright's published lower bound); not a proof of abc |
| AP4 | Stable Legendre Hodge height equals half the cross-ratio height up to logarithmic error; a specified family of small nonzero weight-changing maps would imply abc | Classical height comparison and proved conditional reduction; existence/estimates of the maps OPEN |
| AP5 | Rank-three classical logarithm/dilogarithm connection as a concrete test object for coupling periods | Known elementary connection; arithmetic coupling/metric comparison OPEN |
| AP6 | Explicit analytic Frobenius transport on all three charts; integral graded gauges, norm-one chart corrections, logarithmic complex period-matrix cost | Proved here at the stated local scope, classical depleted polylogs; global Tate normalization OPEN |
| AP7 | Geometric generic Legendre section rank equals interior ramification minus Picard defect; rank-one quadratic marked-point family | Shioda cusp-only vanishing known; rank identity and explicit example proved here |
| AP8 | Exact net base-change cost; sharp half-height loss for a fixed quadratic point cover, simultaneous obstruction for a fixed finite library | Proved here; direct globalization obstruction, not an upper bound at the viable epsilon scale |
| AP9 | Direct quadratic twist yields a genuine arithmetic 1-motive; ordinary symmetric cup-square kills the single extension class | Classical descent and proved restricted obstruction; surviving higher operation OPEN |
| AP10 | Exact all-power horizontal q-transport; integral finite-jet saturation; nonnegative source slope and controlled normalized transport | Explicit construction proved, chartwise formal category only; infinite descent/evaluation OPEN |
| AP11 | Same rational Legendre regulator in real and syntomic realizations; real nonvanishing and good ordinary quotient integrality | Asakura's published construction and proved specialization bounds; full comparison OPEN |
| AP12 | Exact depth of the residue divisor at the main nodal component for odd primes dividing b | Proved here; complete bad-model comparisons OPEN |
| AP13 | Sharp sublinear common depth saturation and global residue map on nonnegative-slope rational source | Proved here; restricted globalization cost, not the AP4 Hodge bound |
| AP14 | Full good-prime regulator integrality and Frobenius splitting correction in p times the integral lattice; relative log-family defect and norm-one geometric transport at two cusps | Published integral comparison applied to the actual symbol; splitting and transport bounds proved; intrinsic bad-fiber comparison OPEN |
| AP15 | Residue divisors on every component of the split semistable models at odd bad primes; same common saturation suffices | Proved here; dyadic wild residue and full bad-fiber comparison OPEN |
| AP16 | Nonzero geometric Higgs map from stable Hodge square to logarithmic cotangent line; exact finite metrics including 2, logarithmic complex cost | Classical geometric map with explicit proved metric comparison; arithmetic reduced-support target OPEN |
| AP17 | Three-step filtered chain and full-rank symmetric-power basis with extra invariant seeds and exact determinant | Proved here in the associated graded; independent arithmetic lifts OPEN |
| AP18 | Independent degree-zero split determinant and linear integral colength obstruction for that full-rank family | Proved here (restricted); arbitrary multiplicity constructions not excluded |

The mathematics is written out in [01 — Local estimates and obstructions](01-local-periods.md), [02 — Architecture and the Hodge-slope test](02-architecture-and-higgs.md), [03 — Coupled Frobenius transport](03-coupled-frobenius.md) and [04 — Elliptic extension ramification](04-elliptic-extension-ramification.md), [05 — Global q-transport](05-global-q-transport.md), [06 — Mixed regulator and residue saturation](06-mixed-regulator-and-residue-saturation.md), [07 — Full regulator and stable Hodge comparison](07-full-regulator-and-stable-hodge.md), and [08 — Filtered multiplicity](08-filtered-multiplicity.md). See [sources and intellectual provenance](../../references.md#additive-period-geometry-exploratory-route-c), [CP-C01](../../checkpoints/F0-5c-C01-additive-periods.md) and [CP-C02](../../checkpoints/F0-5c-C02-period-transport.md) and [CP-C03](../../checkpoints/F0-5c-C03-q-regulator.md), and [CP-C04](../../checkpoints/F0-5c-C04-multiplicity.md).

## The decisive target

For $x=a/c$ with $a,b,c$ positive and primitive, write $R=\mathrm{rad}(abc)$ and $h=\log c$. On the logarithmic cotangent line of the three-punctured projective line, construct local linear functionals from the power flow of $1-t$ in the three charts $t=x,1-x,1/x$. Their finite costs are bounded by $\log R$, while the maximum Archimedean cost is $O(\log(2+h))$.

The missing step is a *single independently constructed global comparison* or an invariant of a nontrivially coupled complex with compatible norm and degree control. **Audit correction:** demanding the exact joint AP2 budgets globally would force the false bound $h\le\log R+O(\log(2+h))$; Bright's lower-bound theorem supplies infinitely many counterexamples (AP3c). The viable goal is an independently proved additional loss bounded by $\epsilon h+C_\epsilon$ for each $\epsilon>0$, not just logarithmic in $h$. It must not be a direct sum of independently globalized local period scalars or build the unknown height deficit into the source metric. A claimed global norm bound at the viable scale is already as difficult as abc for the relevant line; it needs a genuine construction and proof.

The Milnor–Wood/Arakelov interpretation suggests using a weight-one Hodge line in the Legendre family. The conditional AP4 calculation specifies exactly the nonzero map, source quotient slope and target degree needed. Repeated tensor powers alone give no gain. Any growing construction needs genuinely new directions and an independent multiplicity/rank-versus-cost estimate.

## Current research decision after CP-C04

**Substantive positive restricted globalization progress.** AP13's sharp $O(\sqrt{1+h})$ common depth-saturation budget now covers the full good-prime regulator and Frobenius splitting correction (AP14a), including supersingular primes, and the complete collection of odd-prime split semistable residue divisors (AP15). The original rational mixed elliptic–Tate regulator is established work of Asakura; the integral good-prime theorem is Asakura–Miyatani. The relative log-family comparison also has an integral full defect, and a geometric change-of-fiber transport is controlled in an explicit frame (AP14b); their identification with the intrinsic bad-specialization defect is still missing. AP16 supplies the nonzero geometric Higgs map $L^2\to J$, with controlled stable finite metrics even at 2 and a logarithmic complex cost. Here $J$ has degree $h$, not $\log R$.

**Multiplicity test.** Motivated by the competing reconstruction's conditional short-column sandwich, AP17 uses the actual mixed-regulator Higgs chain and additional invariant seeds to generate a full-rank symmetric-power family, rank $\binom{m+2}2$, with exact determinant. AP18 calculates its independent ambient degree (zero) and carrying colength after arbitrary local scalar normalizations making the operation integral. The colength divided by $mR_m$ is at least $h/3$ on every odd-prime-power denominator family with $a=1$, for every $m$. This strategy does not give the needed small global loss merely by increasing multiplicity. These are geometric graded sections, not independently lifted short arithmetic sections. Exact off-leg Frobenius-image compatibility of simultaneous evaluated lattice jets is deliberately not imposed. Main retains the general GRH machinery audit; the present branch tests its multiplicity clue in additive period geometry.

**Full AP4 gate NOT MET.** The positive good-prime estimate and the residue budget are substantive independent controls of specific globalization losses. No all-place arithmetic comparison with the required reduced-support degree has been obtained. Dyadic wild residues, the intrinsic bad-fiber Frobenius/monodromy defect and its canonical lattices remain open; the all-place geometric metric comparison does not fix those. No promotion or merge by the agent.

## Next mathematical work, in order

1. Investigate genuinely new higher-weight seeds and weight-changing correspondences, especially higher elliptic polylogarithm/Eisenstein classes on the rational Legendre base; prove arithmetic specialization independence and controlled integral colength and lower covolume. Alternatively find a controlled independent-column saturation of AP17 that preserves source metrics and lifts to an arithmetic filtered object. AP18's linear loss and the off-leg rigidity warning are mandatory constraints.
2. Finish the intrinsic bad-fiber comparison by identifying the integral relative log-family defect and the actual change of fiber with the semistable Hyodo–Kato/Frobenius/monodromy lattice, including the divided Frobenius factors. Resolve the 2-adic wild components, residues and full splitting correction. Do not equate AP15 residue divisors or AP16's dyadic stable metric with that defect.
3. Construct the actual arithmetic comparison replacing $J$ by the reduced-support line $\mathcal B$, or a higher-rank comparison with independently proved negative ambient Hodge-degree term, short columns, carrying colength and lower covolume. Establish the combined epsilon-height norm budget on that object. The signed norm of a rational isomorphism $J\to\mathcal B$ is the unknown height deficit; AP3c forbids an overly strong logarithmic budget. AP10 chart/refinement descent or its common realization with AP11 remains an independent candidate.
4. Proceed to F0.6 number-field, marked-curve and higher-rank arithmetic inequalities only after the rational benchmark. F0.8 remains separate and main retains the original GRH audit.

## Reproducibility and boundaries

Run from the repository root:

```sh
python3 research/additive-period-geometry/check_local_periods.py
```

Exact finite checks executed with Python 3.13.5: 1,547 primitive triples ($1\le a,b\le50$), 25 primes up to 100 for each, 38,675 prime/triple cases; 785 cases with dyadic contact depth one and 762 with depth at least two. Also checked the explicit rational Legendre height bounds in every triple. These are consistency checks, not independent proof review or Lean verification.

CP-C02 adds the exact checks in `python3 research/additive-period-geometry/check_c02.py`: 204 refinement, 144 inversion, 615 Frobenius Laurent-coefficient cases; 1,547 primitive triples for the new discriminant part, 51 `a=1` and 11 high-2-power specialized doubling checks, and 165 simple-root specialization cases. All passed in Python 3.13.5. The precise ranges, SHA256 and limitations are in CP-C02. Neither independent review nor kernel verification has been performed.

CP-C03 adds `python3 research/additive-period-geometry/check_c03.py` (Python 3.13.5, SymPy 1.14.0): 5,710 exact counted checks of cocycle coefficients, horizontal identities, cyclotomic divisions, periodic approximants, Hasse polynomials, regulator coefficient majorants, depth divisibility and symbolic identities. The checkpoint specifies the tested script hash, counts, scope and limitations. No numerical p-adic regulator evaluation or kernel verification is claimed.

CP-C04 adds `python3 research/additive-period-geometry/check_c04.py` (Python 3.13.5, SymPy 1.14.0): 5,941 counted exact rank, determinant, stable discriminant valuation and odd semistable residue checks. The precise scope, hash and limitations are in CP-C04. No numerical evaluation of syntomic regulators, wild-residue verification or kernel verification is claimed.

All proofs, counterexamples and exact remaining lemmas belong in the repository. Follow the established workflow for subsequent commits and review. Keep this track separate until its mathematical usefulness and correctness have been independently assessed.
