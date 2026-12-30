# Galois invariance on two actual chains, without generated complements

This is a positive case of the [generated-rank question](ap34x8g-generated-rank-witness.md) on the chosen original generic geometry. It applies to **two arbitrary finite chains of actual one-row cuts**, possibly from incompatible physical frames on the same support, with no simultaneous cell splitting assumed. Coefficient conjugation fixes both lists of physical cuts. Neither a completion, a relative complement theorem, nor a normalized-copy limit is needed.

Let the actual carrier be \(M\), with rank normalized to one, and take increasing chains
\[
 0=U_0\le U_1\le\cdots\le U_I=M,\qquad
 0=V_0\le V_1\le\cdots\le V_J=M .
\]
Define \(w_{ij}=\Delta_i\Delta_j r(U_i\cap V_j)\), the two mixed differences at the corresponding rectangle. They are nonnegative by modularity: the join of the two neighboring intersections lies in the upper corner and their meet is the lower corner. They sum to one. They are numerical weights of the actual rank grid, **not** ranks of newly chosen simultaneous geometric cells.

**Theorem.** For a finite generated positive-primitive term in these cuts, let \(W_{ij}^{\rm alg}\) be the ordinary coefficient space obtained by substituting the whole one-dimensional coefficient slot for leaf \(U_k\) if \(i\le k\), and zero otherwise; for \(V_l\) use \(j\le l\). Keep all scalar equations, existential variables, and output maps. Then
\[
                   r(W)=\sum_{ij}w_{ij}\dim_K W_{ij}^{\rm alg}.
\]
In particular its numerical rank, and the rank of the sum or intersection of two such terms on this same two-chain roster, are invariant under conjugating the coefficients. Therefore conjugation cannot flip an equality of two finite generated expressions on these two fixed chains, even if a common geometric splitting is not available.

## Finite proof in the actual carrier

For an ordinary coefficient subspace \(A\le K^d\), write \(A\cdot L\subset M^d\) for the image of the corresponding scalar basis matrix applied to \(L^{\dim A}\), for an actual one-row cut \(L\). This is independent of the chosen coefficient basis. Let \(A_{ij}\le K^d\) be decreasing separately in \(i,j\), and put
\[
 H_i=\sum_j A_{ij}\cdot V_j,\qquad
 D(A)=\sum_i(H_i\cap U_i^d).
\]
For each fixed \(i\), choose an ordinary \(K\)-basis adapted to the decreasing coefficient chain \(A_{ij}\). In these coordinates \(H_i\) is the coordinate direct sum of \(V_{j(e)}\), where \(j(e)\) is the highest \(j\) in which the chosen basis vector occurs (use \(V_0=0\) for unused vectors). Changing this coefficient basis does not change \(U^d\). Consequently for every actual row cut \(U\),
\[
 H_i\cap U^d=\sum_j A_{ij}\cdot(U\cap V_j),\qquad
 r(H_i\cap U^d)=\sum_j(\dim A_{ij}-\dim A_{i,j+1})\,r(U\cap V_j),
\]
with \(A_{i,J+1}=0\). There is no choice of complements of \(U\) or \(V_j\) in this argument.

Because \(H_i\) decreases and \(U_i\) increases, the sum before adding \(H_i\cap U_i^d\) lies in \(U_{i-1}^d\) and contains \(H_i\cap U_{i-1}^d\). Its intersection with the new term is exactly that latter subspace. By modularity the rank increase is the difference of the two corresponding ranks. Summing by parts in \(j\) gives
\[
 D(A)=\sum_{ij}A_{ij}\cdot(U_i\cap V_j),\qquad
 r(D(A))=\sum_{ij}w_{ij}\dim_K A_{ij}.
\]

Finite joins of these arrays are coordinatewise from the displayed sum, and a scalar matrix takes \(D(A)\) to the array of its ordinary coefficient images. Coordinatewise intersection gives an included subspace, which is an equality by weighted rank modularity applied to the coordinatewise sum and the two terms. In particular intersecting a scalar kernel is just meeting with the constant array \(\ker_K L\); ordinary Gaussian elimination identifies that array with the actual kernel on the full carrier. Direct sums use coordinate direct sums. A leaf \(U_k\) is represented by the one-slot array full for \(i\le k\) and otherwise zero, since the second chain ends at \(M\); similarly for \(V_l\). These operations implement the entire finite equation and output presentation \(B(D\cap\ker A)\), including existential images. They prove the formula intrinsically, without asserting that any of the weight rectangles is realized by a generated cell. The same result is consistent with the [existing monotone-grid rank calculation][grid].

Each \(W_{ij}^{\rm alg}\) is conjugated as an ordinary \(K\)-space while the \(w_{ij}\) do not move, so the conclusions follow. This proof includes zero, full, duplicate and atomic steps. It covers finite threshold lists for two source profiles, or any two actual nested chains. It does not silently treat an independent signed third profile as part of one of those chains. If \(g\) also moves the physical cut lists, one would need transport of the relevant rank grids; the present theorem has fixed physical cuts.

This directly rules out a flipped equality in the two-chain subsystem, going beyond the one common split frame in the earlier reply. Arbitrary joint terms using three or more incompatible leaf chains do not admit this two-staircase proof. We do not choose a complement in the full generated lattice or claim the general mixed-frame implication.

Two independent finite rank proofs and scope checks. No completion or Lean compilation claimed. The underlying [rank module operations and rank-nullity][rank] are the pinned source ones.

[grid]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1bebf4bea09f1ef79e53dce6b4c690873f3954ee/research/foundations-rebuild/print/finite-place-pairing-on-actual-lattices.tex#L690-L732

[rank]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/RankModule/Defs.lean#L41-L142
