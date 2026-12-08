# Absolute shtukas: reverse engineering

**An attempt to reverse-engineer the absolute shtukas theory**

An independent research programme in arithmetic geometry. We work backwards from strong announced arithmetic inequalities and ask what geometric structures could explain them together. The objective is a theory with independently provable foundations, not a relabelling of its desired consequences.

![Research architecture: cyclotomic deformations and local logarithmic geometry feed a proposed global comparison; applications depend on its proof.](assets/architecture.svg)

## Why this problem?

Over a finite field, a shtuka is, roughly, a vector bundle together with a Frobenius identification away from specified modifications. Such objects encode powerful links between local arithmetic, geometry and global arithmetic. What could play a comparable role over the integers, incorporating all primes and the Archimedean place?

A December 2026 [announcement and statement-only release](references.md#motivation-and-statement-release) reports a candidate notion of absolute shtukas together with major arithmetic results. The release gives Lean formulations, not complete proofs. It is an important source of targets, not evidence that the present construction is the announced one. We assume intended statements only in explicitly conditional investigations. We neither assert that the announcement has been verified nor claim to reconstruct its unpublished definition.

## Intellectual origins and attribution

This programme is a synthesis of existing mathematics, not an invention of its constituent theories. We are particularly indebted to **Peter Scholze and his collaborators** for the cyclotomic/Frobenius architecture, and to **Levent Alpöge** for the announced targets that motivate our reverse engineering. The principal intellectual antecedents and actual mathematical inputs are:

| Foundation | Credit and role in this programme |
| --- | --- |
| [Shtukas and arithmetic Frobenius](references.md#shtukas-and-arithmetic-frobenius) | Vladimir Drinfeld introduced shtukas in the function-field setting; Laurent and Vincent Lafforgue developed their role in Langlands. Robert Kottwitz constructed a number-field analogue of generic shtukas, discussed by Scholze. Laurent Fargues, Jean-Marc Fontaine and Scholze developed the mixed-characteristic geometric and local-shtuka precedents. |
| [Cyclotomic and Habiro geometry](references.md#background) | Kazuo Habiro introduced the cyclotomic completion. Scholze's 2017 work on canonical q-deformations and his 2025 Habiro Cohomology course articulate the all-roots-of-unity, prime-independent cohomological direction. Stavros Garoufalidis, Scholze, Campbell Wheeler and Don Zagier construct the Frobenius-twisted Habiro ring of a number field; Ferdinand Wagner develops relative Habiro and q-Hodge/Witt constructions. These are especially close antecedents, not results originating in this repository. |
| [Prismatic and absolute geometry](references.md#shtukas-and-arithmetic-frobenius) | Bhargav Bhatt, Matthew Morrow and Scholze supply the integral p-adic comparison and q-de Rham background, and Bhatt–Scholze the prismatic theory. James Borger's Lambda-ring geometry is an important related approach using compatible Frobenius lifts. We do not identify our test category with any of these theories. |
| [Arithmetic degrees, slopes and logarithmic geometry](references.md#arakelov-slopes-and-diophantine-geometry) | Suren Arakelov, Gerd Faltings, Henri Gillet and Christophe Soulé established arithmetic intersection theory; Jean-Benoît Bost and collaborators developed the arithmetic slope and capacitary methods. Logarithmic geometry originates with Fontaine–Illusie and Kazuya Kato. Paul Vojta's analogy with Nevanlinna theory and the abc conjecture of David Masser and Joseph Oesterlé motivate our global degree target. |
| [Arithmetic derivatives](references.md#arithmetic-logarithmic-derivatives) | Hector Pasten's relation-specific Leibniz derivatives and their connection with abc directly underlie our arithmetic differential-lattice approach. Alexandru Buium's arithmetic differential calculus is a distinct precedent; the work of R. Laniewski and K. Müller must also be considered when assessing the exact Wronskian calculations. |
| [Stable curves, analytic discs and metrics](references.md#intrinsic-stable-disc-metrics) | Pierre Deligne, David Mumford and Finn Knudsen supply stable reduction and moduli; John Tate, Vladimir Berkovich, Matthew Baker, Sam Payne and Joseph Rabinoff supply non-Archimedean analytic foundations; Scott Wolpert, Gerard Freixas i Montplet and Siarhei Finski supply the cusp and degeneration background. Bost and Antoine Chambert-Loir provide the adelic analytic/capacity comparison framework. |
| [Trace and spectral geometry](references.md#cohomological-and-spectral-programmes) | Emil Artin, Richard Brauer and Erich Hecke underlie the classical Galois L-functions; André Weil, Alexander Grothendieck and Deligne the function-field cohomological model. Christopher Deninger, Alain Connes and Caterina Consani are major precedents for arithmetic cohomology and spectral trace programmes. Sergei Stepanov's auxiliary-polynomial method motivates a separate line of investigation. |

Our test objects, exact lattice calculations, metric comparisons, obstruction theorems and spectral certificates are worked out in the [manuscript](manuscript/README.md). Many are elementary consequences, adaptations or independently derived proofs of known mathematical mechanisms. **The proposed synthesis and its missing global comparison/trace theorems are the research objective.** Neither a completed absolute-shtuka theory, a recovery of Alpöge's unpublished proofs, nor priority over the cited literature is claimed.

See the [bibliography](references.md) and the attribution notes at the relevant constructions in the manuscript for the precise distinction between a theorem used as an input, an adaptation, a conceptual precedent, and an open conjectural connection. The [additional consequences](new-consequences/README.md) separately credit earlier conditional implications and distinguish project-developed deductions whose priority remains unverified.

## A small example

The classical Gaussian q-integer (see [Scholze, §1, and the q-calculus references](references.md#cyclotomic-and-q-calculus-precedents)) deforms the integer $n$ as follows:

```math
[n]_q=1+q+\cdots+q^{n-1},\qquad [n]_1=n.
```

The identities

```math
[mn]_q=[m]_q[n]_{q^m},\qquad [n]_q=\prod_{d\mid n,\ d>1}\Phi_d(q)
```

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
| Researcher | [Manuscript index](manuscript/README.md), then [the global cornerstone](manuscript/16-global-cornerstone.md) |
| Looking for applications | [Announced target catalogue](consequences/README.md), [additional consequences with proofs](new-consequences/README.md) |
| Contributor | [Master plan](MASTER_PLAN.md), [workflow](WORKFLOW.md), [agent instructions](AGENTS.md), [checkpoints](checkpoints/README.md) |
| Reproducing computations | [Exact checks](computations/README.md) |
| Checking a claim or citation | [Status ledger](manuscript/STATUS.md), [references](references.md) |

## Exploratory subproject — additive-period geometry (F0.5c-C)

[**Additive-period geometry and arithmetic Milnor–Wood**](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry) is a dedicated research subproject, currently maintained on a separate branch. It investigates whether additive relations carry coupled Kummer–Steinberg and polylogarithmic period objects with compatible local realizations, an arithmetic logarithmic connection, and an independently norm-controlled weight-changing comparison. Habiro cohomology may be one realization of this proposed geometry; that is a hypothesis, not an identification with the announced absolute shtukas.

The initial work establishes local logarithmic flow estimates and obstructions to their globalization, together with a conditional Legendre Hodge-slope reduction. In particular, known exceptional abc triples rule out globalizing the exact local budgets without additional arithmetic loss; the viable target is an independently proved error of order $\varepsilon h+C_\varepsilon$ for each $\varepsilon>0$. No global arithmetic comparison or new positivity theorem has been obtained.

The subproject complements, rather than replaces, the Kummer–Frobenius and capacitary routes. See its [mathematical audit](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry/AUDIT.md), [corrected research specification](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry/HANDOFF.md), [issue #8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8) and [PR #9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/9). Keep conjectural developments on the topic branch until reviewed; integration of the subfolder into main requires a separate decision.

## Current mathematical status

**The arithmetic cornerstone (F0.5c) is open.** For the distinguished cotangent line of a stable marked curve, equipped with the finite model metric and the Archimedean cusp metric, the target is

```math
h_\psi^{\mathrm{st}}\le(1+\varepsilon)(r_K+d_K)+C_{g,n,D,\varepsilon}.
```

Here $`r_K`$ counts each prime of bad marked reduction once, $`d_K`$ is the normalized logarithmic discriminant, and the degree of the ground field is bounded by $D$. This statement contains sharp abc in the four-pointed rational case and would imply the curve case of Vojta. See [the precise target](manuscript/16-global-cornerstone.md). Its proof does not follow from the local comparisons.

- **Arithmetic differential and prime-dependent interpolation:** [Chapter 18](manuscript/18-arithmetic-differential-lattice.md) constructs a Pasten-style logarithmic quotient with exact degree $\log R-\log c-\log\eta+O(1)$, where $R=\mathop{\mathrm{rad}}(abc)$ and $\eta$ is effectively subpower. [Chapter 20](manuscript/20-prime-dependent-jets.md) proves exact cyclotomic denominator truncation at Taylor order $p^r-1$, constructs actual additive prime-separated lifts, and obtains exact cancellation to the reduced denominator $1/R$. [Chapter 23](manuscript/23-coupled-jet-lattice.md) classifies even the full mixed first-layer array and proves that its unrestricted integral syzygies leave all mixed coefficients free. [Chapter 24](manuscript/24-number-field-quotients.md) extends the relaxed quotient degree to all number fields and gives a higher-rank Plücker budget. [Chapter 29](manuscript/29-higher-layers-and-defects.md) computes higher-layer determinant costs and shows the large-rank unrestricted model recovers full depth; ordinary Witt and scalar coherent defects satisfy exact rigidity/size constraints. [Chapter 30](manuscript/30-kummer-codifferent-slopes.md) proves nonnegative minimum quotient slopes of the trace codifferent of a Kummer source with fixed mean-square orbit metric. [Chapter 34](manuscript/34-trace-norm-obstruction.md) strengthens this to arbitrary finite étale algebras and computes the exact optimal linear comparison norm. A genuinely independent small comparison onto the arithmetic differential quotient remains missing. Fixed rational maps, unconstrained determinant optimization and independent congruence repetitions have proved obstructions. [Chapter 38](manuscript/38-cartier-primitive-obstruction.md) gives a general Cartier test obstructing A-analyticity of logarithmic primitives; the independent capacity route still needs a net global gain.
- **Geometric comparison and descent:** [Chapters 6–10](manuscript/06-marked-discs.md) construct normalized marked discs, intrinsic high-pole comparisons and integral stabilization on reduced nodal models. [Chapters 13–14](manuscript/13-intrinsic-disc-metric.md) establish the qualitative stable cotangent comparison and controlled ramified descent. [Chapter 19](manuscript/19-effective-elliptic-metrics.md) makes the upper comparison error explicit in genus one: $2\pi+\log512$, uniformly in the marks. [Chapter 25](manuscript/25-hyperelliptic-metrics.md) extends explicit comparison to the hyperelliptic Weierstrass locus in arbitrary positive genus with upper error $4\pi+\log(32\sqrt{2g+1})$. [Chapter 31](manuscript/31-effective-pluriform-mass.md) supplies a general effective algebraic-chart metric comparison via cubic differential mass, avoiding evaluation of the Wolpert metric. [Chapter 36](manuscript/36-hyperelliptic-branch-transfer.md) identifies the stable cotangent degree at a hyperelliptic Weierstrass point with half the branch-line height, up to a bounded error; with invariant marks a multi-marked genus-zero GP bound would transfer with coefficient $(1+\epsilon)/2$. [Chapter 37](manuscript/37-moduli-atlas-and-genus-two.md) supplies the universal Hilbert rank-equation parameters and a worked degenerating non-Weierstrass genus-two family. The full stable atlas and universal numerical constants remain open.
- **Galois and spectral realization:** [Chapter 17](manuscript/17-ramified-spectral.md) recovers the classical ramified Artin factors and signed explicit formula. [Chapter 21](manuscript/21-integral-inertia.md) gives exact integral inertia correction and a splitting-field refinement obstruction. [Chapter 22](manuscript/22-effective-spectral-reduction.md) gives bounded-support self-adjoint operators with compact resolvent, an explicit negative-index bound and a failure semidecision procedure. [Chapter 26](manuscript/26-intrinsic-finite-etale.md) classifies power-compatible finite étale covers of the Laurent-polynomial test geometry, recovering the ordinary arithmetic Galois category. [Chapter 27](manuscript/27-formal-habiro-etale.md) extends this classification to the formal Habiro inverse limit with full power isomorphisms; [Chapter 32](manuscript/32-localized-habiro-descent.md) proves automatic extension of localized finite étale comparisons on the literal ring. [Chapter 35](manuscript/35-twisted-finite-stages.md) explicitly constructs the genuine relative twisted stages on unramified arithmetic opens and recovers completed Frobenius, with exact finite-stage indices. Ramified coefficient geometry and the full absolute realization remain open. [Chapter 28](manuscript/28-window-spectral-certificates.md) proves computable convergent lower and upper bounds for the lowest eigenvalue of each bounded window, with an exact Dirichlet-character certificate. [Chapter 33](manuscript/33-spectral-implementation-and-strictness.md) implements the general finite-parameter certification routines and proves conditional strictness of each window under global positivity. [Chapter 39](manuscript/39-spectral-shift-energy.md) expresses the Archimedean term as an exact positive increment energy, with sharp compressed-shift bounds and an executed conductor-43 window certificate. Geometric trace and unrestricted positivity remain open.
- **Conditional consequences:** see the separately labeled inventories and proof notes below. No major announced conjecture has been independently proved here, and no implication from the cotangent estimate alone to the analytic targets is asserted.

See the [master plan](MASTER_PLAN.md), [proof status ledger](manuscript/STATUS.md), [research checkpoints](checkpoints/README.md) and [exact computational checks](computations/README.md). Independent review and Lean kernel verification remain pending. Elementary results may be classical or consequences of known techniques; no priority claim is made.

## Part I — The 41 announced Lean targets (Alpöge)

This is the original statement-release inventory, **not our list of additional consequences**. This conditional roadmap accounts for all 41 Lean statement files. It distinguishes direct geometric targets from consequences requiring stronger uniformity, further realizations, or independent arguments. It is not a list of proved theorems.

The strongest evidence for this direction is the match between specific invariants in the statements and our partial constructions:

- [Cyclotomic gluing and divided jets](manuscript/01-cyclotomic.md) (C1–C3) give actual integral test objects and exact overlap indices.
- [Logarithmic geometry](manuscript/02-logarithmic.md) (L1–L3) recovers the reduced conductor, triangular jet weight $`s_N=N(N-1)/2`$, and the discriminant/different term with its exact base-change defect.
- [Normalized marked discs](manuscript/06-marked-discs.md) (M1–M3) reproduce the local Laurent-series and leading-coefficient fingerprints of the sharp Mordell statement.
- [Principal parts](manuscript/07-principal-parts.md) (J1–J4) give a canonical high-pole comparison, with no generic exceptional points, and determinant line $`(T_PC)^{\otimes\sum_{k=a}^b k}`$. Its integral defect is a torsion-cohomology length, and vanishes on the reduced connected models of I2; see the [manuscript status ledger](manuscript/STATUS.md) for subsequent refinements. The all-place estimates now transfer a global disc-scale bound to logarithmic pluriform coefficient bounds with a fixed Archimedean error.
- [The radius benchmark](manuscript/08-radius-benchmark.md) (R1) identifies optimal embedded-disc height on a four-pointed line with cross-ratio height up to $\log4$. Its reduced-conductor bound is equivalent to abc. At a single bad prime the local radius loss can grow with arbitrary contact depth.

The critical missing step, **F0.5c**, is a genuinely independent global estimate: a lower bound for the product of intrinsic disc radii, or an equivalent geometric determinant comparison with controlled finite defects and Archimedean loss. The local comparison of J3 uses norms induced by the same disc on both sides; it does not supply this estimate. In the graded cotangent jet model $`J_N=\bigoplus_{j=0}^{N-1} L^{\otimes j}`$, the determinant degree is $`s_N\widehat{\deg} L`$. Bounding it by $`s_N(N_D^{(1)}+d+\varepsilon h_A+C)`$ would yield the desired height inequality after division by $`s_N`$. Both G2 and R1 warn against assuming the global inequality in disguise.

### A. Principal geometric and approximation targets (12 files)

These are the most natural tests of F0.5–6, including extensions to families, fields, higher rank and higher-dimensional logarithmic geometry.

| Lean file(s) | Conditional proof mechanism and remaining input |
| --- | --- |
| AbcInequalityRationals | For $x=a/c$, height is $\log c$ and the reduced boundary count is $\log\mathop{\mathrm{rad}}(abc)$ (L1, R1). The sharp global comparison gives abc; quantitative F0.5d must recover the specified explicit constant. |
| AbcInequalityFields; AbcInequalityRelative | Apply comparison over number fields, using L3 to track reduced boundary plus different. Uniform control of wild ramification, relative degree and base-field complexity must yield the fixed-degree, relative and all-degree bounds with their stated slopes and logarithmic degree errors. |
| SzpiroConjecture; SzpiroConjectureSharp | Transfer abc to elliptic curves via $`c_4^3-c_6^2=1728\Delta`$ or the Legendre parameter after bounded base change. Power savings, minimal models and local reduction computations must give the $6+\varepsilon$ slope and sharper $j$, naive/Faltings height and Tamagawa estimates. |
| SharpMordellConjecture | Closest local match: identify intrinsic disc-scale height with the moduli $\psi$-class height; extend M1–M3 and J1–J4 through stable degeneration and descent; bound global scale by $(1+\varepsilon)$ times the specified conductor. Uniform families, height comparisons, auxiliary inequalities and constants remain open. |
| VojtaConjecture | Extend comparison from curves to logarithmic cotangent/pluriform data in arbitrary dimension: $`h_{K_X+D}\le N_D^{(1)}+d+\varepsilon h_A+C`$ off a proper closed locus. The Lean target additionally requires controlled equations for that locus, height moduli, explicit constants and an all-degree variant. |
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
| DedekindConjecture | Both assertions are announced and follow conditionally from Artin holomorphy; see [the detailed proof](consequences/announced-implications.md). For $L/K$, the permutation module contains the constants once; its complement gives the entire quotient. For the compositum, work over $K\cap M$ in a common Galois closure with group $G$ and subgroups $H,J$ fixing $K,M$. In $`\mathbb C[G/(H\cap J)]`$, the pullbacks of $`\mathbb C[G/H]`$ and $`\mathbb C[G/J]`$ intersect exactly in the constants since $\langle H,J\rangle=G$. Their sum has an invariant complement with no trivial summand; by Artin formalism its L-function is $`\zeta_{KM}\zeta_{K\cap M}/(\zeta_K\zeta_M)`$. |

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
| FueterPolyaConjecture; FueterPolyaExplicit | An alternative derivation of the already announced eventual odd-power injectivity from FourTermEquation is as follows. Over $\mathbb Q$: a collision $x^n+3y^n=u^n+3v^n$ gives four terms with fixed coefficients. In the noncancelling case the asserted bound gives $n h(x:y:u:v)\le C$ for an absolute $C$; for $`n>C/\log2`$, any nonzero rational projective tuple has height zero, so primitive entries are $0,\pm1$, where injectivity is immediate. A nonzero pairwise cancellation either gives equality of matching coordinates or would require $3$ to be an $n$-th power in $\mathbb Q$; cancellation of two zero terms reduces to the remaining pair. This yields eventual injectivity, **not** the specified explicit cutoffs. The result is already part of the announcement; see the full [internal dependency proofs](consequences/announced-implications.md). Integer pairing claims have partial reductions via polynomial-value sparsity and degree-two sector rigidity; quadratic classification and exclusion of integer/rational bijections need separate arguments. |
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

**Further geometric and integral foundations:** [Chapter 40](manuscript/40-low-degree-stable-atlas.md) reduces the starting stable Hilbert parameter space to degree three and computes actual nodal-family relations; [Chapter 41](manuscript/41-ramified-frobenius-graph.md) constructs a ramified first-stage graph order with explicit derived correction and nontrivial wild inertia. The [parallel research archive](checkpoints/F0-5c-parallel-research.md) preserves the selected branch checkpoints, without implying PR approval. Neither foundational global estimate is proved.

[Chapter 42](manuscript/42-mirror-finite-differences.md) constructs common A-analytic multiplicative mirror stencils of any order and proves the persistent inner-boundary residue obstruction. [Chapter 43](manuscript/43-asymptotic-spectral-sign.md) shows that failure of signed positivity forces linear or exponential window instability; a sublinear global lower bound is an equivalent open target.

[Chapter 44](manuscript/44-multimarked-conditional-transfer.md) records the conditional transfer from ordinary bounded-degree number-field abc to multi-marked lines using norm-dominating anchors, including sharp integral-anchor cases and the subsequent hyperelliptic half-height transfer. It does not assert that the full moving-moduli inequality follows.

[Chapter 45](manuscript/45-outer-mirror-divided-residues.md) extends the mirror outer-boundary obstruction to orders through $p^2-p$, including the first residue-characteristic-divisible orders. [A6](checkpoints/F0-5c-A6-dense-mixing.md) is integrated in the parallel research archive, with the corrected reduced base radical. Neither yields the independent arithmetic slope bound.

[Chapter 46](manuscript/46-cluster-triangle-transfer.md) gives conditional multi-marked transfer beyond dominating anchors using collision-weighted triangle conductors. [Chapter 47](manuscript/47-higher-ramified-qwitt.md) identifies higher prime-power graph orders and their derived corrections with actual truncated q-Witt ghost operations. No global comparison theorem follows.

[Chapter 48](manuscript/48-relative-hyperelliptic-charts.md) executes symbolic relative cohomology and cubic ideal equations on the normalized non-Weierstrass genus-two family. [Chapter 49](manuscript/49-twist-averaged-spectral-cancellation.md) proves growing-window positivity after averaging twists, without implying fixed-representation spectral positivity.

The [parallel research archive](checkpoints/F0-5c-parallel-research.md) now includes the final A6 and B6 snapshots. The original pending research PRs are superseded by selective integration; closing their bounded delivery issues does not resolve F0.5c.

[Chapter 50](manuscript/50-all-order-outer-residues.md) removes the stencil-order restriction at the outer Gauss boundary, so all unpowered finite mirror stencils retain the same maximal local capacity at the indicated primes. A different geometric comparison or analytic family is necessary.

[Chapter 51](manuscript/51-configuration-motion-lattice.md) constructs the simultaneous geometric logarithmic motion quotient and its exact tree-height degree and collision saturation defect. [Chapter 52](manuscript/52-fixed-moduli-curve-transfer.md) gives a conditional sharp transfer on fixed moduli curves with a degree budget, including nonisotrivial configurations without a dominating triangle. The independent lower slope and full GP remain open.

[Chapter 53](manuscript/53-log-tangent-modification.md) identifies the geometric motion lattice intrinsically with a reduced elementary modification of the stable log tangent bundle and its fixed metric. It gives exact ramified and forgetful comparisons and explains why separate flag-line positivity is not a valid substitute for the coupled global slope estimate.

[Chapter 54](manuscript/54-qwitt-refinement-and-limit.md) computes higher nonadjacent ramified q-Witt specializations and their actual Tor transitions. The ordinary Frobenius limit retains only the unramified coefficient subring, so it cannot by itself serve as the full ramified absolute realization.

**Important negative result:** [Chapter 55](manuscript/55-parallel-motion-counterexample.md) disproves blanket positivity of every quotient slope (and even the total degree) of the higher-rank reduced motion lattice. Parallel unit intervals at prime-power separation give a linear negative degree. This corrects the research target, not the original abc/GP conjecture: only an appropriately selective comparison to the actual cotangent line should be sought.

[Chapter 56](manuscript/56-frobenius-cofiber-realization.md) recovers ramified coefficient quotients from actual Frobenius cofiber towers and computes their refinement traces. [Chapter 57](manuscript/57-rational-iteration-capacity.md) constructs a distinct common nonalgebraic integral germ via rational iteration, with genuine bad-prime open continuation and a strictly negative total degree approaching zero. Neither proves the global arithmetic estimate.

[Chapter 58](manuscript/58-moving-plane-transfer.md) gives a conditional marked-height transfer with explicit moving Plücker-plane overhead. [Chapter 59](manuscript/59-stable-boundary-gluing.md) executes compact-type boundary relations with componentwise gluing. [Chapter 60](manuscript/60-fixed-representation-modulation-average.md) proves a fixed-representation modulation-average bound, not a sign theorem for the actual form. The universal moduli and both global cornerstone problems remain open.

**High-priority GRH mechanism investigation:** [research/grh-comparison](research/grh-comparison/README.md) studies Alpöge's earlier method through Sernau's pinned rewrite. The initial source audit, dependency diagram and proved local cycle/rank/covolume transfer lemmas are available; the simultaneous arithmetic comparison remains open.

[Chapter 61](manuscript/61-prime-sum-landau-transfer.md) gives a conditional fixed-field prime-sum route to off-line Artin nonvanishing, independent of signed spectral positivity. [Chapter 62](manuscript/62-iteration-neutral-capacity.md) determines the exact neutral capacity suprema of the rational-iteration germ; further adapted continuation cannot yield positive degree for it.

**Research priority update:** [CP-041](checkpoints/CP-041-C05-priority-audit.md) elevates the higher Eisenstein class/monodromy construction in additive-period geometry to the leading constructive comparison candidate, coordinated with the independent GRH covolume machinery. Its coefficient-metric lattice estimates have been audited and sharpened; the actual Hodge comparison remains open. The exploratory branch is not merged.
