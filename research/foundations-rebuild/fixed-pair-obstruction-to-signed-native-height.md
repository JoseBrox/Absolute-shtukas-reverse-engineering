# A fixed raw pairing cannot carry the signed multiplier

This is a no-go result for one proposed native height architecture, not for place-dependent chart sections or the source Witt construction. It also gives a positive common-actor contact test on actual named CP397 marks.

## The fixed-pair obstruction

Work in one fixed source over \(\mathbf Q\) or \(\mathbf Q(i)\), with vector pair \(y,x\), and write \(I=\langle y,x\rangle\) for the generic pairing. Write \(\overline\beta_p\) for the local pairing at a rational prime \(p\) averaged over its places with the normalized log-norm weights divided by \(\log p\), where \(p\) is unramified. Suppose one proposed pole contact is negative: \(\beta_{\mathfrak p_0}(y,x)\le-\sigma\) with \(\sigma>0\). The source local lower bound by the generic pairing gives \(I\le-\sigma\). Suppose the same fixed pair has \(\overline\beta_p(y,x)=0\) at infinitely many good odd rational primes. More generally the lower bound \(\overline\beta_p\ge-\epsilon\sigma\) for fixed \(0\le\epsilon<1\) suffices.

For a finite set of those good primes take the actual squarefree rational divisor \(u=\prod p\) and put \(\nu=\log u\). Each local exponent above a selected prime is one, and their normalized weights sum to \(\log p\). Therefore the divisor-pairing **excess** on this same pair is at least \((1-\epsilon)\sigma\nu\). This is one use of the divisor theorem. Repeating powers of one old prime would not prove it: a repeated exponent changes the right input.

Suppose that, for all \(\Lambda\ge0\), the actual source envelopes satisfy
\[
  H_\Lambda(y)\le D_y+\Lambda R_y,\qquad
  H_\Lambda(x)\le D_x+\Lambda R_x .
\]
Use the source excess theorem at \(\Lambda=2\nu\|x\|\) to get
\[
 (1-\epsilon)\sigma
 \le {D_y\over\nu}+2\|x\|R_y+
       \|y\|\sqrt{2D_x/\nu+4\|x\|R_x}.
\]
Take arbitrarily large finite good-prime sets for this **fixed** pair. Then
\[
 (1-\epsilon)\sigma
 \le 2\|x\|R_y+2\|y\|\sqrt{\|x\|R_x}.
\]
In particular no such pair with a genuine negative pole and vanishing good-prime contact has finite exact ordinary height on both sides. If the intended order \(\sigma\) is of order \(N\) and both norms are of order \(\sqrt N\), both relative radii cannot tend to zero. The order of limits is important: first let the good divisor grow for a fixed pair and fixed finite height allowances, only then let the external format \(N\) grow.

This excludes encoding the literal signed chart by **one** raw source pairing with the specified uncharged good places. It does not exclude taking a difference of two excesses, or retaining a labelled local choice and accounting for its real price. Nor does it replace the source's jet proof.

## What one common actual right actor can do

Let \(U,V\) be the original CP397 signed plane. Its two literal tags decode the coordinates integrally; the four marks \(U,V,U+V,cU+aV\) give the literal rows \((1,0),(0,1),(1,1),(c,a)\) for a primitive positive triple \(a+b=c\). The ordered \(2\times2\) determinants against the last row are \(a,-c,-b\); valuations retain the three branch orders, but the minus signs do not create a negative denominator height.

Use the actual independently repeated original factors to pack \(K,X\) as ordinary digits in base \(P_0=7\cdot11\cdot19\cdot23\). At each of these tested primes the joint low and high packets give independent uniform residues modulo \(p^{2H}\), by the stated CRT finite law. The **same** literal right actor is \(G=cK+aX\) at all places. The three left marks are \(F_i=K,X,K+X\). Fix \(t\ge1\), \(1<q\le7\), and one profile of weight one on the first \(H\) digits throughout \((t,qt]\). Denote its actual unboxed point on \(G\) by \(y\). It has squared norm \(H\log q\) by the full norm on one prime-period envelope. This does not pretend the three full \(p\)-period profiles are one profile.

For an old prime \(p\), let \(r=\min(H,v_p(d_i))\), \(d_i=a,c,b\) for the corresponding branch. Use a primitive integral complementary row to \(F_i\), and express \(G\) as the unit multiple of \(F_i\) plus the determinant multiple of that row when \(r>0\). The unit correction is a permitted generic rechart in the source; it is not asserted to preserve a native real shortest lift. After it, the first \(r\) digits agree with the literal least \(F_i\) box. The source right-prefix replacement and staircase condition give the same ambient right class for those digits; monotonicity on the full profile of this same \(G\) gives a positive contact lower bound \(r\log q\) against the free information of the low \(F_i\) box. **Intermediate equality is not asserted.**

More explicitly one can select, at each old prime, its literal branch \(i(p)\) and prefix \(r_p\) and use the single free information probe
\[
 v=\mathcal I((F_{i(p)}\bmod p^{r_p})_p)
\]
on the same low packet. Under the literal independent CRT sampling, the other components at a fixed prime are independent of its \(G\) residue and contribute no left generic or reduced cross term. The source pairing addition inequality keeps the lower bound \(r_p\log q\). Independent primitive high noise gives \(\langle y,v\rangle=0\) in the generic cone. Thus one squarefree divisor charges the **positive** height floor
\[
 H_\Lambda(y)\ \ge\ \log q\,\sum_p r_p\log p,\qquad
 \Lambda\ge2\left(\sum_{p:r_p>0}\log p\right)
                    \sqrt{\sum_p r_p\log p}.
\]
This is one labelled free probe with the true CRT information norm, not a sum of independent height inequalities. No upper price or signed pole subtraction follows. It uses the original four-prime packet only, not arbitrary abc prime supports. Using larger common depth everywhere would require a larger true CRT sample; heterogeneous finite caps alone do not ensure one common full source profile.

The positive contact and the fixed-pair no-go identify a precise design constraint: a native construction has to retain the selected chart or a genuinely signed comparison with a justified common baseline. It cannot encode the multiplier simply as one fixed Busemann pairing. Independent proof/source checks; no new Lean compilation.

Exact pins: [one divisor and normalized weights](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L66-L87), [the actual excess bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/DigitHeight/DivisorPairing.lean#L180-L211), [local generic/reduced comparison](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FiltrationCone/LocalPairing.lean#L14-L20), [same-actor monotonicity and right replacement](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L111-L228), and the [actual original two-tag decoder](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1b632c8b/computations/support/cp397-growing-graph-pairing.js#L6-L18).
