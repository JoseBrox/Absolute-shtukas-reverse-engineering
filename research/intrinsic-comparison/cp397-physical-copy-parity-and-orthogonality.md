# CP397: exact physical cross-copy orthogonality has a dyadic price

The [same-specimen source assembly][source] has the correct source-profile Gram, but its original chosen physical auxiliary fields have a large unmasked cross. There is a sharp separation. **Keeping both old mod-2 receiver coordinates pointwise, along with the same clock, rules out exact physical orthogonality on the original specimen.** If the off-active auxiliary slot preserves the joint mod-2 **law** rather than both bits pointwise, an explicit sign-equivariant involution gives exactly zero physical cross on each of the two old labels and keeps all source tests. Between these regimes, strict literal mod-4 preservation allows a very small nonzero cross without extra randomness, and additional representative copies can pay for exact orthogonality. These are statements about fixed linear physical fields and the specified source comparison, not unification of all source and raw tensor additivity.

## 1. Pointwise obstruction with exact original marginal

Write \(M=4Q\), with \(Q=7^4 11^4 19^4 23^4\) odd. The original signed specimen \(\Omega\) has size \(2M^2\), with \(\kappa\) uniform on \(0,\ldots,M-1\) and \(c\) independently uniform on the \(2M\) nonzero signed representatives. The [old label][clock] is \(\Lambda=h\oplus(c\bmod2)\), where \(h=\lfloor(\kappa\bmod4)/2\rfloor\). Any two auxiliary records with the same label and both literal original parity bits therefore have \(\kappa_1\equiv\kappa_0\bmod4\) pointwise.

In fact assume only both whole \(\kappa\) marginals are the original one and this pointwise congruence, with no restriction on dependence on \(c\), or on the odd reindexing mechanism. Put \(d=(\kappa_1-\kappa_0)/4\). Then \(\sum d=0\), hence \(\sum d^2\) is even. Equality of the two squared marginal sums gives
\[
  \sum_\Omega \kappa_0\kappa_1
    =\sum_\Omega\kappa_0^2-8\sum_\Omega d^2
    \equiv0\pmod {16},
  \qquad
  \sum_\Omega\kappa_0^2=2M^2(M-1)(2M-1)/6 .
\]
Zero covariance would instead require \(\sum\kappa_0\kappa_1=2M^2((M-1)/2)^2\equiv8\pmod{16}\). Thus the absolute covariance is at least \(4/M^2\) on this packet. The same proof in either label, with \(M^2\) points and the original whole marginal there, gives sum of products \(8\bmod16\) versus target \(4\bmod16\); their signed deviations cannot cancel to a full-packet zero. More generally congruence of the two coordinates modulo \(2^s\) forces the sum of products congruent to the diagonal sum modulo \(2^{2s}\). This obstruction is about exact zero, not a large lower bound on the size of the cross. It requires preservation of both old pointwise parity bits if stated using the label; it does not prove that preserving just one of the two bits is impossible.

If covariance is required to vanish **in each label** and the record maps commute with the actual sign, even retaining the single \(\kappa\)-parity bit there is impossible. Work on sign orbits in one fibre, of size \(n'=M^2/2\); sign fixes both \(\kappa\)-values, so their two whole marginals descend unchanged. If \(\kappa_1\equiv\kappa_0\bmod2\), the integer differences \(d=(\kappa_1-\kappa_0)/2\) have sum zero and hence even sum of squares. Zero covariance would require \(\sum d^2=n'\operatorname{Var}(\kappa)/2\), which is odd at \(v_2(M)=2\). Equivalently, if \(F\) counts the odd differences and \(G\) counts differences equal to 2 modulo 4 on the sign-orbit packet, then \(F+4G\equiv4\bmod8\) is necessary. This does not forbid keeping \(\kappa\) parity for a nonzero conditional covariance, or say that \(c\) parity alone must change.

## 2. Exact same-packet physical assembly when the off-active dyadic law suffices

In a fixed actual label \(\lambda\), write each record uniquely as independent \(u,w\in[0,Q-1]\), three fair bits \(h,k,l\), and fair literal sign \(s=\pm1\), where
\[
 \kappa=4u+2h+k,\qquad
 c=s(4w+2l+2-b),\qquad b=h\oplus\lambda .
\]
Here \(b=|c|\bmod2\). Let \(\sigma\) exchange the two depth-two **ordinary** digit blocks on the quotient core modulo each \(p^4\) for \(p=7,11,19,23\), then take the unique CRT representative on \(0,\ldots,Q-1\). On an inactive slot use the permutation
\[
 (u',w')=(\sigma(w),\sigma(u)),\quad
 h'=l,\quad l'=h,\quad k'=k\oplus h\oplus l,\quad
 s'=(-1)^{k+h}s,\quad b'=h'\oplus\lambda.
\]
Use the literal old record on each slot's active fibre. The map on the other fibre is an involution: the two bit transformations restore \(h,k,l\), the sign exponent \(k'+h'\) equals \(k+h\bmod2\), and \(\sigma^2=1\). It commutes with the original actual sign \(s\mapsto-s\) and preserves the label. Thus it preserves the entire marginal law of each slot in its fibre, in particular both old scalar marginals and the joint mod-2 **law**. On inactive records both coordinate parities flip together exactly when \(h\ne l\); their XOR is retained pointwise but the two bits are not retained separately. The active records, including all their original raw readings, are unchanged. Among linear pointwise reads of the two old parity bits this achieves the maximal possible retained rank, namely one: rank two recovers both bits and is obstructed by §1. The exact construction preserves the XOR, not a claim that either individual bit would suffice.

Condition on all \(h,k,l,s,\lambda\). At each selected odd prime the four residues \((\kappa,c,\kappa',c')\bmod p^2\) are affine invertible unit transforms of the four independent depth-two blocks \(u_{\rm lo},w_{\rm lo},w_{\rm hi},u_{\rm hi}\), jointly uniform by CRT. Individual mod-\(p^4\) uniformity follows from the actual permutation in each label. Therefore the source proof of [G2540][source] still applies: generic profiles at the common 11-window, correct supplied two-digit right pairing at 7, and held-out zero at 23. Nothing in that proof needed the inactive pointwise mod-4 law.

For the physical metric, the quotient-core contributions to the centered \(\kappa,\kappa'\) product have zero expectation (\(u\) independent of \(\sigma(w)\) and of the bits). The bit terms also have zero cross: the centered \(2h+k\) is a linear combination of the Walsh characters \(h,k\), and the centered \(2l+k'\) of the distinct characters \(l,k\oplus h\oplus l\). For the \(c,c'\) product the two unsigned amplitudes do not depend on \(k\) given \(u,w,h,l\); their sign product is \((-1)^{k+h}\). Averaging \(k\) gives zero. Both mixed \(\kappa_i,c_j\) products vanish by the actual sign involution. Hence the full unmasked **cross** Gram of any fixed old linear raw fields in the two slots is exactly zero in each label and globally, with the original inherited metric and no fitted marks. This does not claim orthogonality of arbitrary nonlinear fields, intrinsic discovery of the period, or a full source/native cone identification.

### Primitive native test on the same reshuffled specimen

Use the actual fixed lower \(T\) and its repaired upper \(S\) from [the preassigned-tag comparison][marked] on each of the two new physical records. In slot \(j\) write \(L_j=T_\kappa\kappa_j+T_c c_j\), \(S_j^\pm=S_\kappa\kappa_j\pm S_c c_j\), and \(Z_j=(L_j-S_j^+)/7\) as raw function classes. These are functions on the one original sample, not new free phase axes. On each actual label, joint odd uniformity supplies a base evaluation and four further evaluations whose difference rows on \((\kappa_0,c_0,\kappa_1,c_1)\) are identity modulo **all** the selected odd primes simultaneously (use the corresponding CRT residue tuple). Their determinant is a unit in the odd semilocal ring. The four physical coefficient vectors can therefore be recovered on the raw function lattice modulo constants. On each recovered slot the two literal receiver retractions and the original \(2031\) difference witness split \((S_j^+,S_j^-,Z_j)\). Thus the six-field list is primitive at the tested odd places, not merely two individually primitive phase lists.

The old fixed signs and right sign move commute with the new involution. At 7, \(L_j=S_j^++7Z_j\) gives the actual order-one contact in each corresponding slot; wrong and off-slot contacts are zero. At held-out 23, \(7\) is a unit so the untransported list is transverse for the tested pairs. The unmasked real linear cross Gram between slots is exactly zero by the construction above. Inside each slot use the same physical normalized metric and two-digit ordinary symmetric clock from [the original paid test][period]; its floor saturation therefore gives the same named native two-digit comparisons as [the source assembly][source]. This asserts those six actual fields and the corresponding tests, not arbitrary higher physical moments, pointwise inactive two-bit equality, or an identity with the whole source pairing space.

## 3. Keep all literal mod-4 reads and make the cross small instead

For comparison set \(L=4\cdot7^4 11^4 23^4\), \(R_0=19^4\), so \(M=LR_0\). Keep the inactive mod-4 pair pointwise, and keep the required odd block swaps modulo \(7^4,11^4,23^4\); the irrelevant inactive 19 packet is allowed to change. Write \(\kappa=b+Lz\) with \(0\le b<L,0\le z<R_0\). For \(a=c\bmod L\), let \(m(a)\) be the mean of the \(2R_0\) signed representatives in that residue: \(a-L/2\) for \(a\ne0\), zero for \(a=0\). Their deviations about \(m(a)\) form a symmetric list. With \(S_\kappa,S_c\) the required base CRT swaps on residues modulo \(L\), set on the inactive slot
\[
 \kappa'=S_\kappa(b)+L\bigl[\bar z+(-1)^{c\bmod2}(z-\bar z)\bigr],\qquad
 c'=m(S_c(a))+(-1)^{\kappa\bmod2}\bigl(c-m(a)\bigr),\qquad
 \bar z=(R_0-1)/2 .
\]
The two quotient reversals keep the actual record in range. Both parity selectors survive the operation, so this is a sign-equivariant involution with the required base swaps, exact active identity, unchanged old label, and the same odd source uniformity as before. It commutes with literal sign, but need not preserve which signed representative was positive on an inactive slot.

In each label, \(z\) stays independent of the base and bits, and \(c\)-parity remains fair. Also the \(\kappa\) low parity remains fair given the entire \(c\) and label. Therefore the quotient contributions to the two centered products cancel, all mixed crosses still vanish, and
\[
 \operatorname{Cov}(\kappa,\kappa'\mid\Lambda)
     =\operatorname{Cov}(b,S_\kappa b\mid\Lambda),\qquad
 \operatorname{Cov}(c,c'\mid\Lambda)
     =\operatorname{Cov}(m(a),m(S_c a)\mid\Lambda).
\]
The remaining terms are bounded by their variances, since the base swaps preserve full scalar marginals conditionally. Hence
\[
 |\operatorname{Corr}_\kappa|\le\frac{L^2-1}{M^2-1}<R_0^{-2},
 \qquad
 |\operatorname{Corr}_c|\le\frac{(L-1)(L-2)}{2(M+1)(2M+1)}
       <\frac1{4R_0^2}.
\]
The bounds are about \(5.8880\cdot10^{-11}\) and \(1.4720\cdot10^{-11}\) for the actual packet. The same bounds hold globally, since the means remain identical per label. This is a fixed-specimen, fixed-mark **near** orthogonality result: exact \(\kappa\)-orthogonality in this regime is forbidden by §1.

An exact variant with the literal mod-4 marks can instead pay for additional equal-weight representative copies. In the last formula choose constant quotient signs \(\varepsilon,\eta\) rather than the two old parity selectors, producing four allowed involutions. The two crosses are \(C_\kappa+\varepsilon A_\kappa,\ C_c+\eta A_c\), where \(C\) is its base term and \(A>0\) the quotient variance; \(A>|C|\) holds since \(R_0>1\) is the stated unused factor. Mix the four involutions over new equal copies with rational positive-sign proportions \((1-C_\kappa/A_\kappa)/2,(1-C_c/A_c)/2\). Use a common multiple of their denominators; the least common multiple is sufficient (intersect the two plus-index sets in any feasible integer size) and necessary **within this four-sign construction**. Exact cross zero follows without changing any active record or source odd cap condition. In any sign-equivariant exact mod-4 solution on \(T\) full copies, the parity argument on sign-orbits imposes \(4\mid T\); without equivariance on the full sample it imposes \(2\mid T\). This is only an arithmetic lower bound outside the explicit mixture, not a claimed global minimum copy count. Representative copies spend actual new randomness and do not solve the single-specimen pointwise obstruction.

**Scope and provenance.** The exchange worker gave the modular obstruction and the quotient reversals, including the paid-copy arithmetic. The native-bridge worker gave the exact crossed-core/bit involution independently; both audited its CRT and covariance conditions. The [replay][replay] checks the exact modular numerator, bit involution and conditional physical products on a full finite toy packet, and the constants for the actual CRT moduli. No Lean compilation or broader cone identification is claimed.

[source]: cp397-fibre-gluing-means-and-source-copies.md
[clock]: cp397-dyadic-clock-capacity.md
[marked]: cp397-preassigned-lower-tags-and-transport.md
[period]: cp397-inherited-positive-transported-pair.md
[replay]: ../../computations/support/cp397-physical-copy-parity-and-orthogonality.js
