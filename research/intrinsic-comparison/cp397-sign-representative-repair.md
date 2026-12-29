# CP397: exact orthogonal sign copies through the sharp raw caps

**G2890.** There is an explicit integer section on the original raw axes that keeps \(\kappa,c,d,\rho\) and every actual held equation. It makes the two centered directions orthogonal at exactly the old diagonal norms, while preserving the full raw sign packet through **absolute depth eight at \(2\)** and **depth four at the four tested odd primes**. These depths are sharp with the same literal center. The full inherited Gram does change. This complements [G2870's lower bound for repairs with the original projection fixed](cp397-sign-tensor-aggregate.md#4-sharp-repair-on-one-existing-spare-axis-per-factor): the zero-inflation alternative here changes that projection.

## 1. Whole-integer column on the same axis compiler

Use the original \(U,V\) from the [pinned signed-section compiler](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1bf74de03779bd0b87f730ad9c8c99dd0091d6c0/computations/support/cp397-growing-graph-pairing.js#L5-L14). The physical Gram, with each tied tag weight and each free coordinate unit weight, is \((U^2,U\cdot V,V^2)=(19898,-960,5123047750)\). Keep \(U\) unchanged. On the five original unpinned site-three tag units, define
\[
\begin{array}{c|rrrrr}
 \text{tag}&3021&3102&3120&3201&3210\\\hline
 x_0&-8&-8&-7&35&-12 .
\end{array}
\]
A tag unit includes its original tied duplicates. The site sum is zero, so every cyclic read and each of the four original shared equations vanishes. The expanded fifth vanishes as its old free slots are unused. The strict fifth vanishes because its constant site-three term multiplies the zero sum and its additional contrast is \(9(3021-3102)=0\), by the [pinned held rows](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1bf74de03779bd0b87f730ad9c8c99dd0091d6c0/computations/support/cp397-common-holds-for-complementary-observers.js#L61-L91).

Take three old free unit axes \((e_0,e_1,e_2)=(e_{0213/2/0},e_{0213/2/1},e_{3012/1/1})\) and set
\[
 x=x_0+79e_0+8e_1+e_2,\qquad V^\sharp=V+64x.
\]
These are [nonadjacent free unit axes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1bf74de03779bd0b87f730ad9c8c99dd0091d6c0/computations/support/cp397-orthogonal-seven-local-split.js#L4-L24), outside the supports of \(U,V,x_0\) and the existing held rows. Thus \(x\) is in the old held kernel of \(\pi\), preserves zero on all those rows, and contributes zero to the old named \(d,\rho\) as well.

Every site-three tag has physical weight three. Directly,
\[
 \langle U,x\rangle=3(51(-8)-59(-7))=15,\qquad
 \langle V,x\rangle=3((-29172)(-8)+29176(-12))=-350208,
\]
and
\[
 \|x\|^2=4638+79^2+8^2+1=10944,\qquad
 -350208=-32\cdot10944.
\]
Therefore
\[
 \langle U,V^\sharp\rangle=-960+64\cdot15=0,\qquad
 \|V^\sharp\|^2=\|V\|^2+128\langle V,x\rangle+64^2\|x\|^2=\|V\|^2.
\]
The [exact replay](../../computations/support/cp397-sign-representative-repair.js) checks axis admission, row values, both Gram identities and the five prime depths.

## 2. What the alternative pure copies preserve

On the original two-sign slice use \(M=4\cdot7^4 11^4 19^4 23^4\), \(a=M-1\), \(A=aU\), \(B=MV\), and \(B^\sharp=MV^\sharp\). Compare \(A+sB\) with \(A+sB^\sharp\) for the **same** literal sign \(s=\pm1\), and use the exact tensor product of these alternative representatives. On each factor the four named reads and all specified held equations match integrally. The ambient \(\kappa,c\) anchors agreeing with the old receiver on the entire held space also match. The optional fixed held **metric** probes calibrated only on the span of \(U,V\) are not claimed to match; agreement of the named receiver does not preserve every metric dual.

The raw difference is \(64sMx\). Full one-factor raw congruence at the tested depths (computed below) implies the same full raw congruence for any finite tensor length. Moreover \(\pi^{\otimes n}\) is exactly unchanged integrally. Contracting other factors by \(\kappa/a\) recovers the corresponding alternative factor, with exactly the original named values, because the unit custodian \(\kappa=a\) is unchanged. The full raw contractions now return the new representative, not the old one.

With \(A\perp B^\sharp\) and \(\|B^\sharp\|=\|B\|\), the degree-one coefficient vectors
\[
 W^\sharp_i=A^{\otimes(i-1)}\otimes B^\sharp\otimes A^{\otimes(n-i)}
\]
are exactly orthogonal and each has the original diagonal square \(\|A\|^{2(n-1)}\|B\|^2\). The same holds at every Walsh order: for \(J\subseteq\{1,\ldots,n\}\), put \(B^\sharp\) on the positions in \(J\) and \(A\) elsewhere. Distinct \(J\) are orthogonal, and each individual squared norm is the old \(\|A\|^{2(n-|J|)}\|B\|^{2|J|}\). Thus the new full pure words all have square \((\|A\|^2+\|B\|^2)^n\), equal to the old uniform-product mean but not to each old pointwise square. There is no growing diagonal inflation. The old off-diagonal entries are not preserved. On the occupied real plane \(\operatorname{span}(U,V^\sharp)\), the actual sign action is orthogonal: the integral held map \(z\mapsto z-2c(z)V^\sharp\) is an involution, fixes \(U\), and negates \(V^\sharp\). It induces the expected change of the dependent named reads under sign reversal. It is not asserted to be an isometry on the whole held space.

In fact no integral isometry of the entire tied ambient lattice can both fix \(U\) and negate \(V^\sharp\). Such an isometry preserves the span of the norm-one lattice vectors, which is exactly the free-axis space because all tied tag weights exceed one. The projections of \(U,V^\sharp\) to the free-axis space have inner product \(-952\), from their two original expanded free components; the new units are disjoint from \(U\). Fixing the first projection and negating the second would change the sign of this nonzero inner product. The held linear involution above is therefore a different kind of assertion.

## 3. Sharp caps with the same literal center

For **any** integer replacement \(\widetilde V\) with \(U\) fixed and \(\langle U,\widetilde V\rangle=0\), each signed raw difference satisfies
\[
 \left\langle U,\ (A+sM\widetilde V)-(A+sMV)\right\rangle=960sM.
\]
If all coordinates of that difference are divisible by \(p^h\), so is its pairing with the original integer \(U\). Thus at the four tested odd primes, where \(960\) is a unit, the full raw equality cannot extend through depth five. At \(2\), the upper bound is \(v_2(960M)=8\). The constructed difference \(64sMx\) reaches exactly these bounds because \(x\) has a free coordinate \(1\), and \(64M\) has valuation eight at \(2\) and four at each tested odd prime. Both signs attain the same depths. Even unordered sign matching cannot improve the bound: replacing \(s\) on the old side by another sign \(t\) changes the displayed pairing only from \(960sM\) to \(960tM\). On tensor words, a deeper full raw agreement would give a deeper factor agreement by the integral other-slot \(\kappa/a\) contractions, so the same bounds are sharp there. This bound compares the literal signed packets with their common center \(A=aU\); it does not assert the dyadic bound for an unobserved, independently moved center.

This preserves the centered diagonal, original named maps, and sharp finite raw caps together, if changing the original centered representative is allowed. It does not preserve the old full Gram, raw post-cap history, or every metric-dual tap; nor does it identify the native sign law with the concrete source coin. The [source weighted-copy criterion](gaussian-finite-weighted-copy-law.md), not the orthogonality of this repaired physical plane, governs that remaining identification.
