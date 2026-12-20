# The third allocated normal-1 pair extends the primitive Schur return to rank four

**Result (F0.7a).** Keep the [two previous normal-1 arrows and their return block](sixteen-letter-max11-or1-two-unit-returns.md) fixed. Using the third already charged pair per quarter gives four split primitive Schur directions against the same locked rank-456 comparison. No further stock is used. This is not a unit on the whole defect.

Use the same two sparse raw blocks \(a,b\) and raw defect vectors \(u_1,u_2\) of the earlier replay. Into the third positive normal-1 slot send \(a\) from old slot 1 and \(b\) from slots 0, 2 and 9 with multipliers \(1,2,1\), respectively. Add the true negative transpose at each opposite slot. Use both defect vectors in the third negative slot and the corresponding dot-product reads in the third positive slot. Those two vectors have disjoint support and a unit coordinate minor at \((17,8)\). The positive target contains \(e_{17}\) and \(-e_8\), on which the two reads give the identity. Both reads kill the natural image.

In precisely the row convention of the earlier result, integral solutions \(p_i A=y_i\) give the full return matrix
\[
 \begin{pmatrix}
 0&1&0&0\\
 -1&0&5&0\\
 0&-5&0&1\\
 0&0&-1&0
 \end{pmatrix}.
\]
Add five times row 1 to row 3 and five times column 1 to column 3, with one-based indices. The matrix becomes two copies of \(\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), with the original pivot intact. These operations are on the four test coordinates, not changes to the previously installed arrows or to the literal marks. Inverting this four-dimensional block splits the four output directions integrally and after every residue reduction.

The [exact replay](sixteen-letter-max11-or1-four-unit-returns.js) verifies the four source blobs, all 58,772 carried products, the four old-block solves, primitive natural ranks 15 and 16, and the reads and determinant. Run `node sixteen-letter-max11-or1-four-unit-returns.js .` in this directory.

Using the same arrows, [two additional primitive tests](sixteen-letter-max11-or1-six-unit-returns.md) extend the block to rank six without new stock.
