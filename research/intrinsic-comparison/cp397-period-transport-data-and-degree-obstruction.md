# CP397: what the right-period operation must remember

The original inherited receiver admits the [paid, explicitly transported tests][group]. That does not determine the transport from the old degree or from unlabelled weights. Two independent obstructions isolate the missing information. A homogeneous raw Frobenius-power implementation already fails the second 7-adic digit on the original specimen. Even the true degree-one sign map needs the **assignment of each digit weight to its folded band and sheet**, not just the period or the generic norm. This is a fixed-source, two-digit result, not a general no-go for a richer absolute-period model.

## 1. Homogeneous degree is not the lifted right sign

Keep the exact original signed CP397 specimen \(v=\kappa+ic\), with \(M=4\cdot7^4\cdot11^4\cdot19^4\cdot23^4\), \(\kappa=0,\ldots,M-1\), and signed \(c=\pm1,\ldots,\pm M\). Use either the literal old columns or the [fixed calibrated linear sections][fixed]. The same original reads are \(d=4c-7\kappa,\rho=7\kappa,\kappa,c\). Every chosen physical section on this two-coordinate chart is linear in \((\kappa,c)\). Scaling the specimen scales the actual raw coordinates, old receiver values and holds (the inherited squared norm scales by the square). The right sign on the receiver is \(\Gamma(\kappa,c)=(\kappa,-c)\).

Suppose a homogeneous rational polynomial map of total degree \(d\) in the original raw coordinates is proposed to implement that receiver sign at depth \(h\) at 7. Compose the map with the actual two receiver rows. It must be integral on the compared evaluations; no assumption on denominators elsewhere is needed. Write \(z=(1,1)\). Both \(z\) and \(7z\) are literal named inputs. For \(h\ge2\) and \(d\ge2\), homogeneity would give \(F(7z)=7^dF(z)\equiv0\bmod49\), although the target is \(7\Gamma(z)\not\equiv0\bmod49\). Degree zero fails since its two evaluations agree. Thus the **full uniform specimen already forces \(d=1\)** at depth two. This also holds if equality is required only modulo a constant function: use the three named inputs \(z,7z,49z\). The difference from \(7z\) to \(49z\) is \(7^d\) times the difference from \(z\) to \(7z\); the required differences are \(42\Gamma(z)\) and \(6\Gamma(z)\), impossible modulo 49 for \(d\ge2\). The second-digit obstruction is on values, so adding raw coordinates or allowing rational coefficients integral on those values does not fix it.

On the primitive input rays alone there is still a precise necessary congruence. Put \(a=1+M/7^3\). The actual \(z,az\) are primitive at 7 and agree in the old raw reductions modulo \(4,7,11^4,19^4,23^4\), not modulo 49. The right sign scales by \(a\), so any homogeneous receiver match through \(7^h\) forces \(a^{d-1}\equiv1\bmod7^h\) by the unit coordinate of \(\Gamma(z)\). Since \(v_7(a-1)=1\), the order of \(a\) is \(7^{h-1}\), by the binomial valuation rule. The other actual primitive input \(3z\) gives \(6\mid d-1\) because 3 generates \(\mathbf F_7^\times\). Thus
\[
 d\equiv1\pmod{6\cdot7^{h-1}} .
\]
Equally, for output classes modulo constants on primitive inputs, use the three named inputs \(z,3z,9z\). The difference from \(3z\) to \(9z\) is \(3^d\) times the one from \(z\) to \(3z\); the required differences are \(6\Gamma(z)\) and \(2\Gamma(z)\), so \(3^{d-1}\equiv1\bmod7^h\). The order of 3 there is \(6\cdot7^{h-1}\), since \(v_7(3^6-1)=1\). This is a necessary test, not a sufficiency statement for all primitive inputs. In particular 7 passes the first field test but fails the second digit on two **primitive** inputs. The fixed packet has the source uniformity needed only through \(7^4\); the pointwise scaling obstruction itself concerns any demanded equality at the indicated evaluations.

The true conjugation is allowed: it is degree one and preserves the elementary grade, giving no period shift. In \(\mathbf Z[i]\) one has \(v^7\equiv\bar v\bmod7\), so \(Q(v)=(\bar v-v^7)/7\) is integer-valued on the specimen. But for the primitive multiplier above,
\[
 Q(av)-Q(v)\equiv((a-1)/7)\bar v\not\equiv0\pmod7
\]
when \(v=1+i\); the binomial term \((a^7-1)/7\) vanishes modulo 7. Thus the held correction already depends on the next digit, not on the first residue alone. Supplying the **exact** correction \(v^7+7Q(v)\) cancels the top generic degree and simply gives degree-one conjugation. This is not a no-go for semilinear Witt conjugation or for an arbitrary inhomogeneous marked map. It rules out a specific proposed identification of degree multiplication with the actual lifted right sign.

## 2. A nonconstant two-digit period test on the same actual sheet

At 7, let \(A=(20/7,3]\), \(B=7A\), \(x\in A\), and \(\ell=\log(21/20)\). On the identity sheet use lower weights \((x/5+1/7,1/7)\). Compare two right profiles on the **same conjugate raw field**, one staying on \(A\) with weights \((1/4+x/11,x/11)\) and one on \(B\) with the same weights in the pulled coordinate \(x=\mu/7\).

The marked raw \(\kappa,c,d,\rho\), holds, cap reductions of the underlying field, signed elementary grade, and inherited field metric are the same. The joint weight histogram for \(d\mu/\mu\) is identical; in particular each generic right squared norm is \(\ell/16+1/154+41/5929\) under the profile normalization. The generic lower–upper crosses are zero. With the actual [MoveDigits hypothesis][move] (two digits, uniform modulo \(7^4\), prefix slopes \(1/4,x/11\le x\)), the **second** right profile moves to \(A\) on the identity sheet. The first stays on the conjugate sheet, already inside the first period. The [same-period central terms][orbits], peeled in the symmetric reduced inner product and then using [local pairing additivity][central], give respectively
\[
   0,\qquad
   \int_A\left[(x/5+1/7)(1/4+x/11)+(1/7)x/11\right]\frac{dx}{x}
       =\frac{199}{10780}+\frac{\ell}{28}.
\]
The two results have the same old grade and unlabelled weight data. This states a failure of the **specified forgetful read**; it does not pretend that a clock already carrying absolute \(A\) or \(B\) cannot tell them apart.

## 3. Absolute period plus the joint weight histogram still does not suffice

There is a separate comparison at a **fixed** absolute period, on the very bands of [the grouped construction][group]. Split \(A=(20/7,3]\) at \(\sqrt{420}/7\) into equal logarithmic widths. On the high band \(B=7A\) put digit zero identically 1 and digit one equal to \(1/2\) on the first half, \(1/4\) on the other, or swap only the digit-one assignments. Both use the old conjugate-sheet field; the full digit-zero read, support, absolute period, entire joint weight distribution and hence all histogram moments agree. Prefix slopes on both sub-bands are admissible. All constant whole-band prefix probes agree. After transporting the second operand, an independent identity first probe \((x,x/2)\) on \((20/7,29/10]\), contained strictly in the first half, reads
\[
  \frac54(29/10-20/7)=\frac3{56}
  \quad\text{or}\quad
  \frac98(29/10-20/7)=\frac{27}{560}.
\]
Thus a period flag, even with the whole first-digit function and arbitrary unlabelled weight moments, cannot replace the assignment of the later digit to its marked sub-band.

The same failure holds even if the read retains any fixed number of polynomial clock moments. Split \(\log B\) into \(2^d\) equal cells and use the Thue–Morse parity of the cell index to assign the two digit-one weights \(1/2,1/4\), then swap them. For every polynomial \(P(\log\mu)\) of degree \(<d\), and every function \(g\) of the digit values, the two profiles have the same \(\int P(\log\mu)g(b_0,b_1)\,d\mu/\mu\): the cell integral of \(P\) is a polynomial of the same degree in its index, and the signed sums of all its monomials vanish by the order-\(d\) zero at 1 of \(\prod_{j=0}^{d-1}(1-z^{2^j})\). A probe \((x,x/2)\) inside the first folded cell \(J\) still separates the two right pairings by \(|J|/8\). Thus the failure is not remedied by any one fixed finite suite of these clock moments. The actual labelled-band read, unlike a moment summary, distinguishes the assignments.

In this admissible two-digit orbit-shift class there is a concrete right-pairing criterion. Pull a right profile to the fixed base window by the permitted sheet/period move. Equality of its resulting sheet-by-band digit weights almost everywhere gives the same right pairing by the [source MoveDigits theorem][move]. Conversely, to recover the canonical profile, use an arbitrary contained interval on one sheet with first digit probe \((1,0)\), and a prefix probe \((1,1)\) on that interval. Both have prefix increments at most \(x\) on the base window \((1,7]\), with the necessary uniformity furnished by the same specimen. By the same-period central calculation their pairings give the integrals of the first digit and the sum of the two, so their difference recovers the second digit integrals. Intervals with rational endpoints suffice to recover the profile almost everywhere; equality almost everywhere gives zero full-norm distance of the canonical profiles, hence equality in all right pairings. Equivalently, two prefix measures on each folded sheet are the minimal sufficient data in this class: \(d\nu_1=b_0\,dx/x,\ d\nu_2=(b_0+b_1)\,dx/x\). The admissible pairs are absolutely continuous, with \(\nu_1\le\nu_2\le2\nu_1\) and each of \(\nu_2-\nu_1,\ 2\nu_1-\nu_2\) bounded above by \(x\,dx/x\); their densities recover the two nonnegative prefix increments. This is a two-digit, one-window criterion: it does not classify the full source space or allow one to exchange the arguments of an asymmetric pairing.

The prefix-measure criterion classifies only the **local** right pairing. A lift that also preserves the generic source Gram cannot forget all absolute period data. When two successive moves are admissible, the same sheet reappears after two moves at an inert prime; the disjoint absolute bands can be generically orthogonal even though their folded local right classes agree. The sign swap squared is the identity on the raw two-sign section and does not by itself provide that second generic direction.

Thus one repair would be to retain original marked **band assignment**, including folded sheet and ordered digit weights, and then prove it is produced by a native marked operation. Neither the integer raw degree nor the existing inherited cost supplies this field. The positive fixed tests remain valid after the supplied move; no general prime comparison is claimed.

**Provenance.** The native-bridge worker supplied the actual named nonconstant profile and lifted-digit obstruction. The exchange-audit worker supplied the same-period swap and independently checked the primitive-ray test and profile separation. The [replay][replay] checks the modular orders, 420 lifted-carry controls and rational parts of the profile integrals. It is not a Lean formalization.

[group]: cp397-inherited-grouped-transports.md
[fixed]: cp397-preassigned-lower-tags-and-transport.md
[move]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean#L209-L227
[orbits]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Orbits.lean#L410-L429
[central]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L273-L291
[replay]: ../../computations/support/cp397-period-transport-data-and-degree-obstruction.js
