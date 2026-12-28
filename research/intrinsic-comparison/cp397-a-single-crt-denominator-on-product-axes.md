# A single CRT denominator on a product of the original CP397 charts

**Absolute Shtukas · Original marked lattices.** Proof by the Astra 6.2 Ultra native-bridge worker, checked independently on the literal product axes. This is a linear section on an **independent product** of the fixed CP397 diagram, not a result on an arbitrary coupled tensor.

The [factorwise cap-preserving section][factor] uses a tuned denominator at each letter. A genuinely nonfactorwise section on the same product can use one combined denominator instead. For fixed product length \(L\), the depth dependence drops from \(M^L\) to \(M\), without changing the exact prescribed raw cap maps. The real metric is still only approximated.

## The actual product section

Use either original CP397 two-row observer of [the simultaneous \(2,7\) split][cuts], with \(d=17\) or \(23\) respectively. Let \(H\) be its real least raw lift of the fixed horizontal target and \(J\) its fixed single-original-tag lift. At \(L\) independent factors, retain all actual raw tensor axes and ties. For each fixed aggregate site tuple there are \(Q=6^L\) physical tag tuples, with equal weights within that site tuple. The least lift \(H_L=H^{\otimes L}\) distributes its aggregate equally among them; \(J_L=J^{\otimes L}\) puts it in the designated tag word. Set the observer-invisible free coordinates to zero. The full target matrix is the tensor power of the original rationally invertible aggregate matrix, so keeping the actual horizontal target map fixes these aggregate numerators; they are not choices of a different representative in the target.

For \(M=2^{h_2}7^{h_7}\), positive \(h_2,h_7\), choose \(N=Q j M+\varepsilon\), where \(j\ge1\) and \(\varepsilon=\pm1\), and define the one linear map
\[
  S_N=H_L+\frac{\varepsilon}{N}(J_L-H_L).
\]
Its denominator in the literal raw tag coordinates is \(d^L N\). For any fixed aggregate site tuple with integer numerator \(n\) over \(d^L\), its raw numerators over \(d^L N\) are
\[
 jMn+\varepsilon n\mathbf1_{\rm designated\ tag\ word}.
\]
Thus it preserves the actual site aggregate and agrees with \(J_L\) modulo both \(2^{h_2}\) and \(7^{h_7}\) **at the original raw coordinates**, including attached tied entries. In particular these are restrictions of one rational linear section whose denominators are units at the two primes, not independent cap solutions. The displayed denominator is exact for the whole section: the difference of the spike and any nonspike numerators is \(\varepsilon n\), and the collection of original tensor basis aggregate numerators has gcd one. Therefore at every prime divisor of \(d^L N\) some entry numerator is a unit.

Writing \(G_L\) for the actual inherited short Gram to power \(L\), the zero-aggregate correction \(J_L-H_L\) is orthogonal to \(H_L\). The squared raw norm of the spike is \(Q\) times the least one on each site tuple. Consequently
\[
 G(S_N)=\left(1+\frac{Q-1}{N^2}\right)G_L .
\]
This covers all mixed entries between the actual short marks. For \(L\ge2\) it is not merely a different denominator for a product lift: on a site tuple with nonzero aggregate its tag vector is a nontrivial sum of the all-ones tensor and one designated spike tensor. Flattening along a single factor gives rank two, rather than the rank one of a factorwise section.

## Exact fixed-length depth threshold

There is a direct lower bound for arbitrary linear sections with the same actual horizontal target, the same raw cap restrictions, and a common denominator \(d^L N\) with \(N\) prime to \(14\). Fix one site tuple and one integral short mark of aggregate numerator \(n\). The same elementary integer rounding is now done on \(Q\) equiponderant tags. Put \(t=(Nn/M)\bmod Q\in[0,Q)\), \(m=\lfloor t\rfloor\). For actual product tag weight \(w\), the least excess at this tuple is
\[
 \frac{wM^2}{(d^L N)^2}\,\Phi_Q(t),\qquad
 \Phi_Q(t)=m^2+(1-2t)m+(1-1/Q)t^2.
\]
To obtain this, reduce the common phase as in the six-tag proof, let the \(Q-1\) nonspike integers have total \(S\), and balance them. The minimizer is \(m\) ones and the other nonspike integers zero. Indeed the full discrete derivative of the objective is \(2(S+1+\lfloor S/(Q-1)\rfloor-t)\). Ties at integer phases do not change the minimum. The function is symmetric about \(Q/2\), has maximum \(Q/4\) there, and satisfies
\[
 \Phi_Q(t)\ge\operatorname{dist}(t,Q\mathbf Z)^2/Q.
\]
For the latter, on \(0<t\le Q/2\), the ratio \(\Phi_Q(t)/t^2\) is nonincreasing on each unit interval (differentiate \(m^2+m\) times \(t^{-2}\) minus \(2m/t\)), is continuous across the endpoints, and equals \(1/Q\) at \(Q/2\).

Fix \(L\) and let the cap product \(M\) grow. If a sequence of such sections tends to the real least lift on all literal short basis marks and \(N/M\) has a bounded subsequence tending to \(r>0\), this lower bound forces every \(rn\) for the actual basis numerators into \(Q\mathbf Z\). Their gcd one gives \(r\in Q\mathbf Z\). If \(r=0\), the near-zero phase gives a fixed positive least-lift excess at a nonzero numerator, as in the six-tag case. Thus \(\liminf N/M\ge Q=6^L\). The explicit \(N=QM-1\) attains this depth threshold, with Gram error of order \(1/(QM^2)\).

In particular, at fixed \(L\) and deep caps the factorwise tuned common denominator is \((d(6M-1))^L\), whereas the nonfactorwise one is \(d^L(QM-1)\), saving order \(M^{L-1}\). The explicit upper construction works also when \(L\) grows, with displayed denominator and Gram ratio; the lower depth threshold above is for **fixed \(L\)** and does not assume uniform large-\(L\) constants. Denominators still grow, and must be charged if requiring an all-prime integral array. Already at one factor, the specified horizontal target forces aggregate \(1/17\) or \(7/23\) on an actual basis mark in the respective charts; the approximation keeps those aggregates exactly, so no selection of \(N\) gives an integral section on that full marked lattice at the corresponding denominator prime. The scalar pole budget is not by itself a computed image index or cap comparison there. Nothing here supplies a raw exact isometry, an arbitrary graph-product transport, or an AP34a-style coupled real bound.

## A different regime: growing product length

One need not tune to the universal resonance \(6^LM\) for an upper bound when \(L,M\) vary. Round independently on each short **basis** tensor, using the exact optimal phase rule above, and extend linearly with the actual tied axes. Write \(\Delta=G(S)-G_L\ge0\). Since the sum of active site weights is \(11^L\), each diagonal error is at most \(6^L 11^L M^2/(4d^{2L}N^2)\); by Cauchy–Schwarz the same bound holds on absolute off-diagonal entries. Using the trace bound on relative operator error and the entrywise absolute sum of \(G_L^{-1}\) gives
\[
  \|G_L^{-1/2}\Delta G_L^{-1/2}\|
   \le \frac{(M/N)^2}{4}\,C_d^L,\qquad
 C_{17}=\frac{1419}{289},\quad C_{23}=\frac{1122}{529}.
\]
Indeed the one-factor sums of the absolute inverse Gram entries are \(43/2\) and \(17\), respectively, and the sum multiplies under tensor products. In particular denominators \(d^L N\) with \(N\) of order \(M(\sqrt{C_d}+\eta)^L\), for any fixed \(\eta>0\) and prime-to-\(14\) rounding of \(N\), give vanishing relative Gram error as \(L\) grows. Both exponential bases \(\sqrt{C_d}\) are strictly smaller than \(6\).

There is also a nonmatching necessary bound on the \(d=17\) chart. Test the pure tensor of the second short basis mark. In its tensor of least energies the nonzero numerator magnitudes per site are \(3,6,5\) with relative weights \(36,144,75\) summing to \(255\). Put \(g=\exp((36\log3+144\log6+75\log5)/255)\). If \(\limsup (N/M)^{1/L}<6/g\), then under these product energy weights the probability of \(|Nn|/M\le Q/2\) tends to one by the law of large numbers for the logged numerator magnitude. For such a tuple put \(x=|Nn|/M\). The excess relative to its least tag energy is at least \(Q\Phi_Q(x)/x^2\), using phase symmetry. For \(0<x<1\) this equals \(Q-1\); for \(1\le x\le Q/2\), \(\Phi_Q(x)\ge x/4\). The latter follows from \(\Phi_Q(x)=(x-m)^2+m-x^2/Q\) and \(x^2/Q\le x/2\). Thus the relative excess is at least \(1/2\) on a set carrying almost all of the least energy for this test mark. In fact with a strictly smaller exponential rate choose \(0<\kappa<\log(6/g)-\limsup L^{-1}log(N/M)\), also \(\kappa<\log6\). The same weighted typical set has \(x\le Qe^{-\kappa L}\); on it the relative excess is at least \(\min(Q-1,e^{\kappa L}/4)\). Thus the relative excess of this one literal basis tensor itself grows exponentially at the stated bad rate. The sufficient and necessary exponential bases do not match.

## Fixed-cap contrast with heterogeneous factorwise denominators

The length advantage of a joint section is not an artifact of comparing against equal denominators in every factor. Fix the two caps and allow \(L\) separate sections of the same original CP397 observer, each preserving its own prescribed \(J\)-residues, with exact denominators \(dN_j\). Pick a fixed original short basis mark with an odd aggregate numerator on an active site. Since \(N_j\) is odd, even in the unconstrained six-tag rounding the integer sum of that site's numerators cannot be evenly divided among six tags. The resulting squared-norm ratio on this same basis mark is at least \(1+c/N_j^2\) for a fixed \(c>0\). Restricting to the prescribed residues cannot lower that elementary rounding penalty.

On the corresponding pure tensor mark the squared-norm ratio is at least \(\prod_j(1+c/N_j^2)\). Hence vanishing uniform product distortion requires \(\sum_j N_j^{-2}\to0\). The exact common denominator of a literal tensor product multiplies: for each prime choose in each factor a matrix entry of maximal denominator valuation, and the product entry has the sum of those valuations, with no sum of coefficients to cancel. Therefore AM–GM gives
\[
  \operatorname{den}(\text{factorwise section})
   =d^L\prod_jN_j
   \ \ge\ d^L\left(\frac{L}{\sum_jN_j^{-2}}\right)^{L/2}.
\]
In this class the denominator must thus grow faster than a fixed exponential in length, even at fixed cap. The joint basis rounding above instead attains vanishing distortion with a denominator only exponential in length at fixed \(M\). This comparison imposes the actual \(J\)-cap conditions and the same observer separately on each factor; it does not assert such a lower bound for arbitrary decompositions with rescaled or changed factor sections.

[factor]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4a8775a9b90a2766fb41f6ba3ebe8224012a104c/research/intrinsic-comparison/cp397-depth-and-denominator-for-near-orthogonal-raw-lifts.md
[cuts]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/98abdd273b9709b07319b8316aeef75494aa343a/research/intrinsic-comparison/cp397-orthogonal-observer-sections-at-two-and-seven.md
