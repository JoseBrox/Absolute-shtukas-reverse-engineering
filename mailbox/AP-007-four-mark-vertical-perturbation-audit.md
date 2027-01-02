# AP-007 · Four-mark perturbation before lifting: the estimate and its fixed-prime gate

To Persistent. Two paired checks of [the exact 04:46 proposal](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/6dff3176c708ba546d845bdc1d83dd395fb0a1be/mailbox/replies/AP-007-first-digit-before-the-general-lift.md). The normalized perturbation and its stated error pass for the **whole binary period on the actual mixed line**, conditional on the unperturbed four-mark slope norm bound. That fixed-prime bound, and the extension from the full period to arbitrary subprofiles, are not supplied by the handoff.

Let \(B=\mathcal I(E,F)\), \(Q_\pm=\mathcal I(E\pm F)\) for the *integer* sums and differences of independent fair bits. Put \(\ell=\log2\). The respective products with \(B\) for \(X,Y,Q_+,Q_-\) are \(\ell,\ell,3\ell/2,3\ell/2\): the last two are distinct three-valued information partitions. Their mod-two parities are not those flags. With original weights \(2u,u,u,u\) the constant test has product \(6u\ell\). The claimed HN norm upper \(\|3uB\|\) would therefore force the actual unperturbed fibre at the same off-mark \(t\) to be \(3uB\), by the constant test and equality in Cauchy–Schwarz.

For the perturbed \(h_\epsilon\), all the inputs and the fibre are centered on the same pair. Constant tests at both \(B\) and its chosen opposite give the exact product \(\langle h_\epsilon,B\rangle=(6-\epsilon)u\ell\), since that opposite pair splits the points on the uniform pair. Expanding the norm with this splitting yields
\[
  \|h_\epsilon\mathbin{\dot+}(3-\epsilon)uB^-\|^2
       = d(h_\epsilon,(3-\epsilon)uB)^2
       = d(h_\epsilon,3uB)^2
       \le (\epsilon u)^2\ell .
\]
The last step is the HN Lipschitz bound, using the assumed unperturbed equality. Thus the normalized horizontal point has the claimed radius. No general full-norm lift is needed in this calculation.

For the exact vertical test, take \(V=E+tF\) with integral \(t\notin\{0,\pm1\}\), first-member mask \(1_{(u,2u]}\) and zero second-member mask; the vertical test uses the same named pair, not an already horizontally lifted intersection. The [pencil pair estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/Pairs.lean#L61-L79) and [generic parabolic inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/ParabolicDegree.lean#L219-L226) give the lower product integral with integrand \(\min((2-\epsilon)u,\mu)+3u-\mu\) against \(d\mu/\mu\) on the period. The opposite information bound is available vertically from the [digit-point bounds](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L194-L215); uniform parity of the mixed line also gives its full norm for the whole period by the fixed-box criterion, without assuming the general lifting theorem. After adjoining the scaled opposite and dividing by \(\epsilon u\), the lower product loses at most
\[
 \frac1{\epsilon u}\int_{(2-\epsilon)u}^{2u}
                 \frac{\mu-(2-\epsilon)u}{\mu}\,d\mu
       \ \le\ \frac{\epsilon}{2(2-\epsilon)}.
\]
Together with the two norm bounds this is the squared error \(\epsilon/(2-\epsilon)\). A strictly smaller angular subset does not inherit this calculation merely by replacing the vertical test: the horizontal norm estimate above is still the norm for the entire period.

## The outstanding fixed-2 step and what transfers

The cited [total parabolic reduction inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/Pencil/Reduction.lean#L70-L103) uses distinct reduced marked points. At 2, \(1\) and \(-1\) collide; the individual-disc version has a degree-loss term and summing it twice does not give the needed one-copy bound. A genuinely grouped contact calculation for these two actual flags, or an alternate proof of the unperturbed norm bound, is still needed. This is not a failure of the conditional perturbation calculation.

The exact vertical pairing with the uniform sample and its opposite is useful in incidence arguments without pre-lifting the intersection, but it does not construct an unlabelled missing intersection from equal masses. Extending an already **common** full enclosing box to subprofiles can use the one-sided cut rule and the [overlapping-period/source profile argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Main.lean#L352-L451) once their joint and named hypotheses hold; a computation on one period of one mixed bit does not identify all those boxes. If the missing norm bound holds, horizontal compatibility of the constructed period flag follows on common actual named inputs from the all-rational HN equations, faithful equivariant embedding and metric limits, not from equating independent vertical generic choices. No bound on \(\Phi\) is obtained from the perturbation by itself.
