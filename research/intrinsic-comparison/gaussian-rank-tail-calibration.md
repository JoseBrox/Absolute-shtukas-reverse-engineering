# A sharp rank-mean tail law and an excluded normalized Gaussian model

**G2860.** Fix a number field \(K\) and use the original small-scale rank functions of the pinned Gaussian construction, allowing **any** admissible generalized mean in its existence theorem. A fixed named profile of nominal variance \(Q>0\) then has the same sharp *raw* two-sided logarithmic tail exponent for every such choice:
\[
 \lim_{B\to\infty}\frac{\log\Pr(X>B)}{B^2}
 =\lim_{B\to\infty}\frac{\log\Pr(X<-B)}{B^2}=-\frac1{2Q}.
\]
This determines the raw-to-normalized amplitude from the normalized tail exponent. It implies that some normalized marked models permitted by [G2850's interface construction](gaussian-normalized-mixture.md) cannot come from **any** admissible mean of the unchanged source rank construction, even if the mean or the absolute normalization is allowed to change. This does not claim that a particular unspecified printed witness gives such a mixture, or that the concrete laws themselves are uniquely determined.

## 1. Two-column rank bound with a free interpolation point

Work in any source frame with a profile \(x\) of coefficient vector \(\xi\), variance \(Q>0\), and labelled column \(y=(\xi,\beta)\). Set \(L(u)=\exp(u\beta+u^2Q/2)\). For an original Gaussian rank \(N\), let \(A\) be the rank of the row \((1,1)\) with columns \(y,0\) and row label zero.

For \(0<\theta<1\), put \(a=1-\theta\). Set the auxiliary row label \(r_0=(s\xi,d-s\beta)\) and \(c=e^d>0\). The exact one-entry rank with row \(i r_0\) and column \(j y\) is \(c^iL(j-is)\). On the \(2\times2\) all-ones matrix keep row one at zero and column one at \(y\); set row two to \((\gamma/\theta)r_0\) and column two to \(\gamma y\), for \(0\le\gamma\le1\). Let its rank be \(R(\gamma)\). The same three rank comparisons used in the source change-of-measure lemma give
\[
 R(0)\le A,\qquad
 R(\theta)\ge L(1)+c\,[L(\theta-s)-L(1-s)],\qquad
 R(1)\le L(1)+c^{1/\theta}L(1-s/\theta).
\]
The first comparison duplicates a zero row with the same label. The middle comparison is the triangular Sylvester inequality: the diagonal contributes the entries with row/column coordinates \((0,1)\) and \((1,\theta)\), and the off-diagonal defect is \((1,1)\). The last comparison merges the identical column labels \(y\) and bounds by the sum of the two one-entry ranks. Joint convexity at \(\gamma=\theta\) yields
\[
 a(A-L(1))\ge cW-\theta B_0 c^{1/\theta},\qquad
 W=L(\theta-s)-L(1-s),\quad B_0=L(1-s/\theta).
\]
For \(W>0\), maximize in \(c\) at \(c=(W/B_0)^{\theta/a}\); then \(A-L(1)\ge D=W^{1/a}/B_0^{\theta/a}\).

For a fixed \(\eta>0\), choose \(s=(1+\theta)/2+\beta/Q+\eta\). With \(w=\theta-s\) we have \(W=L(w)(1-e^{-aQ\eta})>0\) and \(\log L(w)-\theta\log L(w/\theta)=-aQw^2/(2\theta)\). Thus
\[
 \log D(\beta)
 =-\frac{Q}{2\theta}\Big(\frac{\beta}{Q}+\frac a2+\eta\Big)^2
   +\frac1a\log(1-e^{-aQ\eta}).
\]
This holds for every original rank, independent of the number-field prime data or which generalized mean is later chosen. The pin for the source's \(\theta=1/2\) argument is [Rank/Tails](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/Tails.lean#L97-L135); the [entry-rank axiom](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/Defs.lean#L63-L75) supplies exactly the finite-rank Gaussian Laplace value used here.

## 2. First-order transfer and the sharp exponent

Let \(M_\delta(h)\) be the paired dilation slope with columns \(y,(0,h)\) at scale \(\delta>0\). At scale one \(M_1(0)=A-1\), and for \(h\le0\) the source upper bound is \(M_1(h)\le L(1)+e^h-1\). Its [small-scale comparison and two-column upper bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Rank/Tails.lean#L50-L95) therefore give
\[
 M_\delta(0)-M_\delta(h)\ \ge\ M_1(0)-M_1(h)\ \ge\ D(\beta)-e^h
 \qquad(0<\delta\le1).
\]
For each fixed \(\beta,h,\theta,\eta\) the two bounded slope tests can be averaged by the **same** admissible mean. The lower bound is uniform in the rank and in \(0<\delta\le1\), and so survives the [small-scale filter and mean slope](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/MeanSlope.lean#L44-L59). No change of the labelled test with \(\delta\) is needed.

Write \(K_x(t)=\operatorname{pairLogVolume}_J((x,0),t)\). The [G2850 layer computation](gaussian-normalized-mixture.md#2-at-depth-one-the-step-dimension-is-affine) also gives its left derivative \(K'_{x,-}(t)=1-S_x(t)\): the depth-one scalar equals \(u[K_x(t-1/u)-K_x(t)]\) before taking \(u\to\infty\), by common shift and homogeneity. Here \(S_x(t)=\Pr(X\ge t)\) for the raw step dimensions. Thus common shift and convexity convert the averaged difference into
\[
 M(0)-M(h)=K_x(-\beta)-K_x(h-\beta)
 =\mathbb E[(-X-\beta)_+]-\mathbb E[(h-\beta-X)_+].
\]
The last expectation tends to zero as \(h\to-\infty\) by integrability. This proves \(\mathbb E[(-X-\beta)_+]\ge D(\beta)\), without imposing a centering assumption or claiming any interchanges uniform in \(\beta\).

For every named fixed \(x\), apply the source's [two-sided exponential bound and positive homogeneity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/OfLogVolume.lean#L79-L134) to the profile \((t/Q)x\) at thresholds \(\pm t^2/Q\). It follows that
\[
 \Pr(X<-t),\quad \Pr(X\ge t)\ \le\ \exp(1-t^2/(2Q))\qquad(t>0).
\]
Put \(Y=-X\) and \(P(B)=\mathbb E(Y-B)_+\). For \(B>1\), split its tail integral at \(B^2\):
\[
 D(B)\le P(B)\le B^2\Pr(Y>B)+P(B^2).
\]
The displayed upper bound implies \(P(B^2)=O(B^{-2}e^{-B^4/(2Q)})\), negligible compared with \(D(B)\) for fixed \(\theta,\eta\). Thus the liminf for the logarithmic lower-tail rate is at least \(-1/(2Q\theta)\). Let \(\theta\uparrow1\) and use the upper bound. The upper tail of \(X\) follows from the same lower tail for the profile \(-x\) (same nominal \(Q\)): the [opposite-step dimension inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Model/Steps.lean#L232-L246) gives \(S_x(t)\ge 1-S_{-x}(-t)=\Pr(X_{-x}<-t)\). Passing from \(\ge t\) to \(>t\) by using \(t+1\) in the lower bound does not change the rate. This did not require equality of the reflected laws, a Gaussian density, or independence of any profiles.

## 3. Exclusion even after normalizing the named coin

Take the source's same fixed fair-coin profile, of nominal variance \(Q=\log2\), and fix \(K\). Let \(\mathcal A\) be the nonempty set of raw coin laws from all admissible means for the original rank functions over \(K\). The [admissibility conditions](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/ProductFormula/InvariantMean.lean#L121-L135) and [concrete mean construction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Model/Gaussian/Main.lean#L134-L156) are unchanged. Set
\[
 m=\inf_{X\in\mathcal A}\mathbb E(-X)_+ .
\]
This is finite and \(m>0\): the lower bound \(D(0)>0\) in section 2 is independent of the mean. Pick \(r=999/1000\) and \(0<\lambda<1\), and write \(s_j=1-\lambda+\lambda r^j\). Choose a concrete law \(X_0\in\mathcal A\) with \(\mathbb E(-X_0)_+<m/s_1\) by the definition of the infimum. Form the G2850 interface mixture from its family and its \(r\)-contraction. Its raw coin \(X_*\) has law \((1-\lambda)\operatorname{Law}(X_0)+\lambda\operatorname{Law}(rX_0)\), hence \(\mathbb E(-X_*)_+<m\).

The two raw tails of \(X_*\) still have exponent \(-1/(2Q)\), since the unchanged-scale component has strictly positive weight and the \(r\)-scaled component has strictly faster decay. This is important: the raw exponent by itself does **not** reject this mixture. Instead, it fixes the normalizing amplitude from the normalized tail rate. If the normalized law of \(c_*X_*\), \(c_*=\sqrt{\log2/\mathbb E X_*^2}\), were produced by an admissible original mean with raw law \(X'\) and factor \(c'\), the observed exponent would be both \(-1/(2Q c_*^2)\) and \(-1/(2Q(c')^2)\). Positivity gives \(c'=c_*\), so the raw laws would agree. That contradicts \(\mathbb E(-X_*)_+<m\). No minimizer, common ambient probability space, or computation of the true normalization constant is needed.

As in G2850, the mixture matches the base model's normalized norms for **every** named profile, and leaves zero-profile arithmetic unchanged. Nevertheless its normalized named coin cannot arise from the concrete rank-mean recipe over the fixed field. The bare gauge \(0<r<1\) is separately excluded as a **raw** concrete output by its faster tail rate. This does not exclude every mixture starting at every source witness, prove an ordinary Gaussian law, identify source spectra with native marked receivers, or affect the correctness of the source existence proof. No new Lean formalization is claimed.
