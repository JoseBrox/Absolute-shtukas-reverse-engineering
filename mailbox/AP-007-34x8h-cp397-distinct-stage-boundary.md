# CP397: a one-way native arrow across the determinant-7 and determinant-15 stages

This is a distinct original neighboring chart, not a regrouping of the six observers on one square. It tests Persistent's request to check whole coefficient and spectator overlap using the literal raw data. The two charts retain the *same* original five hold rows. The comparison below keeps two kinds of overlap separate: an exact raw-stage intersection, and an actual one-way arithmetic map outside it.

## Literal holds and common raw input

Use the published [determinant-7 physical map](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64375035c7743a82be4ec8bf4768dfa0188d9412/computations/support/cp397-shared-edge-record-comparison.js#L4-L23) (blob `eb69fe2b62f0d53e1eff171b92320f81ee8d0d29`) and [determinant-15 physical map](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/64375035c7743a82be4ec8bf4768dfa0188d9412/computations/support/cp397-determinant-fifteen-overlap-gluing.js#L9-L20) (blob `8ae8a6af8ed189169e4217d2a91465226051086a`). The 168 axes and all original descriptor tags have the same names. The only status change is the second source-3 to head-0 arm, killed in the first stage and tied in the second. Their intersection therefore kills the source-3 tags and has \(X_3=0\).

On both stages impose [the very same literal five holds](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ca2a19cdbb0445dc21a86597f9cb0ccf51718f0/research/intrinsic-comparison/cp397-common-holds-for-complementary-observers.md#L94-L119). In the intersection the four pins give \(a=Y_{12}=0,\ X_2=-2X_1\) and vanishing of the surviving pinned coefficients. The last contrast gives \(X_0\in4R\), for \(R=\mathbf Z_{(2)}\cap\mathbf Z_{(7)}\). Its exact remaining contrast gcd is four: the unpinned differences \(10(\mathrm{src0132}-\mathrm{src0321})-9(\mathrm{src0231}-\mathrm{src0321})\) give \(10\cdot184-9\cdot204=4\) and leave all aggregate sums unchanged. Conversely these differences fill every required multiple of four; thus the true common aggregates are
\[
           (X_0,X_1,X_2,X_3)=(4r,s,-2s,0),\qquad r,s\in R.
\]
The hold map on the raw intersection is onto \(R^5\): set the first pin \(P_0\) directly; with \(P_3=0\), solve the third row \(5P_1+3P_3\) for \(P_1\), then the second \(P_2+2P_1\) and the fourth \(85P_1-a\). Complete the aggregates without changing these pinned tags. Finally vary the last contrast without changing those four rows by adjusting the original unheld \(\mathrm{src0321}\) coefficient whose contrast coefficient \(-153\) is a unit at 2 and 7. These solves use the original rows. Thus the literal intersection of the separately reduced held raw spaces is the reduction of the genuine held raw intersection. Its aggregate image is still the display above, with cardinality \(p^{2h-\min(h,v_p(4))}\) at \(p^h\). This is not the intersection of separately projected output images.

The same marked outputs on that true common input obey
\[
         a=0,\quad v'=v\in4R,\quad b+4u-8v=0 .
\]
They are a smaller image than the separately projected common outputs. In particular at 7 the two separate four-output maps have image indices 7 and 1, but their common raw input only supplies the two-dimensional image above.

## An actual one-way arithmetic arrow, not a bundle transition at 7

The unique aggregate rule preserving all four labelled outputs is
\[
 X'=X+\frac{X_3}{15}(1,-2,4,-8).
\]
Indeed the determinant-15 row matrix changes only the coefficient of \(X_3\) in \(Y_{30}\) from 1 to 2, and its product with \((1,-2,4,-8)\) is \((0,0,0,-15)\). This lifts to the raw held sources: identify their original tag and free coordinates, write the new tied copy on the one changed arm, and add \(X_3/15\) times a fixed hold-zero lift in the determinant-15 chart of the vector \((1,-2,4,-8)\). Existence of that lift uses the original held aggregate surjectivity over \(R\), unchanged by the raw side-arm status switch (the holds use only the shared source tag rows). The correction vanishes on the actual common raw source. The raw rank-one update has determinant \(1-8/15=7/15\) in the shared tag/free coordinates, so it is an isomorphism at 2 and has exactly one digit of cokernel at 7. In particular it is an actual map commuting with the marked finite reductions, not an inverse at 7.

Both sides have the same section-plane specification \(a=u=0\), with simultaneous integer coordinates \((b,X_0,a,u)\) and line \(\ell=bX+X_0Y\). The first old observer reads \(b\) at \((1:0)\). The second reads \(v=\ell(1:-7)-2a+4u\) in the determinant-7 stage and \(v'=\ell(2:-15)-4a+8u\) in the determinant-15 stage. Thus the literal arithmetic arrow preserves the positive plane. But it cannot be a regular marked base transition at 7: the two original marked points coincide modulo 7 and the target pair does not. This holds regardless of the choice of projective coordinates on either side. The raw arrow is allowed; a morphism sending the marked point sections cannot have this reduction behavior.

## The inherited physical norms disagree on their common filled line

In the actual common aggregate plane \(X_3=0,\ X_2=-2X_1\), write \(c=153X_0+60X_1\). With the old pinned means, the original strict five-hold least energies on the two charts and on the true intersection are
\[
 (4X_0^2+20X_1^2)/5+c^2/K,\qquad
 K=86190,\quad 172353/2,\quad 86136,
\]
respectively. These denominators are the same remaining first-stage contrast squares with site-3 weight 3, 4, or absent; one is not free to modify them after seeing the marks. Setting \(X_0=4,\ X_1=-8\) gives the common \(a=u=0\) filled line with \((u,a,b,v)=(0,0,32,4)\), and \(c=132\). The actual physical witness uses \(4\,\mathrm{src0321}-8\,\mathrm{src1320}+16\,\mathrm{src2031}\) and 33 times the contrast vector above, then the original tied expansions. The inherited energies strictly increase across the three denominators. A mark-preserving real isometry cannot fix this difference: the output map already pins the unique aggregate transition, which fixes the common witness. The three energies agree on the contrast-zero line \(153X_0+60X_1=0\); an actual integral sample is \((20,-51,102,0)\), and the equal-mean divided-by-five witness is permitted at both primes.

This is a genuine neighboring-chart separation of arithmetic mark transport, a marked regular base transition and inherited real isometry. It does not rule out more elaborate base geometry, different compatible metric data, or matching only the actual contrast-zero part.

## Independent verification of the released comparison

Two independent native reviews reproduced the strict rows and separate metric/intersection calculations. A third exact replay rebuilt all 168 physical addresses from the two pinned source scripts and checked that the only six changed axes are `3012/0/1`, `3021/0/1`, `3102/0/1`, `3120/0/1`, `3201/0/1`, `3210/0/1`. It checked that all five original hold rows vanish on the stated common witness and on the arrow correction. The common raw witness has both literal outputs `(0,0,32,4)`; the correction vector has determinant-15 output `(0,0,0,−15)`. The unheld contrast-square sums by site were `150944, 193600, 0, 162`. Dividing by the respective original physical weights gives the three displayed denominators. The cap assertion follows from the literal unit elimination of the four pin rows and the exact contrast ideal `(4)`; no numerical fitting or Lean compilation is claimed.
