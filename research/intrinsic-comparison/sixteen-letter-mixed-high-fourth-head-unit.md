# An integral fourth-head restriction on a mixed high component

On the isolated original comb, [three anchored restrictions and two shared commutators](sixteen-letter-pure-comb-sharp-defect.md) leave a sharp two-rank deficit in the fourth restriction. Here a pair of maps between the original comb and tied tensor-square components removes that deficit on the high fourth-head restriction itself. It does not yet extend to a comparison preserving the two shared commutators.

Use the original primal comb charts with normal masks \(7,3\) and the original tied tensor-square charts with the same masks. The tied tensor-square flag for an idempotent \(p\) on the comb is the image of \(1-(1-p)\otimes(1-p)\); the actual original flags and multiplicities on these four charts are unchanged. The ambient rank is \(8+64+8+64=144\). The restriction from the literal partner \(P_5\) to the literal fourth-head sublattice \(X_4\) has source and target of rank \(68\).

**Proposition.** There is an integral marked retraction with image \(X_4\) whose restriction \(P_5\to X_4\) is an isomorphism on these four charts. In the ordered primitive bases of the [independent replay](sixteen-letter-mixed-high-fourth-head-unit.py), the comparison determinant is \(-1\), and all \(68\) Smith invariants are units.

## Construction and verification

Keep the four original diagonal projections. The four off-diagonal blocks go from normal \(7\) to normal \(3\). On the comb-to-comb block use the inherited high correction from the pure anchor. On the tied tensor-square block use the actual physical shear \(4\mapsto4+2\), with its tied square restricted from the source fourth-head kernel to the receiving fourth-head image. In addition, use one map in each cross direction; their coefficients have support of sizes five and thirteen, respectively, and are all \(1\) or \(-1\). The replay reconstructs them from literal marked sign subspaces in the raw character frames. Each block maps the source kernel to the receiving image and preserves every literal carried mark on which head \(4\) is absent. Hence the diagonal-plus-block map is a marked idempotent with exactly the original head image.

Remove the primitive direct summands supplied by the diagonal projections. On the remaining comparison the tied square contributes a \(33\)-dimensional integral unit. Its Schur complement on the three-dimensional comb deficiency is itself integral. The exact matrices in one primitive quotient frame are
\[
 A=\begin{pmatrix}0&0&0\\0&0&-1\\0&0&0\end{pmatrix},
 \qquad
 S=\begin{pmatrix}0&-1&0\\0&0&-1\\1&1&1\end{pmatrix}
\]
for the pure correction and the mixed Schur complement, respectively. In the row-vector convention, postmultiplying both by the integral target basis change \(-S^{-1}\) gives \(\operatorname{diag}(0,-1,0)\) and \(-I_3\). The independent replay also checks the full unprojected comparison on primitive source and target bases. No reduction modulo one prime is used in the isomorphism assertion.

## Compatibility still missing

The two cross blocks intertwine the literal projections of the other designated heads. The tied square's diagonal-to-diagonal shear does not commute with the old natural second-head projection. Thus this result does not preserve that projection as a commuting second head. Even along the proposed adjacent first-head paths, propagation without additional lower blocks has 10 and 48 nonzero fourth-head mark pairings in the two cross directions. The original signed comparison requires simultaneous restrictions and compatible maps, not just this individual integral restriction. An [exhaustive check of the four fixed upper and lower blocks](sixteen-letter-mixed-high-fourth-head-propagation-obstruction.md) rules out this particular propagation even when all marked coefficients in those blocks are allowed to vary.

The construction is due to the signed construction worker. Its paired signed review independently rebuilt the physical projections and cut bases, verified the four marked blocks and the full Smith calculation, and checked the two propagation failures.
