# Absolute shtukas: reverse engineering

**An attempt to reverse-engineer the absolute shtukas theory**

An independent research programme in arithmetic geometry. We work backwards from strong announced arithmetic inequalities and ask what geometric structures could explain them together. The objective is a theory with independently provable foundations, not a relabelling of its desired consequences.

![Research architecture: cyclotomic deformations and local logarithmic geometry feed a proposed global comparison; applications depend on its proof.](assets/architecture.svg)

## Why this problem?

Over a finite field, a shtuka is, roughly, a vector bundle together with a Frobenius identification away from specified modifications. Such objects encode powerful links between local arithmetic, geometry and global arithmetic. What could play a comparable role over the integers, incorporating all primes and the Archimedean place?

A December 2026 [announcement and statement-only release](references.md#motivation-and-statement-release) reports a candidate notion of absolute shtukas together with major arithmetic results. The release gives Lean formulations, not complete proofs. It is an important source of targets, not evidence that the present construction is the announced one. We assume intended statements only in explicitly conditional investigations. We neither assert that the announcement has been verified nor claim to reconstruct its unpublished definition.

## A small example

The integer $n$ has a cyclotomic deformation

$$[n]_q=1+q+\cdots+q^{n-1},\qquad [n]_1=n.$$

The identities

$$[mn]_q=[m]_q[n]_{q^m},\qquad [n]_q=\prod_{d\mid n,\ d>1}\Phi_d(q)$$

encode divisibility by means of divisors in a characteristic-zero polynomial ring. Prime powers correspond to successive cyclotomic layers. Local logarithmic geometry, in contrast, charges a prime only once. Reconciling those two viewpoints, while controlling the Archimedean metric, is a central question.

~~~mermaid
flowchart TD
    A["Integers and number fields"] --> B["Cyclotomic / Frobenius deformations"]
    A --> C["Adelic logarithmic geometry"]
    B --> D["Integral layer gluing and divided jets"]
    C --> E["Conductor, discriminant, metrics"]
    D --> F["Global comparison: OPEN"]
    E --> F
    F -. "arithmetic route" .-> G["abc, Vojta, effective heights"]
    F -. "additional cohomology needed" .-> H["Trace formulas and L-functions"]
    G -. "separate derivations needed" .-> I["Effective arithmetic and applications"]
~~~

The dashed arrows are research goals, not established implications of our construction.

## Start here

| Reader | Route |
| --- | --- |
| Curious mathematician | [Short guide](GUIDE.md) |
| Researcher | [Manuscript index](manuscript/README.md), then [the P0 comparison problem](manuscript/03-global-comparison.md) |
| Looking for applications | [Announced target catalogue](consequences/README.md), [additional consequences with proofs](new-consequences/README.md) |
| Contributor | [Master plan](MASTER_PLAN.md), [workflow](WORKFLOW.md), [agent instructions](AGENTS.md), [checkpoints](checkpoints/README.md) |
| Reproducing computations | [Exact checks](computations/README.md) |
| Checking a claim or citation | [Status ledger](manuscript/STATUS.md), [references](references.md) |

## Current mathematical status

- **Proved in the notes:** a cyclotomic modification category and Tate examples; exact divided-jet identities; an integral gluing theorem for thickened prime-power cyclotomic layers; the logarithmic different identity in towers; explicit normalized local discs on smooth pointed and marked curves of arbitrary positive genus; an intrinsic principal-part comparison, with no exceptional points in the high pole band and exact integral descent even on reduced nodal models; complex and non-Archimedean local pluriform estimates; a qualitative two-sided stable disc-to-cotangent comparison and controlled ramified descent; exact determinant minimization for rational adelic lattices.
- **A limitation proved, not merely suspected:** the initial bare adelic interpolation criterion for abc is equivalent to abc, as is a reduced-conductor bound for the optimal embedded-disc height of four-pointed projective lines. A genuine proof needs geometric constraints on the comparison, not just determinant identities or arbitrary metrics.
- **Conditional:** consequences of the announced intended inequalities, including effective height bounds, an application to greedy prime assignments, and a fixed-sextic height argument relevant to explicit Diophantine definitions.
- **Open:** the intrinsic global comparison/positivity theorem, an absolute descent category realizing nonabelian Galois representations, and a cohomological trace formula. A finite Galois descent test now realizes noncommuting Artin Frobenius separately from coefficient Frobenius, and gives the local Euler factors and a regularized determinant on the half-plane of absolute convergence of the higher-power terms. The ramified finite local system, classical signed global explicit formula, and a restricted-support positivity estimate are available in Chapter 17; an absolute geometric trace and unrestricted positivity are still absent. No major announced conjecture has been independently proved here.

See the [master plan](MASTER_PLAN.md) for proof priorities and acceptance tests. The notes are written to be audited; elementary results may be classical or consequences of known techniques, and no priority claim is made.

## Part I — The 41 announced Lean targets (Alpöge)

This is the original statement-release inventory, **not our list of additional consequences**. This conditional roadmap accounts for all 41 Lean statement files. It distinguishes direct geometric targets from consequences requiring stronger uniformity, further realizations, or independent arguments. It is not a list of proved theorems.

The strongest evidence for this direction is the match between specific invariants in the statements and our partial constructions:

- [Cyclotomic gluing and divided jets](manuscript/01-cyclotomic.md) (C1–C3) give actual integral test objects and exact overlap indices.
- [Logarithmic geometry](manuscript/02-logarithmic.md) (L1–L3) recovers the reduced conductor, triangular jet weight $s_N=N(N-1)/2$, and the discriminant/different term with its exact base-change defect.
- [Normalized marked discs](manuscript/06-marked-discs.md) (M1–M3) reproduce the local Laurent-series and leading-coefficient fingerprints of the sharp Mordell statement.
- [Principal parts](manuscript/07-principal-parts.md) (J1–J4) give a canonical high-pole comparison, with no generic exceptional points, and determinant line $(T_PC)^{\otimes\sum_{k=a}^b k}$. Its integral defect is a torsion-cohomology length, and vanishes on the reduced connected models of I2; see the [manuscript status ledger](manuscript/STATUS.md) for subsequent refinements. The all-place estimates now transfer a global disc-scale bound to logarithmic pluriform coefficient bounds with a fixed Archimedean error.
- [The radius benchmark](manuscript/08-radius-benchmark.md) (R1) identifies optimal embedded-disc height on a four-pointed line with cross-ratio height up to $\log4$. Its reduced-conductor bound is equivalent to abc. At a single bad prime the local radius loss can grow with arbitrary contact depth.

The critical missing step, **F0.5c**, is a genuinely independent global estimate: a lower bound for the product of intrinsic disc radii, or an equivalent geometric determinant comparison with controlled finite defects and Archimedean loss. The local comparison of J3 uses norms induced by the same disc on both sides; it does not supply this estimate. In the graded cotangent jet model $J_N=\bigoplus_{j=0}^{N-1} L^{\otimes j}$, the determinant degree is $s_N\widehat{\deg} L$. Bounding it by $s_N(N_D^{(1)}+d+\varepsilon h_A+C)$ would yield the desired height inequality after division by $s_N$. Both G2 and R1 warn against assuming the global inequality in disguise.

### A. Principal geometric and approximation targets (12 files)

These are the most natural tests of F0.5–6, including extensions to families, fields, higher rank and higher-dimensional logarithmic geometry.

| Lean file(s) | Conditional proof mechanism and remaining input |
| --- | --- |
| AbcInequalityRationals | For $x=a/c$, height is $\log c$ and the reduced boundary count is $\log\operatorname{rad}(abc)$ (L1, R1). The sharp global comparison gives abc; quantitative F0.5d must recover the specified explicit constant. |
| AbcInequalityFields; AbcInequalityRelative | Apply comparison over number fields, using L3 to track reduced boundary plus different. Uniform control of wild ramification, relative degree and base-field complexity must yield the fixed-degree, relative and all-degree bounds with their stated slopes and logarithmic degree errors. |
| SzpiroConjecture; SzpiroConjectureSharp | Transfer abc to elliptic curves via $c_4^3-c_6^2=1728\Delta$ or the Legendre parameter after bounded base change. Power savings, minimal models and local reduction computations must give the $6+\varepsilon$ slope and sharper $j$, naive/Faltings height and Tamagawa estimates. |
| SharpMordellConjecture | Closest local match: identify intrinsic disc-scale height with the moduli $\psi$-class height; extend M1–M3 and J1–J4 through stable degeneration and descent; bound global scale by $(1+\varepsilon)$ times the specified conductor. Uniform families, height comparisons, auxiliary inequalities and constants remain open. |
| VojtaConjecture | Extend comparison from curves to logarithmic cotangent/pluriform data in arbitrary dimension: $h_{K_X+D}\le N_D^{(1)}+d+\varepsilon h_A+C$ off a proper closed locus. The Lean target additionally requires controlled equations for that locus, height moduli, explicit constants and an all-degree variant. |
| BogomolovMiyaokaYau | Compare determinant bundles of relative one- and two-pluriforms of stable arithmetic curves. Arithmetic intersection/Noether identities and analysis of nodal thickness and reduction types must produce the specified $\kappa,\delta,\nu,\tau$ bounds and auxiliary section, rank, fibre and model identities. |
| HeightConjecture | Use invariant top forms and stable Néron/semiabelian lattices as determinant objects. A dimension-dependent comparison should bound stable height by $(g/2+\varepsilon)$ times conductor plus discriminant. Base-change stability, models and sharpness examples require proof. |
| EffectiveSubspace | Construct higher-rank comparison for independently chosen local frames of linear forms. An excessively small normalized product must force an actual rational exceptional relation of bounded height. Nonvanishing, degeneration and the explicit threshold are new obligations. |
| EffectiveRoth; EffectiveRidout | Specialize approximation comparison to two-dimensional linear forms, first at infinity and then with finite-place frames. Derive the $2+\varepsilon$ exponent, bound exceptional directions, track coefficient heights and prime sets, and calibrate the specified thresholds. |

### B. Expected deductions from a sufficiently strong, effective geometric theory (14 files)

These are downstream of the height/comparison programme, often with additional uniformity or moduli results. The proposed reductions are not established implications of the current construction.

| Lean file(s) | Conditional proof mechanism and remaining input |
| --- | --- |
| EffectiveMordell; MordellPlaneCurves; EffectiveMordellSharp | On genus-$\ge2$ curves the canonical divisor is ample. Effective Vojta with empty boundary, small height error and controlled finite exceptions gives a height bound; Northcott gives finite enumeration. Compare plane/superelliptic coordinate heights to canonical height effectively. Logarithmic boundaries handle Siegel; all-degree forms require field-uniform comparison. |
| UniformMordellCount; UniformMordellCountSharp | Apply uniform height/exceptional-locus control on moduli and fibre powers (or quantitative uniform Mordell–Lang). Height bounds depending on each curve's height are not uniform point counts. The sharp file also requires bounded-complexity models for curves with sufficiently many points. |
| EffectiveShafarevich; ShafarevichVarieties | Interpret good reduction outside a finite set as a reduced boundary condition in moduli/determinant comparison. Bound moduli heights, descend to small equations, then enumerate. Higher dimensions require uniform birational models, auxiliary extension degrees and counts for the specified hypersurface/general-type/rigid classes. |
| BombieriLangConjecture; BombieriLangHeights; BombieriLangHypersurface; UniformBombieriLang | Bigness of the canonical/log-canonical divisor lets higher-dimensional Vojta bound heights off an exceptional locus. Effective log-pluriform generation, stratification, complexity and uniformity are needed for bounded-height, hypersurface, count and algorithmic statements. Hyperbolic finiteness requires control of exceptional strata. |
| EffectiveFaltings; EffectiveFaltingsCosets | Combine comparison on subvarieties of abelian varieties with invariant logarithmic differentials, stabilizer quotients and effective exceptional-locus induction. Obtain height bounds off positive-dimensional cosets and effective equations/lists of those cosets, controlling addition laws and complexity. Qualitative Mordell–Lang is not enough. |
| LangSilvermanConjecture | Develop a polarization-compatible comparison relating canonical heights of generating points to bad reduction and Faltings/model heights. Lower bounds for non-torsion heights, regulator inequalities and lattice counting are required. The upper stable-height bound in HeightConjecture does not alone give this reverse inequality. |

### C. Analytic extension of the theory (3 files)

The scalar coefficient Frobenius of C1 cannot itself realize noncommuting Galois Frobenius elements. [F0.7–F0.8](manuscript/04-realizations.md) require new descent/realization and cohomology constructions.

| Lean file(s) | Conditional proof mechanism and remaining input |
| --- | --- |
| ExtendedRiemannHypothesis | Identify a cohomological trace or divided-jet/Stepanov construction with the actual Dedekind zeta function, including finite primes, infinity and the pole at $1$. Weil-type positivity or an equivalent zero-location argument would give the entire pole-removed function and critical-line condition. Arithmetic height positivity alone does not imply ERH. |
| ArtinHolomorphy | Construct nonabelian Galois realizations and a trace/determinant theory identifying the actual inertia-invariant Euler factors. Prove cancellation of possible poles (or absence of pole-producing cohomology) for every nontrivial irreducible representation. |
| DedekindConjecture | Both assertions are announced and follow conditionally from Artin holomorphy; see [the detailed proof](consequences/announced-implications.md). For $L/K$, the permutation module contains the constants once; its complement gives the entire quotient. For the compositum, work over $K\cap M$ in a common Galois closure with group $G$ and subgroups $H,J$ fixing $K,M$. In $\mathbb C[G/(H\cap J)]$, the pullbacks of $\mathbb C[G/H]$ and $\mathbb C[G/J]$ intersect exactly in the constants since $\langle H,J\rangle=G$. Their sum has an invariant complement with no trivial summand; by Artin formalism its L-function is $\zeta_{KM}\zeta_{K\cap M}/(\zeta_K\zeta_M)$. |

### D. Further geometric and Galois modules required (5 files)

| Lean file(s) | Conditional route and missing bridge |
| --- | --- |
| ZilberPinkConjecture; ZilberPinkHeights | A Shimura/mixed-Shimura realization might connect the height theory with special subvariety complexity. It must also supply effective period/functional-transcendence and unlikely-intersection arguments, bounds for optimal subvarieties, and uniform projective models. No such deduction from the current comparison is known here. |
| ClassGroupsAndFields | Descent with quantitative bounds on finite étale arithmetic covers might control ramification, discriminant multiplicities and field counts. Class field theory connects class-group torsion to unramified abelian extensions. Subpower counts and Malle upper exponents require independent quantitative results; neither L3 nor ERH alone supplies them. |
| TorsionConjecture | Use level structures in abelian moduli and uniform constraints on integral/Galois realizations to bound torsion in dimension and field degree. The CM-field part is stronger than ordinary rational torsion boundedness and needs its own argument. A non-torsion height gap does not bound torsion. |
| SerreUniformityQuestion | Apply nonabelian descent and effective uniform arithmetic geometry to modular curves with prescribed mod-$p$ image, excluding non-CM points in exceptional subgroup cases for large $p$. Uniformity in the varying level and precise degree/discriminant and rational thresholds are essential new inputs. |

### E. Discrete and algorithmic consequences to investigate (7 files)

| Lean file(s) | Conditional route and missing bridge |
| --- | --- |
| FourTermEquation | Apply explicit height comparison on diagonal power hypersurfaces away from pairwise cancellation loci. The special range $N\ge7$, $N\ne8$ and a bound uniform in $N$ require geometric control of the exceptional locus, not merely general-type non-density. |
| FueterPolyaConjecture; FueterPolyaExplicit | An alternative derivation of the already announced eventual odd-power injectivity from FourTermEquation is as follows. Over $\mathbb Q$: a collision $x^n+3y^n=u^n+3v^n$ gives four terms with fixed coefficients. In the noncancelling case the asserted bound gives $n h(x:y:u:v)\le C$ for an absolute $C$; for $n>C/\log2$, any nonzero rational projective tuple has height zero, so primitive entries are $0,\pm1$, where injectivity is immediate. A nonzero pairwise cancellation either gives equality of matching coordinates or would require $3$ to be an $n$-th power in $\mathbb Q$; cancellation of two zero terms reduces to the remaining pair. This yields eventual injectivity, **not** the specified explicit cutoffs. The result is already part of the announcement; see the full [internal dependency proofs](consequences/announced-implications.md). Integer pairing claims have partial reductions via polynomial-value sparsity and degree-two sector rigidity; quadratic classification and exclusion of integer/rational bijections need separate arguments. |
| SkolemProblem | Express recurrence terms as exponential polynomials over a splitting field. An effective Subspace/zero estimate with controlled moving polynomial coefficients, after splitting into residue classes modulo the root-of-unity period, could bound nonidentically-zero class zeros; identically-zero classes and finite search give the algorithm and periodic zero description. General repeated roots and the explicit cutoff are not covered by the present S-unit deduction. |
| SkolemPositivity | Combine effective lower bounds for dominant exponential-polynomial terms with algebraic descriptions of phase tori and exact sign analysis. Critical near-zero phases, subdominant errors and repeated roots require control for the specified recurrence classes. Zero decidability alone does not imply positivity or ultimate positivity. |
| ErdosSzemeredi | Effective bounds on nondegenerate additive/multiplicative relations from a sufficiently strong Subspace theory might bound collisions, followed by a combinatorial incidence/energy argument. Near-quadratic and higher-fold exponents with uniform field-degree constants have not been derived. |
| PolynomialValues | Uniform arithmetic/geometric control of lattice points and repeated values of bounded-below binary polynomials is needed for the $O(N/\sqrt{\log N})$ distinct-value bound. An additional degree/sector counting argument is needed for packing polynomials. Sparsity itself would rule out a rational polynomial mapping $\mathbb Z^2$ onto $\mathbb N$, since that would produce $\lfloor N\rfloor+1$ distinct values up to $N$. No derivation of the sparsity theorem from F0.5 is established. |

**Reading the roadmap.** A + B are the main height-theoretic targets; C requires a distinct analytic extension; D + E are research directions with varying degrees of supporting evidence, not promised corollaries. All 41 files are accounted for. The displayed mechanisms concern the intended mathematical assertions: proving the full Lean conjunctions would also require their auxiliary claims, exact quantifiers and numerical constants, and a Lean kernel check. The [target catalogue](consequences/README.md) records the inventory; the [status ledger](manuscript/STATUS.md) remains authoritative for what has actually been proved. None of the 41 major target files is claimed independently established by the current candidate.

## Part II — Alternative derivations within Alpöge's announced list

The Dedekind quotient and compositum quotient, and eventual odd-power injectivity of $x^N+3y^N$ over $\mathbb Q$, were **already explicitly announced**. The deductions in Part I show dependencies rather than new conclusions. The complete mathematical arguments, including ramified Euler factors, non-Galois composita and all zero/cancellation cases, are in [announced implications](consequences/announced-implications.md).

## Part III — Further conditional consequences outside the 41-file announcement

The [proof directory](new-consequences/README.md) separates **research provenance** from proof status. A result absent from Alpöge's statement bundle is not necessarily new to mathematics. The following classification reflects a targeted literature audit, not a proof of priority.

### III.A. Consequences developed in this project — candidates for original contributions

We derived the following three results from the specific quantitative forms in the release, rather than obtaining their exact formulations by invoking a published implication. Classical ingredients and overlapping prior results are credited below. We have not established that these precise conditional deductions are unprecedented in the literature; they are candidates for novelty, not certified priority claims.

| ID | Project-developed result | Importance | What the project adds |
| --- | --- | ---: | --- |
| NC1 | [Effective arbitrary-length S-unit equations](new-consequences/effective-toric-mordell-lang.md) | 9/10 | A finite recursive algorithm from the released bounded-height exceptional relation, for any number field, finite prime set and number of terms. Qualitative finiteness and the exceptional-subspace induction are classical. |
| NC2 | [Effective toric Mordell–Lang and fixed-base exponential Diophantine equations](new-consequences/effective-toric-mordell-lang.md) | 9/10 | From NC1, compute the actual finite union of subgroup cosets, including exponent lattices via Smith normal form, rather than only proving its existence. The qualitative toric theorem is classical. |
| NC4 | [Explicit binomial polynomial injections over number fields](new-consequences/polynomial-injections.md) | 8/10 | For bounded field degree and discriminant, compute a common prime threshold such that every prime exponent above it gives the injection $X^N+5Y^N$. The conditional **existence** of polynomial injections over all number fields was already proved by Poonen (2010), and the rational binomial case was noted by Cornelissen (1999). Our candidate contribution is the particular effective, uniform binomial strengthening. |

### III.B. Consequences already known in the literature

These ten consequences are not claimed as our discoveries. Some are given fresh elementary proofs with the release's explicit constants; others use the cited published theorems.

| ID | Known consequence | Importance | Prior work / conditional route |
| --- | --- | ---: | --- |
| NC3a | Effective Fermat–Catalan finiteness | 9/10 | Classical consequence of abc; we substitute the announced constant to give an explicit symbolic search bound. |
| NC3b | Effective weak Hall | 8/10 | Classical abc implication; explicit constant calculated here. |
| NC3c | Effective Pillai | 8/10 | Classical abc implication; see Waldschmidt; explicit bound calculated here. |
| NC5 | Logarithmically many non-Wieferich primes | 8/10 | Silverman (1988), via abc; a direct proof is included. |
| NC6 | Artin primitive roots, uniform counts, least prime and bounded gaps | 10/10 | ERH via Hooley, Fan–Pollack and Pollack. |
| NC7 | Polynomial Morton–Silverman uniform boundedness and dynamical Lang | 9/10 | Vojta gives generalized abc; Looper's theorem for fixed fields. |
| NC8 | Squarefree values and almost one distinct quadratic field per input | 9/10 | abc via Granville and Poonen. |
| NC9 | Algebraic model checking of linear and affine dynamics | 8/10 | Luca–Ouaknine–Worrell (2022), Theorem 7; we spell out the encoding into the released integer Skolem zero-set algorithm. |
| NC11 | Critical-strip RH for finite-image Artin L-functions | 9/10 | Standard Artin formalism from ERH and Artin holomorphy. |
| NC12 | Eventual primitive prime divisors in polynomial orbits | 8/10 | Number-field abc via Gratton–Nguyen–Tucker. |

### III.C. Known implication in recent literature, pending audit

**Hilbert's tenth problem over every quadratic number field (NC10, 10/10):** [precise reduction and caveat](new-consequences/hilbert-tenth-quadratic.md). This is an implication stated in the November 2026 Pasten–Vidaux preprint, not our discovery. Its recent Diophantine-definability inputs have not been independently audited by this project.

**Summary:** three project-developed conditional deductions (NC1, NC2 and the specific strengthening NC4), ten known literature implications, and one provisional literature implication. The distinction concerns provenance, not proof strength: all depend on the indicated announced hypotheses, and the proof notes have not received independent review or Lean kernel verification. The scores measure mathematical importance. The [status ledger](manuscript/STATUS.md) governs the current foundational work.

## Collaboration and license

We welcome rigorous corrections, counterexamples and independently checked proofs. Read [WORKFLOW.md](WORKFLOW.md) before opening a pull request. Original repository material is licensed under [Creative Commons Attribution 4.0 International](LICENSE). Third-party works and linked statement files retain their own licenses; they are not redistributed here.

**Latest foundation:** [Chapter 13](manuscript/13-intrinsic-disc-metric.md) proves the qualitative two-sided comparison with the stable cotangent metric, including potential stable descent. The sharp global cotangent-degree estimate and the independent analytic trace theorem remain open.

[Controlled stable reduction](manuscript/14-controlled-descent.md) now gives a bounded-degree extension and an explicit additive bound for its conductor/discriminant cost. [Effective charts](manuscript/15-effective-charts.md) gives a terminating scale-bound algorithm given finite algebraic presentations. Neither supplies the missing global positivity theorem.

**Central open problem:** [Chapter 16](manuscript/16-global-cornerstone.md) identifies the sharp arithmetic stable cotangent degree inequality (GP) and proves a limitation of fixed algebraic comparisons. Its implication to curve Vojta is conditional. Exact local Frobenius tests and the metric comparison do not prove GP.

**Analytic foundation:** [Chapter 17](manuscript/17-ramified-spectral.md) extends the finite Galois test through ramification, derives the classical signed explicit formula and proves a support-dependent positivity bound. This uses known Brauer–Hecke meromorphy and does not prove Artin holomorphy or ERH. The proposed absolute cohomological realization and unrestricted positivity remain open.

**Arithmetic base differential test:** [Chapter 18](manuscript/18-arithmetic-differential-lattice.md) constructs a Pasten-style logarithmic differential quotient with a precise Arakelov degree identity, and computes the exact cost of relaxing additivity to a congruence. This identifies the missing lower slope bound; it does not prove it.

[Explicit elliptic metrics](manuscript/19-effective-elliptic-metrics.md) give the genus-one disc–cotangent upper comparison error $2\pi+\log512$ for any number of omitted marks, independent of degeneration. This is a local comparison, not a sharp conductor estimate.

[Prime-dependent cyclotomic jets](manuscript/20-prime-dependent-jets.md) exhibit exact truncation at Taylor order $p^r-1$ and construct an additive multivariable lift with optimal reduced-denominator cancellation. The remaining Archimedean size is exactly the sharp abc benchmark; no independent smallness theorem is known here.

[Integral wild inertia](manuscript/21-integral-inertia.md) gives exact reduction sequences and a cochain-level Frobenius action. It proves that finite derived invariants are not invariant under refining a splitting field; continuous inertia cochains solve that local dependence but require a separate rational trace comparison.

[Bounded-support spectral reduction](manuscript/22-effective-spectral-reduction.md) gives a self-adjoint operator with compact resolvent for the classical signed explicit form, an effective bound on its possible negative subspaces, and a certified-failure semidecision algorithm. Unrestricted positivity and a geometric trace remain open.
