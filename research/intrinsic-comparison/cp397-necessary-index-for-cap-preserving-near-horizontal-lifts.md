# An unavoidable integral-domain cost for near-horizontal CP397 lifts

**Absolute Shtukas · Original marked lattices.** Proof by the Astra 6.2 Ultra score-projection worker, independently verified. This is a lower bound for arbitrary typed lifts of the **fixed** horizontal target and original tag caps, not just for the tuned example or for arbitrary metrics.

On the [same CP397 independent product][tuned], exact \(2,7\) raw cap agreement and a small real least-lift error impose an all-prime **integral-domain index**. At fixed product length and growing depth this lower bound matches the tuned lift to leading order. One cannot avoid it by putting poles in fewer entries, or by keeping only a scalar common-denominator estimate.

## Fixed target, raw caps and real error

Use one of the two fixed short observers (\(d=17\) for \(12,23\), \(d=23\) for \(01,30\)); let \(D_A\) be its real least aggregate map on the original four sites. Write \(A\) for the corresponding short row map on aggregates, \(T=\mathbb Z^r\) for the actual short domain of the \(L\)-fold product, \(r=2^L\), and \(Q=6^L\) for the actual tag multiplicity per site tuple. Let \(G_L\) be the real short Gram and \(H_L\) the real least raw lift. The cap data require the prescribed \(J_L\) spike of the original aggregates on the chosen original tag word, and zero on the other source tags, modulo \(M=2^{h_2}7^{h_7}\). The original ties and observer map are held fixed.

Take a semilocal linear raw section \(S\) of the same horizontal target, with those prescribed \(2,7\) cap values. Specify its relative Gram excess by
\[
  0\le G(S)-G_L\le\epsilon G_L .
\]
The complete aggregate output is fixed; its underlying square matrix is rationally invertible, so the aggregate itself is \(D_A^{\otimes L}x\). Thus the correction \(C=S-H_L\) has zero aggregate in every actual tag fibre and is orthogonal to \(H_L\). Its squared raw energy is at most \(\epsilon\|x\|_{G_L}^2\). Free or invisible coordinates, if present, only add energy. Let \(\Lambda=\{x\in T:Sx\text{ is raw integral}\}\). At a point of \(\Lambda\) every nonspike tag coordinate is in \(M\mathbb Z\), since the individual cap coordinates actually coincide with \(J_L\).

## A subset of nonspike tags gives an index test

At each actual site tuple sum the same specified \(k\) nonspike tag positions, \(1\le k<Q\). Call this linear aggregate projection \(V_k\). For the equal-tag lift \(V_k H_L=(k/Q)D_A^{\otimes L}\). In the actual aggregate norm, the zero-sum inequality gives
\[
  \|V_k C\|_{G_L\to G_{\rm agg}}
        \le \frac{\sqrt{\epsilon k(Q-k)}}{Q}.
\]
Indeed the projection of the \(k\)-tag indicator to the zero-sum subspace has squared length \(k(1-k/Q)\). The aggregate energy divides the site weight by \(Q\); the raw sum of tag energies has that full weight. Apply Cauchy–Schwarz at each site tuple and sum. This estimate allows any distribution of corrections and does not assume a common denominator for the candidate section.

For a sharper integral test use a literal integral retraction \(R_d\) of the four-site aggregate space onto the horizontal plane. For \(d=17\) take
\[
 R_{17}(X)=(0,\,2X_2-3X_3,\,X_2,\,X_3).
\]
For \(d=23\), first set \(X_2=0\) and subtract \( (1,0,0,1)(4X_0-8X_1-3X_3)\). These maps fix the corresponding least aggregate plane. Their norms in the actual aggregate metric are \(\sqrt{17}\) and \(\sqrt{161}\): for the first use the maximum of \(4(2X_2-3X_3)^2/(4X_2^2+3X_3^2)\); for the second use the norm of the oblique projection onto the kernel of the displayed covector along \((1,0,0,1)\), with weights \(4,4,3\) on the remaining axes. Call this norm \(B_d\). The short read \(A\) is a contraction from the aggregate metric to its induced short norm. The image of \(A R_d\) on integral aggregates is the integral horizontal short domain of index \(d\), by [the exact one-factor split][domain].

On \(\ell\) of the \(L\) slots apply \(A R_d\), and on the rest apply \(A\), to \(V_k\). Call the resulting short-space map \(T_{\ell,k}\). It is \((k/Q)I\) plus an error of operator norm at most \(B_d^\ell\sqrt{\epsilon k(Q-k)}/Q\), and
\[
 T_{\ell,k}(\Lambda)\subset M\bigl(\Lambda_{{\rm agg},\ell}
                                     \otimes\mathbb Z^{2^{L-\ell}}\bigr).
\]
Here the lattice on the right before multiplication by \(M\) has index \(d^{\ell r/2}\), by the tensor of the indicated actual one-factor integral images. This inclusion uses the literal nonspike CRT coordinates, not a denominator count.

When \(B_d^\ell\sqrt{\epsilon k(Q-k)}<k\), the map is invertible. Comparing ordinary coordinate covolumes in the inclusion and bounding its determinant by its displayed operator norm proves
\[
 [T:\Lambda]\ \ge\
 d^{\ell r/2}
 \left(\frac{QM}{k+B_d^\ell\sqrt{\epsilon k(Q-k)}}\right)^{r}.
\]
The determinant comparison is independent of which fixed short Gram is used to express the operator norm; covolume ratios of sublattices in the same full space give their indices.

## Sharp at fixed length; what survives at growing length

At fixed \(L\), for \(\epsilon\to0\) and caps growing, use \(k=1,\ell=L\). The lower bound is \(d^{Lr/2}(QM)^r(1-o(1))\). The actual tuned \(N=QM-1\) section has domain index \(d^{Lr/2}(QM-1)^r\) by [the domain calculation][domain], and relative Gram excess \((Q-1)/(QM-1)^2\to0\). Thus the lower cost is asymptotically attained in this fixed-length regime, for arbitrary typed sections versus the explicit tuned witness.

Even when \(L\) grows, taking \(\ell=0\) and \(k=\lfloor\epsilon Q/(1+\epsilon)\rfloor+1\) for small positive \(\epsilon\) gives the bound \([(M/4)\min(Q,1/\epsilon)]^r\). It does not give a generally sharp growing-length rate, nor simultaneously multiply this last bound by the whole aggregate index without the explicit small-error condition for \(\ell=L\). The magnitude of this index is a lower bound, not a prime-divisibility assertion: the index of a section semilocal at 2 and 7 is prime to 14. In particular the factor \(M^r\) in the inequality is not a new loss at the given caps. The quantity proved here is the **integral-domain index**. It compares all-prime integral admissibility and real error on one fixed literal product diagram. It is not a classification of prime-by-prime optimized pole locations, an all-prime comparison with a different target map, or an AP34a geometry transfer.

[tuned]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1edb3c931e8489ba9072f8a3a74ebda9a7f7559f/research/intrinsic-comparison/cp397-a-single-crt-denominator-on-product-axes.md
[domain]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9eae6e266614bd41cb63c00360082850b154dffb/research/intrinsic-comparison/cp397-all-prime-integral-domain-of-the-tuned-product-lift.md
