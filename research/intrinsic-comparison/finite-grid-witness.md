# Exact rational witnesses and finite prime support on a fixed product grid

Main/D · F0.7a / F0.7b · [Product supremum theorem](product-universality.md)

Fix any finite number of independently unrestricted CP121-U packets. In factor $i$ fix finite rational mass grids; refine them to bins of equal width $1/d_i$. Put $D=\prod_i d_i$. Consider a finite list of integral elementary presentations: a fixed integer scalar matrix on columns restricted to any down-sets of product-grid cells in named tensor frames. Colors, repetitions, and the number of columns are arbitrary and finite.

**Theorem.** Every limiting normalized rational rank $R$ on this list is an integer multiple of $1/D$. There is one finite product of rational flags in the prescribed proportions attaining **all** the ranks exactly. Its chains can be given adapted unimodular integral bases. In particular every presentation on the list has finite exceptional-prime support on the actual shift-packet limit, simultaneously at all fixed depths.

This is an existence result on a **fixed rational grid**, not an algorithmic bound on witness size. It does not imply the same for curved or arbitrary real cuts by approximation. The transfer from finite witnesses to the native labels uses CP121-U, not a change of integral model.

## Why the generic rank is quantized

For a fixed size tuple, write the dimension in factor $i$ as $d_i n_i$; padding copies allows this common format if a coarser original grid has fewer equal portions. For each of its colors use an arbitrary square matrix of basis columns, divided into $d_i\times d_i$ blocks of size $n_i$. Give each block its own matrix of independent commuting indeterminates. Repeated occurrences of a color must use the **same** blocks. Reorder the tensor coordinates by their bin indices first and multiplicity indices second. The selected columns from a down-set consist of whole blocks. Entries of the block presentation are then polynomials in the generic matrices for factor $i$, acting as identity in all other multiplicity indices. The global block size is $N=\prod_i n_i$. For example, an entry from one physical column is its integer scalar coefficient times a Kronecker product of one selected block per factor. Inactive factors can use their identity basis. A fixed scalar stacking or restriction to a sublist still has this form.

The generic matrix algebras in different factors therefore act exactly via the multipartite representation of Klep, Vinnikov and Volčič. Their [Proposition 2.6, §§2.1–2.2](https://arxiv.org/pdf/1509.03316#page=6) over $\mathbf Q$ puts the generated algebra in a division ring inside the $N\times N$ matrices over the rational function field in the entries. One can include dummy generic blocks in any factor. This is a fixed-size statement, not an appeal to convergence of noncommutative ranks. Gaussian elimination on the rectangular presentation over this division ring gives invertible row and column transformations to a diagonal of identities and zeros. In the split representation these transformations remain invertible and each identity contributes rank $N$. The generic rational-function-field rank is a multiple of $N$.

Over the infinite field $\mathbf Q$ that generic rank is attained with all basis matrices invertible: intersect the nonempty open set of a maximal nonzero presentation minor with the nonempty determinant opens for the bases. No specialization can increase the rank. Dividing by $DN$ shows that the normalized **maximum at each size** is in $D^{-1}\mathbf Z$. The individual ranks of nongeneric flags need not be quantized this way.

The sizewise maxima are bounded by the fixed number of scalar target rows, so their supremum is a maximum. By CP121-U §1 it equals the native limiting rank. For finitely many presentations, choose a maximizing size tuple for each and pass to coordinatewise common multiples by direct-sum copying in each factor. This preserves normalized ranks of each witness separately. At the common size intersect the finitely many maximal-rank opens and the basis determinant opens. A rational point supplies one tuple for all tests. Finally intersect each rational chain with the standard lattice in its factor. Successive steps are saturated, so compatible bases extend to integral unimodular adapted frames. Replacing the bases in this way preserves the images on a down-set: down-sets are sums of tensor products of prefix subspaces, independent of the adapted lifts.

## Transfer back to the true arithmetic readings

Let $b$ be the full product dimension of the chosen integral witness. For one witness presentation let $a_1,\ldots,a_{bR}$ be its positive nonzero Smith entries. Use empty lists for rank zero. For the actual limiting image length at $p^h$ **divided by $b$-type packet rank, not by depth**, write $L_{p,h}$, in the notation $L_{p,h}=hJ_{p,h}$ of CP121-U §4. That theorem's supremum and the rational upper bound give
$$
 0\le hR-L_{p,h}\le \frac1b\sum_{k=1}^{bR}\min\{h,v_p(a_k)\}.
$$
Indeed the right side is the fixed witness's deficiency at depth $h$. Outside the primes dividing $\prod_k a_k$ it is zero **for every** $h$. For all primes and depths together, the limiting total Smith valuation is bounded by the same finite certificate:
$$
 \sum_p(\log p)\sup_h(hR-L_{p,h})\le \frac1b\log\prod_k a_k .
$$
Here $hR-L_{p,h}$ accumulates the first $h$ normalized Smith layers. The formula bounds their whole sum, not a further sum of these accumulated deficiencies. Neither a uniform stagewise torsion cutoff nor a finite limiting depth cutoff at each exceptional prime follows merely from this inequality.

For a finite family of generated primitive expressions and scalar maps on this grid, take the stacked elementary presentations $(A,P)$ and $(A,gP)$, and for successive indices include the full auxiliary variable as in CP121-U §4 / CP120-U §3. Apply the simultaneous witness theorem to the finite list of all required stacks. True torsion for each map is controlled layer by layer by the indicated raw torsion via the subquotient inequalities in those sections. It therefore has finite prime support and finite total cost on these tests as well. This does not identify the finite witness's primitive maps with the native ones at the exceptional primes; the witness supplies a one-sided Smith bound. There is no single exceptional set asserted for infinitely many tests or for all grid refinements.

**Dependencies.** Igor Klep, Victor Vinnikov and Jurij Volčič, [*Multipartite rational functions*](https://arxiv.org/abs/1509.03316), Proposition 2.6 (central quotients of multipartite generic matrix algebras); CP121-U §§1, 3–4 (suprema of native tests, normalized lengths and stacked presentations); elementary Gaussian elimination over a division ring and Smith form over $\mathbf Z$. The characteristic-zero division algebra theorem here is not invoked in residue characteristic.

**Follow-up.** [CP-126](finite-grid-depth.md) proves the finite-depth assertion separately using quantization of mixed-characteristic local lengths; it is not deduced from bounded total cost alone.
