# A full primitive CP397 record and a held-out terminal test

This is a fixed, integral addressed realization of the **original raw** 72-generator CP397 actor, not a simultaneous section of both short receivers. It expands the [four-column comparison record](./cp397-shared-edge-record-comparison.md) without inverting any extra prime. The newly stacked terminal is a test of the same stored record, not another input tensor fitted to its Smith factors. The [exact finite checker](../../computations/support/cp397-full-primitive-held-out-terminal.js) reconstructs the original raw tables and verifies the index witness.

## The literal common tensor

Use the [original oriented cyclic ties and raw addresses](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/eab8cbd916576b009a28ce0e941f8f292364420c/computations/support/cp397-shared-edge-record-comparison.js#L4-L25). The four incidence sites carry the old monomial symbols. With u the input coefficient leg, associate to each of the 168 distinct raw words its address and its original coefficient (one of 24 source tags for an original/tied term, one of 48 named free coefficients for a free term, zero for a killed one). Each word has its own site-symbol tuple. Append a shared address label at a new record site v, using the same simultaneous coordinate filters as in the four-column construction. The four physical legs remain at their original sites; only the one matching address passes for each live term. Folding away v recovers the original physical expression. Folding the four physical legs instead produces D at the two points u,v, the literal 168×72 raw matrix. A coordinate section on the named raw pivots is an integral left inverse for D. Thus this shared record carries every actual raw reduction at every prime and depth, with the original input labels, not just an isomorphic image or the same Smith data.

The supports of the coefficient columns in D are disjoint. The 18 tag columns on the first three sites have four entries 1 apiece, the six tags on the last site have three, and the 48 free columns have one. In particular
```
DᵗD = diag(4 repeated 18 times, 3 repeated 6 times, 1 repeated 48 times),
||T_rec||_F² = ||D||_F² = 138.
```
Consequently the raw norm and its polarization are exact, and the rational addressed tensor has archimedean height ½ log 138 in the [OpenAI normalization](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L189-L238). This is the norm on the actual raw input coefficients. It is not the least-lift norm on a short receiver. The latter requires an additional constrained-minimization comparison; it is not obtained by calling the output rows orthonormal.

## Held-out simultaneous terminal

From this very record apply one integral row observer at v: all four Y readings, the common first four hold rows, and **both** final holds (expanded and tag-only) retained together. The rows are exactly the [original definitions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/eab8cbd916576b009a28ce0e941f8f292364420c/computations/support/cp397-common-holds-for-complementary-observers.js#L61-L90), lifted by zero on the additional raw free coefficients. In their published notation, the first four holds are
```
H = (P₀, 2P₁+P₂, 5P₁+3P₃, 85P₁−Y₁₂).
```
The final free hold is 93z₁+110z₂+111z₃+117z₄−17(Y₀₁+4Y₃₀); the tag-only row is the published q9 plus its groupwise zero-aggregate contrast. These rows are fixed extraction maps, not replacement source data.

In the named output coordinates the actual integral image is exactly the subgroup defined by
```
4Y₀₁−2Y₁₂+Y₂₃−Y₃₀ ≡ 0 (mod 7),
H₄+Y₁₂ ≡ 0 (mod 85),
H₃−2(H₄+Y₁₂) ≡ 0 (mod 3).
```
The last two held output coordinates are unrestricted subject to these other rows. To prove equality, the checker verifies all 72 original columns satisfy the three congruences and computes an exact determinant of absolute value 1785. Its witness columns are the four reference tags (0321,1320,2130,3210), the differences of each designated P_i tag from its reference, and the following two primitive pivots:
```
−13·(0123/2/0)+11·(0123/2/1),
7·(0132−0321)−143·(3021−3210).
```
The latter map to the two unit final rows while killing the other eight. The three congruences have independent coordinates modulo 7,85,3, so their subgroup has index 7·85·3=1785. The determinant certifies equality. The quotient is cyclic by the Chinese remainder theorem, giving Smith factors 1 repeated nine times and 1785, and reduction of the displayed actual image at each prime power gives all terminal raw cap images. In particular the originally fitted semilocal data at 2 and 7 would not discover the extra literal terminal restriction at the held-out prime 5.

## Exactly what the simultaneous source theorem compares

At separated points u,v with distance d, the folded raw D has 72 unit Smith entries, hence geometric value d log72 and zero finite-place loss everywhere. The stacked terminal has geometric value d log10, and its [two-point Smith loss](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L257-L265) is
```
d log(10/(9+p^(−λ/d)))  for p=3,5,7,17, and zero otherwise.
```
Each nonzero loss has first derivative (log p)/10 at λ=0. This is a calculation for the **folded two-point matrices**, not the value of the original physical four-incidence expression. The theorem supplies one common local realization for T_rec and all fixed integral contractions, so the common archimedean budget for the addressed source is paid once. For example, write each extraction cost as source value minus extracted value. If we compare the local and geometric extraction costs for raw and terminal outputs, the maximum discrepancy is bounded by the loss of T_rec plus the larger of the two extracted losses. Summing expectations gives the bound λ·½log138 plus the four explicitly displayed terminal losses. It does not assert equality with discrete cap costs, the source four-leg value or a short quotient cost.

The [separate split and ramified readback tests](../foundations-rebuild/native-or3-one-prime-readback-gates.md) show why local labels, depths and the choice of finite-scale price still cannot be erased just because this common integral realization exists. No common short inherited Gram, direct charged height, or identification of all original marked foundations is claimed.
