# A direct cross-template arrow adds two primitive Schur directions

**Result (F0.7a).** Keep the [frozen eight-axis S-mediated return](sixteen-letter-max11-or1-eight-unit-returns.md). A direct primal normal-3 to primal normal-1 arrow, together with its true negative adjoint, adds two split primitive directions on the named already charged pairs. It gives a selected rank-ten return on this enlarged family, not a rank-ten upper bound or a whole Schur unit. It changes the arrow family and does not contradict the frozen rank-eight profile or the [direct identical-normal opposite-sign no-go](sixteen-letter-normal1-native-opposite-sign-obstruction.md).

## Literal blocks and charged locations

Use the first normal-3 donor of each quarter, canonical frame \((8,9,2,4)\), with the installed return into old slot 4. Use the first normal-1 pair of that quarter, canonical frame \((8,1,2,4)\). In the sequential transported allocation these are groups \(6j\) and \(3j\) in quarter \(j\), with the original 56-chart groups and corresponding sign selections. They belong to different normals and use no uncharged stock.

In the normalized zero-based raw basis let the primal arrow be \(B=\phi^{\mathsf T}v\), where
\[
 \phi=-e_9-e_{10}+e_{11}-e_{17}-e_{18}+e_{19}+e_{25}+e_{26}-e_{27},
 \qquad v=e_{11}+e_{25}+e_{27}.
\]
The opposite arrow is \(-B^{\mathsf T}\), from normal-1 negative to normal-3 negative. The paired additions are on new complement-to-complement blocks, not on the previously used solved-to-complement edges. Their normalized raw entries have absolute value at most one; no bound on a transported metric follows.

The two new test rows are \(x=e_{19}\) on the normal-3 positive source and
\[
 w=-e_1-e_2+e_3-e_9+e_{11}+e_{18}-e_{26}-e_{33}-e_{34}+e_{35}
\]
on the normal-1 negative source. Both lie in their literal natural kernels and define reads on the opposite natural cokernels killing the marked \(W\)-targets. Their old mediated inputs are zero: the existing return on that normal-3 donor has no row 19, and \(w\) kills the old normal-1 source block on its pair.

## Return matrix

The strict head and carry identities and \(\langle xB,w\rangle=1\), \(\langle w(-B^{\mathsf T}),x\rangle=-1\) are verified integrally. These are direct terms in \(D-CA^{-1}B_{\rm old}\), not terms from a different inverse. In the first eight test coordinates followed by \(x,w\), the upper-left block remains exactly \(F_8\). The upper-right columns are \((0,0,0,0,0,0,0,-172)^{\mathsf T}\) and zero; the lower-right block is the standard alternating unit. Clearing the mixed columns with \(F_8^{-1}\) leaves that unit unchanged, since the second mixed column is zero. Thus the enlarged return has determinant 1, splitting all ten directions integrally and on every residue base change.

The [pinned exact replay](sixteen-letter-max11-or3-or1-direct-unit-return.js) checks the charged donor's original location and old zero inputs, the signed new arrows, 12,416 new carried products, 58,772 old carried products and the determinant and clearing. Run `node sixteen-letter-max11-or3-or1-direct-unit-return.js .` here.

The [full defect certificate](sixteen-letter-max11-or3-or1-full-defect.md) proves rank ten is exact for this enlarged frozen family on the named normal-1 and normal-3 stocks.
