# Two primitive Schur directions from already allocated normal-1 stock

**Result (F0.7a).** On the [max-11 marked comparison](sixteen-letter-eight-donor-complementary-transpose.md), use two of the three [allocated normal-1 tied-square pairs per quarter](sixteen-letter-normal1-stock-fourth-sector-balance.md). There are three carried integral arrows and their signed opposite arrows for which the induced Schur comparison contains a split rank-two block. Its matrix in the two displayed source and read coordinates is
\[
\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
This works over the integers and survives reduction at every prime and depth. It does not imply a unit on the whole remaining defect, and does not add stock or control the real norm of the enlarged comparison.

## Construction and certificate

Write the enlarged comparison in row convention as
\[
 \begin{pmatrix} A&B\\ C&D\end{pmatrix},
 \qquad \operatorname{Schur}(A)=D-CA^{-1}B,
\]
where \(A\) is the locked rank-456 comparison on one quarter. Give the first positive normal-1 slot one strict arrow from old source slot 2. Give the second positive normal-1 slot two strict arrows from old source slots 8 and 9, with coefficients \(-7\) and \(-3\), respectively. The three underlying sparse blocks and the source and target orientations are given explicitly in the [replay](sixteen-letter-max11-or1-two-unit-returns.js); use their negative transposes at the actual opposite slots 6, 10 and 11. The two outside companion heads commute with every block and its opposite. The replay verifies all 25,188 carried raw products on the seven required labels.

In the two negative normal-1 slots, take the following raw input rows and the corresponding dot-product reads on the positive target slots, with zero-based coordinates:
\[
 u_1=e_{17}+e_{22}-e_{23},\qquad
 u_2=-e_8-e_9-e_{32}+e_{38}-e_{39}+e_{40}+e_{41}.
\]
The inputs are in the kernel of the negative natural comparison; the reads kill the positive natural image and its \(W\)-target. The inputs themselves need not and do not lie in the negative \(W\)-source. The positive and negative natural comparisons have primitive image ranks 15 and 16. In particular the named reads and inputs test the actual natural defect, not ambient coordinates that only look independent before taking the defect.

For each input assemble \(y_i=u_i C\) in the actual old target coordinates from the signed opposite arrows. Solve \(p_i A=y_i\) over the integers, and check that identity in the full 456 coordinates. The natural term vanishes on the selected defect; evaluate \(-p_i B\) against the two named reads. The replay returns exactly the matrix above. Its determinant is 1, so the two images are split by composing the two output reads with the inverse of that matrix, over \(\mathbb Z\) and every base ring. This proves a rank-two primitive return, independent of the still-unresolved rest of the block. The same marked transports copy the construction to the other quarters.

Run with Node from this directory:

```sh
node sixteen-letter-max11-or1-two-unit-returns.js .
```

The script verifies the four input blobs against the max-11 source certificate and reconstructs the raw arrows and their action with exact integer arithmetic.

The [third allocated normal-1 pair](sixteen-letter-max11-or1-four-unit-returns.md) extends this return to four split directions without altering the two displayed arrows.
