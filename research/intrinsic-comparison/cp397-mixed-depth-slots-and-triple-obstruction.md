# CP397: the mixed-depth slot budget and the complete triple obstruction

The two depth-two slots of the [same-specimen assembly][two] fill four available independent low digit positions on the original packet. Those positions can instead support **three slots of depths \(2,1,1\)**, in any assignment, or **four slots of depth one**, with genuine assembled source pairings. But pairwise-independent depth-two slots do **not** substitute for joint data in a three-full-slot construction. A two-slot first probe detects a positive cross with the third even when each individual first probe gives zero. This is a source pairing obstruction, not just a count of low residues.

## 1. Exact mixed low digits on the old specimen

Use the original \(M=4\cdot7^4 11^4 19^4 23^4\) packet and the [same two physical records][packet] \(W_0,W_1\) whose active values are literal. At each selected prime \(p\), write their joint low-depth-two residues as \(A=(A_0,A_1)\), \(B=(B_0,B_1)\), each digit a pair over \(\mathbf F_p\): use ordinary digits of \(\kappa\) and balanced signed digits of \(c\). On a fixed old label, even given the old dyadic bits and actual sign, all four digit pairs are independent uniform. This is the actual Walsh packet's low-block property. No new sample variable is supplied.

For a third slot put
\[
  C_0=A_1+B_1,\qquad C_1=A_0+B_0+B_1
\]
digitwise modulo \(p\), independently on the two components, and put \(A_0,A_1\) in its high block. For fixed \(A\), the map \(B\mapsto C\) is invertible, and for fixed \(B\), \(A\mapsto C\) is invertible. Therefore \((C,A)\) gives a full individually uniform depth-four record and all pairs of low depth-two records are independent. In addition every mixed depth assignment \(2,1,1\) is jointly uniform. If \(A\) is full, \(B_0,C_0\) recover \(B_1\); if \(B\) is full, \(A_0,C_0\) recover \(A_1\); if \(C\) is full, \(A_0,B_0\) recover \(B_1=C_1-A_0-B_0\) then \(A_1=C_0-B_1\). These are actual bijections, including for the signed residue coordinates.

The old values of \(W_0,W_1\) are not changed. For the new record keep the old dyadic bits and signed representative orientation; the CRT lift of \((C,A)\) to the same ranges is an actual permutation in each fixed old bit-and-sign class. This follows by composing the conditional bijection \((u,w)\mapsto(A,B)\) from the physical packet with the reversible two-block transform above at each odd prime. The balanced signed \(c\)-digits make the operation commute with actual sign. There is no third old active label. Alternatively for **four one-digit slots**, retain \(W_0,W_1\), and take two further records by permuting the actual digit positions so that their low digits are \(A_1,B_1\). This gives joint low digits \(A_0,B_0,A_1,B_1\), still without new randomness and with individual depth four if desired.

For a common prime \(p\) on this specimen the sum of depths of genuinely joint uniform boxes cannot exceed four: a joint product of depths \(n_i\) has \(p^{2\sum n_i}\) values, while \(v_p(2M^2)=8\) (and the same valuation holds on each old fibre). That counting restriction alone does not settle the source comparison; we next check actual mixed full norm and give a genuine source obstruction for the complete triple.

## 2. Mixed-depth full norm and the actual source pairs

Here is the useful mixed-depth argument, keeping the generic reduction embedding \(A.\mathrm{reduce}\) distinct from fixed-prime reduction \(q.\mathrm{red}\). At a reference prime \(q\), let \(\theta_j\) be the complete one-window period profile of \(n_j\) digits (all sheets of slot \(j\)) and \(E_j\) the corresponding joint-uniform residue variables of their possibly different depths. The individual full envelopes \(X_j=\zeta(\theta_j,W_j)\) have norm squares \(N_j\), and fixed-\(q\) reduction equals that of \(\mathcal I(E_j)\), by [the period rule][period]. Independence of the \(E_j\) gives the uniform information sum after reduction. For each iterative sum of the \(X_j\), the new fixed-place red cross is zero; generic cross is at most that by contraction and at least zero by the [supported-period positivity rule][positive], with the previously summed first point centered and finitely supported. Thus each addition preserves inner product, and \(Y=\mathop{\dot+}_j X_j\) has square \(\sum_j N_j\).

Now let \(X\) be the single digit point of the concatenated variable with heterogeneous envelope \(\bigoplus_j\theta_j\). The [coordinate inclusion lower bound][include] compares its limit filtration with each slot's limit filtration, and the [nearest-lift inequality][nearest] gives \(\langle X,X_j\rangle\ge N_j\) in the generic cone. Cone superadditivity gives \(\langle X,Y\rangle\ge\sum_jN_j\), and the elementary norm upper bound gives \(\|X\|^2\le\sum_jN_j\). Cauchy–Schwarz forces equality and \(X=Y\). Thus the heterogeneous envelope really has full norm; the [support restriction and sum/profile formulas][rules] give the generic Gram and sum reindexing for the bounded subprofiles. This is not an invocation of common depth-two uniformity for the whole three-slot tuple.

Use the whole high band \(B=(20,21]\) on each right, and the respective low band \(A_p=B/p\) for the first probes, with the original identity lower sheet and conjugate correct right sheet. As a generic anchor \(q=23\) has a common \((1,23]\) window containing the displayed bands for \(p=7,11,19\). Mixed joint low residues of the indicated depths exist **at that reference** by §1. At each active prime, individually use [MoveDigits][move] with uniformity to \(2n_j\) (each constructed individual has depth four). Combine moves on the right as follows:

1. Each original high piece and its landed low piece have equal generic norm from the reference full norm and period mass invariance, and are right-equivalent. Thus their fixed-prime reductions coincide by the sandwich and equal reduced norms.
2. On the landed window [box periodicity][box] only needs each slot's own \(n_j\). It replaces the low piece by its canonical low box with the same reduction, and the same applies to the designated low first profiles, whose weights lie below the same stairs. The boxes are genuinely independent at their **mixed** depths by construction.
3. For any partial sum of different slots its generic cross with a new slot is zero by the reference mixed full norm, and its red cross is zero by induction on the corresponding independent box sum, using [independent conditional cancellation][cancel] with the **entire** earlier box tuple. Hence reduction of that partial sum is the sum of the reductions. The [common-addition theorem][add] now permits moving one right slot at a time even in the three- or four-slot sum.
4. In the landed mixed product, the [symmetric reduced-inner central rule][central] peels the two flat digit layers where present (left via symmetry of the reduced inner product), then the remaining first digits. Use each box variable conditioned on the other entire boxes. This gives exactly the sum of the matched per-slot profile products. Reference generic and landed reduced values coincide, so the local sandwich proves the exact pairing.

Consequently the assembled **whole right** is genuinely right-equivalent to the landed assembly, while the formula for pairings is asserted for the designated assembled first probes, not a purported decomposition of every first source point. For example take a depth-two slot with weights \(a=(1,1/2), b=(1/2,1/4)\) and two depth-one slots with weights \(1,1/2\) and \(3/2,3/4\) respectively. With all using the whole corresponding bands, the matched total is \((5/8+1/2+9/8)\ell=9\ell/4\), \(\ell=\log(21/20)\), with zero wrong and off-slot values. Four unit one-digit slots give \(4\ell\). The untransported comparison is zero at the same reference 23 by the one-window test, not a separate reference. These are **source** assemblies on explicit reindexed old data, not a three- or four-slot equality of all unmasked inherited physical linear-field Grams.

## 3. Exact obstruction beyond pairwise tests for three full slots

Let \(E_0,E_1,E_2\) be any pairwise joint-uniform low depth-two boxes at a selected prime on the same packet, with \(N=4\log p\) the entropy of one box. For complete low two-digit windows the canonical box points are the [information points][period] \(x_i=\mathcal I(E_i)\). All individual generic and reduced cross terms are zero. But a new first probe is
\[
 U=\mathcal I(E_0,E_1)=x_0\mathbin{\dot+}x_1,\quad
 T=x_2,\quad J=\mathcal I(E_0,E_1,E_2).
\]
Since the triple is not jointly uniform (the packet count is not divisible by \(p^{12}\)), \(\gamma=\|J\|^2=H(E_0,E_1,E_2)<3N\). The [information factor bounds][info] give \(\langle J,U\rangle\ge2N\) and \(\langle J,T\rangle\ge N\). Superadditivity and Cauchy–Schwarz yield
\[
 \langle U,T\rangle\ \ge\ \frac{(3N)(3N-\gamma)}{2\gamma}>0 .
\]
Thus the actual grouped first probe has positive pairing with the third low box, even though both individual probes have zero pairing. The same holds for any original right point right-equivalent to that box. This excludes the universal complete-window zero-offslot extension, not all special profiles.

For an exact named example take \(E_2=E_0+E_1\) in the additive depth-two residue group. It has a genuine individually uniform depth-four lift on the old packet: put \(E_2\) low and \(E_0\) high, a reversible transform of the two old low blocks, and use the same signed CRT representative convention. Each pair of low boxes is independent. Since any pair now determines the same packet, all three pair sums of their information points are \(U\). Thus
\(\langle U,T\rangle=\beta(U,T)=N\), by the generic and reduced information laws, and \(\|(x_0\mathbin{\dot+}x_1)\mathbin{\dot+}x_2\|^2=5N\), not \(3N\). Rebracketing can change the point, even when pairwise dots vanish. This is an actual source test using a new **first sum** on the same variable, not a cardinality objection alone.

There is also a whole-generic test for complete **boxed** profiles. If the boxed complete concatenated profile had full norm, the [translation absorption bound][absorb] applied to the information of its determining residue tuple would give inner product at least its total profile mass \(3N\) with \(J\). Its putative norm \(\sqrt{3N}\) and \(\|J\|=\sqrt\gamma\) contradict Cauchy–Schwarz. Thus a complete boxed full norm also detects the missing triple uniformity. This argument permits narrower profiles with smaller profile mass and is not a no-go for arbitrary selected sheet supports, enlarged samples or untested comparison problems.

For the literal Latin example, the grouped first-probe obstruction survives **a single selected sheet** of the third slot, as long as that nonzero profile is admissible for the right move. Fold the third right to its low window and replace it by the same-right-pairing box point. Its input is a function of the uniform tuple \((E_0,E_1)\). The [information inner-product rule][mass] gives the generic product with \(U=\mathcal I(E_0,E_1)\) as the exact positive profile mass, so the local pairing is positive by the sandwich. The separate first information probes remain zero by pairwise independence. This assertion concerns the deterministic Latin third variable, not every nonuniform coupling or every choice of first-profile restrictions.

The entropy gap in the full-box argument also admits a finite exact bound. If a fibre has \(m\) atoms and the target count is \(D=p^{12}\), write \(m=bD+r\), \(0<r<D\). Entropy is maximized among integer counts when they are \(b,b+1\), giving
\[
  \gamma\le \log m-\frac{(D-r)b\log b+r(b+1)\log(b+1)}m<\log D
\]
with \(0\log0=0\). Filling the same three complete boxes on the original finite packet cannot make the grouped first probe arbitrarily exact merely by choosing a different pairwise independent coupling within that fixed sample.

**Provenance.** Native-bridge constructed the reversible mixed-depth packets and heterogeneous full-norm argument; exchange-audit independently checked the full-norm steps, fixed-place sums and the actual information first-sum obstruction. The [replay][replay] checks digit bijections, sign and mixed-depth tables at all four old odd primes and rational score controls. We checked source lemma hypotheses; no new Lean compilation is claimed.

[two]: cp397-joint-two-slot-three-prime-comparison.md
[packet]: cp397-physical-copy-parity-and-orthogonality.md
[period]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L364-L410
[rules]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean
[positive]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L90-L96
[include]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L259-L266
[nearest]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L169-L192
[move]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/MoveDigits.lean#L209-L227
[box]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L222-L228
[cancel]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L72-L91
[add]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L263-L269
[central]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L273-L291
[info]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/Family/Info.lean#L139-L149
[mass]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L279-L289
[absorb]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L270-L286
[replay]: ../../computations/support/cp397-mixed-depth-slots-and-triple-obstruction.js
