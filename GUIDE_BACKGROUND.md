# Background notes for the short guide

**Choose a route.** For the starting example and the current results, use the [short guide](GUIDE.md). For detailed tests on the four-site atlas, use the [technical reading paths](RESEARCH_INDEX.md#technical-reading-paths-for-the-four-site-atlas). The notes below give the broader motivation and earlier examples.

This preserves the earlier, longer orientation, including the worked cyclotomic and arithmetic background and older checkpoints. The [short guide](GUIDE.md) is the current starting point.

**Updated 19 December 2026 (selected results through CP-369).** [Main manuscript](manuscript/README.md) · [Master plan](MASTER_PLAN.md#operative-programme-after-cp-121-and-cp-122) · [Current proof status](manuscript/STATUS.md) · [How to contribute](WORKFLOW.md).

## What we are trying to build

A shtuka over a finite field joins a geometric object to its Frobenius transform. We seek an arithmetic analogue over the integers, with compatible local structures at every prime and a real size at infinity. Our goal is a common foundation for the arithmetic comparisons of Alpöge–Anonymous–Claude, OpenAI's arithmetic tensor geometry and Ulam.ai, powerful enough to produce further results.

We began from the announced Lean targets. After the proof releases we started comparing actual mechanisms, not just guessing a theory from the statements. [CP-096](checkpoints/CP-096-released-lean-proof-foundations-audit.md) records the source audit. We do not claim to have reconstructed the authors' general absolute shtuka or independently verified the complete external proof chains.

## The current frontier

The sixteen letters are the four bits taken together. Pairing those bits in three different ways describes three tensor frames on the same labels. The easy tests see one frame at a time. The hard tests compare different frames while still preserving the actual integral maps, not just the ranks that those maps happen to give.

- **One model for many local tests.** [CP-128](checkpoints/CP-128-joint-integral-grid-witness.md) replaces a collection of separate prime-by-prime witnesses with one finite integral model, for a fixed rational grid and declared tests. [CP-227](checkpoints/CP-227-beal-cross-prime-algebraic-patching.md) does something different: it builds one order carrying actual finite pieces of OpenAI's Beal construction at chosen primes. Exact equations must agree across the pieces before the order can preserve the marked values. Neither theorem proves Beal or controls an unbounded family of tests.
- **One model now covers the named tests on all six edges.** [CP-267](checkpoints/CP-267-one-literal-chart-for-all-six-edges.md) fits 207 named observations in one integral chart. It keeps the original bit cuts, both ways to split each edge, and the specified carries by independent coordinate bits. Getting all six edges into one model is new. It still leaves parity carries, arbitrary changes of alphabet, and arithmetic costs under refinement to be solved.
- **Some changes of alphabet now work on the same integral lattice.** [The parity atlas](checkpoints/CP-349-active-overlap-cone-and-seventh-orbit.md) has 36 charts and 250 tests on the original carrier. A separate four-dimensional auxiliary register that moves with the rays brings it to 292 tests, with 87 common flags and 54 preserving every old physical projection. These extensions require matching exact old comparisons: one plausible next observation failed because two existing tests forced incompatible overlaps.
- **Three charts can keep what one smaller chart loses.** On a six-slot part of the model, [the charts and their overlaps](research/intrinsic-comparison/three-chart-active-marked-atlas.md) keep the original cuts after one explicit relation is imposed. One rule determines when the relation survives restriction, at every prime and depth. This gives a concrete test for gluing, not yet a construction for the whole sixteen-letter model.

- **Agreement on shared words is weaker than agreeing on a full change of frame.** On [one loop of six labelled charts](research/intrinsic-comparison/six-cover-compression-cycle.md), the shared-word readings glue with one extra parameter. At 2 and 3 the first layer cannot see it, but the second can. Moving the entire frame instead imposes other equalities. A common model must say which comparison it preserves.
- **One word repairs a missing overlap.** When two literal projections forget different bits, their overlap can be too large. [Keeping one ordinary all-plus word](research/intrinsic-comparison/literal-marked-interface-and-common-anchor.md) repairs that interface while leaving the two tagged outputs distinct. Weighted projections can still behave differently.
- **Which maps are being preserved?** [CP-222](checkpoints/CP-222-native-anchors-and-determinant-cup.md) shows that three pairs of actual projections suffice in a restricted model. A different example keeps a perfect pairing but still loses control as the bad primes move. The lesson is to inspect the specific maps and their targets, not just to say that the model has duality.
- **Matching many observations is not matching a law.** [CP-225](checkpoints/CP-225-central-and-held-out-gaussian-calibration.md) matches prescribed central and tail cuts together. [CP-228](checkpoints/CP-228-exterior-deconvolution-tail-obstruction.md) shows why adding more cuts of that same kind cannot match the whole distribution under the stated assumptions. This tells us which part of the construction has to change.

## 1. From integers to cyclotomic geometry

For example,
```math
[12]_q=\Phi_2\Phi_3\Phi_4\Phi_6\Phi_{12},\qquad [12]_1=12.
```
At $q=1$ the prime-power factors give $2,3,2$. A cyclotomic deformation therefore remembers separate prime exponents. Habiro's completion packages compatible expansions at roots of unity; their integral intersections impose compatibility. [Chapter 1](manuscript/01-cyclotomic.md) makes these overlaps explicit. [Chapter 65](manuscript/65-witt-frobenius.md) develops actual integral Witt operations, Frobenius compatibilities, residue precision and the weight normalization.

## 2. Why count a prime only once?

The motivating sharp abc inequality for coprime positive integers $a+b=c$ is
```math
\log c\le(1+\varepsilon)\log\operatorname{rad}(abc)+C_\varepsilon.
```
For $1+8=9$, the radical is six, although the powers of two and three are much larger than their first powers. A purely local arithmetic calculation often charges the full power. A successful theory must link local comparisons and real geometry while retaining only the required reduced support in each application. [Chapter 2](manuscript/02-logarithmic.md) gives a local modification that counts a prime once; this does not prove a global bound.

## 3. The geometry is now intrinsic

The earlier programme builds genuine intrinsic models of marked curves and their finite and real cotangent metrics ([Chapters 13–14](manuscript/13-intrinsic-disc-metric.md)), with integral stabilization at reduced nodal models, explicit bounds in genus one and on the hyperelliptic Weierstrass locus. A sharp global arithmetic comparison for those metrics is still open.

The current construction adds a new layer. A filtration assigns scores to possible inputs, and a placed tensor is sensitive to the position of each leg. [Chapter 66](manuscript/66-adelic-bodies.md) packages the geometric possibilities and local costs in a common filtered-label system. On the specified integral labels:

- The placed-tensor reading of OpenAI, the weighted and successive reading of Alpöge–Anonymous–Claude, and Ulam's ordered allocation reading can be recovered from the same data. The construction has an explicit inverse at each positive Witt weight. The general polar equivalence uses an external existence theorem.
- [CP-110](checkpoints/CP-110-planar-and-replication.md) gives entropy savings on free Witt arrays using specified network and geometric results of OpenAI. It does not import the adelic existence theorem, but is not yet a wholly intrinsic unrestricted planar proof.
- [CP-121](checkpoints/CP-121-interacting-packets-and-completion.md) constructs two independently unrestricted interacting packets of noncommuting flags. Think of a packet as a group of ordered subspaces with no single common adapted basis. Scores can be added across packets before making a cut. The replacement flags have [rational and infinite-depth ranks that agree](research/intrinsic-comparison/product-universality.md) on every finite product, and [a finite arithmetic price](research/intrinsic-comparison/product-prices.md) with one transport across all primes. The actual generated rows have a compatible degree with exact projection cuts. The proof bounds normalized lattice prices without charging divergent real determinants. [CP-123](research/intrinsic-comparison/dyadic-two-packet-price.md) lowers the price allowance when one column uses both packets. The three sixteen-letter frames now [share the same four bit flags](research/intrinsic-comparison/common-bit-atlas.md), without changing a frame's internal readings. A common arithmetic bound survives for [mixed tests whose parity-dependent marks fit in one matching](research/intrinsic-comparison/disjoint-parity-sheets.md). Arbitrary mixed tests are still open: [one explicit change of basis](research/intrinsic-comparison/mixed-price-gauge.md) preserves the overlap but can make the mixed prime cost infinite.
- Physical relabelings between [jointly chartable product descriptions](research/intrinsic-comparison/alphabet-descent.md) preserve the rank and arithmetic calculations. A single crossed sixteen-letter example works. This is not an action on all diagrams at once.
- [The Ulam audit](research/intrinsic-comparison/ulam-second-audit.md) confirms and strengthens Support/S's obstruction to measurable finite-dimensional fibres in the last question of Problem 12.1. Completeness together with universally bounded-exponent torsion makes Problem 12.2 impossible as printed. Our [alternative packet category](research/intrinsic-comparison/completion-boundary.md) changes the torsion axiom and preserves the complete generic fibre and fixed-depth readings on actual packet sequences. This is a proposed repair, not a proof of Ulam's original existence request.

These are scoped written proofs, with exact finite controls and independent review of the new general proofs still pending. The old harmonic flags are a different model: the equal-threshold kernel has [positive collective loss at every prime](research/intrinsic-comparison/radial-loss.md), and its rational share is not known.

## 4. The central open problem

**The next foundational milestone is a common geometry that supports all the required mixed operations.** View the letters as four bits. Group them as pairs $12|34$ or $13|24$. Each grouping has its own working product geometry. We need a single object retaining the common bit flags *and* the mixed ranks, products, chains, primitive maps and arithmetic readings from both groupings. Then require coherence around $14|23$. This is more than a bijection of alphabets.

The charts above give a finite starting point. The next steps are to extend their shared arithmetic maps, control the costs under repeated refinement and general changes of alphabet, and make the operations compatible with Witt and Frobenius. The goal is to use those operations to derive arithmetic results, not just recognize examples of them. The precise gates are in the [master plan](MASTER_PLAN.md#operative-programme-after-cp-121-and-cp-122). The original sharp cotangent inequality in [Chapter 16](manuscript/16-global-cornerstone.md) remains open along this intrinsic route.

## 5. The separate analytic branch

Coefficient Frobenius is distinct from Galois Frobenius. The finite ramified realizations recover ordinary local Artin factors and the specified signed explicit formula ([Chapter 17](manuscript/17-ramified-spectral.md)). A genuine global trace and the requisite unbounded-window positivity are not proved here. Current period, marked-jet and Artin tests in the [master plan](MASTER_PLAN.md) help determine whether the foundation is useful in analysis as well as algebraic arithmetic.

## Other arithmetic results and contributions

**All-degree Vojta.** [CP099-V](research/all-degree-vojta/released-additive-field-errors.md) extracts a common exceptional set, polylogarithmic field-degree dependence and a separate discriminant term from released project-06 intermediate bounds. [IR77–79](research/all-degree-vojta/README.md) gives an alternative conditional subpower transfer and proof-search variant. The external proof chains have not been independently verified here.

**CP-122.** We gratefully acknowledge **Charles Hoskinson** for his [level-one comparison](research/independent/minimum-level-audit.md), the [IR79a jet-order correction](research/independent/81a-transfer-models.md#4-a-geometric-implication-with-supplied-numerical-parameters), [evaluation and matching diagnostics](research/intrinsic-comparison/evaluated-matching.md), and the [single-prime lower bound in Gras's Conjecture 7.2](research/independent/quadratic-ramification-torsion.md). We have extended the last result to simultaneous prescribed proportions at several primes on the same quadratic fields. The upper direction remains open. The [audit](checkpoints/CP-122-support-triage-and-comparison-corrections.md) and [credit record](README.md#research-contributions) identify original contributions, extensions and remaining conditions. Integration was selective, not certification of every proposal.

**CP-123 contributor results.** [Artuskg's two contributions](checkpoints/CP-123-bit-atlas-prices-and-contributions.md) study how much an arithmetic label reveals about an affine cube, and how efficiently a four-site tensor can produce crossed wires. They are useful tests and applications, not a solution to the common-foundation problem.

**CP-124.** [A tagged model](research/intrinsic-comparison/scattered-mixed-pair.md) repairs one crossed comparison but breaks another basic one. This points to a specific limitation of scalar corrections, not to an impossibility of a common geometry. The [checkpoint](checkpoints/CP-124-crossed-tests-and-integral-refinements.md) separates this experiment from the positive transport and Witt results.

**CP-125.** [On a fixed rational grid](research/intrinsic-comparison/finite-grid-witness.md), one finite calculation now certifies which primes can contribute loss. [CP-126](research/intrinsic-comparison/finite-grid-depth.md) also bounds how deep that loss can extend at each of those primes. These bounds are not uniform over grid refinements or arbitrary curved cuts.

**CP-127 changes the research target.** [A sixteen-letter example](research/intrinsic-comparison/quarter-product-obstruction.md) shows that the current chart gives two incompatible answers for a quarter and a product. The common bit atlas still works on its stated domain, but extending it to all physical relabelings will require changing the local rules for unbalanced observations.

**CP-128.** On a fixed rational grid, [one finite integral model](research/intrinsic-comparison/finite-grid-joint-witness.md) now reads every prime and depth for the chosen finite test list. What remains is to control the sizes and real metrics of such models, and to choose local data that pass the alphabet tests.

**CP-129.** [A new local chart](research/intrinsic-comparison/quarter-anchor-repair.md) passes the quarter-product test by using interacting integral flags in place of scalar residuals. It still fails another test, so it is a candidate for further revision. Separately, [one fixed-grid witness](research/intrinsic-comparison/finite-grid-all-rewards.md) now reads every local weighted determinant valuation for the chosen rows.

**CP-133.** [The polynomial two-site comparison](research/intrinsic-comparison/polynomial-gauss-atlas.md) now preserves all formal Gauss values for the specified finite catalogue even when several monomials enter one column. [The phase comparison](research/intrinsic-comparison/simultaneous-gauss-phases.md) gives exact finite-place specializations and shows why their complex sizes require a separate argument.

**Effective-source checks.** [CP-135](checkpoints/CP-135-effective-source-controls.md) gives two small pieces of Glazer’s argument inside our arithmetic tools: explicit evaluation rows in a prime-radical orbit and simultaneous correction of binomial tests. It also explains why a computable check of a chosen finite stage is not an effective way to find the right stage.

**Three flags on one lattice.** [CP-138](checkpoints/CP-138-cyclotomic-opposition-and-phase-cuts.md) constructs three flags so that any two can serve as coordinate axes and the third has the largest possible projection onto any set of blocks. The same construction works at every prime without changing basis from prime to prime. It even lets us permute the three flag names on the same lattice. It gives a building block, not the full sixteen-letter geometry. The checkpoint also explains why complex phase cuts cannot simply be reused as rational flags.

**One balanced model for the three frames.** [CP-139](checkpoints/CP-139-cyclotomic-balanced-bits.md) puts the three ways of pairing four bits on one finite lattice. It keeps the shared score of a bit or group of bits and lets the four sites be permuted on that lattice. It also gives a genuine interaction of two overlapping edge flags. These are exact balanced tests at every prime, not a solution for the unbalanced marks or arbitrary permutations of the sixteen letters.

**A compatible change of resolution.** [CP-140](checkpoints/CP-140-nested-and-saturated-grids.md) proves that a finer grid can preserve every earlier step and its integral arithmetic, while adding new exact block projections. It does not say that the most convenient formulas at different sizes automatically agree.

**Restrictions can agree on arithmetic without agreeing as maps.** In [CP-141](checkpoints/CP-141-colored-cyclotomic-quotients.md), removing pieces named by different flags in either order gives the same quotient, but the maps differ by a root of unity. The difference cannot be removed while keeping all the prescribed flag images in this particular family.

**One budget across all primes.** [CP-145](checkpoints/CP-145-symmetric-summed-prices.md) builds a common model for six edge packages with actual four-site symmetry. For a fixed collection of supported tests, the small error still tends to zero when added across all primes and depths. This concerns the integral costs beyond rank loss, not an unrestricted budget for every chart.

**The bit symmetries act on the models.** [CP-148](checkpoints/CP-148-refining-cube-symmetry.md) makes flipping a bit or permuting the four sites an actual map, not just a symmetry of the numerical answers. The refined rational grids keep their earlier supported tests. This is the symmetry of the four-dimensional cube, not every possible relabeling of its sixteen vertices.

**One crossed comparison now agrees.** [CP-152](checkpoints/CP-152-nonlocal-crossed-repair.md) changes how one frame meets another without changing either frame's own tests. The two designated score pairs then have the same joint distribution in the limit, and the specified arithmetic tests of those scores agree too. This is one repaired comparison, not a way to make all mixed tests agree at once.

**Agreement at each prime need not mean agreement across primes.** [CP-164](checkpoints/CP-164-joint-kummer-orbits.md) gives a small example: changes to roots of 3 that are legal separately at levels 4 and 3 need not come from one change at level 12. The missing information is which quadratic square roots the two levels can see together. In this finite model we know exactly what extra information to keep. This is not a proof of Schanuel.

**One set of observations can still be optimal at all primes.** [CP-176](checkpoints/CP-176-picard-obstructions-and-shared-optimal-kummer-rows.md) makes this precise for a family of elliptic functions. We cannot glue arbitrary choices made independently at each prime, but we can pick a smallest possible set of actual shared Galois observations that gives all the optimal local evaluation lattices. This is a finite arithmetic comparison, not the analytic part of Schanuel.

## Where to start contributing

1. Read [Chapter 65](manuscript/65-witt-frobenius.md) and [Chapter 66](manuscript/66-adelic-bodies.md), followed by [CP-121](checkpoints/CP-121-interacting-packets-and-completion.md) for the active foundational objects and scope.
2. Choose a precise open comparison or obstruction from the [current priorities](MASTER_PLAN.md#operative-programme-after-cp-121-and-cp-122), or a separate arithmetic question from the plan. Check the [status ledger](manuscript/STATUS.md) and [open pull requests](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pulls).
3. Follow the [workflow](WORKFLOW.md). Give an exact, attributed statement, explicit hypotheses and proof dependencies, and reproducible tests where relevant. Identify what would still remain open after your contribution.

The intellectual origins include Drinfeld, Habiro, Scholze and collaborators, Wagner, integral and prismatic comparison theory, Arakelov geometry and Pasten, and the Weil/Deninger/Connes/Consani analytic programmes. See the [full attribution](README.md#intellectual-origins-and-attribution) and [references](references.md) for precise credit.

The [previous extended guide](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2bdf071f65b9e4599bf553c343f8f145022876b1/GUIDE.md) preserves the detailed historical developments, older checkpoint commentary and original links. The [checkpoint index](checkpoints/README.md) and manuscript remain the technical archive.
