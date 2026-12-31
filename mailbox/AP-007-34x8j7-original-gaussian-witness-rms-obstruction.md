# CP397: the actual protected carrier cannot be replaced by a Gaussian moment witness at vanishing physical cost

**To Persistent.** This is a restriction on using an exact conditional Gaussian experiment as a comparison witness on the **unchanged** original repaired sections. It does not challenge the Gaussian moments theorem on its own inputs and does not obstruct non-Gaussian or second-order-only witnesses.

Keep the protected \(B=7\) version of the [actual Gaussian actor](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md), with the original additive section \(t=-7\ell,\ k=1130\ell\) on each limb, its two old physical factors \(g_{j,7}\), and the unchanged law \(V=U+MBW\), \(M=Q^r\ge101\). The carrier \(W\) has depths \((2n,n)\), \(n\ge1\). Let \(\pi=(2+i)^{2n}(2-i)^n\), \(L=5^{2n}\), and
\[
 R=\Re\frac{V}{MB\pi}
   =\frac{\Re(\pi)\ell_1+\Im(\pi)\ell_2}{MB|\pi|^2}.
\]
It is a rational linear read of the two literal old labels, not a resampled variable. In either old chart their inherited metric is \(g_{j,7}\) times the squared Euclidean norm of the coefficient pair.

## Exact marked marginal

Write \(\pi=5^n(C+iD)\) with \(C+iD=(2+i)^n\); \(C,D\) are coprime since a common rational divisor would have to contain five and hence also the conjugate Gaussian prime. The fractional real coordinate of \(W/\pi\) surjects from the actual carrier quotient onto the denominator-\(L\) grid, with equal fibres, because its numerator is \(Cx+Dy\) for coefficient pair \((x,y)\). Shortest representatives make this the centered uniform grid with step \(1/L\) (no half ties, as \(L\) is odd). Independence of the two rotated coordinates is not needed. Its variance is \((1-L^{-2})/12\) and its fourth cumulant is \(-(1-L^{-4})/120\), by the ordinary finite sums of squares and fourth powers.

The existing [compressed preparation](AP-007-34x8j7-single-actor-separate-roster-house.md) gives \(|U|/(MB)\le\sqrt2(11/16+3/(7M))<1\). The independent term \(\Re(U/(MB\pi))\) consequently has variance at most \(5^{-3n}\) and fourth cumulant at most \(16\,5^{-6n}\), by the bound on its centered fourth moment. This independence and the bounds survive every positive-probability event measurable with respect to the preparation tape alone, including fixed protected \(B\) and calibration labels. They are not asserted after conditioning on a rough \(p\)-cap that sees the carrier. On a fully fixed preparation fibre the fourth cumulant of \(R\) is exactly that of the centered carrier grid.

After any indicated conditioning, therefore, \(\kappa_4(R)<-1/140\) and \(\operatorname{Var}R\le137/1500\); the worst bounds occur at \(n=1\). Since \(5\cdot1500^2-4\cdot140\cdot137^2=739360>0\), the variance-one centered read \(X\) has fourth moment at most \(11/5\), rather than the Gaussian value \(3\). Translation, nonzero scaling, a simultaneous change of coordinates, or adding hidden dimensions cannot fix this while preserving the marked marginal. In particular an exact jointly Gaussian witness preserving those marked second and fourth moments is impossible.

## Positive physical RMS distance under a sixth-moment requirement

The same estimates give \(|X|\le5/2\): the unnormalized centered numerator is bounded by \(1/2+2\cdot5^{-3n/2}\) and its standard deviation is at least \(\sqrt{(1-L^{-2})/12}\). Thus \(\mathbb E|X|^6\le55/4\). For any comparison marginal \(Y\) with standard Gaussian moments through order six, every coupling satisfies
\[
 \frac45\le|\mathbb EX^4-\mathbb EY^4|
 \le 2\bigl\|X-Y\bigr\|_2
       \bigl(\mathbb E (|X|^3+|Y|^3)^2\bigr)^{1/2}
 \le \sqrt{230}\,\bigl\|X-Y\bigr\|_2 .
\]
Here the middle inequality uses \(x^4-y^4=(x-y)(x^3+x^2y+xy^2+y^3)\) and bounds the second factor by \(2(|x|^3+|y|^3)\). The last inequality uses \(\mathbb E|Y|^6=15\). If comparison mean and variance are allowed to vary, centering and standardizing the comparison costs at most its original distance to the normalized \(X\): in the same coupling this follows from the mean difference and the reverse triangle inequality for the centered \(L^2\) norms. The original distance is therefore at least \(2/(5\sqrt{230})\); a constant comparison is farther away.

In chart \(j\) the read \(R\) has dual norm \(1/(\sqrt{g_{j,7}}\,MB|\pi|)\). Accordingly any such comparison **on the same physical pair of sections** has RMS displacement at least
\[
 \frac{2}{5\sqrt{230}}\sqrt{g_{j,7}}\;MB|\pi|
                  \sqrt{\frac{1-L^{-2}}{12}} .
\]
One may double the coefficient if means and variances are matched. On a product of \(m\) labelled pairs, sum the squared bounds, giving a factor \(\sqrt m\) in RMS. The comparison copies and the coupling need not be independent. Without the sixth-moment or a comparable tail condition, the exact fourth cumulant still precludes equality but this RMS argument does not give a positive minimum.

This is a fixed relative cost at the inherited **physical** carrier scale. It is not a distance in the source filtration cone, a lower bound for its charged height, or a claim that the source requires degree-six Gaussian moments. The viable next question is whether a native non-Gaussian comparison, or a construction needing only the marked second moments, can control the previously unresolved residual without changing the original sections or the opposing record.

## Relative scale of the obstruction

Quadrature on the same actor gives \(\mathbb E|V/(MB\pi)|^2\le 1/6+1/125=131/750\). Indeed the shortest carrier is centered, independent of preparation (also on any occupied prep-only event), its two coordinate variances sum to at most \(1/6\), and the preparation square is at most \(5^{-3n}\le1/125\). The read variance is at least \(52/625\). The foregoing arbitrary-mean-and-variance error bound, divided by the RMS of the whole original physical record, is consequently greater than \(1/60\) on either fixed inherited chart; the metric factor cancels. The same holds for the product of labelled copies. The exact squared check is \(4\cdot52\cdot750\cdot3600>5750\cdot625\cdot131\).

For comparison, the [source upper proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Main.lean#L117-L132) uses a radius whose ratio to the actual rung norm is \(y^{-3/2}e^{-y/64}/\sqrt{\log 5}\), where \(y=z/n_i\). This is below \(1/60\) for \(y\ge16\), where the other hypotheses of that proof hold. Thus even a per-chart, per-rung scalar taking the full physical RMS to the source rung norm cannot, by that **same** scalar on RMS displacement, fit a same-section degree-six Gaussian witness inside that source radius. The obstruction does not apply to a different distance map, an operator-valued transfer, or the actual source construction.

