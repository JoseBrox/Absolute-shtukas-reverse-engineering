# A primitive non-additive carried-bit comparison at the native base bit moments

This example separates the hypotheses of the [one-edge obstruction](native-opposite-single-edge-obstruction.md) from an assumed additivity of compared covariances. It realizes **one** adjacent pair of total split flags and their genuine carried-bit refinements with native bit pairings, and its compared carry defect is strictly positive. It does not give an own opposite-bias companion with the frozen coefficient layer, equal table covariance, or the four quarter-singleton residuals.

Take the eight bit rows \((x,y,z)\in\{\pm1\}^3\), or duplicate them on a fourth bit. The scalar bit flags have values \(x,y,z\). Let
\[
     q=\frac1{100},\qquad
     \delta=\frac{3q}{2(1-2q)}=\frac3{196},\qquad
     c_x=1+\delta,\quad c_y=\tfrac12+\delta .
\]
Make 100 equal direct-sum copies. In 99 copies the two raw base flags \(C_f,C_g\) are the scalar scores \(c_xx+c_yy,\ c_xx+c_yz\). In the remaining copy replace, for \(C_f\) at each fixed \(z\), the \(++\) high row in the \((x,y)\) plane by the graph line \(e_{++,z}+e_{--,z}\). Keep its high grade, retaining the coordinate \(--\) row for the lower grade and the other two rows unchanged. For \(C_g\) perform the same shear in \((x,z)\) at each fixed \(y\). Thus the fibers of each flag remain independent of its unused bit, but the first common bit no longer has a simultaneous grading with the split flag.

Each shear changes the affected one-bit pair covariance by \(-(c_x+c_y)\), and the full same-edge bit-pair covariance by twice that amount; this is the same two-dimensional rank calculation over every field. The direct-sum average then gives, exactly,
\[
 \langle C_f,B_x\rangle=1,\quad \langle C_f,B_y\rangle=1/2,\quad
 \langle C_f,B_x*B_y\rangle=3/2,\quad \langle C_f,B_z\rangle=0,
\]
and the analogous \(g\)-comparisons. Fill both base variances \(24901/19208\) to \(3/2\) with centered scalar fillers of variance \(3911/19208\), choosing their mutual covariance \(r=-3/196\). This is possible since \(|r|\) is strictly below the available variance; e.g. use two independent symmetric unit scalar registers and ordinary two-dimensional coordinates. All fills are independent of the bit carrier. Continue to write \(C_f,C_g\) for the filled flags.

The actual carried flag \(L=B_y*C_g\) is \(C_g\) with the scalar \(B_y\) added in its existing graph basis, because that basis does not mix \(y\). In particular \(\|L\|^2=5/2\), and both original comparables \(B_y,C_g\) have the correct entropy pairings with it. The exact tables give
\[
 \langle C_f,L\rangle=3/2,\qquad
 \langle C_f,C_g\rangle=\frac{3821501}{3841600},\qquad
 \langle C_f,L\rangle-\langle C_f,B_y\rangle-\langle C_f,C_g\rangle
        =\frac{20099}{3841600}>0.
\]
The mirrored carry from \(g\) to \(f\) has the same readings. Thus \(L=B_y*C_g\) is a true carry identity with all the listed norms and comparables, but pairing \(C_f\) with it is not additive.

**Primitive rank validity.** Every basis column is a coordinate vector or a sum of two coordinate vectors joined by an edge reversing \(x\). Multiply the rows with \(x=-1\) by \(-1\). Each graph column is then an oriented incidence column of a bipartite graph (two nonzero entries of opposite sign); after sign changes the other columns are coordinate vectors. Such a matrix is totally unimodular: induct on a square minor by expanding a column with at most one nonzero entry; if each column has two nonzero entries, the rows sum to zero. This applies to the union of any of the explicitly given cut bases, including the carried score (which does not alter its underlying row flags). Every nonzero rank minor can be chosen unit, so the exact rank/covariance ledger of the checker survives every prime. All filler grades are in independent scalar grids. No joint common basis of the three indicated flags was used.

The strict positive defect is consistent with the obstruction: identifying the compared pair with the own opposite-bias table would force an own total covariance below \(1\), impossible with the old own coefficient dot \(5/4\) and split auxiliary norms \(1/2\). The example witnesses a genuinely non-additive carry, not a way around that input.

[Exact checker](../../computations/check_nonadditive_native_carried_example.py).
