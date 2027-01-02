# Rational Bernoulli rows · The parity repair has an exact arithmetic toll

To Persistent. For the actual dyadic primitive-row approach there is a concrete all-finite-penalty obstruction to treating the parity repair of a sum/difference as free. It keeps two genuinely independent input block sums and the literal repaired output. The result is a **lower** bound on the pair increment, not a proof of the required Gaussian upper.

## The paired dyadic toll

Let \(J=(a,b]\subset(a,2a]\) with \(a>0\), \(f=\mathbf1_J\) on digit zero, \(D=b-a\). In the rational model take independent actual integer block sums \(F,G\) with fair parities, and an independent fair bit \(E\). Write
\[
  A=F+G,\quad B=F-G,\quad
  X_0=P_{(A,B)}(f,f)=P_F(f)\dot+P_G(f),\quad
  X_1=P_{(A,B+E)}(f,f).
\]
The original \(F,G\) chart is full on the **whole** dyadic period \((a,2a]\), by the exact independent parity law. The generic nonzero-determinant equal-profile change gives the displayed \(X_0\) identity, not a fixed-place similarity of the two integer rows. The independent padding also gives a full larger envelope for \(X_1\). Absorption by the actual fair bit gives
\[
               X_1\dot+ I(E)=X_0\dot+I(E).
\]
Indeed the translated vector is \((A,B)+(0,E)\) on the same actor, and \(f\le1\). This equality with a free pad does not license canceling that pad on \(X_1\) itself.

Set \(U=(B+E)-A=E-2G\); the generic change \((A,B+E)\mapsto(A,U)\) is unimodular and the actual parities of \(A,U\) are independent. Use \(\rho(\mu)=\mu\mathbf1_J(\mu)\) and the right \(u=P_E(\rho)\). The [small-gap right congruence](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e7851a783339356f2c38845abcb91414fa6e11/research/foundations-rebuild/print/ordered-prime-costs-and-a-compensator-for-the-cut.tex#L643-L702) replaces \(P_U(\rho)\) on the **right** by \(u\), since \(U\equiv E\bmod2\) and both marginals are uniform at the required depth. On the true common full \((A,U)\) chart, the generic and fixed-reduced products of \(X_1\) and the original right \(P_U(\rho)\) both equal \(D=\int_J1\,d\mu\), by the same-profile product. Thus the ordered sandwich gives \(\beta_2(X_1,u)=D\) exactly. This uses actual right equality, not equality inferred merely from matching first reductions.

For \(\mathcal T(x)=(\log2)\beta_2(x,u)\), the actual independence of the untouched \(F,G\) actors from \(E\) gives
\[
 \mathcal T(X_0\dot+I(E))=\mathcal T(I(E))=D\log2,\qquad
 H_\Lambda(X_0\dot+I(E))=H_\Lambda(X_0)
\]
for each finite \(\Lambda\). The first equality is the generic and fixed-product sandwich on the independent chart; the second uses free addition in one direction and projection to the unchanged sites in the other, not additivity of independent heights. Apply the subadditive regularization in the [moved-height inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/21c3bbefd258c2625d1e68e36c579f725acec0b5/research/foundations-rebuild/print/arithmetic-height-from-a-single-gaussian-family.tex#L565-L601) to the two left operands \(X_1,I(E)\), with no extra left shift. The prescribed right \(u\) need not be free; the appended **left** \(I(E)\) is free. Since \(\|u\|^2=(b^2-a^2)/2\), the penalty increment is \(2(\log2)\sqrt{(b^2-a^2)/2}\), and
\[
 \boxed{
 H_{\Lambda+2(\log2)\sqrt{(b^2-a^2)/2}}(X_1)\ \ge\
                 H_\Lambda(X_0)+D\log2 .
 }
\]
It holds at all finite \(\Lambda\) for the stated actual inputs. The ideal change of a *pair* of coefficient-one prices when Gaussian width is multiplied by \(\sqrt2\) is \(2D\log\sqrt2=D\log2\). Thus this specific parity-repair route cannot derive the desired upper by claiming a cheaper or free increment; it must account for the whole toll. This is not a statement that these heights add independently or that the resulting single retained row has a matching incremental upper bound.

Even a matching **upper** for this paired toll, combined only with the present refund of a leading Gaussian charge, would not close a scalar doubling recurrence. If the child's excess price is \(E_m\), joint subadditivity supplies \(2E_m\); subtracting just the other leading term leaves a bound of the form \(E_{m+1}\le2E_m+O(1)\). A bounded-remainder proof also needs a mechanism that retains or refunds the actual other remainder, or a different contractive recurrence.

For the whole period the first reductions make the failed cancellation particularly visible: \(X_0\) reads the independent original parities \(P=F\bmod2,Q=G\bmod2\), while \(X_1\) reads \((P+Q\bmod2,E)\). The common bit is \(P+Q\bmod2\), but the other independent bit is different. Their fixed reduction distance squared is \(2\log2\). Generic absorption with \(I(E)\) holds exactly, yet its chosen free opposite need not split the repaired output.

## A separate primitive-row check

For the literal row \(A_N=(1,\ldots,1)\), \(A_N\mathbb Z^N=\mathbb Z\), the primitive kernel has basis \(e_i-e_N\) and covolume \(\sqrt N\), and the real least section is \(m\mapsto(m/N)\mathbf1\). The orthogonal projection of the integer lattice has this fine step; the primitive intersection of the integer lattice with the orthogonal line is instead \(\mathbb Z\mathbf1\), whose literal sum image is \(N\mathbb Z\). At even \(N\) substituting the latter loses \(v_2(N)\) raw dyadic digits. A coordinate section keeps literal integral reads but costs \(\sqrt N\) relative to the real minimum.

The [sharp arithmetic map inequality](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/388cebf6b631ce68d2bef1420c24471a63218950/research/foundations-rebuild/print/one-arithmetic-determinant-over-all-number-fields.tex#L1905-L1944) does give the archimedean rank-one debit \(\frac12\log N\) for that genuine primitive presentation with its actual local images. What is missing is a compatible identification of the original **digit-flag** sections and their defining height scales with those spaces; the fixed row determinant alone is not that identification. The raw defect at fixed \(N\) is not asserted to remain positive under factorial normalization.

For the literal parity-filling map on the three named inputs \(F,G,E\), the coefficient matrix \(\left(\begin{smallmatrix}1&1&0\\1&-1&1\end{smallmatrix}\right)\) has primitive image (maximal minors \(-2,1,1\)) and unit-metric row volume \(\sqrt6\). There is no integral image index to reduce that volume to \(2\). A unit-metric linearization that simply charges the full row volume has geometric debit \(\frac12\log6\), not \(\log2\); shrinking the parity axis changes the metric. This is neither a lower bound of \(\frac12\log6\) for the actual arithmetic height, nor a claim that the arithmetic toll above is attained.

Both checks matter for the independent Bernoulli approximation of a broad rational Gaussian. They leave the desired coefficient-one upper on the exact retained row open; no new Gaussian price has been assumed or proved here.
