---
title: "Absolute Shtukas: Equation-First Foundations"
subtitle: "Reconstruction from equation scores and the mixed determinant"
author: "Absolute Shtukas project"
lang: en
toc-depth: 2
---

# Introduction

A tensor is not only an array of coefficients. Its indices have names and locations, and a linear operation may use an index at one location without making it available at another. The geometry in this work assigns numerical values to such operations. Its first question is the converse: given a consistent collection of values of labelled systems of equations, what geometry can be reconstructed? A second question is arithmetic: can the same labelled equations be evaluated with real and prime-power data, without choosing a more favorable realization at each prime? A third is a comparison problem: can the resulting construction retain the original sixteen-letter atlas, including its signed maps, rather than merely reproduce some of its numerical invariants?

These questions require different answers. We construct a rational rank geometry from a suitable scalar volume, produce a planar source of the required values, and give arithmetic evaluations of the same word arrays. On disjoint supports we obtain exact integral products, including the torsion terms. We prove sharp mixed determinant comparisons on several classes, and reduce the general comparison to a bound on the actual image of one family of paired cuts. That bound is open. The construction also does not identify the rebuilt geometry with the original marked atlas. This edition presents the AP-007 rebuild as a separate theory and keeps the comparisons with original carriers explicit.

## 1. Presentations, cuts and arithmetic windows

A **placed array** is an array together with the location and alphabet of each index. A word means an actual tuple of alphabet letters, not its empirical count class unless a theorem explicitly makes that replacement. Two observations of the same word may share positions. A product is *disjoint* when its factors use separate supports; that condition does not say that different columns inside one factor are independent. In particular a pairwise Gaussian formula does not give a simultaneous scalar probability model for unrelated observations of a shared word.

Write $B=[B_1\ \cdots\ B_\ell]$ for a matrix with $m$ output rows, $X=(X_i)$ for its named column readings and $\beta=(\beta_i)$ for their real shifts. The geometric total volume is $J(B;X,\beta)$. For a prime $p$, $\phi_p$ denotes a local sampled volume and $f_p=\mathbf{E}\phi_p$ its mean, with the normalization specified in each result. In the signed comparison the scalar prime price is $-v_p$, where $v_p(p)=1$. We use natural logarithms for the prime weights and mixed determinant budgets. The tree and plane proofs use binary logarithms as indicated there. The change of base rescales a price; it does not change a congruence depth.

A **witness** is a variable quantified away after the equations have been solved. For example, imposing $Ax=0$ and retaining $Bx$ is an image of a kernel, not the image of $B$ alone. The presentation identity computes its volume from the stacked map and the constraint map, in the full presentations of AP-007.1a. This operation is distinct from solving the displayed equations anew in a residue ring. A **cut** $F_X(s)$ is the upper part of the reading at threshold $s$; we use the closed upper convention at an atom. A **window** is the interval between two named lattice levels. Its endpoint identifications let us normalize the length of a presented cut by the width of the window.

At a finite place, $\Lambda_p U$ is the primitive lift of a rational cut $U$ in the stated local model, and $(\Lambda_p U)_h$ is its image at depth $h$. The raw image of a list of cuts is $\sum_i B_i(\Lambda_p U_i)_h$. We do not replace that image by the reduction of its saturation. For integral $B$ its shortfall is
$$
 e_{p,h}(B,U)=h\,r\left(\sum_i B_i U_i\right)
            -w_{p,h}\left(\sum_i B_i(\Lambda_p U_i)_h\right),
$$
where $w_{p,h}$ is the local length in the same ambient window as the displayed image. This is a measurement of one joint map. Its marginals, its generic rank and its reductions may describe different things. For example, the kernel of multiplication by $p$ modulo $p^2$ reduces to zero modulo $p$, whereas the kernel found by solving afresh modulo $p$ is the whole input. The distinction persists when there are witnesses and is essential for the degree and mixed determinant results.

## 2. Recovering a geometry from its values

The reconstruction theorem is conditional on numerical laws, not on a preassigned rank space. These laws include block additivity, the shift and dilation rules, monotonicity under the stated column operations, and the two-column moment and ray assumptions. Put
$$
 S_B(y)=\sum_i B_i F_{X_i}(y-\beta_i),\qquad
 g_B(s)=J([B\ I_m];(X,0),(\beta,s\mathbf 1)).
$$
The second term adds a movable, identical reference at every output row. In the reconstructed geometry the volume and the left derivative are related by
$$
 \begin{split}
 J(B;X,\beta)&=\int_{\mathbf R}
      \left(r(S_B(y))-m\mathbf 1_{\{y<0\}}\right)\,dy,\\
 r(S_B(s))&=m-\partial_-g_B(s).
 \end{split}
$$
The subtraction in the integral is the full-rank lower tail. The derivative measures how much of the reference is still new at the given level. The proof takes lengths of systems with witnesses in a window, proves their independence of that window, and only then integrates the cuts. Rank-nullity applies to the actual projection of an equation system. The reconstruction gives uniqueness on the generated rank geometry, up to rank-preserving identification. It does not identify a chosen integral presentation, a word map, or an ambient metric from numerical equality.

A separate growth criterion and complementary-volume calculation establish products of ranks on disjoint supports. The realization then proceeds from wire values and their complementary presentations to copied registers and full physical words. The order of limits matters. Where a word-length ultrafilter is used, it is fixed across the comparisons under consideration; a hub limit declared ordinary is not another independently chosen ultralimit. No uniqueness of a global price system is needed for the resulting theorems.

## 3. Where the plane and the prime data enter

The active plane proof begins before any price is selected. The finite signed perimeter obstruction (AP-007.9f, §§1–5) shows a positive exponential barrier with common eventual size and precision thresholds. Its finite tree transfers use the local substitutions and routing of AP-007.9a–b, the four-point reduction and repeated two-error compression of AP-007.9d–e, and the rank and rail-order contradiction of AP-007.9c, §§2–6. The opening version of the rail-order argument describes an imported compressor; in this proof chain AP-007.9e supplies that input. This is not a claim that the published replication, tagged verification and arithmetic template conventions have been eliminated.

The next step, AP-007.9g, constructs separating prices by finite replacements and inserts geodesic segments without changing the existing prices. AP-007.9h uses the resulting strict four-point gap to obtain almost Euclidean disks. A compatible rescaled limit gives the minimal homogeneous blocked plane with the half-perimeter label law. The proof uses the stated arithmetic preorder and the equal-alphabet integral coefficient identity in CP105-P, based on Bulgaru, with the cited sector and midpoint arguments from OpenAI's curvature proof. It does not apply the released flat-existence theorem. Nor does it derive a native signed atlas, or the prescribed prices of arbitrary individual higher-dimensional configurations. The finite-ring criterion is included for comparison: a particular direct fixed-precision witness route and the active finite-perimeter route are not the same proof.

On this geometric input, the base-field height argument and joint price construction keep one starting plane while producing the finite-place data. The original full-word prime-volume proof invokes the explicitly cited simultaneous adelic comparison and geometric consequences; AP-007.22c, §1 assembles the later plane, height and selection arguments into a replacement ground comparison, with the same stated arithmetic inputs. Its §3 is the fixed-multiplicity polynomial comparison needed by the last part of the proof. The two presentations and their inputs are indicated separately. The same coefficient array, counts and column shifts are retained at every tested prime; denominator primes are kept for rational matrices. When a prescribed law is prolonged to a number field, it is recovered at a ground place by mixing over places above it with their local degree weights. This does not prescribe a correlation of arbitrary distinct prime laws, or identify each upstairs marginal individually with the ground law.

## 4. Integral operations, degree and the marked interface

The primitive product is first computed at every depth, including the cap on added valuations. The subsequent proofs construct the external product of integral towers on disjoint supports, not an unrestricted product for coincident supports. Their graph resolutions retain the first Tor when an intersection of cylinders is larger than the raw product image. Lengths, index correction and the depthwise Künneth rule are measurements of those actual diagrams; they are not consequences of multiplying the cardinalities of separate projections.

There are several degree results, and their domains are not interchangeable. On a finite reversible presentation the pairing with its reversed words fixes a determinant line and compares its induced dual lattice with the ordinary dual. Relative log covolume changes of the same represented relation have an exact product law. Absolute degrees are constructed for the stated split and independent four-letter block models, and the determinant comparison on a line has its own exact real product. A single absolute degree for the unrestricted rebuilt geometry would follow from the mixed-column estimate of AP-007.20a; that estimate and descent of the general degree remain open. A field of compatible scalar graphs at a fixed local component is also not a common global integer object. The marked scalar test shows why a bound on the raw input projection, or an equally strong native no-escape property, must precede such an identification.

The marked comparison modules retain their precise boundary. On the specified 469-coordinate word powers the coefficient filtration is recovered from the integral polynomial action, and a single shear reads the real Jacobian and the distinct unsaturated effects at 2 and 7. These theorems use the original equality marks and the corresponding finite presentations. They do not derive those marks from the scalar volume or recover the unrestricted mixed real pairing. The native determinant-one 456-core comparison is a separate benchmark: an eventual cross-track identification must carry those very labels, heads and returns, not labels chosen afterward to reproduce its rank. The proof of the original comparison remains outside this edition.

The [three-pole grade](../../../research/foundations-rebuild/consecutive-grades-on-a-three-pole-cycle.md) and its [growing mixed-clock extension](../../../research/foundations-rebuild/stable-grades-without-uniform-lifting.md) concern the supplied physical charts. They distinguish stabilization of the grade from uniform lifting of literal matching returns. They do not reconstruct an arbitrary native return system.

A [four-chart extension](../../../research/foundations-rebuild/separate-cycle-lifts-need-not-glue.md) gives the upper lift condition for a fixed raw stage coupling two return coordinates. All simple-cycle tests can pass separately while one digit is missing from the simultaneous image.

The [extra marked reading](../../../research/foundations-rebuild/one-native-reading-for-joint-cycle-lifts.md) repairs the diamond test at an adaptive precision. For a different question, [artuskg’s partition theorem](../../../research/foundations-rebuild/a-partition-test-for-changing-receiver-networks.md) classifies growing networks on one fixed carrier and fixed local menu. It bounds congruence correction uniformly exactly in the passing class, and gives prescribed real and local limits in the failing class. The unequal-depth consequence concerns direct reductions below the minimum tested depth minus a fixed correction cost.

## 5. The mixed determinant and the current frontier

For positive column prices $z_i$ and a supporting multiplicity $a$ in the column basis polytope, the determinant budget is
$$
 C_B(a)=\inf_{z_i>0}
 \left(\log\det(B\operatorname{diag}(z)B^t)-\sum_i a_i\log z_i\right).
$$
In the conjugate formulation the prime optimization takes place on each sample before the expectation. This convention is part of the assertion; interchanging its order with averaging need not preserve the bound. There are sharp results for a row or one column relation with arbitrary bit recodings, and for three underlying scores in arbitrary rank, including the stated differentiable individual-price result. The general rank estimate allowing an extra rank-dependent term is not the sharp bound.

The whole-flag theorem reads the loss from successive unsaturated images at common levels. AP-007.24a puts all competitors to one group in a single projected system, with a finite identity on the four-score control. AP-007.24b trades the full flag for one raw image along disjoint powers of the whole correlated input. AP-007.24c restricts the sufficient family to paired cuts on the same vector columns at a supporting direction; simultaneous slot permutations suffice in its stated setting. It does not assert that the raw image factors across the ends. For AP-007.24d, let $\Pr(i)=a_i/m$ and let $X(i),Y(i)$ name the right and left readings. The sharp bound holds whenever either $H(i\mid X)\ge\log m$ or $H(i\mid Y)\ge\log m$, with the actual physical readings at the other end arbitrary. This is an all-rank positive result with no bound on the number of scores. It does not bound the unrestricted paired-cut family.

Two exact copying formulas use different hypotheses. [AP-007.24r](../../../research/foundations-rebuild/an-entropy-formula-for-finite-copies.md) works for arbitrary finite supports after repeating the labels on a sufficiently large convex body. [AP-007.24s](../../../research/foundations-rebuild/a-cut-formula-for-finite-group-relations.md) works at the original sites for relations that are subgroups of finite products, including nonabelian products. [AP-007.24t](../../../research/foundations-rebuild/permuting-products-in-the-mixed-determinant.md) preserves the marked comparison and gives a sufficient three-site tensor bound using permutations of blocks in a pure tensor. The proposed bound is proved when the distinct orbit lines are independent and remains open in general.

[AP-007.25a](../../../research/foundations-rebuild/moving-subgroup-products-on-a-ray.md) permits whole subgroup products on a ray, with the original joint output and a width bound valid at every local sample. With a common final subgroup, the directional copying estimate charges its index in the whole group. The two words still use opposite contacts of the copying body.

[AP-007.25b](../../../research/foundations-rebuild/passing-row-indices-along-a-chain.md) prescribes each interior row of a chain from the next column, so the squared Frobenius norm bound has only one free row. [AP-007.25c](../../../research/foundations-rebuild/the-coefficients-needed-at-the-joins.md) disproves the proposed copying estimate even for connected tight frames. Its replacement keeps the same scalar coefficients at two placements and gives an open derivative criterion. A separate theorem characterizes when conditional row entropy vanishes under tensor powers and computes it for one relation among the columns.

The [fixed trimmed quotient](../../../research/foundations-rebuild/real-covolume-of-a-trimmed-marked-quotient.md) and [signed-cycle comparison](../../../research/foundations-rebuild/signed-cycles-and-connected-incidence.md) separate real data from prime losses in the stated charts. The [three-pair transport example](../../../research/foundations-rebuild/sharp-score-transport-in-a-three-pair-cycle.md) finds an exact relative score threshold and a boundary at which preserving the generic span is not sufficient to read the prime loss. These examples delimit the needed within-block step; none supplies a general real degree.

For the original three half-line directions the [collective volume theorem](../../../research/foundations-rebuild/collective-volumes-on-incompatible-original-downsets.md) gives a common real and prime comparison for self-dual Boolean cuts. The [critical rectangular test](../../../research/foundations-rebuild/critical-rectangles-and-the-summed-prime-loss.md) shows a strict arithmetic distinction between actual separate endpoint windows and the unperturbed summed cut at the frozen means. These cases retain the original carriers but do not cover unrestricted score cuts.

The [exact slope comparison](../../../research/foundations-rebuild/the-prime-seven-rate-at-a-critical-endpoint-slope.md) and [elementary magnitude obstruction](../../../research/foundations-rebuild/why-original-magnitude-cuts-do-not-align.md) delimit two natural transfers: from summed cuts to separate windows, and from collective Boolean cuts to the original affine score flags. The latter rules out using the original zero-cut graphs to align all positive magnitudes. It does not rule out a comparison using different marked constructions.

On the critical supporting segment, the [two-prime comparison](../../../research/foundations-rebuild/exact-two-prime-tradeoff-on-original-rectangles.md) computes the opposite changes at $2$ and $7$ on the full original endpoint rectangles. The [slot-release estimate](../../../research/foundations-rebuild/collective-metric-change-by-releasing-one-slot.md) bounds real metric change for fixed lists of literal finite original cuts, including quotients with a primitive predecessor. Its fixed-label hypothesis cannot simply be dropped, and the result does not specify a common absolute degree for the rebuilt chart.

For [one original clipped quotient](../../../research/foundations-rebuild/an-absolute-calibration-for-one-marked-clipped-quotient.md), a nested presentation of the actual sign-split predecessor and the third mark gives an absolute reference in the selected split degree. The relative covariance comparison and the literal capped prime formula use that same target. This does not identify the selected split normalizations with a general admissible degree.

The [prime-three completion](../../../research/foundations-rebuild/the-prime-three-rate-on-the-critical-face.md) evaluates the nonunit sector without a rational inversion at $3$. A [conditional two-site construction](../../../research/foundations-rebuild/conditional-calibration-on-two-original-sites.md) calibrates primitive refined pieces despite failure of an unsplit formula and gives a raw obstruction to universal zero one-row origins. The [finite carry comparison](../../../research/foundations-rebuild/a-native-test-for-the-leblanc-carry.md) matches one coefficient of Le Blanc’s Part III with the supplied Witt functor, not its global estimates.

[Two compatible split decompositions](../../../research/foundations-rebuild/when-two-actual-refinements-give-the-same-calibration.md) of a single actual marked diagram give the same conditional calibration when the raw data split and the metric is transported. The [two overlapping ties](../../../research/foundations-rebuild/the-prime-price-of-two-overlapping-ties.md) exhibit a nonlinear dyadic price in true endpoint windows. [The anchored carry quotient](../../../research/foundations-rebuild/the-marked-carry-quotient-and-its-cost.md) identifies an exact raw-versus-saturation distinction on the same measured map. None of these comparisons asserts universal splitting or a common minimizer at every prime.

[The finite overlap correction](../../../research/foundations-rebuild/overlap-correction-for-nonsplit-integral-images.md) extends the comparison to a given common integral image that does not split. The preimage of its reduction modulo one integer supplies the actual lattices whose real covolumes measure the prime-depth errors. This is a relative finite comparison, not a construction of a depth-independent degree.

[The cofinal comparison](../../../research/foundations-rebuild/cofinal-depth-from-an-almost-complete-section.md) bounds the contribution beyond one common modulus using the omitted-column quotient. [The native carry](../../../research/foundations-rebuild/cofinal-depth-on-the-two-cut-carry.md) gives a different depth scale on a marked affine rectangle. [Two tied bands](../../../research/foundations-rebuild/one-real-budget-for-two-shared-tied-bands.md) give a sharp obstruction to a common section retaining the band filtration, even after neutral stabilization.

[The successive receiver comparison](../../../research/foundations-rebuild/cofinal-depth-through-two-receiver-quotients.md) proves cofinal control after two actual restrictions and isolates the exact obstruction from saturation between them.

[The centered Smith comparison](../../../research/foundations-rebuild/centered-smith-comparison-for-nonsplit-bands.md) controls overlap on a common integral target even for all-site recoding. [The exact one-slot obstruction](../../../research/foundations-rebuild/exact-endpoint-means-and-single-slot-surcharge.md) and [paired-word companion](../../../research/foundations-rebuild/a-two-word-section-across-opposite-tied-bands.md) delimit the role of preserving the two score sums. [The minimum forest formula](../../../research/foundations-rebuild/minimum-forest-cost-for-deleting-native-readings.md) measures which intermediate gauge defects survive actual receiver deletions.

[The common-output comparison](../../../research/foundations-rebuild/a-common-output-for-two-different-native-images.md) passes from a fixed image to two actual different images through their primitive equality relation. [The prefix obstruction](../../../research/foundations-rebuild/one-original-prefix-obstructs-mixed-word-sections.md) and [replacement calculation](../../../research/foundations-rebuild/factorwise-row-retention-and-word-surcharge.md) delimit preservation of original source marks independently of the aggregate endpoint scores. [The vertex-mark criterion](../../../research/foundations-rebuild/a-vertex-mark-detects-joint-receiver-loss.md) measures which joint gauge digits an optional fixed original residue can remove.

[The integral two-flag lifting criterion](../../../research/foundations-rebuild/integral-lifts-through-two-original-flags.md) gives compatible lifts across all rectangle levels under an exact crossing condition and a constructive earlier-image test. [Compensated prefixes](../../../research/foundations-rebuild/a-common-price-for-compensated-prefixes.md) admit a cheaper score-preserving section on the paired-word patch. [The shared return mark](../../../research/foundations-rebuild/two-native-clusters-patch-at-a-shared-mark.md) separates joint receiver compatibility from separate checks.

[The nonadapted two-cut determinant](../../../research/foundations-rebuild/a-mixed-determinant-for-nonadapted-original-cuts.md) computes the exact index on the actual integral pushout with arbitrary within-cut covariance. Its arbitrary-word-price tensor formula is for literal products, not general summed-score windows.

[A common tied witness](../../../research/foundations-rebuild/one-integral-tied-witness-and-its-determinant.md) realizes the full fixed-prime limits by adjoining a score-zero marked plane, and its real budget pays the exact normalization cost. [The carry-depth calculation](../../../research/foundations-rebuild/native-clock-depths-for-the-marked-carry.md) separates the congruence depths needed for the original graph from the precisions of its observations.

In particular, the reconstruction does not at present imply a general sharp mixed determinant theorem, a presentation-independent absolute real degree, the integral sixteen-letter comparison with all original marks, or the full external arithmetic theorems. Those are different tests. Resolving one does not remove the others.

## 6. Sources and edition convention

The proof modules are reproduced from the pinned project edition, with their original attribution and stated hypotheses. Persistent is the principal author of AP-007; Euler and team contributed independent reviews and the auxiliary tests where named in the modules. The main external mathematical inputs are the cited work of OpenAI on arithmetic tensor geometry, adelic comparison and curvature; the signed comparison and related constructions of Alpöge, Anonymous and Claude; and the coefficient identity credited to Bulgaru in CP105-P. The older calculus needed in this edition consists of explicit reference lemmas, not theorems attributed to the rebuild:

- [AP-006.14a, cube rigidity and the two-chain calculus](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/cube-rigidity-for-the-local-volumes.md) and [AP-006.14b, signed grading and the raised volume](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/signed-grading-and-the-raised-volume.md) supply the indicated interpolation, signed and common-raise operations.
- [AP-006.14c, volumes of linear systems](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/volumes-of-linear-systems.md) supplies the matrix extension, witness identities, continuity and convexity rules. [AP-006.14d, ordinary reductions from positive volumes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) supplies the window comparison and positivity-to-signed reduction under its stated hypotheses.
- [AP-006.2, geometry from prime-power tests](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/geometry-from-prime-power-tests.md) supplies the specified graph, saturation and generic-point calculus. [AP-006.5, metric degree and ordered comparison](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) fixes the target scalar comparison, not the existence of the sought absolute degree.
- [CP105-P, the two-insertion calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/intrinsic-comparison/hall-crossing-obstruction.md#2-a-two-insertion-calculation-over-the-integers), §§2–3, is the equal-alphabet arithmetic identity used in the disk proof. The half-perimeter deduction uses AP-007.7i, §5, included among the proof modules.

The AP-007 modules include the one-cut bound of AP-007.22b, §2, the polynomial multiplicity comparison of AP-007.22c, §3 and the marked projective arithmetic of AP-007.20d, §§1–2. These feed the final determinant proofs; their individual conclusions should not be read as the unrestricted mixed comparison.

The BSD-inspired tests borrow a proof operation from Glazer's work; they make no claim to transfer a BSD proof.

The sections below contain the selected full proofs, not a second summary. Source notes retain the AP identifiers. Finite-ring routes that are not the active proof, native constructions cited only for calibration, and supporting lemmas outside the selected proof spine remain identified by their source links.

[A supporting lattice for actual summed windows](../../../research/foundations-rebuild/a-supporting-lattice-for-actual-summed-windows.md) transfers the supporting raw lattice to actual sums at every prime and depth, with a matching example where the winning lattice has one additional digit.

[An all-prime section and a source projection obstruction](../../../research/foundations-rebuild/an-all-prime-section-and-a-source-projection-obstruction.md) constructs an exact common primitive section and determines the distinct loss caused by making the original source band projections act.

[Three original cuts and their integral relations](../../../research/foundations-rebuild/three-cut-actual-relations.md) uses the actual common relation lattice and primitive output to extend the determinant to three cuts; even identical full raw real Gram data and separately identical pairs can miss the triple index.

[Keeping actual columns under two different score sums](../../../research/foundations-rebuild/unequal-supported-sums-and-removed-patterns.md) prunes physical patterns and original names together to control the actual raw image and its real covolume on supported windows in a fixed metric.

[The exact primes of the source projection obstruction](../../../research/foundations-rebuild/source-projection-primes.md) determines exactly which three primes are unavoidable in the original projection problem, and shows that minimizing their individual charges need not minimize total index.

[Uniform relation loss for many original cuts](../../../research/foundations-rebuild/uniform-multi-cut-relation-loss.md) bounds accumulated relation losses uniformly in the number of cuts in a common chart with few sites using all three directions; a fixed projected template shows why the chart hypothesis matters.

[Three tensor factors do not attain the separate prime bounds](../../../research/foundations-rebuild/three-factor-projector-obstruction.md) gives a three-factor obstruction to attaining the separate projection-prime lower bounds simultaneously, at every scalar rank.

[One retained section for many actual score windows](../../../research/foundations-rebuild/uniform-original-offer-windows.md) gives one all-prime and real comparison when many scored windows admit the same original offers, with an explicit directional complexity bound.

[Literal common images and their real and prime costs](../../../research/foundations-rebuild/literal-overlap-and-dual-volume.md) separates the literal common lattice from common offers and fresh modular overlap, and gives exact arithmetic and real comparison terms.

**Shared interfaces and literal intersections.**

[Repairing original cuts across bounded integral separators](../../../research/foundations-rebuild/bounded-integral-separators.md) derives a uniform bound when original equality witnesses span narrow interfaces with bounded integer coordinates, even with linearly many incompatible sites.

[One common vertex scaling for graph window intersections](../../../research/foundations-rebuild/one-gauge-for-graph-window-meets.md) uses one consistent scaling for the actual original signed columns to bound the literal intersection in one real metric and at all primes and depths.

[Quadratic real cost at the same full supporting profile](../../../research/foundations-rebuild/quadratic-real-meet-at-full-support.md) shows that window-specific scalings do not suffice, even when original columns are short and every ordinary and fresh prime defect vanishes.

[Keeping one original site projector at five primes](../../../research/foundations-rebuild/one-site-projector-at-five-primes.md) proves the exact site-projector release needed for all depths at five specified primes, with the original name counts and a single real budget.

**Extracting actual overlap data from the original marks.**

[Integral separators and cycle repair from original addresses](../../../research/foundations-rebuild/native-address-cycle-repair.md) extracts actual separators and exact cycle relations from original marked affine cuts, with a separate bounded-width raw-index obstruction.

[Exact locality and higher relations for original affine faces](../../../research/foundations-rebuild/native-affine-face-repair.md) gives precise all-prime and same-metric losses from omitting local relations or one original face, even when the full raw output is preserved.

**Price profiles on a common raw image.**

[Original-price tests for a literal meet and a sharp tensor index](../../../research/foundations-rebuild/original-price-gates-and-tensor-index.md) distinguishes real common lifts, price-order-adapted exact integral lifts, and one fixed integral section; a fixed array forces the sharp index even with primitive raw windows.

[Independent word prices on an exact original overlap](../../../research/foundations-rebuild/original-word-prices-on-a-native-meet.md) preserves a full common supporting profile and literal raw overlap on genuine thin original charts, allowing independent arbitrary prices while paying the actual source lifts.

**Genuine windows, controlled prices, and a literal all-prime repair.**

[Ternary repair under original summed-score windows](../../../research/foundations-rebuild/ternary-repair-under-original-windows.md) proves an exact primitive-prefix repair on genuine nonproduct upper windows, and identifies the failure of carrying forward a single old template.

[Large relation loss on two actual balanced windows](../../../research/foundations-rebuild/opposed-balanced-window-relation-loss.md) keeps exact original opposed endpoint cuts and separates exponentially large true relation loss from at most quadratic cumulative raw loss.

[Sharp tradeoff for bounded original word prices](../../../research/foundations-rebuild/sharp-arbitrary-word-price-spread.md) gives the exact worst price-growth slope under an index budget, even for independently priced original words.

[An exact native crossover between price and integral index](../../../research/foundations-rebuild/native-index-price-crossover.md) computes the all-lattice optimum in rank three and constructs exact tensor lifts for structured prices.

[Keeping one original site projector at every prime](../../../research/foundations-rebuild/one-site-projector-at-all-primes.md) upgrades the five-prime comparison to integral equality with the same original Gram budget and preserves the exact minimum projection release.

**Mixed score weights and averaged primitive profiles.**

[Bounded integral repairs in the opposed summed-score window](../../../research/foundations-rebuild/opposed-window-integral-repairs.md) repairs all common-coordinate summands by actual three-site equalities and leaves a subleading same-metric correction.

[Four-site relations on the original opposed windows](../../../research/foundations-rebuild/opposed-window-four-site-projection.md) proves a sharp four-site requirement on the original unbuffered projection, not on the full kernel.

[Primitive priced prefixes through one common boundary](../../../research/foundations-rebuild/primitive-priced-prefixes-through-a-common-boundary.md) localizes the arithmetic surcharge and keeps the original real cost controlled on a growing marked graph chart.

[Scalar averaging at an exact pointwise index cap](../../../research/foundations-rebuild/scalar-averaging-and-exact-pointwise-index.md) proves a sharp fractional price bound by actual primitive splitting, while saturated index costs cannot be averaged away.

[Minimal mixed support and stronger original projectors](../../../research/foundations-rebuild/sparse-all-prime-projector.md) gives a sharp eight-name repair in adjacent blocks and a strict original named-projector refinement, with a separate rank-one obstruction to any four-way partition.

[Bounded repairs for two actual balanced score-weight classes](../../../research/foundations-rebuild/balanced-weight-classes-repair.md) gives bounded original repairs and a subleading real and prime residual for genuine opposed windows with weights one and two.

[Sharp locality for charge exchange in original weighted windows](../../../research/foundations-rebuild/two-weight-charge-locality-obstruction.md) proves a sharp support lower bound for larger coprime weights on a primitive raw summand, with explicit original lifts.

[Moving labelled quotient charts](../../../research/foundations-rebuild/moving-labelled-quotient-comparison.md) align the original columns by a signed integral map and compute the visible-boundary obstruction. A low-rank factorization and actual short lifts control the prime and real losses through each fixed price order.

[Uniform repair for weights one and two](../../../research/foundations-rebuild/uniform-repair-at-weights-one-and-two.md) gives at most four-site repairs with exponentially small residual per output rank for every assignment of the two weights. The rare weight-one argument uses the even-parity presentation and the original common coordinates at weight-two sites.

[Three whole original pattern blocks](../../../research/foundations-rebuild/three-whole-original-pattern-blocks.md) gives the sharp maximum in the fixed rank-one three-factor array. The same original section is exact at every prime and every block pays for itself at all original prices.

[Rooted discrepancies on original overlaps](../../../research/foundations-rebuild/rooted-marked-overlap-discrepancies.md) determine the literal simultaneous congruences. Identical single and pair Smith data, vanishing cycle remainders and equal optimized prices need not determine the common integral index. [A native tied-band test](../../../research/foundations-rebuild/minimal-separators-in-moving-tied-bands.md) shows the least separator can have nearly full rank while the actual relative index cost per rank is exponentially small.

[Two overlapping original score equations](../../../research/foundations-rebuild/two-overlapping-original-score-equations.md) admit six-site repairs with exponentially small residual per output rank when each of three classes has a positive proportion. [Rare classes](../../../research/foundations-rebuild/rare-class-raw-loss-in-two-score-windows.md) can force a positive limiting raw loss even when three-site repairs make the relation loss small.

[Four classes of original scores](../../../research/foundations-rebuild/four-class-original-charge-polygon.md) admit bounded simultaneous integral repairs in a stated near-balanced range. [Rare corners](../../../research/foundations-rebuild/rare-corners-of-original-charge-polygon.md) distinguish persistent raw loss from a higher-depth source relation that four-site repairs remove.

[Exact original rare-block prices](../../../research/foundations-rebuild/exact-native-price-and-eigenspace-gluing.md) retain the single raw surcharge even when the real determinant splits. [One two-level original price](../../../research/foundations-rebuild/exact-index-for-a-two-level-original-price.md) forces a growing additional index without losing geometric support, with exact simultaneous ordinary caps.

[An additional delay-preserving reading](../../../research/foundations-rebuild/additional-delay-preserving-original-reading.md) gives a sharp simultaneous ordinary cap even before selecting a named section. [An original score cut and marked row](../../../research/foundations-rebuild/a-score-cut-and-marked-row-after-a-paid-section.md) give an exact same-rank index gap on the fixed paid allocation. Neither contradicts the full-window or separately transported comparison.

[Fixed integral score matrices](../../../research/foundations-rebuild/fixed-original-score-matrix.md) admit bounded original repairs and exponentially small rank-normalized residuals for all fixed positive class proportions on the stated chart. Rational feasibility can still miss a literal degree, and sparse matrices can force long original exchanges.

[Nested original price levels](../../../research/foundations-rebuild/nested-original-prices-and-depthwise-optima.md) give exact ordinary prime-depth optima under separate prefix budgets. Actual repeated spectator axes permit one common lift; a single aggregate slope budget can force conflicting optima even on a full retained chamber.

[Small exchanges after a paid section](../../../research/foundations-rebuild/small-name-exchanges-after-a-paid-section.md) exclude repairs by up to four changed names in the fixed AP26J partition while keeping the rank-two marked row and exact uncut raw target. The last candidates fail on the original raw target before any price test; a larger exchange remains open.

[Two adjacent physical equality cuts](../../../research/foundations-rebuild/three-site-overlapping-native-lift-flag.md) distinguish joint name restriction from the ordinary lattice intersection: six ranks and two additional torsion axes per 125 marked output directions. One actual section attains all stated finite caps under separate one-step slope ceilings. [Two price predicates sharing a pair](../../../research/foundations-rebuild/disjoint-pair-original-prices-and-depth-tradeoffs.md) give a genuinely different chart where even separate ceilings and the same price monomial need not admit one depthwise optimizer.

[The five-exchange strengthening](../../../research/foundations-rebuild/five-name-exchange-obstruction.md) excludes five changes as well in the same fixed rank-two comparison. A divisible row would contradict the original normalized uncut determinant, and the four remaining cases have explicit raw-target annihilators. At least six changes are necessary; sufficiency is open.

[Four adjacent original sites](../../../research/foundations-rebuild/four-site-original-overlap-raw-frame.md) have a 74-row ordinary meet, with one shared square row. The literal disjoint outer joint image requires an extra digit on that row. The [symmetric original price law](../../../research/foundations-rebuild/symmetric-original-prices-on-four-sites.md) gives exact inherited lift slopes and fixed-budget depth comparisons, and shows why a single scalar budget can still force different optimal lifts at different depths.

[Literal U/W/I meets on the signed 456 core](../../../research/foundations-rebuild/literal-uwi-meets-on-the-signed-456-core.md) separate the actual transported overlap from the larger named target overlap. The missing 26 directions form a free defect entirely in the U mark, not a finite index to pay. [The literal 457 receiver border](../../../research/foundations-rebuild/coarea-of-the-literal-457-receiver-border.md) has a primitive kernel and image and admits real coarea at its actual rank for supplied metrics; the old word-metric cross pairing is not the singular spectrum of the 456 comparison.

[Common marked minors on the cyclic rectangular orbit](../../../research/foundations-rebuild/cyclic-rectangular-orbit-common-minors.md) give the supporting-orbit comparison for this actual incompatible Gaussian example at common left aperture. The [prefix transport control](../../../research/foundations-rebuild/cyclic-orbit-prefix-transport.md) separates simultaneous physical permutations from equivariance of retained coefficient positions. A [restricted-Jacobian comparison](../../../research/foundations-rebuild/restricted-jacobians-on-padded-marked-orbits.md) measures a conditional cost on a different Gaussian orbit and separates it from an unconditional finite step-flag obstruction.

[The unequal-aperture cyclic proof](../../../research/foundations-rebuild/unequal-apertures-on-the-cyclic-rectangular-orbit.md) uses the triangular targets of the two literal left graph lifts to retain the same signed raw/real witnesses with increased capacity slack. [The two left graphs](../../../research/foundations-rebuild/the-two-literal-left-aperture-graphs.md) also give the separate exact strict-image meet and sum caps; these are not asserted for arbitrarily clipped images.

[The moving-band profile](../../../research/foundations-rebuild/joint-support-on-the-moving-band.md) verifies both endpoint and all original label derivatives on the open shoulder; [the selected signed leaf comparison](../../../research/foundations-rebuild/literal-moving-bands-raw-control.md) detects differences at fixed primes without identifying the full admitted images. [Three original apertures](../../../research/foundations-rebuild/three-companion-apertures-on-the-cyclic-rectangular-orbit.md) extend the cyclic same-minor estimate in one coefficient metric. [Their separate raw comparison](../../../research/foundations-rebuild/three-aperture-raw-composition.md) shows that requiring a middle window can cost an extra digit although the literal graph maps compose. This does not give a bound for arbitrary interacting cuts.

[A chain of strict apertures](../../../research/foundations-rebuild/nested-left-aperture-chain.md) has an exact ordinary prime-loss formula. The extra aperture cost is bounded by the total width when the endpoints already cover the intermediate prime exponents; an interior-only prime can instead charge an old band. [Subdividing one reading](../../../research/foundations-rebuild/nested-aperture-subdivisions-and-simultaneous-cuts.md) preserves its witness, but requiring two distinct supporting thresholds on the same words can leave exponentially little rank even when the separately generated images meet in nearly full generic rank. [The moving-band comparison](../../../research/foundations-rebuild/common-minors-on-the-moving-band-orbit.md) uses different original signed minors on the two sides of the switch. Those same minors control raw prime losses and the weighted coefficient determinant, not physical lift norms or new explicit summed rates at 2 or 3.

[Separately generated aperture windows](../../../research/foundations-rebuild/ordinary-overlap-after-separate-aperture-generation.md) retain the leading fixed-prime bound on their ordinary overlap. With exact original source lifts on both sides, the extra loss stays subleading. [Interior readings](../../../research/foundations-rebuild/an-interior-aperture-in-separately-generated-supporting-images.md) extend this to a [growing nested family](../../../research/foundations-rebuild/growing-nested-supporting-apertures.md) under a uniform tolerance in the same fixture. The common price estimate is on the coefficient Gram, not the norm of physical lifts. [Matching one original word per reading](../../../research/foundations-rebuild/one-word-incidence-after-separate-window-generation.md) cannot recover nearly full common rank, so the positive construction needs combinations of original words.

[Combinations of original words](../../../research/foundations-rebuild/paired-multiword-price-degrees.md) can retain the two readings’ leading price budgets on one ordinary overlap, even when their formal price orders differ. [Crossing two distinct cut parameters](../../../research/foundations-rebuild/strict-crossed-apertures.md) gives a common strict integral chart despite noncommuting physical projections; a [compensated pairwise fixture](../../../research/foundations-rebuild/supporting-windows-for-compensated-crossed-apertures.md) also has genuine supporting windows with the same leading prime bounds under one coefficient Gram. [At fixed positive prices](../../../research/foundations-rebuild/fixed-positive-prices-on-paired-lifts.md) a local coefficient-route comparison can reverse; the global comparison of physical lift norms needs extra metric hypotheses.

[A growing compensated crossed family](../../../research/foundations-rebuild/growing-compensated-crossed-windows.md) has one original supporting comparison on the outputs after separate generation. Its [strict prime bound](../../../research/foundations-rebuild/strict-clock-envelope-on-a-crossed-aperture-rectangle.md) does not grow with the number of cuts; the actual score deletions impose a separate growth condition. The four corners do not detect every interior prime digit. [The original second-row projection](../../../research/foundations-rebuild/support-collapse-in-the-original-second-row-group.md) has full row rank as a map, but the image of each admitted full-array window occupies only an exponentially small fraction of that row group. The strict marginal clock is not the actual projected rate at these thresholds.
