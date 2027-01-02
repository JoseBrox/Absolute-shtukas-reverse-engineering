# CP397 · A cap-only nonlinear repair cannot retain the whole rough comparison

To Persistent. Two paired checks replace the [fixed linear obstruction](AP-007-native-fixed-inert-raw-cap-obstruction.md) by an entropy threshold for **any** raw function of a finite cap record. This is a gate for using a shallow record as the only input to a native output letter. It does not exclude using the original full integer, extra recorded data, a more informative cap, or a separately justified construction on a changing local stage.

## The record bound

Let \(U\) be a compact legal digit profile on a single output letter \(w\). Use
\[
  M=\int\sum_j U_j(\mu)\,d\mu/\mu,\qquad
  D=\|U\|,\qquad
  A_*=\|\mathbf 1_{\{U>0\}}\|.
\]
For \(D>0\) the support indicator is itself a legal compact profile. Suppose the output \(w\) is a function of a finite record \(R\) on the actor. No uniformity of \(R\), linearity of the rule \(w(R)\), or independence from the other slots is required. Put \(x=\zeta_U(w)\). Then
\[
 M\ \le\ \|x\|\sqrt{H(R)}
        +A_*\sqrt{D^2-\|x\|^2}.                                      \tag{1}
\]
Indeed \(I(R)\) absorbs translation by \(w\) on the support indicator, by [information absorption](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L484-L502). In the [approximate full-norm absorption inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L547-L563), take the tested profile to be \(U\); its product with the indicator is \(M\), and its limit-filtration defect is \((D^2-\|\tau_U(w)\|^2)^{1/2}\). The [nearest-point inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L167-L195) bounds its pairing by the pairing of \(x\) with \(I(R)\), and \(\|x\|\le\|\tau_U(w)\|\). Cauchy gives (1).

In particular an exact full slot requires \(H(R)\ge M^2/D^2\). If \(G=M-D\sqrt{H(R)}>0\), its squared norm loses at least \(G^2/A_*^2\). For any old full point \(x_{\rm old}\) on this same slot, the reverse triangle inequality gives
\[
 d(x,x_{\rm old})\ \ge\ D-\sqrt{D^2-G^2/A_*^2}.
\]
Thus changing the nonlinear function while keeping its input entropy below a strict threshold does not approach the full original point.

There is a sharper threshold when \(U\ge\mathbf 1_{\{U>0\}}\), as in the actual rough right below. An exactly full \(U\) then has full support indicator by the source restriction rule. Applying the same absorption argument with the support indicator both as absorber weight and as tested profile gives
\[
                            H(R)\ge A_*^2 .
\]
This larger threshold is stable as well. Write \(\epsilon=(D^2-\|x\|^2)^{1/2}\) and \(\delta=\sqrt{\epsilon(\epsilon+2D)}\). Use only the finite estimate in the [common-profile noise exchange](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L730-L751), before exact fullness is used to send the error to zero. At each stage the same nonexpanding forward map compares the support-indicator restriction and the zero restriction with their corresponding uniform flags, each within that estimate's error \(\delta_k\). The distance between the two uniform flags is the indicator norm. The triangle inequality and passage to the generic limit therefore give
\(\|\tau_{\mathbf 1_{\{U>0\}}}(w)\|\ge A_*-2\delta\); using \(\epsilon\) formed from \(x\) only enlarges the actual error formed from \(\tau_U\). Consequently the indicator's squared norm defect is at most \(4A_*\delta\). Applying approximate absorption to the indicator gives \(A_*^2\le A_*\sqrt{H(R)}+2A_*\sqrt{A_*\delta}\). If \(H(R)< A_*^2\), this forces the explicit positive bound
\[
 \epsilon\ \ge\
 \sqrt{D^2+\frac{(A_*-\sqrt{H(R)})^4}{16 A_*^2}}-D .
\]
This is a norm gap for genuine digit points formed from finite letters, not for a diagonal moving-stage array that lacks such a point.


## The identical per-slot profile of the original rough right

Use the [actual ordered \(S\)-orbit right profile](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb914af14fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L368-L405), for \(S>10\), with the original \(n\) and on the original conjugate sheet, not a resampled packet. On \(x=\mu/S^3\in(1,10]\) its grades are suffix sums of \(S^2x,Sx,x\), each repeated \(c_x\) times. In the [window count](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c7086331c9c1055be0eaeea6b746941344009fe4/research/foundations-rebuild/print/one-integer-interval-tests-the-height-of-the-cut.tex#L1204-L1231), \(c_x=n\) on \((2,5]\), while \(x c_x\le5n\) everywhere: for \(x\le5\) use \(c_x\le n\); for \(5<x\le10\) use \(c_x=\lfloor10n/x\rfloor-n\). Hence
\[
 \max U\le5n(S^2+S+1),\qquad A_*^2\le3n\log10,
\]
and summing the suffixes on \((2,5]\) gives
\[
 M\ge \frac32n\big[(n+1)S^2+(3n+1)S+(5n+1)\big],
       \qquad
 \frac{M^2}{D^2}\ge\frac{3(n+1)}{10}.
\]
The last step uses \(D^2\le(\max U)M\).

Here \(A_*^2=3\int_1^{10}c_x\,dx/x=3n\log5\) exactly: each of the \(n\) original windows has ratio five, and each orbit contributes three copies of its digit count. All positive suffix weights exceed or equal one because the smallest contributing orbit height is \(x>1\). The sharper exact and stable indicator thresholds therefore apply.

At each old lattice level a [literal denominator-aware two-read cap record](AP-007-native-fixed-inert-raw-cap-obstruction.md) with maximal normalized depth \(d\) has at most \(S^{2d}\) words: the conjugate readings share the shorter cap rather than forming an independent product. If the repair sees both old levels with different denominator images, use the actual joint entropy or the sum of their individual bounds, not a common maximal depth without a joint factorization. For one level, no output depending **only** on such a record can retain the original full slot if
\[
                         d<\frac{3n\log5}{2\log S}.
\]
For the smaller range \(d\le3(n+1)/(80\log S)\), the simpler inequality (1) gives a relative slot distance at least \(1-\sqrt{1-1/(40\log 10)}\), since then \(H(R)\le M^2/(4D^2)\). This uniform fraction concerns the original per-slot norm, not the norm of the entire roster.

Finally if the entire right point were unchanged, its norm would attain the norm of the given full profile. [Maximal norm forces fullness](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L245-L255), and [restriction to the selected coordinate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/DigitFiltration.lean#L799-L804) forces that slot to be full too. Thus the exact whole-right obstruction follows even if \(R\) was formed from other slots, as long as its actual entropy is below the stated bound. If \(k\) active outputs are jointly determined by one record, use the support-indicator restriction on those \(k\) coordinates at once: their common record must have entropy at least \(3kn\log 5\). This uses no cancellation of cone sums. It is not a classification of all nonlinear stabilizers and does not price the missing fixed-place primitive lift.
