# F0.5c-C — Exploratory absolute period geometry of additive relations

**Independent research track; not a new established foundation.** This branch is an exploratory alternative to the existing cyclotomic/Frobenius, Kummer saturation and capacitary investigations. It neither replaces them nor assumes their outstanding conclusions. No absolute category, arithmetic Milnor–Wood theorem, abc/Vojta proof or analytic continuation theorem is claimed. The initial arguments have been audited at their stated scope; see [AUDIT.md](AUDIT.md). Independent expert/kernel review and literature priority checks remain pending. The [handoff](HANDOFF.md) and [CP-C02](../../checkpoints/F0-5c-C02-period-transport.md) record the current research target and the first completed research round.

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

The mathematics is written out in [01 — Local estimates and obstructions](01-local-periods.md), [02 — Architecture and the Hodge-slope test](02-architecture-and-higgs.md), [03 — Coupled Frobenius transport](03-coupled-frobenius.md) and [04 — Elliptic extension ramification](04-elliptic-extension-ramification.md). See [sources and intellectual provenance](../../references.md#additive-period-geometry-exploratory-route-c), [CP-C01](../../checkpoints/F0-5c-C01-additive-periods.md) and [CP-C02](../../checkpoints/F0-5c-C02-period-transport.md).

## The decisive target

For $x=a/c$ with $a,b,c$ positive and primitive, write $R=\mathrm{rad}(abc)$ and $h=\log c$. On the logarithmic cotangent line of the three-punctured projective line, construct local linear functionals from the power flow of $1-t$ in the three charts $t=x,1-x,1/x$. Their finite costs are bounded by $\log R$, while the maximum Archimedean cost is $O(\log(2+h))$.

The missing step is a *single independently constructed global comparison* or an invariant of a nontrivially coupled complex with compatible norm and degree control. **Audit correction:** demanding the exact joint AP2 budgets globally would force the false bound $h\le\log R+O(\log(2+h))$; Bright's lower-bound theorem supplies infinitely many counterexamples (AP3c). The viable goal is an independently proved additional loss bounded by $\epsilon h+C_\epsilon$ for each $\epsilon>0$, not just logarithmic in $h$. It must not be a direct sum of independently globalized local period scalars or build the unknown height deficit into the source metric. A claimed global norm bound at the viable scale is already as difficult as abc for the relevant line; it needs a genuine construction and proof.

The Milnor–Wood/Arakelov interpretation suggests using a weight-one Hodge line in the Legendre family. The conditional AP4 calculation specifies exactly the nonzero map, source quotient slope and target degree needed. Repeated tensor powers alone give no gain. Any growing construction needs genuinely new directions and an independent multiplicity/rank-versus-cost estimate.

## Current research decision after CP-C02

AP6 establishes actual bounded *local* graded Frobenius transport on a coupled connection, with an explicit complex period matrix. AP7 constructs a distinct nontrivial elliptic extension, but AP8 proves that direct globalization by a fixed quadratic cover brings a linear extra discriminant loss on an infinite sequence; even choosing among a fixed library of such covers cannot achieve arbitrary epsilon. AP9 removes the character by a twist and even tensor power but shows that the ordinary single-class symmetric cup-square vanishes. No comparison from AP6 to AP7 or AP4 has been constructed.

**Priority gate NOT MET.** The new independent cost estimate is a sharp restricted obstruction, not an upper bound satisfying the global arithmetic target. The positive local comparisons and the nonzero 1-motive are not a new all-place controlled arithmetic object. Retain the independent track and do not merge. A substantial independently proved upper bound for the actual descended correction or a genuinely new arithmetic comparison with independently controlled norms would trigger immediate priority review.

## Next mathematical work, in order

1. Complete AP6's comparison architecture: examine actual Frobenius and Tate descent operations in Gestalten, Aoki/Lahoti–Manam and relative Habiro realizations; prove how the primewise weight factors and change-of-lift correction can be incorporated on the original rational base. Do not ignore the divergent raw inverse costs, equate local integral gauges with rational descent, or assert A-analyticity of the prime-dependent formal series.
2. Seek a nonzero weight-changing operation involving a mixed elliptic–Tate regulator, a derived/filtered operation beyond the ordinary symmetric cup-square, or at least two genuinely independent extension directions. The geometric rank-versus-interior-ramification budget AP7 and specialization-cost obstruction AP8 are mandatory for marked-point approaches. Distinguish genuine classes from the local norm budget and establish the source slope independently.
3. Prove a noncircular estimate for the actual descended comparison costs at the AP4 epsilon-height scale; check a=1, high prime powers, and Bright's infinite exceptional families. Neither a fixed quadratic cover nor a fixed library charged by direct base change suffices. Investigate arithmetic Higgs/Kodaira–Spencer and Stepanov-type operations only with their precise hypotheses.
4. Proceed to F0.6 number-field, marked-curve and higher-rank versions only after the rational benchmark. F0.8 is a distinct prospective direction; no transfer is presumed.

## Reproducibility and boundaries

Run from the repository root:

```sh
python3 research/additive-period-geometry/check_local_periods.py
```

Exact finite checks executed with Python 3.13.5: 1,547 primitive triples ($1\le a,b\le50$), 25 primes up to 100 for each, 38,675 prime/triple cases; 785 cases with dyadic contact depth one and 762 with depth at least two. Also checked the explicit rational Legendre height bounds in every triple. These are consistency checks, not independent proof review or Lean verification.

CP-C02 adds the exact checks in `python3 research/additive-period-geometry/check_c02.py`: 204 refinement, 144 inversion, 615 Frobenius Laurent-coefficient cases; 1,547 primitive triples for the new discriminant part, 51 `a=1` and 11 high-2-power specialized doubling checks, and 165 simple-root specialization cases. All passed in Python 3.13.5. The precise ranges, SHA256 and limitations are in CP-C02. Neither independent review nor kernel verification has been performed.

All proofs, counterexamples and exact remaining lemmas belong in the repository. Follow the established workflow for subsequent commits and review. Keep this track separate until its mathematical usefulness and correctness have been independently assessed.
