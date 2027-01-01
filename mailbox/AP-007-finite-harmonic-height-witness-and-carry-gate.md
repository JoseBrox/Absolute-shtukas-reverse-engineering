# AP-007 · A finite coefficient-one height witness and its carry gate

This is a finite test for the imported upper-height side of [the common-tuple prime-sum](../research/foundations-rebuild/the-local-lattice-pairing-and-a-prime-sum-inequality.md). It uses the primitive source disc law in the stated harmonic configuration, not the global height theorem (13.5). It does not construct the required cofinal family on the original project chart.

## Actual four-mark fibres

Work in the stated source filtration cone over a number field with the required integral $i$, $i^2=-1$. On one specified original **uniform** finite pattern $E$, take four actual deterministic integer-valued readings $Z_v$ at $0,\infty,1,-1$. Their information points are $I(Z_v)$. Choose one of the source’s height-zero opposites $O$ of $I(E)$ that splits the $E$-families as in [the source centering argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/StepHeight.lean#L84-L119). It need not be a function of $E$. Retain that same opposite rather than choosing an independent one at each evaluation. For $r\ge0$, use the actual centered data $rI(Z_v)\dotplus(r/2)O$. Since $\langle I(Z_v),I(E)\rangle=\|I(Z_v)\|^2=H(Z_v)$, and $O$ has the negative of that pairing, the squared norm of **each** centered datum is exactly $r^2H(E)/4$. The readings need not be uniform. The original points and opposite have height at most zero, and height subadditivity gives a zero upper bound on the four data.

Let $h$ be the actual saturated fibre at $i$ of these data in arithmetic unit $\omega>0$: scale the four input points by $\omega$ and divide the fibre by $\omega$. With $z_E=H(E)/2$, the sharper radius bound in the [four-point disc proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/QuadrantDiscs.lean#L245-L256) gives, for $N\ge2$,
\[
 \operatorname{ht}(h)\le
 \omega r^2(\log 2)\,z_E
 +\omega r^2z_E\log(1+2/N)
 +\tfrac{\omega}{2}\log(1+N)\|h\|^2 .
\]
This is a statement about all Lipschitz heights of the actual fibre. Its real metric and its normalized variance are not fitted to the desired stack. The first coefficient is the full-support harmonic tent area $\omega r^2\log 2$. For the source tent truncated to $\mu\le1$, the support is complete when $r\le1/2$; the disc inequality itself does not need this restriction. If the original ordered marks have nonharmonic cross-ratio (as in the CP109-G3 example), this particular four-mark estimate does not identify their fibre; passing to a compositum preserves the cross-ratio.

## A checkable finite stack certificate

Write $z=ny$, $y\ge2$, and use the same $m,\ell,S,q$ as in the target cost estimate, with $\ell\le2(q-1)nS$. Suppose a finite bracketing of actual fibres $h_j$ on the retained marked input has the following explicitly testable properties:
\[
 \sum_j\omega_j r_j^2\log 2\le m\ell,\quad
 z_{E_j}\le z+\Delta,\quad
 \sum_j\omega_j\|h_j\|^2\le A_0mSn^2,\quad
 \Delta\le Bn\log y .
\]
Also certify its distance to the actual target stack $\tau$ in the same anchored cone, e.g.
\[
 d\big(\mathop{\dotplus}\nolimits_j h_j,\tau\big)
       \le \sqrt{mz}\,y^{-2}\exp(-c\, y^\theta).
\]
No means or local optima are substituted for $\tau$. If its actual right-place moves remain the prescribed ones, their contact error is at most the sum of their norms times this distance (use the corresponding place weights when the charges are weighted) by left Lipschitz continuity of the pairing.

Set $N=y$. Subadditivity of the height for the stated bracketing and the finite disc inequality give cost at most $mz\ell$ plus
\[
 m\ell\Delta+\frac{2m\ell(z+\Delta)}{y\log2}
       +\frac{A_0}{2}mSn^2\log(1+y).
\]
It is at most $mz\ell+C_{\rm err}mSn^2\log y$, where
\[
 C_{\rm err}=2(q-1)\!\left[B(1+1/\log2)+2/(\log2)^2\right]+A_0 .
\]
Here we used $2/y\le1$, $\log y\ge\log2$, and $\log(1+y)\le2\log y$. Adding the height Lipschitz parameter times the certified distance gives the corresponding coefficient-one near-height inequality. This is a finite sufficient witness test for the Lipschitz heights of the actual fibre; it does not exhibit a finite-stage determinant representative or assert that the source’s full stack admits such witnesses on a different carrier. A fixed multiplicative loss on $mz\ell$ is not part of this error at the growing source scales.

## The carry test rules out an attractive shortcut

For the single actual harmonic fibre, [mass additivity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/FamilyFibre.lean#L77-L79) and the [opposite shift calculation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tree/StepHeight.lean#L95-L109) give its original-information pairing
\[
 \langle h,I(E)\rangle
       =r\left(\sum_v H(Z_v)-2H(E)\right).
\]
The pairing with the chosen opposite is the negative of this number. For balanced modular reads $X,Y,X+Y,X-Y\bmod M$ on a uniform pair of size $M^2$, this is zero. Any bracketing of such blocks sharing the **same** $E$ and splitting opposite has zero information pairing: superadditivity against both opposite points and their opposite inequality force equality. This conclusion need not hold for different opposites with no common splitting law.

On the same pattern, if the actual full-norm original stack factors through $E$, then [the original digit-information pairing](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/DigitPoint/Basic.lean#L275-L292) is its profile mass; for $m$ copies of $n$ normalized windows it is $mn\log q$. Hence the distance from any of the balanced modular witnesses is at least $mn\log q/\sqrt{H(E)}$. If the explicit entropy budget $H(E)\le2mz$ is imposed, this is at least $\sqrt{mz}\log q/(\sqrt2\,y)$, larger than the needed exponential-scale error as $y$ grows. A house bound alone is not that entropy budget, and adding unused random symbols to $E$ is not a free operation.

For the literal independent integer lifts $X,Y\in\{0,\ldots,M-1\}$ the marks $X\pm Y$ are raw integer readings, not reduced ones. Triangular fibre counts give the corrected mass
\[
 \frac{4r}{M^2}\sum_{j=1}^{M-1} j\log(M/j)>0\qquad(M>1).
\]
It tends to $r$; the Riemann sum error is at most $8r/(eM)$, since the total variation of $x\log(1/x)$ on $[0,1]$ is $2/e$. Thus the raw carry escapes the zero-mass obstruction without losing the exact four-node variance calibration. It does not give the quantitative distance to the whole stack by itself.

Two separate controls delimit any proposed transfer. Equal displayed column Gram and prescribed finite raw residue tests do not determine primitive height: for even $s$ divisible by the test modulus $M$, $(1+s^2)I_2$ and the integer rotation factor with columns $(1-s^2,2s),(-2s,1-s^2)$ have the same displayed Gram and reduction, but in the inherited identity metric their primitive first-column covolumes are $1$ and $1+s^2$. This is not a claim about simultaneous mixed products against additional named axes or all cofinal auxiliary primes. And the source's own information marks $I(X),I(Y),I(X+Y),I(X,Y)$ need not have one Euclidean Gram. The carry bit bounds the squared distance between the sum information and its least-residue information by $\log2$. The sum residue is independent of each coordinate. Writing $H=\log M$, the formal Gram-null vector $I(X,Y)-I(X)-I(Y)$ pairs with $I(X+Y)$ by at least $H-2\sqrt{H\log2}>0$ for $M>16$. This is an obstruction to a simultaneous Euclidean realization of those specific products, not to the source cone proof or to a separately specified physical comparison.

The missing step is to realize the above trace, carry, and distance conditions on a cofinal family of the intended named input with its inherited real pairing and the charged prime maps intact. The four-mark disc theorem and the original source upper height are not equivalent by notation.
