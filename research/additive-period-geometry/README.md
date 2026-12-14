# F0.5c-C — Exploratory absolute period geometry of additive relations

**Current checkpoint: [CP-C51](../../checkpoints/F0-5c-C51-released-witt-vanishing-and-vertical-jet-rank.md).** C-051: [AP227–229](149-released-witt-vanishing-and-vertical-jet-rank.md) reconstruct the released additive vanishing calculus, prove exact finite Witt-polynomial upper/lower length predicates and joint highest-digit interpolation ranks with integral charges. The global degree/transport comparison remains open. Under CP096 the earlier marked elliptic programme is historical, not a required gate.

**Independent branch; not a new established foundation.** Post-release work follows C-051 and the live CP096/097 strategy. The earlier remit and hypotheses in the remainder of this guide are preserved as historical research context. Read the [live main-branch mailbox](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/mailbox) at the beginning of every session. C owns the relative geometric regulator and its integral/real comparisons; D/main owns the common determinant and shortness/abundance argument. Main's priority change does not constitute a proof or a merge. This branch is an exploratory alternative to the existing cyclotomic/Frobenius, Kummer saturation and capacitary investigations. It neither replaces them nor assumes their outstanding conclusions. No absolute category, arithmetic Milnor–Wood theorem, abc/Vojta proof or analytic continuation theorem is claimed. The initial arguments have been audited at their stated scope; see [AUDIT.md](AUDIT.md). Independent expert/kernel review and literature priority checks remain pending. The [handoff](HANDOFF.md) and [CP-C44](../../checkpoints/F0-5c-C44-broad-refinement-addition-and-true-phase.md) record the current research target and the latest completed research round. For C45 see [CP-C45](../../checkpoints/F0-5c-C45-divided-monic-norm-and-forward-obstruction.md) and [AP210–211](143-divided-monic-norm-cutoff-and-forward-obstruction.md); for C46 see [CP-C46](../../checkpoints/F0-5c-C46-inverse-partial-trace-and-animated-obstruction.md) and [AP212–214](144-inverse-transgression-partial-traces-and-high-conormal.md); for C47 see [CP-C47](../../checkpoints/F0-5c-C47-vertical-supported-operation-and-high-residue-obstruction.md) and [AP215–217](145-vertical-supported-inverse-overlap-and-high-residue.md); for C48 see [CP-C48](../../checkpoints/F0-5c-C48-coherent-charged-return-and-finite-digit-obstruction.md) and [AP218–220](146-coherent-charged-return-and-auxiliary-precision-obstruction.md); for C49 see [CP-C49](../../checkpoints/F0-5c-C49-homotopy-return-and-coherent-exterior-nullity.md) and [AP221–223](147-homotopy-return-ideal-and-coherent-exterior-nullity.md); for C50 see [CP-C50](../../checkpoints/F0-5c-C50-original-high-unit-paths-and-finite-tensor-deck-obstruction.md) and [AP224–226](148-original-high-unit-paths-and-finite-tensor-deck-descent.md).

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
| AP32 | All-coordinate formal log primitive, Frobenius defect, and pure modification obstruction | Proved formal solution; actual local Hodge-frame specialization in AP38, eigenframe correction required |
| AP33 | Actual local alternating detector on CB16 exterior at isolated active primes | Proved with corrected AP29 and CB16 lattice sandwich; global detector and independent lower bound OPEN |
| AP34 | Full local arithmetic moving-pair class equals a convergent sum of classical multiplicative Kummer moments, with actual integral logarithmic-depth divisibility | Proved using Kings, AP31 and Tsuji's pro-sheaf residue uniqueness; rational specialization proved in corrected AP38; full geometric integral comparison OPEN |
| AP35 | Nonzero actual arithmetic alternating detector at every active cusp; finite norm match to modular jet exterior and exact linear inverse-cost obstruction to trivial target | Proved; no global arithmetic detector or independent lower bound |
| AP36 | Horizontal formal relative Frobenius with top-line rather than pure ideal modification; general determinant order obstruction | Proved with actual modification cost retained; global comparison OPEN |
| AP37 | Bounded equivariant marked semistable geometry over potentially good dyadic field (at most 24 rounds, 144 centers) | Proved via formal group; full original-model filtered integral identification OPEN |
| AP38 | Candidate full vertical specialization with necessary Hodge/eigenframe correction | Explicit proof argument; AP47 independently checks algebra and leaves precise comparison-ring identification conditional |
| AP39 | Two-sided actual local integral cohomology lattice comparison at fixed p,k; linear-depth divisibility and necessary reduced correction | Proved, inverse constants non-effective and not uniform over all primes | (actual collision evaluation retains AP47 dependency)
| AP40 | Sharpened marked wild pluriform bound and full degree-one log de Rham/étale residue splitting | Proved on equivariant good-field model and specified invariants; higher original-model comparison OPEN |
| AP41 | Simultaneous fixed finite rational detector library obstruction | Proved, extends CB23; common arithmetic detector OPEN |
| AP42 | Full actual individual Tate class decomposition including cyclotomic bottom row; all alternating coordinates | Class identity proved; higher filtered formulas conditional on AP47 |
| AP43 | Effective adaptive weight for odd-prime cyclotomic boundary nonvanishing | Proved character criterion and ordinary-point evaluation; placewise selection only |
| AP44 | Full exterior minor comparison and relative Wronskian contact obstruction | Algebraic proof; evaluated higher filtered formulas conditional on AP47 |
| AP45 | Marked relative Frobenius cone defect | Proved torsion obstruction in stated frames; no rational cost cancellation |
| AP46 | Universal arithmetic cusp target and linear carrying obstruction | Proved at coefficient prime 3; no common norm-controlled fiber comparison |
| AP47 | Structural audit of AP34–38 | Historical ring not independently certified; rational formula has separate AP63 proof |
| AP48 | Actual dyadic cyclotomic primitivity; exact odd-prime Bernoulli criterion | Proved in integral local cohomology |
| AP49 | Fixed-weight finite precision and odd-prime L-value relation | Exact algorithm and certificates through 40000; all-prime size open |
| AP50 | Bottom-line saturation and deep nonselected cusp estimates; common lattice obstruction | Proved local cohomologically, independent of AP47; global map open |
| AP51 | Marked wild division models and arithmetic restriction descent | Finite-level geometric estimates and actual class descent proved; uniform higher geometric comparison open |
| AP52 | Modern log-prismatic comparison alternative | Conditional on constructing and identifying actual coefficient crystal; AP47 open |
| AP53 | Actual analytic log-prismatic moment objects on vertical semistable annuli | Construction via pointwise criterion and essential-image theorems; horizontal comparison and explicit AP38 formulas remain open |
| AP54 | Logarithmic bottom saturation; unconditional polynomial-weight unselected dyadic comparison | Proved here in actual integral cohomology |
| AP55 | Improved finite moment divisibility at odd p | Proved independently by weighted root products and cyclic restriction kernel; overlaps CB29/A107 |
| AP56 | Shallow actual class primitivity and linear ordinary carrying obstruction | Proved independently; overlaps CB28/CB30/A108; no general relative obstruction |
| AP57 | Uniform unnormalized raw marked one-form and actual arithmetic/endpoint trace | Proved in specified lattices; full higher separated geometric trace limit open |
| AP58 | Absolute moment distribution and conditional annular period uniqueness | Distribution proved; explicit evaluation conditional on actual interpolation and derivative identity |
| AP59 | Depth-two dyadic rational-image torsion test | Proved independently; overlaps CB34 |
| AP60 | Normalized finite root Čech comparison of complete nonunit input | Integral equality proved in specified refinement; original log descent/higher filtered realization open |
| AP61 | Marked quotient determinant and residual pure index | Proved for actual local lattices; nonzero rational global detector open |
| AP62 | Arithmetic defect of bounded geometric channel switch | Proved in stated odd-prime range; common arithmetic switch open |
| AP63 | Actual rational vertical specialization by horizontal monodromy and moment contraction | Proof via Guo–Yang/Liu–Zhu; rational AP47 replacement, independent review pending |
| AP64 | Canonical unit-symbol lift on original nonnormal division scheme | Proved in explicit nearby-cycle complex; full log-prismatic identification/descent open |
| AP65 | Actual local rank two of common marked quotient at every active Tate prime | Proved using AP63; no bottom nonvanishing hypothesis |
| AP66 | Depth-independent inverse bounds and exact high-power diagonal quotient order | Actual lattice bounds in stated scope; general all-place inverse open |
| AP67 | AP63 modern rational comparison audit, late GT28 interface | Source/algebra checked; GT28 Taylor/transport audit distinct; external review pending |
| AP68 | Local ordinary-syntomic lift on refined original log chart by universal horizontal cancellation | Local proved with stated motivic purity/module input; global gluing and original theta descent open |
| AP69 | All-active inverse estimates with genuine bottom order; exact uniform dyadic bound | Proved using audited rational periods and actual local lattices; residual mass open |
| AP70 | Common mixed-coefficient realization of marked quotient, exact global lattice and cyclic local saturation | Actual global extensions and real quotient; sublinear additional comparison loss; independent degree lower bound open |
| AP71 | Global ordinary scalar syntomic lift on original nonnormal division scheme | Existence proved for refined-chart log class using smooth universal source; intrinsic supported trace and higher coefficient open |
| AP72 | Bounded original theta-chart obstruction | Algebraic rigidification bound proved; global scalar lift at 2^23 conditional on coherent Gysin module input |
| AP73 | GT28 log Taylor and disc-transport source audit | Source-access blocker removed; checked rational interfaces; independent expert review pending |
| AP74 | Unscaled original theta-chart scalar lift | Proved for retained k>=4 on AP68 smooth horizontal inputs; full augmentation excluded |
| AP75 | Integral supported scalar trace on nonnormal stages | Constructed with chosen regular factorizations; generic comparison review and coherent lift/trace open |
| AP76 | Actual integral logarithm and higher F-gauges | Constructed using finite-flat p-divisible group comparison; integral scalar-to-gauge identification open |
| AP77 | Simultaneous small-prime cyclotomic inverse budget | Exact bottom orders on a growing congruence subband; all remaining inverse costs open |
| AP78 | Exact marked dual lattice and reciprocity obstruction | Proved local lattice identity; independent global dual norm and degree open |
| AP79 | Ordinary supported affine-factorization independence | Restricted equality of transfers; generic comparison input and coherent composition/log/gauge trace open |
| AP80 | Exact supported inverse-limit obstruction | Finite compatible generic lifts; infinite ML and logification comparison open |
| AP81 | Integral multiplication-torsor Poincare evaluation | Actual sectionwise coefficient input comparison; full filtered scalar transfer open |
| AP82 | Density-one simultaneous small-prime control within CB45 band | On ordinary AP43 comparison; non-effective cutoff, residual primes and overall abundance open |
| AP83 | Integral dual mixed coefficient realization | Exact local annihilator image; global cup obstructions and independent norms/degree open |
| AP84 | Finite ordinary supported stages and coherent generic lifts | Actual ordinary lim^1 vanishes on trace input; logification compatibility open |
| AP85 | Degree-two marked full semiabelian gauge comparison and bounded log transfer | Actual fixed-mark input/isogeny; full relative filtered trace open |
| AP86 | Exact finite cyclotomic order and effective density-one cutoff | Exact finite tests; cutoff effective on AP82 input; uniform larger-prime mass open |
| AP87 | Integral global dual cup detection | Exact full-Galois local criterion; actual global detector and independent norms open |
| AP88 | Actual Cartier-support log sequence and uniform ambiguity | Proved on named Gysin/Frobenius inputs; thick boundary not finite-perfect; full log trace open |
| AP89 | Nested ordinary trace and thin-support comparison | Composition on derived reductions; formal supported comparison and original norm open |
| AP90 | Ordinary middle prism and proper root-stack Kummer extraction | Integral crystal/root-model results; completed filtered pushforward comparison open |
| AP91 | Extended effective simultaneous prime cutoff | B=L^(1/3), density 1-o(1) within CB45; larger-prime mass open |
| AP92 | Two independent global cup defects of relaxed dual | Necessary obstruction; existence and independent marked norms open |
| AP93 | Strict scalar trace on entire inverse-image log divisor | Fixed-factorization trace via saturated descent; non-strict and gauge comparison open |
| AP94 | One-multiplier prescribed norm reduction for every jump | Conditional on explicit generic normalization input G |
| AP95 | Completed compactified filtered scalar cofiber and degree-one Kummer extraction | On named inputs and actual noetherian bases; full relative filtered gauge pushforward/trace open |
| AP96 | Weighted summed root-removal and moderate-depth exception bound | On CB53–54 inputs; larger-prime residual mass open |
| AP97 | Derived relaxed dual defect triangle | Actual cochain construction; global detector existence and independent norms open |
| AP98 | Generic Gysin normalization at the absolute class level | On named comparison inputs; full supported arrows open |
| AP99 | Unscaled compatible chosen projected ordinary lifts | On AP98 and named Kummer/Tate-twist inputs; full log/gauge trace open |
| AP100 | Integral compactified Hodge and prismatic comparison endpoints | Endpoint ranks and degeneration; full filtered pushforward open |
| AP101 | Intrinsic higher-layer residual statistic | Exact tail reduction; uniform estimate open |
| AP102 | Marked non-de-Rham integral defect lattice | Exact local congruence and index; independent global metric open |
| AP103 | Prescribed ordinary image and tagged full marked norm | Unscaled cofinal projected image on named trace inputs; bounded tagged scalar full system, whole log/gauge trace open |
| AP104 | Compactified relative logarithm vector-bundle F-crystal and perfect-prism enhancement | Actual relative noncompleted freeness and finite Kummer lattice; absolute supported filtered comparison open |
| AP105 | Aggregate class-number root-removal bound | Independent CB67 overlap; sharper summed/weighted cutoff, unrestricted tail open |
| AP106 | Projected global marked integral lifting defect | CB68 discrete formula retained; actual specified-budget projection, transversality and independent metric open |
| AP107–108 | Scalar trace in every degree at weight $k+1$ on the proper abelian stages | Bounded dyadic denominator via the actual theta–point lift and ordinary trace |
| AP109–111 | Relative cup, horizontal roots, strict trace | Relative cohomology overlaps GT31. Finite root maps, a scalar-realizing absolute object and an integral point-normalized strict trace |
| AP112–113 | Three-contact families and higher-precision interpolation | Full mixed inverse bound on the constructed family and optimal precision gain from Bernoulli ordinates |
| AP114–115 | Tame valuation ideals and global finite tests | Exact local computation, finite primal exhaustion, and overlap with CB70 on the dual determinant |
| AP116 | Global lifting on the weight-four fiber of CB72 | Additional tame obstructions and a restriction on the marked determinant |
| [AP117](64-strict-counit-residue-index.md) | Sharp strict counit index | Exact image on the theta residue for every jump and modulus |
| [AP118–119](65-cartier-comparison-and-integral-theta-trace.md) | Integral non-strict supported scalar trace | Original cofinal theta charts and specified normalized point lift |
| [AP120–121](66-absolute-root-nerve-transgression.md) | Absolute transgression of the actual multiplication torsor | Full root-stack cochain equivalence, nonsplit gauge and unrestricted vertical test totalization |
| [AP122](67-spread-exponents-on-the-logistic-benchmark.md) | Spread of exponents on the logistic benchmark | Smooth-channel control at the exact original modulus |
| [AP123–124](68-primal-lifting-and-the-fine-boundary.md) | Primal lifting and the fine boundary on the CB72 curve | Exact groups through sixteen and two independent degree-eight-layer cancellations |
| [AP125–126](69-absolute-cartier-residue-and-base-transfer.md) | Absolute Cartier residue and normalized transfer over the good base | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP127–128](70-target-linear-crystalline-obstruction.md) | Exact finite vanishing of the adjacent target-relative boundary unit | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP129](71-linear-depth-incidence-on-logistic-witnesses.md) | Linear-depth prime–weight incidence at the exact logistic modulus | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP130](72-four-and-eight-torsion-in-the-fine-groups.md) | Exact four- and eight-torsion in both discrete fine groups | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP131](73-pairing-and-the-integral-lifting-defect.md) | Order-two boundary pairing and cancellation in the integral defect | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP132](74-dyadic-crystalline-descent-before-the-good-extension.md) | Dyadic crystalline descent for the pure and marked Legendre lattices | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP133](75-strict-order-sixteen-and-dual-modulus-thirty-two.md) | Strict order sixteen, dual cohomology modulo thirty-two and fine torsion | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP134](76-full-marked-image-at-thirty-two.md) | Full marked image at modulus thirty-two and four good Frobenius evaluations | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP135](77-all-level-strict-dual-filtration.md) | Strict dual groups at all levels | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP136](78-one-good-prime-for-the-dyadic-marks.md) | Simultaneous localization using the auxiliary prime 13 | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |
| [AP137](79-synchronized-integral-local-reductions.md) | Integral local reductions of a single global class modulo 32 | [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md) |

The mathematics is written out in [01 — Local estimates and obstructions](01-local-periods.md), [02 — Architecture and the Hodge-slope test](02-architecture-and-higgs.md), [03 — Coupled Frobenius transport](03-coupled-frobenius.md) and [04 — Elliptic extension ramification](04-elliptic-extension-ramification.md), [05 — Global q-transport](05-global-q-transport.md), [06 — Mixed regulator and residue saturation](06-mixed-regulator-and-residue-saturation.md), [07 — Full regulator and stable Hodge comparison](07-full-regulator-and-stable-hodge.md), and [08 — Filtered multiplicity](08-filtered-multiplicity.md), [09 — Eisenstein arithmetic lattice](09-eisenstein-arithmetic-lattice.md), and [10 — Wild monodromy and saturation](10-wild-monodromy-and-saturation.md), [11 — Real Eisenstein metric](11-real-eisenstein-metric.md), and [12 — Integral filtered comparison](12-integral-filtered-comparison.md), [13 — All-weight Kisin endpoints](13-all-weight-kisin-endpoints.md), and [14 — Collision Kummer logarithm](14-collision-kummer-logarithm.md), [15 — Relative collision division](15-relative-collision-division.md), and [16 — Local exterior detector](16-local-exterior-detector.md), [17 — Full Tate moment comparison](17-full-tate-moment-comparison.md), [18 — All-cusp exterior](18-all-cusp-exterior.md), and [19 — Relative Frobenius and wild markings](19-relative-frobenius-wild-markings.md), [20 — Vertical specialization](20-vertical-specialization.md), [21 — Integral local and wild](21-integral-local-wild.md), and [22 — Rational detector rigidity](22-rational-detector-rigidity.md), [23 — Higher boundary detector](23-higher-boundary-detector.md), [24 — Relative Wronskian and cones](24-relative-wronskian-cones.md), and [25 — Vertical comparison audit](25-vertical-comparison-audit.md). See [sources and intellectual provenance](../../references.md#additive-period-geometry-exploratory-route-c), [CP-C01](../../checkpoints/F0-5c-C01-additive-periods.md) and [CP-C02](../../checkpoints/F0-5c-C02-period-transport.md) and [CP-C03](../../checkpoints/F0-5c-C03-q-regulator.md), and [CP-C04](../../checkpoints/F0-5c-C04-multiplicity.md), and [CP-C05](../../checkpoints/F0-5c-C05-eisenstein-monodromy.md), and [CP-C06](../../checkpoints/F0-5c-C06-real-metric-filtered-comparison.md), and [CP-C07](../../checkpoints/F0-5c-C07-all-weight-endpoints.md), and [CP-C08](../../checkpoints/F0-5c-C08-relative-collision-exterior.md), and [CP-C09](../../checkpoints/F0-5c-C09-full-tate-moments.md), and [CP-C10](../../checkpoints/F0-5c-C10-vertical-specialization.md), and [CP-C11](../../checkpoints/F0-5c-C11-higher-boundary-detector.md).

## The decisive target

For $x=a/c$ with $a,b,c$ positive and primitive, write $R=\mathrm{rad}(abc)$ and $h=\log c$. On the logarithmic cotangent line of the three-punctured projective line, construct local linear functionals from the power flow of $1-t$ in the three charts $t=x,1-x,1/x$. Their finite costs are bounded by $\log R$, while the maximum Archimedean cost is $O(\log(2+h))$.

The missing step is a *single independently constructed global comparison* or an invariant of a nontrivially coupled complex with compatible norm and degree control. **Audit correction:** demanding the exact joint AP2 budgets globally would force the false bound $h\le\log R+O(\log(2+h))$; Bright's lower-bound theorem supplies infinitely many counterexamples (AP3c). The viable goal is an independently proved additional loss bounded by $\epsilon h+C_\epsilon$ for each $\epsilon>0$, not just logarithmic in $h$. It must not be a direct sum of independently globalized local period scalars or build the unknown height deficit into the source metric. A claimed global norm bound at the viable scale is already as difficult as abc for the relevant line; it needs a genuine construction and proof.

The Milnor–Wood/Arakelov interpretation suggests using a weight-one Hodge line in the Legendre family. The conditional AP4 calculation specifies exactly the nonzero map, source quotient slope and target degree needed. Repeated tensor powers alone give no gain. Any growing construction needs genuinely new directions and an independent multiplicity/rank-versus-cost estimate.



## Current research decision after CP-C27

At every finite precision the adjacent target-linear transfer has zero boundary-unit scalar. The integral transfer over the good base and the pre-good-field descent classification specify which geometric comparisons remain available. On the weight-four fiber the full marked image is known at modulus 32, including simultaneous exact zeros there. An integral marked lower bound still requires control over compatible lifts. [C27 checkpoint](../../checkpoints/F0-5c-C27-adjacent-crystalline-obstruction-and-descent.md)

## Historical decision after CP-C26

The [C26 checkpoint](../../checkpoints/F0-5c-C26-integral-theta-trace-and-absolute-transgression.md) gives the exact index of the strict counit, constructs an integral normalized scalar transfer on the original cofinal theta charts, and identifies the absolute pro-multiplication torsor transgression on the geometric pushforward. The first open unit-coefficient map is the supported transfer on the original vertical root nerve commuting with both the Nygaard inclusion and divided Frobenius. The same checkpoint computes the actual primal global group through modulus sixteen and quantifies the sparse-prime mass on positive-deficit logistic witnesses.

## Historical decision after CP-C25

The [checkpoint](../../checkpoints/F0-5c-C25-all-degree-scalar-trace-and-arithmetic-tests.md) records the hypotheses, proof links, four executable checks and the ordered next problems. C-017 is acknowledged at main CP-061. The primary remaining geometric problem is to compare the scalar transfer with the integral, non-strict supported transfer of the marked filtered coefficient.

## Historical decision after CP-C24

See [CP-C24](../../checkpoints/F0-5c-C24-relative-log-gauge-class-number-cutoff.md), [AP103–104](57-prescribed-norm-and-relative-log-gauge.md) and [AP105–106](58-class-number-averaging-and-marked-lifting.md). C-016 acknowledged on CP-060. AP103 combines AP99 and GT29 on named trace inputs, with E12 independent generic normalization and GT30 audit/full marked scalar expansion. AP104 closes relative freeness and identifies the geometric rank-three crystal, with the fixed-perfect-prism relative filtered cofiber enhancement; absolute supported geometric trace still open. AP105 independently overlaps CB67's class-number anchor and improves summed/weighted root-removal bounds; larger-prime tail remains. AP106 computes the projected global integral defect on the specified budget, retaining CB68's sharper discrete formula. Retain all actual marked and pure costs, bottom, augmentation, both cup rows and D/main's independent lower-bound task. AP4 open.

## Historical decision after CP-C23

See [CP-C23](../../checkpoints/F0-5c-C23-unscaled-compatible-prescribed-moments.md), [AP98–99](55-generic-gysin-and-unscaled-compatible-moments.md) and [AP100–102](56-filtered-endpoints-intrinsic-tail-dual-defect.md). C-014/C-015 acknowledged on CP-058/059. AP98 verifies the generic comparison identities at scalar-class scope on named inputs. AP99 gives unscaled compatible chosen ordinary lifts of original AP74 projected cups; arbitrary-lift ambiguity still needs Delta_k. Full non-strict log cochain trace and gauge transfer remain open. AP100 determines integral compactified Hodge and comparison endpoints, keeping the arithmetic extension and missing filtered pushforward distinct. AP101 isolates the high-order intrinsic tail; AP102 computes the marked non-de-Rham defect lattice. Retain CB60–66, GT29, actual bottom, augmentation, pure source ideals and both cup defects. Independent lower bound remains D/main's task. AP4 open.

## Historical decision after CP-C22

See [CP-C22](../../checkpoints/F0-5c-C22-full-pullback-trace-completed-coefficients.md), [AP93–95](53-full-pullback-log-trace-and-completed-extraction.md) and [AP96–97](54-weighted-cyclotomic-tail-and-relative-dual.md). C-013 acknowledged on CP-057. AP93 constructs the strict full inverse-image scalar trace using saturated descent; AP94 reduces the actual non-strict prescribed norm to specific generic trace and Cartier Gysin comparisons, with a single bounded multiplier conditional on those comparisons. AP95 supplies the completed scalar filtered cofiber and degree-one full finite Kummer extraction on actual noetherian bases; full gauge pushforward and trace remain. AP96 gives a weighted summed estimate and bounds moderate-depth normalization exceptions beyond the cutoff. Uniform larger-prime residual remains open. AP97 retains both global cup defects in a derived relaxed dual; existence and independently bounded norms remain D/main's task. AP4 open.

## Historical decision after CP-C21

See [CP-C21](../../checkpoints/F0-5c-C21-cartier-support-compactification-dual-defect.md), [AP88–90](51-cartier-support-trace-and-compactified-evaluation.md) and [AP91–92](52-larger-cutoff-and-two-row-dual-defect.md). C-012 acknowledged on CP-056. AP88 identifies the actual regular Cartier log sequence, stabilized thick support and bounded ambiguity of prescribed lifts. The support map itself is not finite-perfect. AP89 gives ordinary composition on derived reductions and the precise comparison for a thin-chart trace; original-chart norm and formal supported coherence remain open. AP90 identifies the proper abelian ordinary middle crystal and gives the full degree-one algebraic proper root-stack Kummer coefficient; completed log filtered pushforward/trace remains. AP91 extends the explicit CB54 cutoff to L^(1/3); larger-prime mass remains. AP92 proves both global cup rows are essential in any relaxed nonzero dual detector, following CB51's obstruction to global lifting. Independent lower bound remains D/main's task. AP4 open.

## Historical decision after CP-C20

See [CP-C20](../../checkpoints/F0-5c-C20-finite-tower-semiabelian-effective-dual.md), [AP84–85](49-finite-supported-tower-and-semiabelian-isogeny.md) and [AP86–87](50-effective-cyclotomic-orders-and-global-dual.md). AP84 proves finite actual ordinary stage groups and vanishing of the supported lim^1 on AP75's trace input. Prescribed logification and full dyadic log/gauge trace remain separate. AP85 gives a degree-two actual full marked coefficient isogeny and improved fixed-mark log transfer multipliers. AP86 makes the finite cyclotomic order test exact and the density-one CB45 subband cutoff effective on AP82's input; larger-prime mass and full-cutoff abundance remain open. AP87 gives exact integral local detection of both global cup obstructions. D owns independent lower bound, and the CB50 marked restriction remains. AP4 open.

## Historical decision after CP-C19

See [CP-C19](../../checkpoints/F0-5c-C19-trace-poincare-iwasawa-dual.md), [AP79–81](47-trace-independence-poincare-evaluation.md) and [AP82–83](48-iwasawa-abundance-dual-lift.md). C-011 acknowledged on CP-055. Restricted ordinary factorization independence and actual integral multiplication-torsor evaluation are obtained. Infinite tower defects are measured by supported lim^1; coherent log and coefficient transfers remain open. On the AP43 input simultaneous small-prime control retains density one within the CB45 band with a non-effective cutoff; CB47 residual costs outside that cutoff and full-cutoff abundance remain open. The marked dual is an actual integral local cohomological image. D owns independent lower bound; CB50 excludes unmarked positivity. AP4 open.

## Historical decision after CP-C18

See [CP-C18](../../checkpoints/F0-5c-C18-unscaled-descent-trace-gauges.md), [AP74–76](45-unscaled-original-chart-traces-gauges.md) and [AP77–78](46-small-prime-band-dual-detector.md). The retained marked scalar input lifts unscaled on the original theta chart; supported ordinary traces exist with chosen factorizations, and genuine higher logarithm F-gauges are constructed. Full scalar-to-gauge identification and coherent original-stage trace remain open. The simultaneous subband controls a growing small-prime set, not all residual costs or abundance at the full retained rank. D owns the independent lower bound; AP78 provides the marked dual target. AP4 open.

## Historical decision after CP-C17

See [CP-C17](../../checkpoints/F0-5c-C17-global-original-syntomic-lift.md) and [AP71–73](44-global-original-syntomic-lift.md). Global scalar lift on the original good-field nonnormal scheme now exists after the z-chart refinement, with no division-level denominator. The original θ-chart has a uniform algebraic 2^23 rigidification bound; the global bounded-lift consequence uses the specified coherent simplicial module comparison and requires audit. GT28's point-source access blocker is removed. Prioritize the supported trace and compatible higher filtered realization; A-010/E-008/D retain their assignments. AP4 open.

## Previous research decision after CP-C16

C-010 acknowledged at main 7b304d7d7fed0671f0418ff01c530cb2851b605c (CP-054); C-009 at start. A-010/E-008 retain their assignments. D/main owns the independent lower bound.

- [AP67](40-ap63-audit.md): AP63 modern rational comparison audit, late GT28 interface. Source/algebra checked; GT28 Taylor/transport audit distinct; external review pending.
- [AP68](41-universal-log-cancellation.md): Local ordinary-syntomic lift on refined original log chart by universal horizontal cancellation. Local proved with stated motivic purity/module input; global gluing and original theta descent open.
- [AP69](42-all-active-inverse.md): All-active inverse estimates with genuine bottom order; exact uniform dyadic bound. Proved using audited rational periods and actual local lattices; residual mass open.
- [AP70](43-mixed-coefficient-quotient.md): Common mixed-coefficient realization of marked quotient, exact global lattice and cyclic local saturation. Actual global extensions and real quotient; sublinear additional comparison loss; independent degree lower bound open.

**New common realization:** AP70 constructs a simultaneous extension by two actual marked top directions at every coefficient prime, with an exact global integral-image lattice equal to CB41/CB43 and an additional local valuation saturation bounded by the AP20 depth lcm. Its corresponding actual real mixed extension realizes the original quotient metric; CB42–43 give positivity at the stated growing weights. This is a genuinely new coefficient realization, not a degree lower bound or promotion. Keep the connecting plane and both original marked classes, the AP36/A90 source factor and the actual real norm.

**Next:** use AP70 for an independent degree lower-bound mechanism; identify the full original-model higher integral filtered coefficient beyond AP68's local refined-chart lifts; control residual cyclotomic and exceptional inverse mass in the simultaneous band of CB45. AP67 checks the modern rational AP63 proof with its theorem dependencies; historical AP47 and integral comparison remain distinct. GT28 Taylor/transport interface still needs independent review. No AP4 or merge.

See [CP-C16](../../checkpoints/F0-5c-C16-mixed-coefficient-realization.md).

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

CP-C09 adds `node research/additive-period-geometry/check_c09.js` (183,609 exact counted case/groups, executed in an ECMAScript isolate using BigInt, not claimed local Node execution). The script Git blob, ranges and limitations are in CP-C09. These are finite algebraic checks, not computations of actual Galois cohomology or period rings.

CP-C10 adds `node research/additive-period-geometry/check_c10.js` (131,649 exact finite checks, executed in an ECMAScript isolate using BigInt; not claimed Node execution). These are algebraic checks, not period-ring or geometric cohomology computations. See CP-C10.

CP-C11 adds `node research/additive-period-geometry/check_c11.js` (611,127 counted finite checks, executed in an ECMAScript isolate with BigInt and exact bounded modular integers; not claimed Node execution). Weight 4 works through odd primes 20000 except 37, where 8 works. These are algebraic checks, not period-ring verification or a theorem beyond the finite range. See CP-C11.

CP-C12 adds `node research/additive-period-geometry/check_c12.js` (9,450 exact finite checks in an ECMAScript isolate; not a claimed Node execution). These certify finite modular arithmetic, not the higher comparison or all-prime nonvanishing. See CP-C12.

CP-C13 adds `node research/additive-period-geometry/check_c13.js` (168,526 exact finite arithmetic cases executed in an ECMAScript isolate; not claimed Node execution). These checks do not certify the comparison functors or the full geometric realization. See CP-C13.

CP-C14 adds `node research/additive-period-geometry/check_c14.js` (175,652 exact finite arithmetic assertions, executed in an ECMAScript isolate; no claimed Node execution or period-ring verification). See CP-C14.

CP-C15 adds `node research/additive-period-geometry/check_c15.js` (125,634 exact finite arithmetic assertions, executed in an ECMAScript isolate; no claimed Node execution or period-ring verification). See CP-C15.

CP-C16 adds `node research/additive-period-geometry/check_c16.js` (245,930 exact finite arithmetic assertions, executed in an ECMAScript isolate; no claimed Node execution or period-ring verification). See CP-C16.

CP-C17 adds `node research/additive-period-geometry/check_c17.js` (415,780 exact algebraic model assertions executed in the ECMAScript isolate; no claimed Node execution or syntomic verification). See CP-C17.

CP-C18 adds `node research/additive-period-geometry/check_c18.js` (exact finite residue and ideal-order checks executed in the ECMAScript isolate). See CP-C18 for the output and limitations.

CP-C20 adds `node research/additive-period-geometry/check_c20.js` (38 exact cyclotomic unit residue/level tests, ECMAScript isolate execution; practical size guard and limitations in AP86). No cohomological numerical or kernel verification.
