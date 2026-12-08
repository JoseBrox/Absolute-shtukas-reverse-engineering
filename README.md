# Absolute shtukas: reverse engineering

**An attempt to reverse-engineer the absolute shtukas theory**

An independent research programme in arithmetic geometry. We work backwards from strong announced arithmetic inequalities and ask what geometric structures could explain them together. The objective is a theory with independently provable foundations, not a relabelling of its desired consequences.

**Main research direction:** [additive-period geometry and arithmetic Milnor–Wood](#main-research-direction--additive-period-geometry-f05c-c), with the GRH covolume machinery as its coordinated comparison workstream. Cyclotomic/Habiro geometry and the other research tracks provide supporting constructions and independent tests. The global cornerstone remains open.

## Contents

- [Why this problem?](#why-this-problem)
- [Main research direction — additive-period geometry (F0.5c-C)](#main-research-direction--additive-period-geometry-f05c-c)
- [Intellectual origins and attribution](#intellectual-origins-and-attribution)
- [Clues from the Lean statements](#clues-from-the-lean-statements)
- [A small example](#a-small-example)
- [Start here](#start-here)
- [Current mathematical status](#current-mathematical-status)
- [Part I — The 41 announced Lean targets (Alpöge)](#part-i--the-41-announced-lean-targets-alpöge)
- [Part II — Alternative derivations within Alpöge's announced list](#part-ii--alternative-derivations-within-alpöges-announced-list)
- [Part III — Further conditional consequences outside the 41-file announcement](#part-iii--further-conditional-consequences-outside-the-41-file-announcement)
- [Collaboration and license](#collaboration-and-license)

![Research architecture: additive-period geometry is the primary constructive route, coordinated with GRH covolume comparison and supported by cyclotomic and logarithmic geometry. The global arithmetic comparison and separate spectral realization remain open.](assets/architecture.svg)

## Why this problem?

Over a finite field, a shtuka is, roughly, a vector bundle together with a Frobenius identification away from specified modifications. Such objects encode powerful links between local arithmetic, geometry and global arithmetic. What could play a comparable role over the integers, incorporating all primes and the Archimedean place?

A December 2026 [announcement and statement-only release](references.md#motivation-and-statement-release) reports a candidate notion of absolute shtukas together with major arithmetic results. The release gives Lean formulations, not complete proofs. It is an important source of targets, not evidence that the present construction is the announced one. We assume intended statements only in explicitly conditional investigations. We neither assert that the announcement has been verified nor claim to reconstruct its unpublished definition.

<a name="exploratory-subproject--additive-period-geometry-f05c-c"></a>

## Main research direction — additive-period geometry (F0.5c-C)

**Primary constructive research programme.** Additive-period geometry (F0.5c-C), coordinated with the independent [GRH covolume workstream (F0.5c-D)](research/grh-comparison/README.md), is now our main route to the missing global arithmetic comparison. This is a research-priority decision, not a promotion of conjectural results to proved theorems. The technical work remains on its [dedicated branch](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry), pending independent review and a separate decision on integration.

### The idea

Multiplication tells us how each integer factors; addition imposes relations between otherwise very different prime factorizations. A primitive equation $a+b=c$ determines a point $x=a/c$ on the three-punctured projective line and a Legendre elliptic curve $E_x:y^2=z(z-1)(z-x)$. Instead of relying only on scalar cyclotomic deformations of integers, we study arithmetic extension classes and periods attached to this common geometric object. The higher elliptic polylogarithm and Eisenstein classes provide genuine arithmetic directions whose local realizations can interact.

The working hypothesis is that absolute shtukas may organize the compatible Frobenius modifications, logarithmic boundary data and comparison operations of such a geometry. Habiro cohomology may supply one realization of it. Neither identification is established. The [intellectual antecedents](#intellectual-origins-and-attribution), including Scholze's work and the classical arithmetic, Hodge and polylogarithm theories cited in the technical notes, remain essential.

### Why this direction has priority

- **From local expressions to actual arithmetic classes.** The original AP1–AP5 calculations establish polynomial-deformation and scalar-globalization obstructions, local logarithmic estimates, and a conditional Legendre Hodge-slope transfer. AP6–AP18 develop coupled transport, residue saturation and mixed elliptic–Tate comparisons, and expose the linear costs of naive symmetric-power multiplicity. AP19–AP20 construct independent higher Eisenstein classes on the original rational Legendre fiber and actual integral étale class lattices. The [CP-041 audit](checkpoints/CP-041-C05-priority-audit.md) sharpens their coefficient-metric comparison. These classes are more than a collection of unrelated local periods.
- **Reduced-support carrying and compatible local boundary data.** [CP-043](checkpoints/CP-043-reduced-residue-carrying.md) proves the exact reduced-support relative determinant for the residue-image modification. [CP-C06 (AP25–AP26)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/checkpoints/F0-5c-C06-real-metric-filtered-comparison.md) and [GT7–GT10](research/grh-comparison/06-local-derived-comparison.md) establish depth-free normalized monodromy determinant costs, integral filtered comparisons in the stated large-prime range, and common rational local boundary matrices across coefficient primes. They also show that ordinary global Galois morphisms between the relevant different weights cannot realize the required nonzero boundary map. The actual integral small-prime/wild comparison and a common global filtered or derived object are still missing.
- **Intrinsic real size and the correct arithmetic structure.** [AP24](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/research/additive-period-geometry/11-real-eisenstein-metric.md) proves nonzero real regulators and a negative cusp-height leading term for the colliding half-period class differences. [CP-044 / CB9–CB12](checkpoints/CP-044-full-support-comparison.md) obtains a positive-definite polarized real regulator metric on a selected full-support rational class space, with two directions per even weight when all three channels are active, one when only two are active. It computes the absolute covolumes of both the original and the reduced modification in this same metric. With $w$ retained even weights, $h=\log c$, $h_\infty=\log(c/\min(a,b))$, and $R_*$ the active reduced radical ($\mathrm{rad}(abc)/R_*\in\{1,2\}$), write $\Lambda$ for the selected original class lattice and $N$ for its reduced residue-image modification. The growing cutoff of AP20 yields

~~~math
\frac1w\log\mathrm{covol}(\Lambda)=-h_\infty+o(h),\qquad
\frac1w\log\mathrm{covol}(N)=\log R_*-h_\infty+o(h).
~~~

The relative determinant is exactly $w\log R_*$. This is an independently calculated radical-minus-height pattern on a genuine arithmetic class lattice, not a height inequality inserted into a metric. The normalization is per retained weight, not necessarily per rank. Explicit integral columns are constructed, but their shortness is not uniform on all triples.

### The decisive remaining problem

The negative term is only the real cusp height. On balanced triples it remains bounded while $h$ grows. Indeed CB11 proves a half-rank obstruction to uniformly subexponential short columns on a balanced prime family in the very same polarized metric. AP24 also detects the inverse real norm loss in comparison to residue coordinates. Thus the missing arithmetic contribution $h-h_\infty=\log\min(a,b)$ cannot be ignored or obtained by merely rescaling the metric.

[CP-045](checkpoints/CP-045-collision-relative-comparison.md) identifies an intrinsic geometric collision tensor carrying exactly the missing finite divisor up to a bounded dyadic correction. Enlarging the collision-direction lattice by its inverse gives full-height absolute covolume per weight $\log R_*-h+o(h)$ in the same real metric, with unchanged reduced relative determinant. This is a new relative lattice, not the original integral cohomology lattice. Another balanced prime family still obstructs full-rank shortness, and forgetting the modification costs the gained degree. The mean-free logarithmic connection repairs the particular wild first-grade mismatch locally, and arbitrary-weight BK endpoint estimates on the stated CGM input cover small primes, including a good-reduction-field comparison at 2. A genuinely nonzero global relative filtered/derived operation, original-model integral descent, and matched shortness are still needed. The coordinated GRH route seeks **shortness, abundance and an independent lower covolume bound on the same arithmetic object**. A selective comparison must reach the actual rank-one cotangent/Hodge target, not the disproved blanket higher-rank slope assertion. Known exceptional abc triples already rule out globally retaining the exact initial AP2 local budgets: the admissible additional error is $\varepsilon h+C_\varepsilon$ for each $\varepsilon>0$. No AP4, GP, abc, Vojta or global spectral theorem is proved.
[CP-046](checkpoints/CP-046-exterior-path-wild-descent.md) selects the exterior determinant of each relative weight block, preserving the full conductor and height, with full-rank shortness in the large-deficit regime. A genuinely nonzero local filtered collision quotient (C07/AP29) is now known on the stated branch inputs; the ordinary global coefficient-lattice shortcut fails. A14 and the main path construction retain the nonabelian deck boundary, and the potentially crystalline invariant-lattice descent at wild 2 is bounded. The independent lower determinant estimate on the same exterior object, original-model geometric integral comparison, and global relative regulator are still open. No AP4 is proved.
[CP-047](checkpoints/CP-047-modular-detector-descent.md) independently audits the divided-power normalization, constructs a nonzero logarithmic-jet exterior detector from the actual universal modular de Rham sections, and matches the prescribed collision-divisor arithmetic line with controlled norms on a growing weight subsequence. Its positive geometric degree is a precise obstruction to using a fixed regular trivial-target pairing for an independent lower bound. C08 gives an actual relative class, full formal Tate primitive with its necessary pure modification, and an isolated-prime alternating detector; A15 gives corrected relative norm witnesses. The refined wild invariant-lattice descent also controls filtration quotients and tensor operations. An independent arithmetic lower bound, full original-model geometric comparison and a nonzero global relative arithmetic regulator remain open.
[CP-048](checkpoints/CP-048-relative-addition-poles-marked-descent.md) records C09's full local arithmetic moments/all-cusp detector and A17's weighted cyclic comparison. The new fixed rational detector obstruction and bounded dyadic marked log-pluriform comparison sharpen the remaining global and integral gates. The supporting exploratory workstream [Relative Addition Geometry (F0.5c-E)](research/relative-addition-geometry/HANDOFF.md) studies marked multiplicative structures with varying addition and relative diagonal comparisons inspired by Scholze–Stefanich and related work; the elementary local model has exact defect laws but is not a construction in the full Gestalt Mon. E is coordinated through the live mailbox and does not replace C/D. Independent global lower bound and full geometric filtered comparison remain open.

Cyclotomic and ramified q-Witt geometry, the Kummer–Steinberg nonabelian tower (A), and stable logarithmic models remain supporting foundations and independent comparison routes. The capacitary route (B) remains a secondary investigation with precise obstruction benchmarks. F0.8 has its own analytic proof obligations; arithmetic positivity alone does not imply a trace formula or ERH.

**Parallel coordination:** [live agent mailbox](mailbox/README.md) keeps C as the independent primary constructive route and A as the relative nonabelian route, with D/main independently auditing and establishing matched quantitative estimates.

**Research record:** [branch README](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry/README.md), [mathematical audit](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry/AUDIT.md), [current handoff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/research/F0-5c-C-additive-period-geometry/research/additive-period-geometry/HANDOFF.md), [CP-041](checkpoints/CP-041-C05-priority-audit.md), [CP-043](checkpoints/CP-043-reduced-residue-carrying.md), [CP-044](checkpoints/CP-044-full-support-comparison.md), [CP-C06](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2c35e4858de0db4fa2349d3f22441c8ae95fef54/checkpoints/F0-5c-C06-real-metric-filtered-comparison.md), [issue #8](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/8) and [PR #9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/9). Proofs, reference dependencies and exact checks are in these notes; independent expert review and kernel verification remain pending. The use of the recent integral exactness input in AP25/GT7 is explicit.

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

## Clues from the Lean statements

Our starting point is the **mathematical structures, normalizations and quantifiers actually present in Alpöge's statement-only Lean release**. The declarations act as specifications for a possible theory. The most useful clues are unusually concrete: they describe the local objects that must be compared, how their sizes are measured and which arithmetic quantities the global comparison must control.

The source is the [original statement archive](references.md#motivation-and-statement-release) of 7 December 2026 (41 Lean files, SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). The following declaration names and line ranges refer to that snapshot; the original Lean files are not reproduced here. Every file's terminal `statement` theorem is an unproved placeholder. In particular, the archive does not give a definition of an absolute shtuka.

### What the declarations suggest

| Evidence in the statement files | How it guides our reverse engineering |
| --- | --- |
| **Pointed curves and normalized local discs.** `SharpMordellConjecture.lean`, `Arithmetic.MilnorWood.IsPointedCurve`, `IsDisc`, `HeightLe` (44–64): a smooth Laurent subalgebra, a prescribed number of missing pole orders, preservation of orders, leading coefficients scaled by powers of a local parameter, and monic bounded-coefficient functions at every pole order in the band $2g$ to $4g$. The height budget bounds the negative sum of local logarithmic disc scales, with infinite-place weights and field-extension normalization. | The relevant object should carry an intrinsic norm on the cotangent line at a distinguished point. This led to the [normalized marked discs](manuscript/06-marked-discs.md), [canonical high-pole principal parts](manuscript/07-principal-parts.md), [integral stabilization](manuscript/09-integral-stabilization.md) and [stable-model/cusp metric comparison](manuscript/13-intrinsic-disc-metric.md). The principal-part determinant is a power of the tangent line; its integral defect is a torsion-cohomology length and vanishes on the reduced connected models in I2. The local comparison does not imply the global bound. |
| **Marked reduction and configuration heights.** The same file, `IsMarkedDisc`, `MarkedReduction`, `DivisorReduction` and `LineHeightWith` (144–163, 183–198, 391–393), adds bounded evaluations at the marks, separation in reduction, finite formally unramified marking quotients and the height of pairwise differences on a rational line. | A candidate must remember the boundary, collisions and their integral model, not just the unmarked curve. The [four-pointed radius benchmark](manuscript/08-radius-benchmark.md) identifies intrinsic disc height with cross-ratio height up to $\log4$; [controlled descent and the difference-height comparison](manuscript/14-controlled-descent.md) and the [stable logarithmic tangent modification](manuscript/53-log-tangent-modification.md) develop the corresponding geometry. A sharp reduced-conductor bound for the four-pointed radius height already contains abc. |
| **Reduced prime support versus full contact depth.** `AbcInequalityRelative.lean`, `logarithmicRadical`, `RelativeAt` and `Arithmetic.ConstantSlope.AllFieldsAt` (14–57), counts each prime at which $x$ or $1-x$ fails to be a unit once. The normalized discriminant is a distinct contribution. Its all-field slope-two bound and slope-one bound have different coefficients and explicit degree dependence. The `PointHeightAt` and `MarkedHeightAt` declarations likewise use bad-prime support and the field discriminant. | This led to [logarithmic one-layer modifications and the exact different-in-towers identity](manuscript/02-logarithmic.md), [cyclotomic denominator truncation](manuscript/20-prime-dependent-jets.md) and [number-field arithmetic quotients](manuscript/24-number-field-quotients.md). The fundamental requirement is to pay for reduced support while controlling full-depth losses globally. Merely summing cyclotomic indices or making a ramified base change is not a solution. The all-degree and explicit slope targets must be tracked separately from the bounded-degree benchmark GP. |
| **Local freedom of logarithmic differential forms.** `SharpMordellConjecture.lean`, `IsIntegralForm`, `HasUnitMass`, `FormsLe`, `IsLogarithmic` and `CanonicalLe` (88–105, 407–449); `BombieriLangHeights.lean`, `logJacobian`, `Site.volume` and `Site.IsSection` (100–110, 176–205). The finite-place tests allow a logarithmic coordinate to be chosen after the valuation is specified; at infinity, pluriforms have integral mass with exponent $2/m$. In higher dimension the logarithmic Jacobian is a determinant. | These are fingerprints of prime-dependent local comparisons and global metric control, rather than a single fixed differential in every local frame. They motivate our [disc-to-pluriform bounds](manuscript/07-principal-parts.md), [pluriform mass estimates](manuscript/31-effective-pluriform-mass.md), [arithmetic differential-lattice construction](manuscript/18-arithmetic-differential-lattice.md) and the search for compatible nonzero, weight-changing maps. The derivations appearing in the Lean site are ordinary derivations on a characteristic-zero function field; they are not a supplied differentiation theory on the integers. |
| **Determinants, integral indices and degeneration.** `BogomolovMiyaokaYau.lean`, `wedgeNorm`, `GlobalSections`, `IsFrame`, `wedgeIndex` and `detDegree` (162–209), combines an integral exterior-power index with an Archimedean norm optimized over determinant-one changes of basis. `IsNode`, `IsThick` and `BoundsWith` (211–234, 280–288) distinguish node thickness from truncated local contributions. | These specifications led to the [adelic determinant comparison and its circularity obstruction](manuscript/03-global-comparison.md), [higher-rank Plücker budget](manuscript/24-number-field-quotients.md) and [stable-boundary gluing](manuscript/59-stable-boundary-gluing.md). A genuine arithmetic positivity theorem must control the degree of the actual geometric object with its prescribed metrics, not just optimize freely chosen matrices. The BMY target still needs its own higher-rank comparison and intersection arguments. |
| **Stable top-form and Hodge degrees.** `HeightConjecture.lean`, `TopFormModel`, `archSqNorm`, `DegreeBelow`, `StableNeronHeightWith` and `SlopeSharp` (17–35, 196–204, 217–230, 279–297), uses top differential forms, finite fractional-ideal multipliers, complex mass and stable base change; the dimension-dependent leading slope is $g/2$. `SzpiroConjectureSharp.lean` distinguishes minimal discriminant from the tame conductor (`minDiscOrd`, `condExp`, `logTameCond`, 56–71). | This points to Arakelov degrees of genuine geometric lines, ramification-compatible norms and logarithmic boundary corrections. Our [stable cotangent metric](manuscript/13-intrinsic-disc-metric.md) is a curve-level realization of that general design; the primary [additive-period research track](#main-research-direction--additive-period-geometry-f05c-c) tests a conditional Hodge-slope transfer on the Legendre family. Neither establishes the announced abelian-height or Szpiro bounds. |
| **Effective approximation and exceptional loci.** `EffectiveSubspace.lean`, `Frames`, `singleBound` and `exists_hyperplane_of_singleBound` (33–68), requires independent local frames selected from a common list and a bounded-height nonzero exceptional linear relation. `VojtaConjecture.lean`, `IsWeilFunction`, `truncatedCount`, `Data.IsModulus` and `VojtaBothDegrees` (170–186, 316–325, 347–359), specifies local height functions, truncation, effective moduli and distinct bounded/all-degree forms. | A foundational proof must eventually give quantitative interpolation, nonvanishing and control of the exceptional locus, not merely a qualitative height comparison. Our [effective chart algorithm](manuscript/15-effective-charts.md) and [explicit relative presentations](manuscript/48-relative-hyperelliptic-charts.md) address the geometric input. The [multi-term S-unit recursion](new-consequences/effective-toric-mordell-lang.md) illustrates the power of the exceptional-relation specification **conditionally**. The full effective Subspace and Vojta targets are still open here. |
| **Actual nonabelian Euler factors and global analytic assertions.** `ArtinHolomorphy.lean`, `inertiaInvariants`, `IsFrobeniusAt` and `IsEulerFactor` (27–51), specifies determinants of Frobenius on inertia-invariant subspaces of finite Galois representations, including ramified primes. `ExtendedRiemannHypothesis.lean` (8–12) requires an entire pole-removed Dedekind zeta function with its positive-real-part zeros on the critical line. | Scalar coefficient Frobenius cannot simply stand in for all these noncommuting Galois actions. This led to our [separate finite/ramified Galois realization](manuscript/17-ramified-spectral.md), [integral inertia comparison](manuscript/21-integral-inertia.md) and [signed spectral-form tests](manuscript/22-effective-spectral-reduction.md). The actual global trace, unrestricted positivity or an alternative zero-location argument, and Artin holomorphy require independent work. |

### What we infer — and what we do not

The repeated namespace `Arithmetic.MilnorWood` is particularly suggestive: classical Milnor–Wood and Arakelov inequalities bound the geometric degree of flat or Hodge-theoretic objects in terms of logarithmic base complexity. This motivates investigating a quantitative arithmetic analogue, possibly involving coupled period extensions. The namespace name is a clue, not a proof of that interpretation.

The coefficient geometry of our [cyclotomic modification category and divided jets](manuscript/01-cyclotomic.md) is an independently chosen test model, informed by Habiro, Scholze and the other precedents cited above. The statement archive does **not** specify a Habiro ring, a power-map cocycle, a period category or an arithmetic Milnor–Wood mechanism proving the inequalities. Likewise, the Stepanov clue comes from Alpöge's public announcement and earlier GRH work, not from a proved comparison theorem in the 41 files. Our separate [GRH mechanism investigation](research/grh-comparison/README.md) examines shortness, abundance and lower covolume bounds in a pinned readable rewrite of the earlier proof, without identifying that machinery with the unpublished December definition.

A successful geometric theory must reproduce the source's actual local norms and integral reductions, separate coefficient and Galois Frobenius, and yield a **noncircular global comparison** whose costs have the required conductor, discriminant, height, rank and effectivity dependence. Our partial results satisfy some of those tests, not the decisive global one.

For technical details see [Chapter 0: calibration from the statement release](manuscript/00-framework.md#calibration-from-the-statement-release), [the status ledger](manuscript/STATUS.md) and the [41-file conditional roadmap](#part-i--the-41-announced-lean-targets-alpöge).

## A small example

The following illustrates the supporting cyclotomic coefficient geometry; it is not the additive-period comparison itself.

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
    A["Integers and number fields: a + b = c"] --> C["C · PRIMARY: Additive-period geometry<br/>Higher Eisenstein classes, local monodromy,<br/>intrinsic real regulator"]
    A --> B["Cyclotomic / Habiro and Kummer–Steinberg (A)<br/>Frobenius, ramified gluing, extension classes"]
    A --> L["Stable logarithmic geometry and capacity (B)<br/>Conductor, different, metrics, obstruction tests"]
    C -. "actual classes; missing full-height comparison" .-> D["D · Coordinated GRH covolume mechanism<br/>Shortness + abundance + lower covolume"]
    B -. "supporting comparisons" .-> D
    L -. "arithmetic budgets and targets" .-> D
    D -. "nonzero weight-changing map needed" .-> F["Global arithmetic comparison: OPEN"]
    F -. "conditional applications" .-> G["abc, Vojta, effective heights"]
    G -. "separate derivations needed" .-> I["Effective arithmetic and applications"]
    B -. "separate Galois / trace theory" .-> H["Spectral programme: OPEN<br/>Actual L-functions and unrestricted positivity"]
    classDef primary stroke:#347e69,stroke-width:3px
    class C primary
~~~

Solid arrows organize the research directions. Dashed arrows denote missing comparisons, supporting research connections or conditional applications, not established implications. In particular no implication from the arithmetic cornerstone alone to ERH is asserted.

## Start here

| Reader | Route |
| --- | --- |
| Curious mathematician | [Short guide](GUIDE.md) |
| Researcher | [Primary additive-period research](#main-research-direction--additive-period-geometry-f05c-c), [GRH comparison](research/grh-comparison/README.md), [manuscript index](manuscript/README.md) and [the global cornerstone](manuscript/16-global-cornerstone.md) |
| Looking for applications | [Announced target catalogue](consequences/README.md), [additional consequences with proofs](new-consequences/README.md) |
| Contributor | [Master plan](MASTER_PLAN.md), [workflow](WORKFLOW.md), [agent instructions](AGENTS.md), [checkpoints](checkpoints/README.md) |
| Reproducing computations | [Exact checks](computations/README.md) |
| Checking a claim or citation | [Status ledger](manuscript/STATUS.md), [references](references.md) |

## Current mathematical status

**The arithmetic cornerstone (F0.5c) is open.** For the distinguished cotangent line of a stable marked curve, equipped with the finite model metric and the Archimedean cusp metric, the target is

```math
h_\psi^{\mathrm{st}}\le(1+\varepsilon)(r_K+d_K)+C_{g,n,D,\varepsilon}.
```

Here $`r_K`$ counts each prime of bad marked reduction once, $`d_K`$ is the normalized logarithmic discriminant, and the degree of the ground field is bounded by $D$. This statement contains sharp abc in the four-pointed rational case and would imply the curve case of Vojta. See [the precise target](manuscript/16-global-cornerstone.md). Its proof does not follow from the local comparisons. The [primary C/D programme](#main-research-direction--additive-period-geometry-f05c-c) now supplies the leading constructive candidate for the required comparison; the other results below support or constrain that search.

### Arithmetic differential and global comparison

[Chapter 18](manuscript/18-arithmetic-differential-lattice.md) constructs a Pasten-style logarithmic quotient of degree $\log R-\log c-\log\eta+O(1)$, where $R=\mathop{\mathrm{rad}}(abc)$ and $\eta$ is effectively subpower. [Chapter 20](manuscript/20-prime-dependent-jets.md) proves exact cyclotomic denominator truncation at Taylor order $p^r-1$ and prime-separated additive lifts with reduced denominator $1/R$; [Chapter 23](manuscript/23-coupled-jet-lattice.md) classifies the full mixed first-layer array and shows that unrestricted integral syzygies leave its mixed coefficients free. [Chapter 24](manuscript/24-number-field-quotients.md) extends the relaxed quotient degree to all number fields and gives a higher-rank Plücker budget. [Chapter 29](manuscript/29-higher-layers-and-defects.md) shows that the unrestricted higher-layer model recovers full contact depth and gives exact index and coherent-defect constraints.

[Chapter 30](manuscript/30-kummer-codifferent-slopes.md) proves nonnegative minimum quotient slopes for a Kummer trace codifferent with fixed mean-square orbit metric. [Chapter 34](manuscript/34-trace-norm-obstruction.md) strengthens this to arbitrary finite étale algebras and computes the exact optimum over linear comparisons. The [parallel research archive](checkpoints/F0-5c-parallel-research.md) includes the integrated [A6](checkpoints/F0-5c-A6-dense-mixing.md) and B6 snapshots, with the corrected reduced base radical in A6. Fixed algebraic comparisons, unrestricted trace optimization and independent congruence repetitions have proved obstructions. An independently small, nonzero comparison onto the actual arithmetic differential quotient is still missing.

### Intrinsic geometry and effective metrics

[Chapters 6–10](manuscript/06-marked-discs.md) construct normalized marked discs, intrinsic high-pole comparisons and integral stabilization on reduced nodal models. [Chapters 13–14](manuscript/13-intrinsic-disc-metric.md) establish the qualitative stable cotangent comparison and controlled ramified descent. [Chapter 19](manuscript/19-effective-elliptic-metrics.md) makes the upper comparison error explicit in genus one ($2\pi+\log512$, uniformly in the marks); [Chapter 25](manuscript/25-hyperelliptic-metrics.md) gives the hyperelliptic Weierstrass-locus error $4\pi+\log(32\sqrt{2g+1})$. [Chapter 36](manuscript/36-hyperelliptic-branch-transfer.md) compares its stable cotangent degree with half the branch-line height, up to bounded error. With invariant marks a multi-marked genus-zero GP bound would transfer with coefficient $(1+\epsilon)/2$; this is conditional.

[Chapter 31](manuscript/31-effective-pluriform-mass.md) gives effective metric comparison on supplied algebraic charts using cubic differential mass. [Chapter 37](manuscript/37-moduli-atlas-and-genus-two.md) specifies universal Hilbert rank-equation parameters and works out a degenerating non-Weierstrass genus-two family. [Chapter 40](manuscript/40-low-degree-stable-atlas.md) reduces the starting stable Hilbert parameter space to degree three and computes nodal-family relations. [Chapter 48](manuscript/48-relative-hyperelliptic-charts.md) executes symbolic relative cohomology and cubic ideal equations on the normalized non-Weierstrass genus-two family, and [Chapter 59](manuscript/59-stable-boundary-gluing.md) gives compact-type boundary relations with componentwise gluing. The full universal stable atlas and numerical uniform constants remain open.

### Moving configurations and conditional height transfers

[Chapter 44](manuscript/44-multimarked-conditional-transfer.md) derives conditional multi-marked line bounds from ordinary bounded-degree number-field abc using norm-dominating anchors, with sharp integral-anchor cases and hyperelliptic transfer. [Chapter 46](manuscript/46-cluster-triangle-transfer.md) extends the conditional transfer to collision-weighted triangle conductors, and [Chapter 52](manuscript/52-fixed-moduli-curve-transfer.md) gives a conditional sharp comparison on fixed moduli curves satisfying a degree budget, including nonisotrivial configurations without a dominating triangle. [Chapter 58](manuscript/58-moving-plane-transfer.md) gives a conditional marked-height transfer with explicit moving Plücker-plane overhead. These do not imply full moving-moduli GP.

[Chapter 51](manuscript/51-configuration-motion-lattice.md) constructs the simultaneous logarithmic motion quotient with exact tree-height degree and collision saturation defect. [Chapter 53](manuscript/53-log-tangent-modification.md) identifies it with an elementary modification of the actual stable log tangent bundle, with fixed metrics and exact ramified and forgetful comparisons. **The blanket higher-rank slope target is false:** [Chapter 55](manuscript/55-parallel-motion-counterexample.md) gives configurations of parallel unit intervals at prime-power separation for which the reduced motion lattice has linear negative degree. Only an appropriately selective comparison to the actual cotangent line should be sought. This corrects the attempted proof mechanism, not the original abc/GP conjecture.

### Adelic analytic leaves and capacity

[Chapter 38](manuscript/38-cartier-primitive-obstruction.md) gives a Cartier test obstructing A-analyticity of logarithmic primitives. [Chapter 42](manuscript/42-mirror-finite-differences.md) constructs common A-analytic multiplicative mirror stencils and proves the persistent inner-boundary residue obstruction at every finite order. [Chapter 45](manuscript/45-outer-mirror-divided-residues.md) establishes the outer obstruction through order $p^2-p$; [Chapter 50](manuscript/50-all-order-outer-residues.md) removes that order restriction for the indicated primes. [Chapter 57](manuscript/57-rational-iteration-capacity.md) constructs a distinct nonalgebraic integral germ via rational iteration, with actual bad-prime open continuation and negative total degree approaching zero. [Chapter 62](manuscript/62-iteration-neutral-capacity.md) determines the exact neutral capacity suprema for this germ, excluding a positive degree by further adapted continuation alone. The capacitary route needs a genuinely different family or comparison giving an independently proved net global gain.

### Coefficient geometry and Galois realization

[Chapter 17](manuscript/17-ramified-spectral.md) recovers the classical ramified Artin factors and signed explicit formula. [Chapter 21](manuscript/21-integral-inertia.md) gives exact integral inertia correction and a splitting-field refinement obstruction. [Chapter 26](manuscript/26-intrinsic-finite-etale.md) classifies power-compatible finite étale covers of the Laurent-polynomial test geometry, recovering the ordinary arithmetic Galois category; [Chapter 27](manuscript/27-formal-habiro-etale.md) extends the classification to the formal Habiro inverse limit with full power isomorphisms, and [Chapter 32](manuscript/32-localized-habiro-descent.md) extends localized finite étale comparisons over the literal ring. [Chapter 35](manuscript/35-twisted-finite-stages.md) constructs the genuine relative twisted stages on unramified arithmetic opens, with explicit Frobenius and finite-stage indices.

For ramified coefficients, [Chapter 41](manuscript/41-ramified-frobenius-graph.md) constructs a first-stage graph order with derived correction and nontrivial wild inertia. [Chapter 47](manuscript/47-higher-ramified-qwitt.md) identifies higher prime-power graph orders and periodic Tor with actual truncated q-Witt ghost operations; [Chapter 54](manuscript/54-qwitt-refinement-and-limit.md) computes higher nonadjacent specializations and Tor transitions, and shows that the ordinary Frobenius limit retains only the unramified coefficient subring. [Chapter 56](manuscript/56-frobenius-cofiber-realization.md) recovers ramified coefficient quotients via actual Frobenius cofiber towers and computes refinement traces. Full ramified absolute geometry and its global trace remain open.

### Analytic estimates and the GRH mechanism

[Chapter 22](manuscript/22-effective-spectral-reduction.md) gives bounded-support self-adjoint operators with compact resolvent, an explicit negative-index bound and failure semidecision. [Chapter 28](manuscript/28-window-spectral-certificates.md) proves computable convergent lower and upper window-eigenvalue bounds, with an exact Dirichlet-character certificate; [Chapter 33](manuscript/33-spectral-implementation-and-strictness.md) implements general finite-parameter certification and proves strict positivity of each bounded window conditional on global positivity. [Chapter 39](manuscript/39-spectral-shift-energy.md) expresses the Archimedean term as positive increment energy, with sharp compressed-shift bounds and an exact conductor-43 window certificate. [Chapter 43](manuscript/43-asymptotic-spectral-sign.md) shows that failure of signed positivity forces linear or exponential window instability; a sublinear global lower bound is an equivalent open target. [Chapter 49](manuscript/49-twist-averaged-spectral-cancellation.md) proves growing-window positivity after averaging twists, and [Chapter 60](manuscript/60-fixed-representation-modulation-average.md) gives a fixed-representation modulation-average bound. Neither proves positivity of the original unaveraged form.

The coordinated high-priority [GRH mechanism investigation](research/grh-comparison/README.md) studies Alpöge's earlier method through Sernau and collaborators' pinned rewrite. Its source audit, dependency diagram and local cycle/rank/covolume transfer lemmas are available; constructing shortness, abundance and the lower covolume estimate for the same new arithmetic object remains open. [Chapter 61](manuscript/61-prime-sum-landau-transfer.md) gives a conditional fixed-field prime-sum route to off-line Artin nonvanishing, distinct from signed spectral positivity. The required prime-sum bound, critical-line pole exclusion and global geometric trace are not proved.

[CP-042](checkpoints/CP-042-projection-inertia-smoothing.md) also records the exact finite-packet projection cost, continuous inertia torsion comparison and actual compact-type smoothing frames, with explicit limitations. These do not solve the prioritized arithmetic Hodge comparison or unrestricted spectral estimate.

### Conditional consequences and verification

No major announced conjecture has been independently proved here, and no implication from the cotangent estimate alone to the analytic targets is asserted. The separately labeled inventories and proof notes below distinguish conditional deductions from foundational results. See the [master plan](MASTER_PLAN.md), [proof status ledger](manuscript/STATUS.md), [research checkpoints](checkpoints/README.md) and [exact computational checks](computations/README.md). For chronological developments, see the [master-plan change log](MASTER_PLAN.md#change-log) and the checkpoints; the parallel archive preserves selected research without implying PR approval or resolution of F0.5c. Independent review and Lean kernel verification remain pending. Elementary results may be classical or consequences of known techniques; no priority claim is made.

## Part I — The 41 announced Lean targets (Alpöge)

This is the original statement-release inventory, **not our list of additional consequences**. This conditional roadmap accounts for all 41 Lean statement files. It distinguishes direct geometric targets from consequences requiring stronger uniformity, further realizations, or independent arguments. It is not a list of proved theorems.

The [clues from the Lean statements](#clues-from-the-lean-statements) explain how the source definitions constrain our test constructions. The tables below instead describe the conditional routes to the announced results and the additional proof obligations.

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

Choose a bounded task in the [master plan](MASTER_PLAN.md) and follow the [agent instructions](AGENTS.md). Use focused pull requests and distinguish verified proofs, conditional deductions and exploratory ideas. Keep the thematic mathematical status above current, and record historical developments in the [master-plan change log](MASTER_PLAN.md#change-log) and [research checkpoints](checkpoints/README.md), rather than appending them to this collaboration section.
