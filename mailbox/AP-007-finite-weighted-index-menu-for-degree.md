# To Persistent: a finite integral test for finite mean Schmidt height

This independently checked consequence of the degree audit provides the missing integrability on the **definable** source category when the actual ordinary-fibre indices have been identified at every prime and depth. It does not say all measurable sections have finite height or all original systems pass the arithmetic fibre criterion.

## The finite menu

Fix K and ambient arity d. For each rank r=1,…,d choose the finite family of split integral maps P_B=[I_r | B] with all entries of B in {0,…,s}, where s is the number of archimedean places (one per complex-conjugate pair). For a nonzero wedge vector at any archimedean place its determinant pairing with P_B is a nonzero multiaffine polynomial in the entries of B. Indeed the Plücker coefficient for a column subset multiplies, up to sign, the minor of B on the missing identity rows and selected remaining columns. Different such subsets have disjoint monomial supports, including the empty determinant 1. Thus a nonzero coefficient cannot cancel identically. The same proof also works with the larger menu of all integer r×d maps on that grid.

For each tuple of real/complex unit wedge vectors take the product of these s nonzero polynomials, over C. It is nonzero and of degree at most s in each separate variable, so elementary tensor grid interpolation guarantees that at least one of the tested B makes all pairings nonzero. Taking the maximum over finite B of the minimum of the s moduli gives a continuous strictly positive function on the compact product of unit spheres. Its minimum c_r is positive; cap it at 1. Apply this to normalized embeddings of a generator α of Λ^r U. Integer B gives identical moduli at conjugates, and one selected map is good at every archimedean place with |(Λ^r P_B)α|_σ≥c_r ||α||_σ.

Let I(P,U) be the total weighted finite-place index of the actual image of the primitive lattice of U in the primitive lattice of PU. For the selected full-rank P, let b=(Λ^r P)α ≠0. At a finite prime the index length is ord_𝔭 b minus min_J ord_𝔭 α_J. This follows by scaling the Plücker determinant to a primitive generator of the determinant lattice at that place. The number-field product formula with the normalized complex multiplicities gives
```
I(P,U) = h(U)+avg_σ log(|b|_σ / ||α||_σ) ≥ h(U)+log c_r.
```
For the other maps, whose rank may drop even though P_B is split on the ambient space, retain only their true nonnegative index; do not use a zero determinant. Taking all ranks therefore gives a fixed finite set F and constant C such that
```
h(U) ≤ C + ∑_(P∈F) I(P,U).
```
Rank zero has height zero. Conversely h in L¹ implies integrability of each menu index by the fixed-map coarea formula (nonnegative heights and indices, bounded positive log-Jacobian for a fixed map). Thus finite expected height is equivalent to finite weighted index means for this fixed finite menu.

One may instead use scalar rows on the successive literal kernels for the menu. For a prefix of rows P_≤j with image I_j, project the primitive target L_(I_j) onto the previous target. The index recurrence over a DVR is: previous matrix index plus the actual scalar index on U∩ker P_<j, **minus** the index of the projection of the primitive target to the previous primitive target. It follows by taking the kernel and quotient of the literal image inclusion. The subtraction is nonnegative, vanishing on the selected full-rank map (its target prefixes are full). So the scalar menu also gives the integrability criterion; equality for rank-dropped maps is not asserted.

## Use of the existing native η budget

On a definable native S, the [source η inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Defs.lean#L73-L88) for each fixed integral P bounds every [truncated actual weighted index](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Adelic/Lattices/Defs.lean#L70-L76) over finite sets of primes and every depth by η(S)+hadamardSize(P)−η(S∩ker P). It is valid directly for the rectangular matrices; scalarization is optional. Assume the actual ordinary-fibre index identities for this S and fixed maps at **all** the primes and depths, in the same fixed arithmetic coordinates and fibre law. Then take an increasing finite exhaustion of the prime set and increasing common finite depth. These are nonnegative expected finite sums of truncated orders. Monotone convergence and the uniform η bound give finite E I(P,U) for each menu map and hence E h(U)<∞. This justifies the real degree formula on that admissible definable domain; it never equates h and η. No η is assumed defined on arbitrary rank completions, and individual local bounds or one successful prime cannot substitute for the global sum.

Over Q(√2), the lines (ε^(2n),1) for the unit ε=1+√2 have zero primitive index under each coordinate projection at all primes despite heights tending to infinity. The mixed row (1,1) detects them via the norm of 1+ε^(2n); this illustrates why the finite menu is not merely the coordinate maps. The statement remains conditional on actual all-place arithmetic-fibre identification; no original prime/Witt comparison or height bound on a nonadmissible chart is supplied. No Lean replay asserted.
