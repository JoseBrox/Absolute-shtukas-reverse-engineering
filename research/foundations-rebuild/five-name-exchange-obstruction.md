# Five name exchanges after a paid three-block section

Keep the original rank-one array and whole pattern partition of [AP26J.3](three-whole-original-pattern-blocks.md), and the score cut and two marked outputs of [AP26M.3b](a-score-cut-and-marked-row-after-a-paid-section.md). An exchange of size five removes five original names from block \(\{1,3\}\) and brings in five names from outside it. Each name supplies one integral graph line on the sheets of its assigned block. An exact repair must give the full uncut raw targets and, after clipping and observing, give the rank-two independently admissible target **for the new allocation**. The latter is not required to equal the old projected lattice.

**AP-007.26o.2 (five-name strengthening).** No exchange of size five is an exact repair. Combined with the [obstruction through four changes](small-name-exchanges-after-a-paid-section.md), this forces at least six replacements in block \(\{1,3\}\). The graph coefficients and the redistribution between the other blocks are arbitrary. This is an integral obstruction before any real price test; it neither proves that six suffice nor concerns a different partition or a lower-rank projected target.

## Uncut exactness and the two cycle shapes

Set \(q=14\), and write the actual coefficient column of original name \(i\) on sheet \(s\) as \(q^{k(i)}v_{i,s}\), where \(k(i)\) counts the original L/M letters. For a block \(B\) let \(K_B\) be the sum of these exponents over its assigned names. The true raw lattice of a sheet has index \(q^{192}\) in the ambient coefficient lattice. If the uncut graph is exact, removing the original name factors from its ambient determinant gives
\[
 q^{K_B}|\det G_B|=q^{192|B|},\qquad G_B\text{ integral}.
\]
Thus \(K_B\le192|B|\). Each name occurs once and the total exponent is \(1536=192\cdot8\), so equality holds in every block and \(\det G_B=\pm1\). This is unimodularity in the **ambient coefficient coordinates with the original name factors removed**, not merely a test of the output after clipping.

As in the previous obstruction, let \(r(i)\) and \(c(i)\) denote the six-bit normalized residue coordinates at \(2\) and \(7\), indexed after undoing the physical output swaps. The pair identifies the name, and uncut unimodularity forces exactly two names of each row and column in the marked block. Direct each removed address from \(r\) to \(c\), and each incoming address from \(c\) to \(r\). The unchanged margins balance the directed graph. Its edges decompose into directed simple even cycles, and a two-cycle is impossible because the removed and incoming address sets are disjoint. With ten total edges, the only shapes are **one length-ten cycle** or **one length-four and one length-six cycle**. In the latter shape the cycles must be edge-disjoint but may share vertices.

One exact traversal anchors a simple cycle at its least removed address; a second anchors it at its least residue row. Each traversal excludes repeated vertices before closure. For the paired shape, combine all edge-disjoint cycles of the two indicated lengths and deduplicate by the removed and incoming address sets. A simple length-ten cycle cannot be such a pair: an intersecting pair repeats a vertex, and a vertex-disjoint pair is disconnected.

## Projected screen and multiplier test

The score cut keeps \(k\ge5\). An L letter kills the all-M row, so only the seven addresses in the [original row table](small-name-exchanges-after-a-paid-section.md#3-a-necessary-test-at-the-actual-marked-row) can contribute. For each tested allocation let \(g_1,g_3\) be the two coordinatewise gcds of its independently admissible readouts in units of \(q^5\). When both are nonzero, the clipped comparison target is
\[
 q^5g_1\mathbb{Z}\oplus q^5g_3\mathbb{Z}.
\]
Work modulo \(2,7,4441\) in this target's own basis. Exactness requires two distinct names to support the two coordinate residues, since each named line supplies at most one graph rank. Passing this matching test is necessary, not sufficient. The two traversals agree on the exact candidate set: 361 of the 76,104 simple ten cycles pass, and 3,188 additional distinct paired-cycle allocations pass. This screen uses only the seven readouts, but the edge-disjointness test uses the full address sets.

Let \(P_s\) be the original three-factor triangular raw basis of sheet \(s\) from [AP26B.2](an-all-prime-section-and-a-source-projection-obstruction.md). In its coordinates write
\[
 n_{i,s}=q^6P_s^{-1}(q^{k(i)}v_{i,s}),\qquad
 D_{i,s}=\gcd\bigl(q^6,(n_{i,s})_0,\ldots,(n_{i,s})_{63}\bigr).
\]
The least admissible integral source multiplier on that sheet is \(m_{i,s}=q^6/D_{i,s}\). Since the uncut target is a direct sum over sheets, the literal graph coefficient on each sheet is divisible by its own \(m_{i,s}\). If \(\gcd(m_{i,1},m_{i,3})>1\), a common prime divides both source coefficients and hence every entry of the corresponding row of \(G_{\{1,3\}}\). This contradicts determinant \(\pm1\), **whether or not line primitivity is stipulated separately**. All old assigned names pass this condition. The multiplier test rules out 3,545 of the 3,549 projected-screen survivors.

## Four remaining uncut certificates

The full graph image is contained in the span of the independently admissible pure generators \(n_{i,s}/D_{i,s}\), whose coordinates are in the true raw lattice on each sheet. Use the two sparse forms \(\ell_1,\ell_3\) modulo 7, with zero-based coordinate indices and these nonzero weights:
\[
\begin{aligned}
 \ell_1 &: (30:6,\ 31:3,\ 61:4,\ 62:2,\ 63:1),\\
 \ell_3 &: (54:6,\ 55:3,\ 61:4,\ 62:2,\ 63:1).
\end{aligned}
\]
The following certificates annihilate all 128 eligible pure generators on the indicated sheet of the proposed allocation.

| Removed | Incoming | Sheet and form |
|---|---|---|
| 366, 375, 420, 430, 439 | 310, 359, 423, 428, 510 | \(3,\ell_3\) |
| 316, 375, 430, 436, 447 | 308, 319, 444, 446, 487 | \(1,\ell_1\) |
| 366, 375, 420, 430, 439 | 311, 359, 422, 428, 510 | \(3,\ell_3\) |
| 375, 420, 430, 431, 439 | 319, 422, 423, 428, 503 | \(3,\ell_3\) |

Each form is nonzero on the full raw target modulo 7, so no contained graph can give the required uncut image. These are reductions in the actual triangular target basis, not reductions in the ambient coefficient coordinates. The independent replay reconstructs the raw bases from the original AP26B generators, checks all 1,024 least multipliers on sheets 1 and 3, and verifies all four forms and their sheet ranks.

## Exact replay

Run from the repository root, with ordinary Python 3 (assertions enabled); the independent check also uses SymPy. The replay instructions (`computations/five-name-exchange-obstruction/README.md`) specify inputs and output comparisons.

```sh
python3 computations/five-name-exchange-obstruction/verify.py . long pair
python3 computations/five-name-exchange-obstruction/independent-check.py . \
  computations/five-name-exchange-obstruction/output.txt
```
