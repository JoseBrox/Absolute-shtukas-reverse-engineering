# The fixed 686 carrier has no nontrivial mark permutation

**Result (outstanding, scoped).** On the actual \(1,372\)-raw-coordinate carrier of the signed \(686\)-dimensional comparison, no invertible linear map can nontrivially permute the fifteen literal marks, over any nonzero commutative coefficient ring. This holds even if the map may mix the scalar, graph and OR blocks and is not required to preserve the heads or arrows. It concerns a fixed installed marked carrier, not the possibility of comparing it with a genuinely different carrier.

## An invariant of the whole carrier

For marks \(A_l,A_k\), form the rank \(r_{lk}\) of their literal intersection. Use the rows of the two marks themselves and the rank of their stacked sum; do not identify their projections or first quotient by a head. The raw decomposition consists of the original graph blocks, 102 signed scalar pairs, and the actual OR3 and OR1 blocks with their true negatives. Direct sums give additive intersection ranks. For a signed scalar pair with exclusion mask \(M\), its contribution is one exactly when \(l,k\) have the same membership in \(M\), and zero otherwise.

The source-pinned elimination clears each local mark and pair sum to unit rows using row and column swaps, subtraction and \(\pm1\) pivots. There are 1,440 stacks across twelve raw block kinds and 68,000 such pivots, with no nonunit residuals. Hence every mark and pair sum is split. In the split exact sequence
\[
 0\longrightarrow A_l\cap A_k
   \longrightarrow A_l\oplus A_k
   \longrightarrow A_l+A_k
   \longrightarrow0
\]
the same intersection is obtained after arbitrary base change. The ranks are thus valid over every field, including every residue characteristic. No claim about rank stability of unspecified larger sums is needed.

All fifteen marks individually have rank \(686\). The ordered pair
\[
      \left(\sum_{k\ne l}r_{lk},\ \min_{k\ne l}r_{lk}\right)
\]
is an intrinsic signature of mark \(l\) in the family. For the actual labelled carrier these are as follows.

| \(l\) | Sum | Minimum |
| ---: | ---: | ---: |
| 1 | 5785 | 346 |
| 2 | 5409 | 310 |
| 3 | 5215 | 310 |
| 4 | 6091 | 384 |
| 5 | 5765 | 346 |
| 6 | 5968 | 349 |
| 7 | 5701 | 356 |
| 8 | 6399 | 388 |
| 9 | 6267 | 392 |
| 10 | 5794 | 343 |
| 11 | 6038 | 371 |
| 12 | 6183 | 392 |
| 13 | 6399 | 384 |
| 14 | 5796 | 345 |
| 15 | 6390 | 391 |

The only tie in the first component is resolved by the second. Any permutation induced by an isomorphism must preserve these signatures and is therefore the identity. Over a nonzero commutative ring, reduce a putative isomorphism modulo a maximal ideal. In particular swapping the binary basis labels \(1,4\) fixes \(2\) and moves \(3\) to \(6\), but \(r_{2,3}=310\) whereas \(r_{2,6}=417\). No mixing of raw block types can remove this discrepancy.

The [fixed-label affine comb gauges](sixteen-letter-two-W-reads-on-a-rebuilt-OR3-chart.md) are compatible with this theorem: they do not permute the fifteen labels. They identify the mark ranks on the funded synchronized subcopies. The joint direct sum of those copies scales the signature by the same positive copy count, so allowing mixing between copies does not create a mark permutation either.

## A separate typed stock bound

If one asks instead to enlarge the pure signed scalar inventory so that both the current mask multiplicities \(c(M)\) and their relabelled values \(c(g^{-1}M)\) fit, the required number of extra pairs is
\[
     \sum_M \max\{c(M),c(g^{-1}M)\}-102 .
\]
This is a multiplicity requirement on the scalar stock only. It is not a sufficient construction of an enlarged carrier or of its signed arrows. The exact enumeration of all \(20,160\) linear relabellings of the binary label space gives minimum nonzero requirement 20. Restricting to the 23 nonidentity permutations of the four binary basis labels gives minimum 52. With a linear relabelling specified by the images of \((1,2,4,8)\), the two linear minimizers are \((1,2,14,8)\), \((1,2,15,8)\), and the two basis-permutation minimizers are \((1,2,8,4)\), \((2,1,4,8)\). All four are involutions, so the same minima apply to closing the scalar multiplicity stock under all iterates of some nontrivial relabelling.

The [exact replay](sixteen-letter-fixed-carrier-mark-permutation-rigidity.js) takes the intrinsic-comparison input directory, verifies eleven source pins, and emits all 105 off-diagonal ranks, unit-pivot checks and both stock minima.
