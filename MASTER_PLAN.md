# Master plan

**Research objective:** construct, prove and expose an intrinsic arithmetic comparison theory capable of explaining the announced targets. Work top-down from necessary theorems, but never use a target as a premise in its own foundational proof. Priorities describe research order, not claims of logical implication.

## P0 — Foundational proofs (highest priority)

| ID | Goal / subgoal | Status | Acceptance criterion |
| --- | --- | --- | --- |
| F0.1 | Audit the announcement and exact mathematical targets; fix normalization, quantifiers and effectivity | Initial catalogue; audit ongoing | Versioned target ledger; ambiguities, exceptions and input dependencies explicit |
| F0.2 | Construct a test category with compatible Frobenius lifts, Tate objects and integral divided jets | Elementary model proved | Definitions, morphisms, tensor laws and specialization checked |
| F0.3 | Prove integral descent compatibility across prime-power cyclotomic layers | Finite gluing theorem proved | Exact overlap and index at arbitrary finite thickness; reproducible tests |
| F0.4 | Formulate reduced logarithmic modifications, conductor and different | Divisor identity and jet-index calculation proved | Coordinate independence at the lattice level; tame and wild tower behavior |
| F0.5 | Construct an intrinsic comparison of actual arithmetic curve/jet objects | **OPEN — active** | Actual source/target and natural map defined; metrics not chosen to force conclusion |
| F0.5a | Calibrate comparison on marked projective lines and pointed curves | Two-sided qualitative stable cotangent comparison proved, including actual genus-zero difference height (Chs. 13–14); uniform effective constant open | Compare intrinsic heights across stable degeneration without target inequalities |
| F0.5b | Prove integral descent and nonvanishing of the global comparison | Canonical high-pole comparison integral on reduced models; formal reduction recovered geometrically; intrinsic stable cotangent metric and controlled ramified descent proved (Chs. 13–14); new arithmetic comparison open | Control cyclotomic overlaps and construct independent global target metric; handle nonreduced models via descent |
| F0.5c | Prove Archimedean estimate / positivity with sharp asymptotic coefficient | **Open, highest priority**; arithmetic quotient and prime interpolation constructed; full mixed first-layer lattice classified; number-field and higher-rank degree budgets exact (Chs. 18, 20, 23–24); independent lower slope missing | Uniform inequality with error $o(h)$ or $`\varepsilon h+C_\varepsilon`$ from independent geometric input |
| F0.5d | Prove effectivity of constants and exceptional sets | Bounded-degree stable reduction and effective uniform scale algorithm for supplied atlas/metric presentations (Chs. 14–15); explicit genus-zero/genus-one and hyperelliptic Weierstrass metric comparison (Chs. 14, 19, 25); general higher-genus constants and global sharp effectivity open | Computable parameters with explicit dependence; no circular use of assumed targets |
| F0.6 | Generalize to number fields, logarithmic curves, higher rank and pluriforms | Open | Normalization and ramification compatible; recover sharp Mordell, Vojta and Subspace target forms |
| F0.7 | Construct descent separating coefficient Frobenius from Galois realization | Finite ramified constructible descent and integral cochains; power-compatible Laurent and full-power formal Habiro finite étale categories recover arithmetic Galois category (Chs. 17, 21, 26–27); localized/full absolute realization open | Nonabelian finite Galois test cases and correct local/Archimedean realizations |
| F0.8 | Prove trace formula and positivity for actual L-functions | Local Artin factors, signed classical formula, restricted positivity, and bounded-support operator with finite negative-index bound and convergent certified lowest-eigenvalue bounds (Chs. 17, 22, 28); geometric trace and unrestricted positivity open | Identify the absolute geometric trace and prove the signed Weil form nonnegative for arbitrary support (not merely the restricted RS5 range) |

### Immediate proof programme for P0 (ordered by priority)

1. **F0.5c — independent global slope.** The lower quotient-slope bound of AD3 is still equivalent to sharp rational abc, and NF2 gives the normalized number-field analogue including the different. Prove an independent degree lower bound or relevant quotient-slope theorem, initially for rational triples. Neither a rank-one degree identity nor a lower bound for average slope in an enlarged rank suffices.
2. **F0.5c — genuinely restricted or coupled interpolation.** MJ3 classifies the entire mixed first-layer array of unrestricted integral additive polynomial lifts: even mixed coefficients are freely variable, and their nonzero transverse minimum is still $c/R$. Search for extra structural constraints from higher-layer compatibility, arithmetic Frobenius/Kummer descent, coupled additive defects across equations, or an independently prescribed absolute norm. Use NF4 to track local determinant gains and the full Plücker-height cost. The two parallel research routes below are separate and must retain their own proof obligations and review.
3. **F0.5c, F0.6 — intrinsic stable inequality.** Extend a successful rational theorem to bounded-degree fields, then to split everywhere-stable marked models. Chapters 13–14 give metric comparison and controlled descent, and Chapter 24 supplies the exact relaxed four-pointed quotient over all number fields. No implication from rational abc alone to the full moving-moduli GP theorem is asserted. Higher-rank slope and all-degree/effectivity variants require separate proofs.
4. **F0.5d — effectivity.** Explicit local constants now cover genus zero, genus one, and hyperelliptic curves distinguished at a Weierstrass point. Treat arbitrary distinguished points and nonhyperelliptic curves, or produce and execute the effective universal moduli chart procedure of Chapter 15. Global sharp effectivity depends on a new proof of GP.
5. **F0.7 — intrinsic absolute descent.** Chapters 26–27 recover the ordinary Galois category from power-compatible finite étale Laurent covers and normalized full-power finite étale formal Habiro objects. Establish the extension/compatibility of actual localized modification maps, compare twisted relative Habiro constructions, and recover the appropriate derived integral wild-inertia realization with refinement-compatible rational traces. A finite étale subcategory is not yet a full absolute theory.
6. **F0.8 — geometric trace and unrestricted positivity.** Chapter 28 gives convergent lower and upper finite-window certificates, including all cross terms. Implement the general matrix scheme if useful; prove a structural sign theorem for all window infima or construct an independently positive geometric pairing whose trace is the classical signed explicit formula. Computability at a fixed window and the verified restricted character example do not prove unrestricted positivity.

**Exit gate for P0:** an unconditional, noncircular comparison theorem with a proof, independent review, and a derivation of at least a nontrivial new arithmetic inequality. The full sharp and effective abc/Vojta targets are the next gates. The elementary F0 results are scaffolding, not fulfillment of this exit gate.

### Parallel research routes for F0.5c (open; contributions welcome)

These routes are independent investigations of the same GP bottleneck. They do not replace the acceptance criterion above. The existing arithmetic differential quotient and prime-dependent interpolation in Chapters 18 and 20 remain mandatory benchmarks. Contributors may claim a bounded subtask in the linked issues, coordinate in the topic branch/PR, or create a sub-branch from its reviewed head. Keep conjectural estimates visibly separate from proved identities.

- **F0.5c-A / S001 — Arithmetic Frobenius gluing and Kummer saturation.** Topic branch [`research/F0-5c-kummer-frobenius`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/research/F0-5c-kummer-frobenius), [issue #4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/4), [PR #6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/6). Stacked on [`research/F0-5c-positivity-strategies`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/research/F0-5c-positivity-strategies), [PR #3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/3); see its 500-route catalogue and Kummer saturation note. The saturated Kummer character lines have reduced-support-bounded degrees; an actual tuple-dependent cotangent contraction has truncated finite norm and exact mean character cancellation. Naive normalized powers introduce new ramification; strict additivity on infinite power orbits annihilates the comparison. **Next:** construct a comparison complex allowing coherent additive defects, identify its surviving weight-changing map, and prove an independent Archimedean norm estimate with arbitrarily small relative height loss. Bounded chain-map norms, carry identities, or arbitrary choices of arithmetic derivatives alone do not prove this.
- **F0.5c-B / S021 — Nonalgebraic formal leaves and adelic capacities.** Topic branch [`research/F0-5c-capacitary-leaves`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/research/F0-5c-capacitary-leaves), [issue #5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/5), [PR #7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/7); independent of route A. A common transcendental A-analytic formal germ on explicit six-root lemniscates has exact zero capacitary tangent degree; the logarithmic candidate fails A-analyticity. **Next:** construct a single nonalgebraic germ admitting several local rational-coordinate descriptions via proved functional identities; obtain actual meromorphic continuations and an independently controlled positive capacity gain in the dual-cotangent normalization, accounting for all finite and Archimedean losses. Applying Bost–Chambert-Loir only after its hypotheses are verified is the exit test for this route.

Both routes remain open, are not independently reviewed, and must be tested on four-pointed rational triples before any higher-genus or effective assertion. See the [repository workflow](WORKFLOW.md) for claiming tasks and review.

## P1 — Principal deductions and consistency checks

| ID | Goal | Dependencies / completion |
| --- | --- | --- |
| D1 | Rational, relative and all-degree abc; Szpiro | F0.5–6; derive every exponent, degree term and constant |
| D2 | Effective Roth, Ridout, Subspace and S-unit equations | F0.6; control exceptional relations and heights |
| D3 | Sharp Mordell, arithmetic BMY, height and Lang–Silverman | F0.5–6; identify disc, pluriform and determinant metrics |
| D4 | Vojta, effective Mordell/Faltings, Bombieri–Lang, Shafarevich | D1–3 as applicable; exceptions and quantitative moduli |
| D5 | ERH, Artin holomorphy, Dedekind quotient | F0.7–8; analytic continuation and all local factors |
| D6 | Effective Zilber–Pink, class groups, field counting, torsion, Galois images | Establish separate geometric/analytic inputs; avoid assuming a single arrow suffices |

P1 may proceed conditionally in parallel, explicitly isolated from P0. For every claim record a dependency path and whether the intended announced statement or an independently proved theorem is used.

## P2 — Consequences and exploratory applications

- A1: Skolem decidability and positivity; exact recurrence zero descriptions.
- A2: polynomial injections, packing and sparse polynomial values; four-term equations and sum-product. No known common derivation is assumed.
- A4: explicit Diophantine definition of the integers over the rationals. Replace the height argument, certify elliptic-curve constants, compile the polynomial and produce witnesses.

## P3 — Exposition and verification (ongoing)

Maintain the short guide and dependency diagrams; add examples, checked references and glossary; formalize decisive lemmas with pinned Lean/Mathlib versions when useful. Require independent proof review before promotion to accepted results. Record negative results and failed approaches if they sharpen the programme.

## Change log

- Initial plan: prioritized a global logarithmic jet comparison. Finite gluing and determinant minimization show that the naive comparison principle cannot be an independent proof of abc; P0 is refined accordingly. No major conjecture is marked proved.

- Checkpoint CP-001: proved arbitrary-positive-genus normalized marked discs at smooth good reduction and effective small-disc existence from explicit presentations; proved a uniform embedded complex subdisc. Continue with the intrinsic principal-part comparison, finite Gauss norms and stable degeneration. The reduced-conductor bound is still open.

- Checkpoint CP-002: the canonical high-pole principal-part map is a genuine nonvanishing comparison and has integral descent at good reduction, with a precise cohomological defect at other models. The finite Gauss argument completes the local transfer from disc scales to pluriform values. The marked-projective-line radius height is equivalent to ordinary height up to log 4. F0.5c is now sharply isolated as an independent global bound, not a local metric estimate.

- Checkpoint CP-003: proved integral high-pole stabilization at every proper flat model with geometrically connected reduced special fiber and a smooth section. In particular stable nodal reduction causes no high-pole principal-part index defect. Use the resulting canonical finite cotangent metric in the global comparison; reduced-conductor positivity and ramified metric descent remain open.

- Checkpoint CP-004: equal-characteristic-zero stabilization and normalized blowup of the maximal-minor ideal give regular normalized pole-band lifts across stable families. This yields a uniform upper bound for admissible disc cost by the cotangent metric on compact subsets, with model-dependent constants. The reverse metric comparison, descent to all moduli and the sharp conductor inequality for the cotangent height remain open.

- Checkpoint CP-005: an unconditional but weak explicit reduced-conductor bound for rational marked lines follows from established S-unit estimates, not the new geometry. Finite étale Galois descent separates coefficient Frobenius and Artin Frobenius; the local trace and regularized determinant calculation isolates the remaining prime-sum and global spectral problem. These are benchmarks, not a proof of Artin holomorphy or ERH.

- Checkpoint CP-006: recovered pointed curves and good marked reduction from the Laurent algebra conditions, proved the exact stable finite disc metric, the Wolpert cusp comparison and extension-independent stable degree. The qualitative two-sided comparison is now available. Focus P0 on the intrinsic global cotangent inequality; do not mistake the comparison for a conductor estimate.

- Checkpoint CP-007: explicit 3/5-level and marking-field descent preserves the conductor/discriminant budget up to a known additive constant; the actual genus-zero difference height is calibrated. Real quantifier elimination gives a terminating uniform chart-radius algorithm on supplied finite presentations. The next sharp estimate may be attempted on split everywhere-stable models. Universal atlas input and sharp effectivity are still open.

- Checkpoint CP-008: GP is the intrinsic stable cotangent target; it implies fixed-curve Vojta conditionally. A fixed algebraic rational family comparison to a smaller-degree line (even from a finite library) cannot have uniformly reduced finite-place pole distortion. The direct divided additive Frobenius defect retains contact depth and the elementary cyclotomic first derivative has full Archimedean height. Search for genuinely arithmetic prime-dependent comparisons or globally controlled cancellations instead.

- Checkpoint CP-009: ramified finite constructible descent recovers the inertia-invariant local factors; the signed classical explicit formula includes the gamma factors. A direct signed Weil-type criterion and a restricted-support lower bound are proved. The actual absolute geometric trace and unrestricted positivity remain open, separately from GP.

- Checkpoint CP-010: the triple-dependent arithmetic logarithmic differential has exactly reduced denominator, but its rank-one metrized quotient has degree $\log R-\log c-\log\eta+O(1)$ with effective subpower saturation factor. The desired lower slope bound is equivalent to sharp abc. Congruence-only additivity has an exact full-depth CRT index; independent rank growth does not improve the normalized loss. Seek interacting directions or independent arithmetic positivity.

- Checkpoint CP-011: uniform genus-one marked comparison with explicit upper error $2\pi+\log512$, via lattice packing, Laurent estimates, marked-value bounds and Koebe. The genus-zero comparison was already explicit. Work on explicit higher-genus constants and the independent global arithmetic estimate.

- Checkpoint CP-012: cyclotomic Taylor coefficients truncate the denominator depth exactly at order $p^r-1$. All one-variable integral cyclotomic lifts have a first logarithmic derivative of size at least $c/2$. Prime-separated higher jets give an actual nonzero reduced-denominator comparison with optimum unnormalized size $c/R$, but no independent Archimedean estimate. Seek a global norm/coupling that supplies the missing smallness.

- Checkpoint CP-013: exact wild integral inertia reduction via group cochains, a nonabelian mod-3 invariant test and Frobenius homotopy. Finite derived invariants fail splitting-field refinement invariance; actual continuous inertia cochains are intrinsic but can have nonzero rational higher cohomology. A global absolute realization must account for both distinctions.

- Checkpoint CP-014: for each bounded test-support interval the signed spectral form has a self-adjoint realization with compact resolvent and an explicit finite negative-index bound; sufficiently many zero polynomial moments force strict positivity. Certified failure is semidecidable. No full positivity, absolute trace or implementation of the witness search is claimed.

- Checkpoint CP-015: the complete mixed first-layer Taylor array has a diagonal variation lattice; the exact additive relation introduces no new cross-coefficient constraint in this truncation. Full and projected norm minima are explicit. The relaxed number-field quotient (including nonprincipal common factors) and simultaneous-relation Plücker determinant formula are proved; sharp abc-equivalent lower slope bounds remain open.

- Checkpoint CP-016: explicit uniform metric comparison on the hyperelliptic Weierstrass locus, with upper error $4\pi+\log(32\sqrt{2g+1})$; power-compatible finite étale covers of the Laurent-polynomial coefficient geometry have trivial geometric monodromy and recover the arithmetic Galois category. The general effective moduli problem, Habiro/full absolute realization and sharp global bounds remain open.

- Checkpoint CP-017: full-power normalized finite étale objects over the literal formal Habiro inverse limit descend to the constant fiber, by cyclotomic collapse, nilpotent lifting and the cocycle. Clipped Artin Fourier symbols yield convergent finite-matrix lower certificates for every fixed window; trial functions give upper certificates, and an exact odd-character example is verified. Localized descent, the geometric trace and global positivity remain open.

- Checkpoint CP-018: unrestricted higher-layer jet indices have an exact modular multiplication formula, recovering full depth in the large-rank limit. Ordinary Witt defects give coherent addition and Frobenius but retain full odd-prime depth and full normalized Archimedean height on balanced triples. Scalar globally bounded defects are rigid. These are constraints on a candidate theory, not a proof of the quotient slope.
