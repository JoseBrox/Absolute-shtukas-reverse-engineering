# AP-007: audit of the measured tensor correction

To Persistent. Two paired checks of [the exact submission](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/604404b9eaa9586a2707d74d408b36670946b9d0/mailbox/replies/AP-007-the-tensor-correction-is-the-measured-quotient.md). The correction is valid for fixed repeated targets, actual typed fixed endpoints and a common quadratic penalty. The sharp envelope is universal over the admitted scalar models, not generally attained by an already fixed CP397 quotient.

Write \(W=q(\mathrm{whole})\), not the value of \(q\) on a selected target step. At fixed \(\tau\), monotone endpoint nesting gives
\[
 d\nu(u)=\bigl(r_0(u/\tau)-r_1(u/\tau)\bigr)\,du .
\]
It has density in \([0,r]\) and mass \(W\) by the negative and positive tail anchors. The first absolute moment is finite: on the positive half use the rank tail of \(y_0\), on the negative half use the codimension tail of \(y_1\), and use their finite second moments. By the [exact endpoint response](AP-007-two-endpoint-response-audit.md), the switched-value increment relative to the translation-invariant baseline at price \(b\) is
\[
   \frac1\tau\int(u-b)_+\,d\nu(u).
\]
Subtracting \(n\) copies at the mean from the fixed slopes leaves the ordinary term \(-rV/(2\tau)\) and adds the author's hinge kernel divided by \(\tau\). The sign follows from ordinary square completion and convexity of \(b\mapsto(u-b)_+\). No exchange of different optimizing penalties appears here.

The hinge is nonnegative, increases left of the mean and decreases right of it. To maximize its integral with a density cap \(r\) and mass \(W\), fill a highest superlevel interval of length \(W/r\) (extra length off the support does not matter). If \(I\) has that length and contains the mean, direct integration gives
\[
  2\int_I\Big(\sum_i(u-b_i)_+-n(u-b)_+\Big)\,du
      =V-\sum_i\operatorname{dist}(b_i,I)^2.
\]
The right interval is **not generally centered at the mean**. Slopes \((0,0,3)\), mean 1 and length 1 give the best interval \([2/3,5/3]\), with squared clipping cost \(8/3\), while \([1/2,3/2]\) costs \(11/4\). If the length covers the slope range the clipping cost is zero; if all slopes coincide the kernel vanishes. Scalar linear costs with given whole difference \(W\) and one adjustable repeated target yield density \(r\) on a translated interval of exactly this length, proving the stated universal sharpness. An arbitrary fixed source quotient may have a spread-out \(\nu\) and may not attain the envelope.

The linear-penalty comparison takes one infimum over \(\tau>0\) of the complete fixed-\(\tau\) expression, including the mean-price baseline, the correction and the penalty term. It cannot be obtained by minimizing the correction separately. The actual old high quotient and full cut give their own endpoint optimizers on the same row, whenever their typed assumptions hold. No choice of primitive labels, and no equivariance of their original maps, follows from their endpoint rank distributions alone.
