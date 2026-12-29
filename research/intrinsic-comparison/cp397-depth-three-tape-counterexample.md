# CP397: one actor’s complete tested depth-three tape does not determine its generic digit point

**G2770.** There is an actual permutation of the original finite phase-labelled CP397 specimen that fixes all four tested signed odd caps of one literal actor through depth three, yet changes a fixed right profile's generic source digit point by distance greater than \(0.30\). The corresponding right-local pairing remains unchanged at every tested prime for that profile. This is stronger than ambiguity of a single score or a coarse phase marginal. It rules out identifying the generic point with just the observed depth-three tape, not with a fuller marked construction that retains the original raw variable.

## 1. One permutation of the existing specimen

Use the original split specimen in [G2700](cp397-phase-conditioned-walsh-gram.md). Put
\[
 N=7\cdot11\cdot19\cdot23=33649,\qquad P=N^2,\qquad R=N^3,\qquad Q=N^4.
\]
Use the old uniform cores \(u,w\in[0,Q)\), old three bits \(h,k,l\), sign \(s\) and fixed labels \(\lambda,\ell=k\oplus l\). No new sample is used in this construction. The original signed scalar pair is
\[
    \kappa=4u+2h+k,\qquad c=s(4w+2l+2-(h\oplus\lambda)).
\]
Write \(u=u_0+Ri\) with \(0\le u_0<R,\ 0\le i<N\), and similarly for \(w\). Use auxiliary prime \(q=31\), not one of the four observed places, and put \(m=31^2=961\). Partition the interval for \(u_0\) into complete consecutive blocks of length \(mN\) and one possible tail. In a complete block write its internal coordinate as \(ma+b\), \(0\le a<N,\ 0\le b<m\). Leave \(u_0\) fixed and replace \(i\) by \(i+a\bmod N\). On the tail leave \(i\) fixed. Do the same independently for \(w\). This is a permutation (typically not an involution) on every fixed low-core fibre, and it keeps the original bits and sign. In particular it commutes with the original sign action. Call it \(\tau\).

Set \(V=\kappa+ic\) in \(\mathbb Z[i]\), using \(i=\sqrt{-1}\) in this expression, and \(V'=V\circ\tau\). Because the cores are unchanged modulo \(R\), the actual \((\kappa,c,d,\rho)\) readings, with \(d=4c-7\kappa\) and \(\rho=7\kappa\), agree pointwise through all four old signed \(p^3\) caps. This refers to the literal split readings and implies agreement of their fixed integral named reads. The original dyadic labels and actual sign also agree pointwise. Since \(\tau\) is a permutation, the entire one-record law is unchanged, and each individual \(V,V'\) keeps the original conditional full \(p^4\) uniformity. The original raw section has integral fixed columns \(U,V\), so its entire one-record raw image \(\kappa U+cV\) also agrees modulo these caps. This is not pointwise agreement at depth four: \(u_0=961\) with high index zero gives \(a=1\) and increases \(\kappa\) by \(4R\), of order exactly three at every old odd prime. All the depth-two Teichmüller taps and fixed ordered score profiles of [G2750](cp397-marked-right-period-gates.md) consequently agree pointwise, including a common declared clock. This is a one-actor statement, including its conjugate, not pointwise agreement of the *joint* tapes of both old Walsh anchors: their block swap exposes the upper old digit blocks. No joint inherited cross with a different old anchor is preserved by assumption.

## 2. At 31 the two variables are almost jointly uniform

The residue of \(N\) modulo \(m\) is \(14\), and the tail length for \(u_0\) is \(R\bmod mN=196N\). The probability of that tail in either core is \(196/N^2\). Condition on any fixed original bits and sign and a complete low-core block. Within it, \(a\) and \(b\) are independent uniform, and the original high index and its translate \(i,i'\) are independent uniform on \([0,N)\) after averaging over \(a\). The residue \(b\) is independent of them. The residues of the two cores mod \(m\) thus have law
\[
             (b+Ri,\ b+Ri')\bmod m
\]
up to a fixed translation. Multiplication by \(R\) is a unit mod \(m\).

Write the distribution of \(Ri\bmod m\) as \(\mu=U+\delta\), where \(U\) is uniform. The \(14\) surplus symbols give \(\|\delta\|_1\le 28/N\). The first coordinate of the displayed pair is uniform and independent of the difference; that difference has law \(\mu*\check\mu=U+\delta*\check\delta\). Hence its total variation, and the pair's total variation from the uniform pair, is at most \(\|\delta\|_1^2/2\le392/N^2\). This bound is invariant under the fixed offsets and scalar units in the literal signed readings. The two cores are independent at fixed bits and sign, so product total variation is bounded by the sum of the two bounds. Mixing over the fixed bits, sign and complete blocks and including the two tails gives
\[
  \operatorname{TV}\bigl((V,V')\bmod31^2,U_{(\mathbb Z[i]/31^2)^2}\bigr)
   \le \epsilon=\frac{2(196+392)}{N^2}=\frac{1176}{P}<\frac1{900000}.
\]
This estimate is over the phase/bit-stratified specimen with varying low cores. It is not conditional on an exact retained depth-three residue fibre: fixing the two low cores would fix the shifts. The original integer lifts are not asserted to be independent.

## 3. Exact generic distance from a proof-only comparison

The source [finite sample space](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Probability/SampleSpace.lean#L13-L48) has uniform sites of every finite cardinality. The original finite specimen therefore embeds as a cylinder sample; on one further finite site one may realize a rational maximal coupling of the preceding four-coordinate residue tuple to uniform. This site is used only in the proof, not in \(\tau\) or as a new native specimen. Keep \((V,V')\) unchanged on matched atoms. On a mismatch add coordinatewise offsets in \(\{0,\ldots,m-1\}\) to put the two Gaussian integer variables into their coupled target residues. The resulting \((\widetilde V,\widetilde V')\) is exactly jointly uniform modulo \(31^2\) in the product ring. Marginal integer independence is not required.

For either old variable and its comparison, the difference is zero except on an event of probability at most \(\epsilon\), and has at most \(m^2\) possibilities there. Its entropy is at most \(h(\epsilon)+2\epsilon\log m\), with \(h\) the binary entropy in natural logs. Since \(\epsilon<1/900000\), this is \(<29/900000<1/30000\) by \(h(x)\le x(1+\log(1/x))\), \(\log900000<14\) and \(\log961<7\). Passing to the two conjugate coordinate images does not increase this entropy. The [digit-point Lipschitz bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L150-L161) therefore gives distance \(<2/\sqrt{30000}\) from each old generic point to its comparison, for any of the fixed right profiles used below, which have weights at most one.

Take either of the two **fixed** right profiles on \(B=(20,21]\) from the supplied two-digit swap: first weight one on the selected sheet, and second weights \(1/2,1/4\) on the two equal logarithmic halves, in either order. The profile norm squared is
\[
             \|a\|^2=\frac{37}{32}\log(21/20).
\]
At \(31\) both digits lie in the window \((1,31]\). Apply the source [full norm](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L385-L400) and [inner-product rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L465-L469) to the product ring \(\mathbb Z[i]\times\mathbb Z[i]\), with the two usual splitting coordinates per factor. There are two copies of the \(31\)-period window in the envelope. The profiles supported in the separate product slots have zero inner product; each has the norm of \(a\). Dropping zero coordinates identifies these points with the individual comparison points. Thus those comparison points, not necessarily the original two points, have exact distance \(\sqrt 2\|a\|\). By the reverse triangle inequality,
\[
  d(\zeta(a,V),\zeta(a,V'))>
       \sqrt{2(37/32)\log(21/20)}-\frac4{\sqrt{30000}}
       >0.30 .
\]
For example \(\log(21/20)>1/21\), so the first term exceeds \(0.33\), and the subtracted term is less than \(0.024\). Each original ray also has norm squared \(\|a\|^2\) by individual exact uniformity at 23 and the same full-norm theorem. Thus their generic inner product is strictly less than \(\|a\|^2-0.045\). The [arithmetic checker](../../computations/support/cp397-depth-three-tape-counterexample.js) verifies the block sizes, exact residue distribution and total variation bound, and the rational inequalities used in this estimate.

## 4. The right pairing still does not distinguish them

At each of the four observed primes the very same fixed profile meets the one-window two-digit staircase condition in the [periodicity theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L174): take the window \((p,p^2]\) for \(p=7,11,19\), and \((1,23]\) for \(p=23\). The supports lie strictly inside these windows, weights are bounded as required, Frobenius exchanges the two actual sheets, \(V\) is uniform mod \(p^2\), and \(V'-V\) is pointwise divisible by \(p^2\) and finitely dependent. Therefore the two right points have the same local pairing functional at each of those primes. This compares the same profile on two variables at each test, not the two different right profiles with one another. It does not assert pairing equality at the auxiliary prime \(31\).

The map \(\tau\) thus gives the same declared right tapes, same local right functionals for these profiles, and different generic points. This obstructs determining the full generic point from those finite marked data alone. It does not obstruct a construction that retains the full raw actor, and it neither proves a cofinal original-mark comparison nor supplies Alpöge's global underlying object.


## 5. Seven separated points in the same observed-data fibre

Use the seven actors \(V_j=V\circ\tau^j\) for \(0\le j\le6\). In a fixed complete low block the two high indices for distinct \(j,k\) are \(i+ja\) and \(i+ka\) modulo \(N\). The determinant \(k-j\) is a unit modulo \(N\), since the least prime dividing \(N\) is \(7\). Thus the two indices are again independent uniform before adding the shared low remainder. The same pairwise total-variation and coupling estimates apply to every pair. All seven actors have identical old observed tapes and the same stated right-local pairings, and any two of their generic points are at distance greater than \(0.30\). This is pairwise, not joint sevenfold comparison; seven is the size of the exhibited unit-difference scheme, not an upper bound on the observed-data fibre.
