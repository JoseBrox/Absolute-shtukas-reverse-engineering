# 15 — Effective chart bounds for the pole-band construction

**Status:** an explicit terminating algorithm on supplied finite algebraic atlas and metric data. The construction of all such data from genus and marking count and a certified comparison to the Wolpert norm have not yet been implemented or fully audited. No bound of the size in the Lean release is asserted. Track F0.5d.

**Sources.** The effective chart approach uses standard algorithms for polynomial ideals, finite module presentations, normalizations and quantifier elimination over real closed fields (Tarski–Seidenberg), in addition to the classical stable moduli construction; see [effective charts](../references.md#controlled-reduction-and-effective-charts). The algorithm assumes the finite algebraic data specified below; it does not construct an effective global inequality or a new general decision procedure.

## EFF1. The normalized blowup construction is algebraic

For a specified affine chart of a generically smooth stable marked family as in U1, the necessary algebraic data are:
- equations for the family and its marked sections;
- the relative parameter $u$ and a basis for $`R^1\pi_*\mathcal O`$ on the chart;
- the boundary columns of the finite principal parts through order $4g$ in that basis.

They are finite data of ordinary coherent cohomology on a projective family. The standard computational approach is a graded module presentation and a finite complex for relative cohomology, computed by syzygies and projective cohomology; one refines affine base charts to trivialize the locally free Hodge module. Boundary maps are computed from the finite principal-part exact sequence. For this chapter, regard these presentations as given or certified separately; an arbitrary unverified numerical approximation to the boundary map is not sufficient.

Compute the ideal of maximal minors of the early boundary matrix, its Rees algebra (by elimination), the standard affine charts of the blowup, and their normalizations. Over a number field these are standard exact algorithms for finitely presented algebras. On each normalized chart use the Cramer quotients of U1 to obtain the high-pole principal parts. The zero obstruction lifts to a section of $\mathcal O(kP)$ by U1; a lift can be found by exact module equations in a presentation of the global section module, or by enumerating rational functions and checking the finite regularity and principal-part conditions. The existence theorem ensures termination on such a chart. The normalization, divisions, and checks take place in the coordinate algebras, not in floating-point arithmetic.

Thus U1 reduces to ordinary finite algebraic computation given the indicated input. It has not been run on a universal atlas in this project.

## EFF2. Uniform analytic radii by real quantifier elimination

Let the resulting family charts be given over a number field, including:
- finitely many relative étale presentations at the smooth distinguished section;
- the normalized rational functions $`F_k`$ of all pole orders $2g\le k\le4g$;
- an independently specified positive cotangent metric whose values on the chart frames are semialgebraic over the real algebraic numbers (e.g. a metric given by ratios of projective section norms).

The charts may lie on proper modifications of the original base. Suppose a compact semialgebraic subset of the base is given by polynomial equalities and inequalities in real and imaginary parts. Assume these charts cover its inverse image as in U1. Then all required uniform scale choices can be computed, without using numerical compactness or estimating an unknown radius.

**Proposition EFF2.** There is a terminating procedure producing a positive integer $M$ and a uniform bound

```math
-\log|\mu|\le-\log\|dt\|+\log(64M^3)
```

for the normalized pole-band discs on the smooth fibers over the given compact set.

**Proof.** On each chart translate the smooth implicit-function presentation to its section point, invert its constant transverse Jacobian, and write the equations as in M2,

```math
w=b u+G(u,w),
```

with the terms of $G$ of total degree at least two. Write $`u^kF_k=A_k/B_k`$ with constant numerator and denominator one in these centered coordinates. Shrink the algebraic charts where needed for the nonzero denominators. These expressions and their coefficients are rational functions of the base parameters on finitely many chart domains. The values of $`F_k`$ at the other marks are also regular or given by rational expressions with specified nonvanishing denominators. The norm of the frame $du$ is a positive semialgebraic function.

For an integer $M\ge1$ impose the finite inequalities that all the following quantities be at most $M$: the absolute values of the $`b_i`$, the sums of coefficient moduli times total degree in each polynomial $`G_i`$, the sums of nonconstant coefficient moduli of the $`A_k,B_k`$, the marked-value moduli, and the norm of $du$. All are semialgebraic conditions, with square roots of sums of squares expressed by auxiliary nonnegative variables. The condition that every base point of the given compact set have a lift to at least one of the finite charts satisfying these bounds is a first-order sentence over the real algebraic numbers, using existential quantification over lifts and a universal quantification over the base set.

Test this sentence for $M=1,2,\ldots$ by the decision procedure for real closed fields. Some integer works: properness gives compact inverse images, each point has a chart with all quantities finite and continuous there, and finitely many sufficiently small relatively compact neighborhoods cover the inverse images. Thus the search terminates. The procedure can use rational strict upper estimates without changing termination.

For any successful chart take $\nu=1/(64M^2)$. M2 proves the pole-band coefficient bounds at scale $\nu$ in $u$. Its marked-value inequalities follow from $|\nu|^k M\le1$ for every $k\ge2g$. If $u=\lambda t+\cdots$, then $\mu=\nu/\lambda$, and

```math
-\log|\mu|
=-\log\|dt\|+\log\|du\|-\log\nu
\le-\log\|dt\|+\log(64M^3).
```

This proves the claim. ∎

Real quantifier elimination is used only to certify the uniform chart bound. It does not decide the number-theoretic height inequality; the compact base set is a complex algebraic parameter space, not a set of rational points satisfying a prime-support restriction.

### Moduli-wide version with explicit atlas data

There is a useful alternative to specifying compact sets explicitly. Given an explicit finite-type atlas of the stable marked moduli stack, together with a finite-type isomorphism groupoid and the chart data above, test instead the sentence:

> Every complex point of the original atlas represents a marked curve isomorphic to the fiber over a point in one of the normalized charts satisfying the bound $M$.

The isomorphism relation and chart maps are algebraic; with a semialgebraic invariant metric the entire sentence is again decidable in real closed fields. Termination follows from properness of the stable stack, using finite compact chart representatives and the proof of U2. Invariance of the frame norm under marked isomorphism ensures that the bound transfers to the original fiber.

A standard way to obtain a finite-type atlas is the Hilbert scheme of stable marked curves embedded by the third power of the logarithmic dualizing bundle. An isomorphism of two such embedded curves is induced by a projective linear change of basis, so the isomorphism relation can in principle be specified by finitely many polynomial conditions. A positive power of the cotangent line can be descended to the coarse moduli space over characteristic zero, and projective presentations there give semialgebraic metrics. The explicit computation of the relevant Hilbert locus, atlas/groupoid, descent line and all the cohomology data in EFF1 has not been completed. The algorithm proved here is conditional only on these **finite algebraic presentations**, not on an announced number-theoretic inequality.

For the exact Wolpert norm in Chapter 13, its continuity is proved, but we have not supplied a semialgebraic presentation or an effective uniform comparison with the chosen algebraic metric. For a sharp effective upper height estimate one may work directly with the specified algebraic metric and EFF2; a computable global conductor bound for that metric would then suffice. The current algorithm does not by itself give the source's explicit Ackermann constants, nor even a numerical value of $M$ without actual atlas input.

## Remaining effectivity tasks

1. Produce and audit concrete atlas/groupoid and cotangent-line presentations for fixed small $(g,n)$, then execute EFF1 and EFF2.
2. Generalize the explicit input production uniformly in $g,n$ and track field degrees of algebraic chart lifts (or avoid enlarging fields by suitable algebraic descent).
3. Make the independent global positivity theorem effective once a valid proof of it is found. The local exceptional locus of the high pole band is empty; this says nothing about possible exceptional loci in higher-dimensional Diophantine inequalities.
