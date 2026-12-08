# CP-001 — Disc comparison

**Tracks:** F0.5a–d. **Status:** local theorem proved; global estimate incomplete. No announced inequality is assumed for the local theorems.

The source is SharpMordellConjecture.lean, especially Arithmetic.MilnorWood.IsDisc, IsMarkedDisc, MarkedReduction, HeightLe and Arithmetic.SmoothCurve.CanonicalLe. The pole-order band is [2g,4g]. The source allows formal embeddings, not just initially convergent local coordinates. Its genus-zero treatment uses separate constructions; do not apply the two-consecutive-pole argument to genus zero.

[Chapter 6](../manuscript/06-marked-discs.md) proves the smooth good-reduction construction, effective small discs from explicit presentations, and a uniform embedded complex subdisc. The remaining proof tasks are:

1. Construct an intrinsic comparison using the filtration by pole orders and principal parts in the interval [2g,4g]. Test its determinant and finite integral descent, especially at smooth good reduction. Distinguish the tangent and cotangent signs.
2. For a finite-place admissible disc, use bounded normalized series of consecutive pole order to obtain a rational-function-field embedding in fractions of convergent power series. On each closed subdisc of radius r<1, use Gauss norms as valuations; logarithmic derivatives have norm at most r^{-1}. The missing details are the analytic extension of the map to the proper curve, regularity of pulled-back pluriforms, and compatibility with the source's valuation-subring formulation. If successful, let r tend to 1.
3. At infinity the embedded subdisc already bounds the coefficient of a mass-one pluriform by a fixed constant times the inverse scale to its tensor power. This proves a local comparison, not a global upper bound for the negative sum of log scales.
4. Quantify stable degeneration and descent. A node of thickness e or two sections colliding to order e can have metric effects proportional to e; the desired conductor counts the prime only once. An argument estimating each place solely by reduced support is therefore suspect.
5. Seek an independent global constraint on the scale cost. Do not invoke assumed abc, Vojta or sharp Mordell in P0.5c.

The exact obstacle is still the existence of sufficiently large globally compatible discs, or an equivalent intrinsic comparison with uniform reduced-conductor control. The lower-level local theory does not establish that statement.
