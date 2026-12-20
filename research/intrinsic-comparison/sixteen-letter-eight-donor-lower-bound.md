# An eight-donor lower bound with both companion projections fixed

## The exact scope

Retain the original 24 rank-44 exceptional graph–coordinate packets in each true sign, with existing literal first/fourth retractions and the original scalar allocations. Every added donor is one original 24-chart rank-96 coset **in both true signs**, and uses the frozen approved first/fourth lifts in one of the 46 approved decorated clean classes (660 cosets per sign). These come from the three disjoint public covers, 540+24+96. The only variable operator is \(q_2\), a retraction onto the same literal \(X_2=A_2\), commuting with both fixed companions, carrying all original labels \(K_2=\{1,4,5,8,9,12,13\}\), and required to restrict to an integral unit \(P_3=A_3\to X_2\). We allow arbitrary cross-placement and cross-sign couplings by \(q_2\). We do not change any original template weight or sign. The result remains valid if a previously allocated coset is removed from the allowed donor pool.

**At least eight paired clean donors are necessary.** This does not say eight suffice. It does not rule out a different fixed companion gauge, a genuinely unpaired choice of signs, original non-clean or other-template donors, or a more extensive comparison on the original carrier.

## Exact reduction from all seven-multisets

[The lower bound with only the fourth projection fixed](sixteen-letter-clean-donor-lower-bound.md) already eliminates up to six donors. Here the fixed first projection is used in the full marked-map calculation. For each mask \(S\) of carried labels, use relative source \(P_3\cap\bigcap_{\ell\in S}A_\ell\) and its target analogue in \(X_2\). On both signs let \(\Delta(S)\) be the source minus target rank. For two relative cuts use their actual sum, of charge \(C(S,T)=\Delta(S)+\Delta(T)-\Delta(S\cup T)\). A unit implies \(C(S,T)\le0\), and it forces \(\Delta(\{4\})=0\) because \(P_3,X_2\) lie among the relative carried marks of the actual fourth idempotent and a commuting bijection matches its two eigenspaces.

The exact separating coefficient \(-11\Delta(\{4\})+18C(\{4,5,9,12\},\{1,4,9,12,13\})\) has value \(32\) for one exceptional sign-pair, and is at least \(-168\) for every paired clean donor. Thus seven clean donors for 24 exceptional pairs are subject to total A4 donor charge \(-48\) and the nonnegative excess budget \(7\cdot168-24\cdot32=408\). Enumerate nondecreasing seven-multisets respecting each original coset count. There are exactly 2505 at these two tests, and 316 after all 8,256 relative sum inequalities.

For each of those relative sums \(U\), test the actual image \(q_4(U)\), the actual intersection \(U\cap\ker q_4\), and the parallel two tests for \(1-q_4\). Rank of intersection with the kernel is computed as \(\dim U-\dim q_4(U)\); the image is computed on the original marked sum, not inferred by a false meet-of-images equality. Since \(q_2\) commutes with the fixed \(q_4\) and would be injective, all four additional rank inequalities are necessary. All 24 actual E coverings have the same projected profiles, verified separately. For the previously omitted approved class \([1,2,4,9]\), use the nine **original construction JS** coefficients at \(\texttt{positive}\) in \(\texttt{sixteen-letter-degree-one-clean-orbit-sharp-boundary.js}\), and the published natural-gauge first head on its six four-chart blocks. The independent Python witness differs by a marked diagonal integral conjugacy; we use only the construction JS signs. Exactly 12 of the 316 candidates contain this class and none passes the projection tests. All 46 classes were therefore included. The full tests leave exactly eleven seven-multisets.

The following labels are only shorthand for the actual decorated class representatives:

| Label | Representative | Label | Representative |
|---|---|---|---|
| A | \([1,7,2,8]\) | B | \([1,6,10,14]\) |
| C | \([3,15,5,1]\) | C′ | \([3,15,5,7]\) |
| D | \([1,6,10,2]\) | G | \([1,7,8,2]\) |
| H | \([1,7,10,8]\) | H′ | \([1,7,10,15]\) |
| J | \([1,15,2,4]\) | B′ | \([3,4,9,5]\) |

## Complete binary obstruction on the eleven remaining menus

For every class use a pointwise-physical-label-preserving left template permutation to transport the whole accepted construction to its actual physical coset. Conjugating each entire marked packet and its fixed maps preserves the admissible comparison space, so the bound applies to each disjoint choice of original cosets of these classes. The exceptional frozen gauges are rebuilt individually from the published constructors and normalize modulo 2 to two actual gauge types, 16 and 8 copies of each sign respectively. For any proposed \(q_2\), the strict difference \(N=q_2-e_2\) preserves the two companion eigensector labels, kills the natural second-head image, and lands in that image. For each ordered source/target pair this gives the full parameter space before carries. Impose every physical \(K_2\) row using each original source generator and target annihilator across **all** sectors in one equation. Thus the directed kernels are exactly all strict carried intertwiners, not a sectorwise approximation. The [single seven-donor example](sixteen-letter-seven-donor-affine-obstruction.md) gives the equivalence and exact algorithm in detail.

Each binary candidate would have to be a \(1728\times1728\) unit on the literal source and target. A split certificate gives each normalized signed type actual subspaces \(U\subseteq P_3\) and \(W\subseteq X_2\), such that its natural comparison and every directed homogeneous comparison carry the corresponding \(U_{\rm source}\) to \(W_{\rm target}\). The code verifies the latter using a basis of **all** marked Hom restrictions after elimination; it may discard only directions zero upon restriction to the physical comparison. Then any full coupled comparison has rank at most \(1728-(\dim U_{\rm total}-\dim W_{\rm total})\). This is a linear invariant of the full affine comparison space, not a bound from any sampled maximum.

Six menus are disposed of by **one common split certificate on all ten classes simultaneously**, with paired per-packet charges E \(+4\), A \(-24\), B \(0\), C and C′ \(+24\), D \(0\), G \(-30\), H \(-21\), H′ \(-17\), J \(+3\), B′ \(-4\). The strictly positive rank discrepancies for those six are recorded below. On the other five menus, individual complete Hom systems yield direct split certificates. Their representative binary matrices attain the respective upper bounds, although integral lifts of them are not asserted.

| Zero-based menu ID | Paired clean donors (24 E pairs implicit) | Certificate loss \(\dim U-\dim W\) | Individual \((\dim U,\dim W)\) and exact field rank, if used |
|---:|---|---:|---|
| 0 | D, 3A, G, H, J | 24 | (842,818), 1704 |
| 1 | 2B, 4A, C | 24 | common certificate |
| 2 | 2B, 4A, C′ | 24 | common certificate |
| 3 | B, 4A, B′, C | 20 | common certificate |
| 4 | B, 4A, B′, C′ | 20 | common certificate |
| 5 | B, 3A, G, H, J | 22 | (840,818), 1706 |
| 6 | B, 3A, G, H′, J | 22 | (812,790), 1706 |
| 7 | 4A, 2B′, C | 16 | common certificate |
| 8 | 4A, 2B′, C′ | 16 | common certificate |
| 9 | 3A, G, H, J, B′ | 22 | (834,812), 1706 |
| 10 | 3A, G, H′, J, B′ | 22 | (806,784), 1706 |

No binary unit exists in any of the eleven. All other seven-multisets already fail the exact necessary rank screen. An integral unit would reduce to a binary unit; hence seven is impossible, irrespective of matching higher \(2\)-power reductions. Together with the lower bound through six, this proves the stated necessary number eight.

## Exact certificates

The [modular rank screen](eight-donor-certificate/rank-screen.js) independently enumerates the classes and surviving allocations. The [common invariant check](eight-donor-certificate/common.js) and [five remaining checks](eight-donor-certificate/residual.js) independently verify the supplied invariant subspaces by testing row-space membership of the equations, without searching for comparison matrices. The [combined replay](eight-donor-certificate/combined.js) reconstructs the certificates using the construction's method. The split independent checks establish the bound without needing the combined replay or the sample matrices that attain some of the ranks.

From the `eight-donor-certificate` directory, set the four source file paths as follows, then run each independent check with Node 18 or later.

```sh
E=../sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=../sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
S=../sixteen-letter-degree-one-clean-orbit-sharp-boundary.js
J=../sixteen-letter-degree-one-joint-first-fourth-conjugation.js
node rank-screen.js "$E" "$D" "$S" "$J" common.json
node common.js "$E" "$D" common.json
node residual.js "$E" "$D" menu-0.json menu-5.json menu-6.json menu-9.json menu-10.json
# Optional combined reconstruction; its last two arguments are reversed.
node combined.js "$E" "$D" "$J" "$S"
```
