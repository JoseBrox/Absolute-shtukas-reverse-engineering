# Conditional expectations on the original integer vectors

**AP-007.34x8j through 34x8j3, 30 December 2026.** These are four standalone mathematical proofs in the equation-first series. Independent audits have passed for [the finite construction](ap34x8j-conditional-gaussian-moments-audit.md) and [the sharp comparison on the original pair](ap34x8j3-simultaneous-least-lifts-audit.md). The independent audits also passed for [the original finite graph, degree, and mean criteria](ap34x8j1-j2-original-graph-and-mean-audit.md). The [first paper](print/exact-conditional-gaussian-moments-on-integral-lattices.pdf) gives the finite construction. The [second paper](print/the-least-degree-for-two-marked-systems-of-equations.pdf) computes the least degree on two of the original systems. The third gives a general test for recovering both least representatives and the fourth computes the answer for those systems. The results have different hypotheses from the comparison with signed maps on sixteen letters.

## Why take a conditional mean?

The least real solution of $x+2y=1$ is $(1/5,2/5)$. It is not an integer vector. One can, however, average a finite collection of integer solutions to obtain exactly this vector. One can do it separately after fixing the residue of $y$ modulo 14. The problem becomes more restrictive when one collection must have the right averages for many different observations, including the fibers near the edge of its support.

[Theorem 1 of 34x8j](print/exact-conditional-gaussian-moments-on-integral-lattices.pdf#page=2) solves this problem for any Euclidean lattice and any fixed finite list of linear observations with rational kernels. Choose a modulus and a moment order. At large scale the construction gives a finitely supported probability law on the lattice. On every occupied exact fiber all compatible residue classes have equal probabilities. Within each class the moments through the selected order are exactly those of the corresponding Gaussian conditional law. For rational metrics at integer scales a uniform multiset of polynomial size in the scale suffices. The polynomial depends on the fixed data.

The proof corrects a truncated lattice Gaussian by solving for the moments on all fibers at once. The essential estimates control the support in [division by lattice differences](print/exact-conditional-gaussian-moments-on-integral-lattices.pdf#page=5) and keep [the boundary correction](print/exact-conditional-gaussian-moments-on-integral-lattices.pdf#page=12) small enough for positivity. A complete [numerical example](print/exact-conditional-gaussian-moments-on-integral-lattices.pdf#page=14) fits on a plane in three coordinates.

In the same finite experiment, repeated conditional averages implement the finite subgroup averages and the real polynomial projections. One can recover the degree of the entire lattice of relations among a list of subspaces. On four bits this works for the 643 product partitions from the three pairings. Three parity readings can lose one binary digit although no pair does. See [the determinant and the four-bit calculation](print/exact-conditional-gaussian-moments-on-integral-lattices.pdf#page=19). The initial metric is data in this theorem.

## Which pairs of integer vectors can be used?

Start with a joint Gaussian in a real subspace. At finite level prescribe a subgroup of allowed residue tuples. Every sample with the required second moments must lie on the real support. Its integral points have to supply all the prescribed classes. If two classes have the same finite observation, their difference must also lift to an integer vector in the exact kernel of the observation on that support. [Theorem 1 of 34x8j1](print/the-least-degree-for-two-marked-systems-of-equations.pdf#page=2) proves sufficiency as well as necessity. The kernel test depends on whether one reduces a reading in its actual image lattice or in an ambient lattice.

The application uses the two [original 168-coordinate systems](../../mailbox/AP-007-34x8h-cp397-distinct-stage-boundary.md) with the same five equations. One has one fewer tied copy at each of six tags. On the literal intersection a total is divisible by four. In the first four-output image one congruence at seven is required. The forward map preserves the four readings. The two real metrics stay as given on their respective sides.

The original real pair comes from projecting a single standard Gaussian to the two systems. At $M=2^h7^d$ with $d\ge1$ it can use at most the fraction $\gcd(M,106)/M$ of the prescribed forward graph. [Propositions 5 and 7](print/the-least-degree-for-two-marked-systems-of-equations.pdf#page=9) compute this loss and give a repair using only the fourth reading. The entire graph becomes available, including the conditional tests of Theorem 6.

[Theorem 9](print/the-least-degree-for-two-marked-systems-of-equations.pdf#page=14) gives the sharp minimum log covolume, including the integer index and the determinant of the real covariance on its support. Both marginal metrics and every correlation involving the kernel of either four-output list stay fixed. The rank and norm bounds apply to the cross-correlation after the kernel variables are conditioned on. For $N$ copies the rank must change by at least $N$. The optimum holds even when different copies can be correlated with each other. At a minimum the projections on the common physical subspace agree in every direction except the one measured there by the fourth reading.

[Proposition 18](print/the-least-degree-for-two-marked-systems-of-equations.pdf#page=25) distinguishes the two marginal conditional means from the conditional mean given both matching values. A specific common integral record excludes simultaneous recovery of the two marginal least lifts on that minimum-degree support. No isometry of the two original least sections, general height comparison, or complete signed sixteen-letter comparison follows.

## When do both least representatives survive a joint observation?

The [third paper](print/recovering-least-lifts-from-joint-observations.pdf), AP-007.34x8j2, starts with two measured spaces and an invertible linear identification of the observed values. Retain the marginal covariances and every correlation involving either kernel. On a matched pair of values, observing the second value can reveal a component in the first kernel. The problem is to make the two conditional means equal their individual least representatives, for every match.

[Theorem 3](print/recovering-least-lifts-from-joint-observations.pdf#page=4) gives an exact construction and determinant formula when all contributions from the kernels remain possible at a match. [Theorems 6 and 7](print/recovering-least-lifts-from-joint-observations.pdf#page=9) compute the minimum dimension. When only one reading receives a contribution from the kernels, two counts of positive eigenvalues suffice. Requiring rational support can cost at most two further dimensions in total. [A five-dimensional example](print/recovering-least-lifts-from-joint-observations.pdf#page=12) attains this loss over the rationals and on actual integer records. In the one-sided case the loss vanishes on four copies, even if the copies can interact.

The [finite lifting test](print/recovering-least-lifts-from-joint-observations.pdf#page=13) explains how integer records can force the assumption about the kernels. [Theorem 15](print/recovering-least-lifts-from-joint-observations.pdf#page=15) also treats singular laws when it fails. [Theorem 16](print/recovering-least-lifts-from-joint-observations.pdf#page=16) reduces the optimal positive determinant for any number of copies of a single contributing direction to one real minimization. [Proposition 17](print/recovering-least-lifts-from-joint-observations.pdf#page=17) shows why even correct joint means may leave the wrong conditional variances.

## Both answers on a matched pair of readings

The [fourth paper](print/the-degree-of-simultaneous-least-lifts.pdf), AP-007.34x8j3, applies this test to the same 168 coordinates. It retains the equations, the residue graph and each marginal covariance. A comparison is a joint Gaussian covariance with rational support, subject to the stated finite tests. The answer for the original correlations involving either kernel is as follows.

| Requirement for one copy | Dimension | What happens at matching values |
|---|---:|---|
| Project one standard ambient Gaussian | 73 | Only part of the prescribed residue graph occurs |
| Realize the full graph and recover the least lifts separately at minimum cost | 74 | A joint observation can change the means |
| Recover both least lifts on every matching joint observation | 75 | Both means agree with the separate answers |

The [integral test](print/the-degree-of-simultaneous-least-lifts.pdf#page=5) uses a diagonal class with aggregate $(1,0,0,0)$ and a linear form that is a unit at seven there. Requiring exactly matched lifts of this class in each copy suffices for the dimension conclusion of [Theorem 3](print/the-degree-of-simultaneous-least-lifts.pdf#page=7). The [minimum degree](print/the-degree-of-simultaneous-least-lifts.pdf#page=9) includes both the extra integer index and the exact determinant of the real covariance. Even when all the copies can interact, the optimizer for the original kernel correlations is a direct sum. The [stability estimate](print/the-degree-of-simultaneous-least-lifts.pdf#page=18) bounds the mean square deviation from this optimizer in terms of the excess degree per copy.

After conditioning on both kernel components, the optimal covariance of the two remaining lists has determinant $\kappa$ per copy in unit marginal metrics. [Theorem 11](print/the-degree-of-simultaneous-least-lifts.pdf#page=15) gives $0.28027084344678<\kappa<0.28027084344679$ and proves that $\kappa$ has degree thirteen with every positive integer power irrational. Arbitrary positive sample weights attain the minimum for finite moment tests. [Uniform multisets](print/the-degree-of-simultaneous-least-lifts.pdf#page=16) approach it with the means still exact.

One can also change the contribution of the first kernel to the second reading by a matrix on the copies. Each nonzero singular value contributes its own determinant factor. The [jump when it vanishes](print/the-degree-of-simultaneous-least-lifts.pdf#page=14) comes from an equation on the conditional mean that disappears at zero. [Preserving both conditional variances](print/the-degree-of-simultaneous-least-lifts.pdf#page=20) requires removing that entire rank-one correlation in each copy. Every correlation between the two kernels and both individual metrics can still be kept. These statements compare the original systems on the specified joint observations. The further signed operations on the sixteen-letter construction remain open.

## Reproduction and status

- [First TeX source](print/exact-conditional-gaussian-moments-on-integral-lattices.tex), [second TeX source](print/the-least-degree-for-two-marked-systems-of-equations.tex), [third TeX source](print/recovering-least-lifts-from-joint-observations.tex) and [fourth TeX source](print/the-degree-of-simultaneous-least-lifts.tex). Use pdfLaTeX with repeated passes until references stabilize. The sources are self-contained.
- [Integer enumeration](../../computations/support/conditional_integral_observations.py) uses only Python 3. It checks all 127 points and 393,216 records in the plane example, 156 ordered fiber tests, all four residues, the partitions and joint images at six moduli.
- [Exact matrix check](../../computations/support/cp397_joint_covariance.py) reconstructs the original 168 coordinates. It checks the projection, dual lattice, orthogonal lengths, the two nontrivial singular factors, the common mark, and the difference of the two least sections. The five dual minors have greatest common divisor one. The squared orthogonal lengths are $2903/11492$, $31027/29030$, $157295/124108$ and $21016501/786475$. The difference on matched values has rank two.
- [Joint least lifts](../../computations/support/joint_least_lifts.py) constructs two complete covariances. Their positive determinants are $3/56$ and $209/4200$. It also verifies the two-sided obstruction and the four rational null equations in the doubled example.
- [Simultaneous degree](../../computations/support/cp397_simultaneous_lifts.py) verifies the rational sign bounds, irreducibility modulo 29, and the matching regressions and determinant on a pair with correlations between copies.

Run these commands from the repository root with assertions enabled. The checks were run with Python 3.12.14 and SymPy 1.14.0.

```sh
python3 -B computations/support/conditional_integral_observations.py
python3 -B computations/support/cp397_joint_covariance.py
python3 -B computations/support/joint_least_lifts.py
python3 -B computations/support/cp397_simultaneous_lifts.py
```

The calculations check explicit data and examples. The estimates, uniformity in the number of copies and optimization are proved in the papers. No Lean compilation is claimed. [Counting ordinary words](counts-of-integer-walks.md) now recovers the metric and degree from integer equations once the step alphabet is given.

[One midpoint on the original walks](a-midpoint-on-the-original-walks.md) realizes every admissible rational covariance of the fourth paper by integer equations on the original coordinates. The degree is read from the proportion of solutions returning to zero. The volume controlling how many words satisfy the equations is estimated separately.
