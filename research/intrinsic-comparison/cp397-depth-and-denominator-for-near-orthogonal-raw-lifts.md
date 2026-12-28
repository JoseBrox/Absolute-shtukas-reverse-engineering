# Depth and denominator for a nearly orthogonal CP397 raw lift

**Absolute Shtukas · Original marked lattices.** Proof by the Astra 6.2 Ultra native-bridge worker, checked independently on the fixed CP397 source. This gives an exact cap-compatible **approximation** to the real least lift, not a raw isometry.

On the [two CP397 observers integral at 2 and 7][cuts], the actual target section is horizontal, but its real least lift distributes each aggregate equally among six tags and is not raw integral at \(2\). Prescribing the original fixed-tag lift at both depths makes the extra energy depend on the *phase* of the chosen denominator. There is a sharp linear threshold for the denominator relative to the combined cap, and denominators tuned to it give an exact tensor-power estimate.

## One true site with a prescribed cap

Keep all the original ties and their raw Gram. Use \(d=17\) for the \(12,23\) observer and \(d=23\) for \(01,30\), so that the actual least aggregates for a short mark have the form \(X_s=n_s/d\) with the integer linear numerators \(n_s\) in [the fixed formulas][cuts]. Let \(J\) be the actual cap-compatible lift putting each aggregate into the previously chosen single source tag at that site, and \(H\) the real least lift dividing the aggregate equally among the six original tags. Use a prescribed cap \(M=2^{h_2}7^{h_7}\), \(h_2,h_7\ge1\). Choose an integer \(N>0\) prime to \(14\), and restrict the actual tag coordinates to denominator \(dN\). At site \(s\) write the six coordinates as \(U_i/(dN)\). Requiring the actual aggregate and the two literal cap values of \(J\) is exactly
\[
  \sum_i U_i=Nn_s,\qquad
  U_0\equiv Nn_s\pmod M,\qquad
  U_i\equiv0\pmod M\quad(i=1,\ldots,5).
\]
Here tag zero means the chosen physical tag, not a new source coordinate. The attached tied entries are then formed by the original integral maps, and the original free-hidden entries are zero.

Let \(t=(Nn_s/M)\bmod6\) in \([0,6)\), \(m=\lfloor t\rfloor\), and \(w_s\in\{4,3\}\) be the original per-tag weight at this site. The exact minimum raw excess over equal division at this site is
\[
 \frac{w_s M^2}{(dN)^2}\,\Phi(t),\qquad
 \Phi(t)=m^2+(1-2t)m+\frac56t^2.
\]
To see this, subtract a common integer multiple of \(M\) from all six numerators to reduce the total divided by \(M\) to \(t\). If the five nonspike integer coordinates have total \(S\), the spike is \(t-S\), and the sum of squared deviations from \(t/6\) is \(S^2-2tS+\sum_i k_i^2+5t^2/6\). The minimum of \(\sum_i k_i^2\) at fixed \(S\) has all five integers differing by at most one. Its forward difference in \(S\) is \(2\lfloor S/5\rfloor+1\). Hence the full forward difference is \(2(S+1+\lfloor S/5\rfloor-t)\), and a minimizer is \(S=m\), realized by \(m\) ones and the other nonspike entries zero. This also covers ties at integer phases.

The piecewise quadratic satisfies \(0\le\Phi\le3/2\), reaching \(3/2\) at \(t=3\); also \(\Phi(t)\ge\operatorname{dist}(t,6\mathbb Z)^2/6\). These follow by checking the quadratic pieces on \([0,3]\), and using reflection about \(3\). Choosing these minimizers on both short basis marks defines one linear integral-local section with the exact aggregate and CRT constraints. Its Gram excess is the positive semidefinite Gram of the correction vectors: they have zero aggregate at every site and are orthogonal to the real least lift. Its operator norm in short-coordinate Euclidean normalization is at most \(33(M/(dN))^2\), since the active site weights sum to \(11\), with two basis marks. This gives a uniform bound without claiming simultaneous per-vector minimization by that particular linear section. The worst-order \(M^2/N^2\) cannot be improved uniformly in the denominator phase: on an original odd numerator choose \(N=(6j+3)M+1\), so as \(M\) grows its phase approaches \(3\).

## Tuned denominators and a sharp depth threshold

If \(N=6jM+1\) or \(N=6jM-1\), \(j\ge1\), use the actual single linear section
\[
 J_N=H\ \pm\ (J-H)/N,
\]
with the corresponding sign. In denominator \(dN\), the \(H\)-part has coefficient \(N\mp1\), a multiple of \(6M\), so it respects both prescribed literal cap residues. The \(J\)-part has the correct signed residue because \(N\equiv\pm1\bmod M\). This carries the same actual aggregate and tied maps. Since \(J\)'s squared energy is six times the equal-tag energy and the correction is orthogonal to \(H\), the whole two-mark Gram is **exactly**
\[
   G(J_N)=(1+5/N^2)\,G_{\rm short}.
\]
It scales the crossed entry as well as both diagonals. At marks with \(|n_s|<M\) on every site this tuned section attains the sitewise least excess formula (each site phase is within one of \(6\mathbb Z\)); in particular for both short basis marks at sufficiently deep caps. Conversely, an odd \(N n_s\) cannot be evenly divided among six integer numerators, so even without imposing the congruence a basis-site excess of order \(1/N^2\) is necessary. Thus the tuned order is sharp for this allowed denominator.

There is also a sharp threshold when the caps grow. Along any sequence of exact cap-preserving denominator-\(dN\) sections approaching the least real lift on both basis marks, if \(N/M\) has a bounded subsequence with a positive limit \(r\), the lower phase bound forces every \(n_s r\) on those marks to lie in \(6\mathbb Z\). The gcd of the actual numerator coefficients is one in either observer (one includes \(1\), the other includes \(3,7\)), so \(r\in6\mathbb Z\). The limit \(r=0\) cannot work either: once \(N|n_s|<M\), the near-zero phase formula gives the same positive excess as the single-tag section on a nonzero basis aggregate. Hence \(\liminf N/M\ge6\), attained by \(N=6M-1\). This is a threshold for the prescribed raw tag residues and common denominator, not for arbitrary choices of raw cap data.

On a **literal independent tensor product** of \(L\) copies, the tuned Gram ratio is \((1+5/N^2)^L\), and the uniform untuned metric distortion from the operator bound is at most \(\exp(O(L(M/N)^2))\) relative to the old short metric. The tensor section reduces to \(J^{\otimes L}\) at both caps by the same literal factor maps. A basis direction with odd active numerator has an unavoidable excess of order \(1/N^2\); its pure tensor therefore has ratio at least \((1+c/N^2)^L\) for some fixed \(c>0\). Thus \(N/\sqrt L\to\infty\) is necessary for vanishing uniform product distortion in this factorwise class, and the tuned grid attains it while also permitting \(N\) of order \(M\) when the depth dominates. For the displayed resonant section the least common denominator is exactly \(dN\) in the original bases: the difference of the spike and any nonspike numerators in a site and basis column is \(\pm n_s\), and the gcd of these actual \(n_s\)'s is one. At any prime dividing \(dN\), some entry is a unit in the numerator; its pure power shows that the product denominator is exactly \((dN)^L\). This does not make the approximation free, does not remove its denominator growth, and does not apply to a new coupled tensor merely because its cap ranks agree.

An exact replay checked all 1,260 tested phase residues at the two combined caps 14 and 196 against finite integer correction searches, and replayed the actual two observer numerator matrices and tied tag residues over three increasing cap products. These finite checks supplement the rounding proof and the product estimates.

[cuts]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/98abdd273b9709b07319b8316aeef75494aa343a/research/intrinsic-comparison/cp397-orthogonal-observer-sections-at-two-and-seven.md
