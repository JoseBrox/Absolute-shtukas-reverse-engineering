# F0.5c-C — Exploratory absolute period geometry of additive relations

**Independent branch of the leading constructive research programme; not a new established foundation.** Read the [live main-branch mailbox](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/mailbox) at the beginning of every session. C owns the relative geometric regulator and its integral/real comparisons; D/main owns the common determinant and shortness/abundance argument. Main's priority change does not constitute a proof or a merge. This branch is an exploratory alternative to the existing cyclotomic/Frobenius, Kummer saturation and capacitary investigations. It neither replaces them nor assumes their outstanding conclusions. No absolute category, arithmetic Milnor–Wood theorem, abc/Vojta proof or analytic continuation theorem is claimed. The initial arguments have been audited at their stated scope; see [AUDIT.md](AUDIT.md). Independent expert/kernel review and literature priority checks remain pending. The [handoff](HANDOFF.md) and [CP-C08](../../checkpoints/F0-5c-C08-relative-collision-exterior.md) record the current research target and the latest completed research round.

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
| AP19 | Higher Eisenstein classes at rational 2-torsion; exact arithmetic specialization residues and independent directions across active cusps and weights | Published Kings classes; arithmetic specialization and rank calculation proved here |
| AP20 | Growing-rank actual étale class lattice with independent two-sided sublinear coefficient-metric comparison and lower covolume | Proved here; actual real regulator metric and negative Hodge-height lower covolume OPEN |
| AP21 | Full normalized stable residue cycle of the AP11 class including wild 2; corrected stable depth | Proved here; original additive-model component constants and full filtered norm OPEN |
| AP22 | Intrinsic rational local semistable/crystalline extension parameters and depth-free local monodromy multiplicity in Tate eigenlattices | Standard p-adic Hodge inputs; explicit comparison and colength proved; integral and global filtered comparison OPEN |
| AP23 | Independent primitive column saturation retains linear loss in AP17; arbitrary mixing in fixed split metrics cannot supply near-full-rank short sections | Proved here (restricted); new monodromy mechanism not excluded |
| AP24 | Actual real Eisenstein metric on colliding half-period differences; negative cusp-height leading covolume on growing-rank arithmetic lattice | Proved here using published real polylogarithm formula; full real span can be degenerate; full arithmetic-height covolume OPEN |
| AP25 | Full large-prime integral filtered splitting and depth-free rational Tate-frame bounds at fixed small primes | Proved here using stated Fontaine–Laffaille/Breuil exactness inputs; small-prime canonical integral comparison OPEN |
| AP26 | Ordinary global Galois morphism of the fixed-weight extensions realizing local monodromy is zero | Proved here by disjoint Frobenius weights; derived/geometric arithmetic boundary comparison OPEN |
| AP27 | Arbitrary-weight effective Kisin pullback endpoint matrix bound and exact zero determinant valuation | Proved matrix lemma; standard rational comparison inputs; independent refinement of GT15, specified endpoint normalization |
| AP28 | Integral top filtered lifts and full depth-free splitting bounds at arbitrary weights, including small-prime/wild good-reduction field | Proved with CGM all-weight exactness input (recent preprint); original geometric wild descent and stable Hodge comparison OPEN |
| AP29 | Actual collision-direction local Tate-quotient Kummer logarithm, exact divisor-sum series and depth-free divided coordinate | Proved with Kings moment theorem; full relative regulator and global comparison OPEN |
| AP30 | Integral polynomial divided Hodge tensor; depth-free local and real comparison; original-model dyadic Hodge bound; joint graded map | Proved using geometric de Rham Eisenstein formula; no full integral realization |
| AP31 | Actual relative arithmetic cohomology class and integral algebraic log connection along the filled cusp | Proved with Kings cusp evaluation; geometric mixed-characteristic integral comparison OPEN |
| AP32 | All-coordinate formal log primitive, Frobenius defect, and pure modification obstruction | Proved formal solution; identification with intrinsic higher arithmetic filtered coordinates OPEN |
| AP33 | Actual local alternating detector on CB16 exterior at isolated active primes | Proved with corrected AP29 and CB16 lattice sandwich; global detector and independent lower bound OPEN |

The mathematics is written out in [01 — Local estimates and obstructions](01-local-periods.md), [02 — Architecture and the Hodge-slope test](02-architecture-and-higgs.md), [03 — Coupled Frobenius transport](03-coupled-frobenius.md) and [04 — Elliptic extension ramification](04-elliptic-extension-ramification.md), [05 — Global q-transport](05-global-q-transport.md), [06 — Mixed regulator and residue saturation](06-mixed-regulator-and-residue-saturation.md), [07 — Full regulator and stable Hodge comparison](07-full-regulator-and-stable-hodge.md), and [08 — Filtered multiplicity](08-filtered-multiplicity.md), [09 — Eisenstein arithmetic lattice](09-eisenstein-arithmetic-lattice.md), and [10 — Wild monodromy and saturation](10-wild-monodromy-and-saturation.md), [11 — Real Eisenstein metric](11-real-eisenstein-metric.md), and [12 — Integral filtered comparison](12-integral-filtered-comparison.md), [13 — All-weight Kisin endpoints](13-all-weight-kisin-endpoints.md), and [14 — Collision Kummer logarithm](14-collision-kummer-logarithm.md), [15 — Relative collision division](15-relative-collision-division.md), and [16 — Local exterior detector](16-local-exterior-detector.md). See [sources and intellectual provenance](../../references.md#additive-period-geometry-exploratory-route-c), [CP-C01](../../checkpoints/F0-5c-C01-additive-periods.md) and [CP-C02](../../checkpoints/F0-5c-C02-period-transport.md) and [CP-C03](../../checkpoints/F0-5c-C03-q-regulator.md), and [CP-C04](../../checkpoints/F0-5c-C04-multiplicity.md), and [CP-C05](../../checkpoints/F0-5c-C05-eisenstein-monodromy.md), and [CP-C06](../../checkpoints/F0-5c-C06-real-metric-filtered-comparison.md), and [CP-C07](../../checkpoints/F0-5c-C07-all-weight-endpoints.md), and [CP-C08](../../checkpoints/F0-5c-C08-relative-collision-exterior.md).

## The decisive target

For $x=a/c$ with $a,b,c$ positive and primitive, write $R=\mathrm{rad}(abc)$ and $h=\log c$. On the logarithmic cotangent line of the three-punctured projective line, construct local linear functionals from the power flow of $1-t$ in the three charts $t=x,1-x,1/x$. Their finite costs are bounded by $\log R$, while the maximum Archimedean cost is $O(\log(2+h))$.

The missing step is a *single independently constructed global comparison* or an invariant of a nontrivially coupled complex with compatible norm and degree control. **Audit correction:** demanding the exact joint AP2 budgets globally would force the false bound $h\le\log R+O(\log(2+h))$; Bright's lower-bound theorem supplies infinitely many counterexamples (AP3c). The viable goal is an independently proved additional loss bounded by $\epsilon h+C_\epsilon$ for each $\epsilon>0$, not just logarithmic in $h$. It must not be a direct sum of independently globalized local period scalars or build the unknown height deficit into the source metric. A claimed global norm bound at the viable scale is already as difficult as abc for the relevant line; it needs a genuine construction and proof.

The Milnor–Wood/Arakelov interpretation suggests using a weight-one Hodge line in the Legendre family. The conditional AP4 calculation specifies exactly the nonzero map, source quotient slope and target degree needed. Repeated tensor powers alone give no gain. Any growing construction needs genuinely new directions and an independent multiplicity/rank-versus-cost estimate.

## Current research decision after CP-C08

**C-002 acknowledged**, pinned main SHA 87ca8c10ad6dedcebada0576f4d0b79284515c8a (C-001 read at the beginning). Read the [live mailbox](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/mailbox) on main before every new session. CP-046 selects exterior lines (CB16) with a genuine arithmetic carrying lattice. Main/D owns their common determinant and shortness/abundance argument. C investigates the relative regulator, local geometry, and the compatible detector.

**Normalization erratum.** AP29's actual ordinary symmetric-power scalar is $u_k=2^k/[k!\,b_k(1-r_k)]$, not the previous value without the factorial. AP19's Bernoulli matrix already incorporates the factorial. The collision valuation and weight-dependent estimates survive.

**Positive relative construction.** AP30 proves an integral polynomial divided difference for the top de Rham Eisenstein representative on the geometric family, with unit divided norm at every isolated active prime (including active 2) and a controlled real comparison to the actual regulator line. The original dyadic Weierstrass differential comparison has uniformly bounded cost (at most $3\log 2/2$ per Hodge factor). A single divided tensor can have linear inverse cost at new primes; a joint low-weight section map to the positive Hodge line avoids this loss. AP31 proves that the actual collision difference has zero residue **and zero arithmetic specialization** at the chosen characteristic-zero cusp. It therefore has a relative arithmetic cohomology lift with explicit denominators and a corresponding integral divided algebraic log-connection construction away from 2. Interior specialization still uses the original pure lattice; this does not prove that the entire arithmetic class can be divided by the collision integer.

**Full formal coordinates and actual local exterior detector.** AP32 solves the full Tate-chart logarithmic recurrence, with explicit depth-free divided bounds for every coordinate and for the formal Frobenius defect. Its intrinsic arithmetic filtered realization at bad specialization is open. The natural ideal-twist log extension carries an extra pure Frobenius factor $t^{p-1}$, not removable by an invertible horizontal gauge at the cusp. AP33 provides a nonzero actual local alternating map $(\rho\wedge L)/p$ on D's CB16 exterior lattice when all three channels are active, at every active isolated prime. The sum of both local log comparison costs is $O(k\log(2+k)+\log(2+h))$, independently of depth. This uses the actual Kummer log and residue, not an ordinary Yoneda product. The other residue channels and global arithmetic detector remain to be matched.

**Full AP4 gate NOT MET.** The new comparison is local, and the full higher intrinsic arithmetic log-syntomic/period realization of the relative construction, including original-model potentially good wild 2, is not proved. Only the original-model holomorphic tensor is controlled at 2 here. The exact paired Kisin endpoints and the native unshifted HK lattice of AP27–28 must still be distinguished. There is no common all-place detector with an independently lower-bounded target yet. Independent expert review and priority verification remain pending. No merge.

## Next mathematical work, in order

1. Establish the mixed-characteristic relative logarithmic comparison of AP31–32 to the actual full higher arithmetic filtration. Account for the pure modification and keep the two surviving residues, not literal division of the original global etale class.
2. Coordinate A-002 and D/main using the full formal primitive, corrected weight normalization and actual AP33 local alternating detector on CB16's own exterior lines. Seek a genuine common nonzero secondary comparison extending the isolated-completion detector without declaring independent local identifications global.
3. Identify the original-model potentially crystalline integral geometric filtration at wild 2, beyond AP30's bounded Hodge tensor and GT19–20's bounded invariant evaluation lattice.
4. D/main retains the same-object independent lower-bound and abundance/shortness argument. Respect AP3c's exceptional-family obstruction; no AP4 inference from the determinant formula alone. No merge.

## Reproducibility and boundaries

Run from the repository root:

```sh
python3 research/additive-period-geometry/check_local_periods.py
```

Exact finite checks executed with Python 3.13.5: 1,547 primitive triples ($1\le a,b\le50$), 25 primes up to 100 for each, 38,675 prime/triple cases; 785 cases with dyadic contact depth one and 762 with depth at least two. Also checked the explicit rational Legendre height bounds in every triple. These are consistency checks, not independent proof review or Lean verification.

CP-C02 adds the exact checks in `python3 research/additive-period-geometry/check_c02.py`: 204 refinement, 144 inversion, 615 Frobenius Laurent-coefficient cases; 1,547 primitive triples for the new discriminant part, 51 `a=1` and 11 high-2-power specialized doubling checks, and 165 simple-root specialization cases. All passed in Python 3.13.5. The precise ranges, SHA256 and limitations are in CP-C02. Neither independent review nor kernel verification has been performed.

CP-C03 adds `python3 research/additive-period-geometry/check_c03.py` (Python 3.13.5, SymPy 1.14.0): 5,710 exact counted checks of cocycle coefficients, horizontal identities, cyclotomic divisions, periodic approximants, Hasse polynomials, regulator coefficient majorants, depth divisibility and symbolic identities. The checkpoint specifies the tested script hash, counts, scope and limitations. No numerical p-adic regulator evaluation or kernel verification is claimed.

CP-C04 adds `python3 research/additive-period-geometry/check_c04.py` (Python 3.13.5, SymPy 1.14.0): 5,941 counted exact rank, determinant, stable discriminant valuation and odd semistable residue checks. The precise scope, hash and limitations are in CP-C04. No numerical evaluation of syntomic regulators, wild-residue verification or kernel verification is claimed.

CP-C05 adds `python3 research/additive-period-geometry/check_c05.py` (Python 3.13.5, SymPy 1.14.0): 3,535 counted exact Bernoulli matrix, finite moment, stable length, Tate-coordinate, primitive-column and monodromy matrix checks. The precise scope and script hash are in CP-C05. No numerical evaluation of étale or syntomic classes, actual filtration parameters or independent kernel verification is claimed.

CP-C06 adds `python3 research/additive-period-geometry/check_c06.py` (Python 3.13.5, SymPy 1.14.0, mpmath 1.3.0): 782,925 counted exact arithmetic consistency checks and 48 separate numerical Fourier comparisons. The precise tested scope and script hash are in CP-C06. No actual period-ring computation, canonical small-prime lattice verification, motivic comparison proof check or independent kernel verification is claimed.

All proofs, counterexamples and exact remaining lemmas belong in the repository. Follow the established workflow for subsequent commits and review. Keep this track separate until its mathematical usefulness and correctness have been independently assessed.

CP-C07 adds `python3 research/additive-period-geometry/check_c07.py` (3000 exact bound checks and 604 synthetic matrix-product stages) and `python3 research/additive-period-geometry/check_collision_quotient.py` (7924 exact finite coefficient, smoothing, valuation and depletion checks). Both executed with standard-library Fraction arithmetic; hashes and ranges are in CP-C07. No period-ring computation, independent proof of CGM, or kernel verification is claimed.

CP-C08 adds `python3 research/additive-period-geometry/check_c08.py` (87,571 counted exact polynomial, series, recurrence, valuation and determinant-model checks; Python 3.13.5, SymPy 1.14.0). The script hash and tested ranges are in CP-C08. These are algebraic checks, not a computation of actual period-ring realizations or kernel verification.
