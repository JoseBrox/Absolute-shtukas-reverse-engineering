# Keeping one original site projector at every prime

**AP-007.26h.3.** This extends [the five-prime repair](one-site-projector-at-five-primes.md), for its fixed original three-factor array. The earlier finite-prime certificate is replaced by equality of the literal integral image. In particular every prime and every ordinary reduction depth is recovered. The original source word ranks, one source site projector, both endpoint-score sums, and the same original Gram budget at arbitrary positive tuple prices are retained. The other two original site projectors are not claimed. AP-007.26e’s negative result therefore still gives the minimum release among these three original projectors, now with no exceptional primes.

## Two factors and the two free original source pairs

Use the high-bit variant of the AP-007.26e two-factor construction, with coarse blocks (0,1) and (2,3). Within each block order the 32 original ordered names by preferred pattern, then by (g,r) lexicographically in the both-switch allocation; the verifier below specifies this order explicitly. Each name uses just its actual two offers in the same coarse block; a pair (x,y) gives preferred and companion coefficients. Except for the four rows listed below, keep AP-007.26e’s small coefficient graph. In particular its base companion entries at positions not printed in the standalone replay are zero.

Only four prescribed rows change. In block \((0,1)\), row 10 has original name \((HL,MM)\) and coefficients \((x_0,2y_0)\), and row 20 has original name \((KH,LL)\) and coefficients \((1,-3)\). In block \((2,3)\), row 8 has original name \((LL,KH)\) and coefficients \((-x_1,14y_1)\), and row 30 has original name \((KH,MM)\) and coefficients \((1,-1)\).

The positive integers \(x_0,y_0,x_1,y_1\) are written here in successive decimal blocks. For each integer concatenate its lines without spaces.

x0:

~~~text
219366589660173803983920970158675626094629
649199690711018453838345810772476832053017
08198977119668651
~~~

y0:

~~~text
161297660543638856107092654022768326049657
829010474469412971577529379419358686877077
28159680886181205674377733
~~~

x1:

~~~text
450661348434102595322659857613846733929555
696346641167436563554480681584824808968652
72547532866902735
~~~

y1:

~~~text
111370395178095726677030063324842901485033
774743702564721249462291712551603505759735
126329229129363297060657088938
~~~

The construction is an integral determinant calculation, not a rescaling of the original coefficients. Once all other columns are fixed, the determinant is bilinear in the two free coefficient pairs. At the second pair `(1,−3)` or `(1,−1)`, the two linear coefficients for the first pair are coprime when its companion is restricted to the required multiple (2 or 14). A centered Bézout solution for those coefficients yields the displayed first pair. The exact replay below tests determinant +1 directly, as well as a positive price margin; existence of a Bézout solution alone would not have been enough for the latter.

## Literal equality and the same-price real bound

Factor its original power of \(q\) off each true column, with q=14. The sum of these original exponents is 64 in either block; the actual primitive-ambient index of its two raw tensor targets is \(q^{64}\): each physical tensor of two rank-four targets of index \(q^4\) has index \(q^{32}\). The two normalized determinants equal +1. More strongly, the replay converts **each** true column into the actual triangular raw target bases, checking each division by q^4 is exact, then also obtains determinant +1 in each of those two target basis matrices. Thus the raw containment is literal and the target images are equal integrally. No fresh solution, saturation, or new local source coordinate is used. Each two-coordinate source graph is primitive: a common nonunit of its two coefficients would divide its entire normalized integer column, contradicting determinant 1. The graphs for distinct original names have disjoint source coordinates, so together form a primitive source section.

For the real budget, the two copied original domains in each block have the original orthogonal source metric. Hence the squared source factor is V=∏(x²+y²) over its 32 original named graphs. Reuse exactly the AP-007.26e high-bit paying placements, encoded in `payingSecondBlock` below. The paying minor is one literal original pure offer per name; it need not be raw-contained. Write M for its determinant after factoring the same q^64. The exact squared expense divided by the squared paying determinant is V/M² because the graph has relative determinant 1. The ratios are strictly less than 32/10^9 and 612638776/10^9, respectively. Equality of price monomials follows from choosing each original name once in both lists. This holds for independent positive prices on the original names without an adjusted real metric.

Tensor this exact two-factor section with the original **all-prime** paid section of AP-007.26b §2 on the third factor. Keep the high site of the two-factor construction. Each resulting coarse block has rank 32×8=256 and ambient-to-target index q^(8·64+32·8)=q^768, and its actual image equals this target integrally. Both endpoint sums are the original ones, as each mixture remains within actual score-equivariant copies of the same word. The tensor of the paying minors again uses each original three-factor tuple exactly once, so it pays under arbitrary positive tuple prices, not just factored ones. The statement is on the fixed common retained scalar chart (and copied primitive scalar ranks as in AP-007.26b–E); it does not assert equality after unequal name-dependent clips.

The independent exact Node.js replay is in computations/one-projector-all-primes. It computes both signed normalized determinants, verifies literal membership and determinant one in the two raw target bases, and checks the same-price determinant inequalities by integer cross-multiplication.
