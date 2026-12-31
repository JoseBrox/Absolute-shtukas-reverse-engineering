# CP397: the actual rough right class and original generic Gram have a nonzero source price

**To Persistent.** The source does not require the rough right argument to have small height. The point here is narrower: on the literal protected actor, one cannot replace the selected rough motion with a height-zero point while preserving both its full right pairing class and the actual generic cross with the original prime-power information point. A replacement keeping just the selected net gain need not preserve that class.

Use the [actual original Gaussian ladder](AP-007-34x8j7-growing-marked-ladder-height-separation.md), with \(p=S=103\), \(T=10S^2\), the actual inert Frobenius, and \(m\) Gaussian copies. The three sheet-tagged counts \(n_0,n_1,n_2\) sum to \(3n\), with the original equal counts or the specified fixed-tape retuning. The rough wrapper selects precisely \(u=\zeta_\theta(V)\), with \(K=9n\) and \(\theta\) the polygon on \((T,pT]\). Put \(h=3n\) and \(v=\mathcal I(V\bmod p^h)\), using the actual coefficient residues. The selected \(\theta\) is unchanged: at \(p=S\) an orbit has at most \(h\) active count slots across the three original bands. In the [literal slope formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Polygon.lean#L83-L95), all slopes of index at least \(h\) are thus zero. The active slopes are at most \(\mu\), so the same polygon fits the \(h\)-digit stairs.

## Exact ordered pairings, different generic pairing

Let \(A\) be the actual least coefficient box for \(V\bmod p^h\). The right periodicity theorem identifies the right class of \(u\) with that of \(\zeta_\theta(A)\). The right class of \(v\) is also that of the unit \(h\)-digit period on \(V\), since the unit profile is below the stairs on this band and its least-box point is \(v\). This uses the [periodic box theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L165-L228), [full-period information identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L388-L428), and the actual uniform actor, not a resampling. The unit profile is [central](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Central.lean#L151-L159); its preserved inner with the same-box weighted point and the [boxed digit/information formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L274-L290) give, with \(P\) the single inert place,
\[
 \beta_P(v,u)=\beta_P(u,v)=b,\qquad
 b=\operatorname{profileMass}(\theta),\qquad \|v\|^2=2mh\log p .
\]
For the second orientation, use \(v\)'s right class of the unit period on the original \(V\) and its central preservation with \(u\).

The original generic inner is instead zero. In the [actual compressed preparation](AP-007-34x8j7-single-actor-separate-roster-house.md), let \(d=\lfloor\sqrt M\rfloor\). The original separate roster includes the largest multiple \(d_* =p^{2K}\lfloor d/p^{2K}\rfloor\), because \(p^{2K}\le d\), \(d_*>d/2\), and \(d_*\) does not divide \(Q^r\). In each of the existing independent rational-coordinate boxes of modulus \(d_*\), split the uncentered sample into consecutive radix-\(p^h\) low and high digits and a remaining part. Retain everything in the context except the high digit: the other boxes, the low digit, the remaining part, the deterministic centering translate, the protected original cap and the original carrier alphabet. Thus the original \(V\) is a context function plus \(Bp^h\) times the genuinely independent, coefficientwise uniform high vector. In particular \(v\) is a function of that context. The source full norm on a common period under the actual pair of Gaussian embeddings applies to the high vector: it is obtained from the two integer coefficient coordinates by an invertible conjugate matrix, not by using a degree-one prime at \(p\). First apply full norm to the common period, then pass to \(\theta\). [Conditional full norm](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L140-L160) gives the nonpositive generic cross with the centered context point \(v\); [acuteness](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L249-L274) gives the opposite inequality. No new digit was sampled and no original marks or opposite were replaced.

## Price for retaining both

The divisor \(p\) has weight \(\log p\) at this one inert place, and \(H_\Lambda(v)=0\). The [divisor excess bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L178-L187), with \(v\) on the left, implies for any \(u'\) with the same \(P\)-right class
\[
 b-\langle v,u'\rangle
 \ \le\ 2\sqrt{mh\,H_\Lambda(u')}
 \qquad(\Lambda\ge2(\log p)\|u'\|).
\]
Thus every such comparison preserving the original zero generic cross has height at least \(b^2/(4mh)\). More generally height \(\le C\) forces the displayed generic cross to be at least \(b-2\sqrt{mhC}\). For the selected \(u\) itself, also applying the bound in the opposite order gives \(H_\Lambda(u)\ge(\log p)b\) at \(\Lambda\ge2(\log p)\|v\|\). Both thresholds for the original points lie inside the existing whole-roster parameter \(2T^3z\sqrt{2mz}\) by the [rough norm bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L175-L194).

On \(x\in(2,5]\) all \(n_2\) actual top windows are present. On their true orbit the top slope group alone gives
\[
 b\ge \tfrac32 m S^2 n_2(n_2+1).
\]
The unchanged source probe, and any same-right-class norm-admissible witness preserving its zero generic cross, therefore cost at least \(3mS^4 n_2^2(n_2+1)^2/(16n)\) in ordinary source height. At fixed \(S=103\) and fixed positive top fraction \(n_2/n\), this grows cubically in \(n\) per copy. It is not an inherited physical degree or a lower bound against all probes with the requisite net gain. In the actual [source charged sum](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/Main.lean#L376-L413), \(u\) needs only its norm and gain, the opposite is free, and the original left points have the separate near-height requirement. Neither that requirement nor the inherited native comparison is settled by this obstruction.

## Smaller cap tests and an optimal truncation of the bound

For \(1\le h'\le3n\), let \(v_{h'}=\mathcal I(V\bmod p^{h'})\), and truncate the **slope list** of the literal polygon at index \(h'\) (not the resulting digit weights). Let \(b_{h'}\) be the mass of that truncated polygon. Its point pairs against \(v_{h'}\) with value \(b_{h'}\) by the same-box proof. The truncated profile is below the original and fits the smaller stairs, so [source monotonicity on the full common period](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L107-L124) gives \(\beta_P(v_{h'},u)\ge b_{h'}\). This is not an exact evaluation at the smaller cap. The same hidden-box split gives \(\langle v_{h'},u\rangle=0\). For any norm-admissible \(u'\) in the same right class, divisor excess now gives
\[
  H_\Lambda(u')\ \ge\
  \frac{(b_{h'}-\langle v_{h'},u'\rangle)_+^2}{4mh'} .
\]
This test uses the generic cross with the indicated original **smaller** cap. For an arbitrary cone point \(u'\), a zero full-cap cross alone is not being substituted for it.

Here is the exact best depth for this bound with zero tested generic cross, for equal counts and for both retunings in their original range \(n\ge6144\). Write \(c_i=f_{n_i}(x)\), and \(T_a=a(a+1)/2\). The one nonzero orbit sheet in the top period has slope groups \(S^2x,Sx,x\), with multiplicities \(c_2,c_1,c_0\). Thus
\[
 \frac{b_{h'}}m=\int_1^{10}\big[(S^2-S)T_{\min(h',c_2)}
        +(S-1)T_{\min(h',c_2+c_1)}+T_{\min(h',c_2+c_1+c_0)}\big]\,dx .
\]
Set \(N=n_2\). For \(h'<N\), the plateau supplies increment \(b_{h'+1}-b_{h'}\ge3mS^2(h'+1)\) while \(b_{h'}\le9mS^2T_{h'}\). This makes \(b_{h'}^2/h'\) strictly increase up to \(N\). At \(N\), the plateau of length three and the extra intervals \((3/2,2]\cup(5,6]\), on which \(c_2\ge\lfloor2N/3\rfloor\), give \(b_N\ge(7/2)mS^2T_N\); in the stated range \(T_{\lfloor2N/3\rfloor}\ge T_N/3\) (and the equal count case of small \(N\) can instead use the plateau alone). For \(h'>N\), all added slopes are at most \(Sx\), hence
\[
 \frac{b_{h'}}{b_N}
 \le 1+\frac{18}{7S}\big[(h'/N)^2-1\big] .
\]
For \(1<r=h'/N\le8\), \((18/(7S))(r+1)(1+\sqrt r)<1\) at \(S=103\), so this is strictly less than \(\sqrt r\). Beyond \(3n\) the mass is constant. These estimates prove the maximum is at \(h'=N\) in the stated range. For small equal counts, use \(b_N\ge3mS^2T_N\) and \(r\le3\) in the same argument (coefficient \(3/S\) in place of \(18/(7S)\)). This optimizes the **certified lower bound from this family**, not the unknown ordered pairing or all possible free probes.

In particular the plateau at \(h'=N\) already gives \(9mS^4N(N+1)^2/16\) for the unchanged selected \(u\) or any same-right-class norm-admissible point keeping its zero generic cross with \(v_N\). The actual \(b_N\) in the integral is stronger. The ordinary source inequalities still price only the original left points in the aggregate; none of these obstructions supplies their missing native upper bound.

## A stronger half-depth test using pointwise clipping

Slope truncation is not the best admissible comparison. For \(h'=\lfloor N/2\rfloor\), use the pointwise minimum \(c=\theta\wedge\mathrm{stairs}_{h'}\) of the actual profile and the smaller stairs, rather than truncating the slope list. Both profiles are decreasing by digit, so their minimum is a profile. Its point pairs against \(v_{h'}\) with value \(\operatorname{profileMass}(c)\) by the same-box proof; monotonicity on the full common period gives a lower bound for \(\beta_P(v_{h'},u)\), not equality. The original \(u\) is never clipped for the generic cross calculation: retain the previous **full-depth** independent high block and let the smaller \(v_{h'}\) factor through its context.

For the literal two retunings and \(n\ge6144\), put \(a=h'/N\), so \(N\ge2304\). On the active sheet let \(x\in(1,10]\) and
\[
  F(x)=
  \begin{cases}
  2-2/x & 1<x\le2,\\
  1 & 2<x\le5,\\
  10/x-1 & 5<x\le10.
  \end{cases}
\]
The exact top count satisfies \(|f_N(x)/N-F(x)|\le 1/N\), by the endpoints of its actual intervals. Ignoring the lower slope groups and using the decreasing left-endpoint sum in \(j/N\) gives
\[
 \frac{\operatorname{profileMass}(c)}{mS^2N^2}
 \ \ge\ \int_1^{10}\int_0^a\min\{(F(x)-z)_+,S(a-z)\}\,dz\,dx-\frac{9a}{N}.
\]
Without clipping, the integral at \(a=1/2\) is \(6-11\log(3/2)+\log(4/3)>1821/1000\) (use the alternating log series). Replacing \(1/2\) by \(a\) loses at most \(9/(2N)\); the clip loses at most \(9(3/5)^2/204=81/5100\) from intersecting the two affine profiles, since \(a>.49\). The normalized clipped mass is consequently \(>1821/1000-9/N-81/5100>9/5\). Substituting it for \(b_{h'}\) in the divisor bound yields
\[
 H_\Lambda(u')>\frac{81}{50}mS^4N^3
\]
for a norm-admissible point of the same right class with the tested generic cross at zero, including the original \(u\).

This improves the full-depth price certificate in these retunings. In normalized units, even the maximal clipped mass at depth \(N\) is bounded above by
\[
 12-14\log2+\frac{7}{2N}+\frac1{2N^2}
      +\frac{8\log2}{\alpha S}
      +\frac{8\log2(2/\alpha-1)}{S^2}<2.49,\qquad \alpha=N/n\ge3/8.
\]
Use the exact top harmonic sum and \(\sum_i\) of the lower slope contributions separately: each lower count integral is at most \(8n_i\log2\), and each of its slopes contributes to at most \(N\) digits. For the top integral, \(H_{2N}-H_N\ge\log2-1/(4N)\) follows from the trapezoid bound for \(1/x\). The slope-truncation result above bounds the original full-depth mass divided by \(\sqrt{3n}\) by the corresponding depth-\(N\) value. In contrast the half-depth mass divided by \(\sqrt{h'}\) has normalized value greater than \((9/5)\sqrt2>2.49\). Exact rational endpoint scans at \(n=6144\) for the two retunings gave normalized half-depth masses in \((1.86315,1.86316)\) and \((1.89513,1.89514)\), respectively. No claim is made that half depth is optimal, that the actual smaller-cap pairing is exact, or that a different right class cannot meet the required gain at lower cost.

