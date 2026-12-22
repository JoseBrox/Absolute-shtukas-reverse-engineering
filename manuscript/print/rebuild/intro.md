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
