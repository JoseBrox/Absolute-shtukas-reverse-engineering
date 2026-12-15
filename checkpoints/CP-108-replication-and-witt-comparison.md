# CP-108. Independent powers, compatible degrees and Witt comparisons

15 December 2026 · Main/D · D-019 · F0.7a / F0.7b · [Plan](../MASTER_PLAN.md) · [Audit of Support](CP-108-support-audit.md) · [Previous checkpoint](CP-107-six-cuts-and-uniform-powers.md)

**Record.** Starting main and D head `f07bc452e0fb3a7cb77ecd80bc7f079b902dbe77`. Serial continuation under D-019. S-020 handoff 4d03c02269da0e02aa0e4bf7deacd87240fb0415, [Support's CP-S17](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/checkpoints/CP-S17-ulam-foundations.md), issue 49 and draft 50. T08 at 13f0107c7867357e07616d4e23a65e3d368a3204 and S16 at d0f4a72555563c800b69e19759c336e85bcc71d4. The comparison targets and sources are pinned in [references](../references.md#cp-108). No merge, specialist reactivation, formal replay or application claim.

## What should be retained?

Ulam's specification gives tests that a common foundation should pass. Support showed that two of them follow from the field structure. [The TeX proof](../research/intrinsic-comparison/ulam-height-laws.tex) gives both parts of §18(1), the scope of literal nonuniqueness, the obstruction to ordinary joint laws, and the difference between fixed-level and reindexed Frobenius. The proof of disjoint invariance works without assuming a local comparison. Full product-alphabet permutations are used. The result cannot be invoked just from our restricted block symmetries.

[CP108-A](CP-108-support-audit.md) records the disposition of all ten Support notes and authorship. Especially useful are the joint subgradient test, the finite Witt spectrum and the regular equality case of the six cuts. The latter has a compatible degree over a function field. Fixed-prime convergence of its finite-label approximations misses a total $(\log2)/3$ in the doubled test. Keep genuine integral data and the all-prime cost.

## Research results

1. **[CP108-R](../research/intrinsic-comparison/independent-blocks.md), counterexample and positive theorem.** Replicating the second of two interacting signed four-letter blocks four times changes a uniform scalar matrix rank. A pencil of bidegree $(1,3)$ gives disjoint limiting bounds, without assuming existence of the bivariate interpolation limit. This settles the proposed uniform extension negatively. For the harmonic ranks of CP105 there is now simultaneous arithmetic replication on three sums of signed profiles with the same positive amplitudes across orientations and independent counts across packets. This even permits subpolynomially growing counts. Each block uses all three directions. The positive theorem is about joint tests on summed scores.
2. **[CP108-D](../research/intrinsic-comparison/anchored-flags.md), proved on the indicated domain.** Retain three pairwise complementary middle cuts, take any number of inner cuts on one arm and one on each of the others, or refine any two sides without a bound. Dual versions and **all** deletions are allowed. The middle cuts identify two copies of a common space. The pulled-back flags reduce the problem to lines and planes there, yielding pieces of dimension at most four upstairs. On the four-space six integral splittings and four overlap arguments give the same degree on every common derived subspace. The correction costs at most $0.491$ per output row for injections, inside the existing slack. Fixed templates have uniformly finite Smith support on the replacement labels. Section 6 shows positive mass of the four-space in the one-block uniform law. No corresponding positivity assumption is needed in the harmonic proof.
3. **[CP108-W](../research/intrinsic-comparison/witt-placed-loss.md), proved on integral labels.** Separately linearizing the actual curve law at weight $d$ recovers the array with factor $d^{s-1}$ in arity $s$. Divide integrally before reduction. In each two-site placement the initial derivative of the geometric minus local value is the normalized log image index at that prime. Full pure-weight Smith lengths give the same quantity with the partition normalization. This proves (7) and (8) on the same labels as the degree, using CP099-D and Support H. For large direct sums, the normalized finite-scale gap of the whole pure-weight label converges to the intrinsic mixture of Smith data, even when weight is $o(\text{rank})$. The proof counts distinct active labels, then controls collisions by a positive generating function. Raw spectra under tensor constructions and a sum of separately evaluated gaps would be different data.

**What the hypotheses buy.** Dropping the harmonic weighting while keeping ordinary disjoint tensor composition fails by CP108-R. Dropping complementary middle steps loses the graph identification in CP108-D. The four-space case solves an unequal path type with $(d,k,l)=(4,1,2)$, but does not decompose the other paths. Dropping the integral lift in CP108-W loses the array in characteristic dividing its normalization factor. Dropping prime-tail control is unsafe even for cyclic approximations, as CP-S17-G3 shows.

## Checks

Python 3.12.16 with SymPy 1.14.0 for CP-108. Standard library only for Support's script. Assertions enabled. Run at repository root.

~~~sh
python3 computations/CP-S17/smith_check.py
python3 computations/CP-108/check.py | diff -u computations/CP-108/output.txt -
pdflatex -halt-on-error research/intrinsic-comparison/ulam-height-laws.tex
pdflatex -halt-on-error research/intrinsic-comparison/ulam-height-laws.tex
~~~

Support's check passed 600 full scalar spectra with extremes. [Exact calculations](../computations/CP-108/check.py) and [output](../computations/CP-108/output.txt) cover all six regular charts, three overlap eigenbases, seven cyclic determinants, the pencil and 37 excluded small jet systems with surviving monomials, six four-space deletions, six cross projections, twelve metric checks and 207 minors. The direct polynomial calculation on a non-diagonal matrix gives two-adic lengths $1,5,17,49,124$ in weights one through five without changing to ghosts or using the spectrum formula. The 24 finite transform checks use the scalar formula. The TeX source compiled twice to six pages with local pdfTeX. Finite checks do not prove the limit arguments. Main/D's new proofs await independent review.

## Next steps

1. Take a fourth nonempty refinement chain on the inner space, beginning with both sides of one middle mark. Classify the first new pieces before proposing an additive degree. Keep the two-sided case of at most two chains as a control.
2. Allow different amplitude patterns across the columns of the interacting test and remove the common middle cuts. Compare one-block harmonic and uniform ranks directly. Their joint products cannot agree throughout. Bound the rectangular harmonic cycle costs on the original labels.
3. Seek a common realization of the product-alphabet relabelings, saturated transports and scaled local objects. Extend CP108-W from bipartition measurements to a simultaneous value with the required crossing and restriction laws. Keep the remaining analytic and application tests in the [live queue](../mailbox/CURRENT.md).
