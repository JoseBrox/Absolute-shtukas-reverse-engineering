# A radius-12 line guard and an actual compact prime-power readout for χ₄

**Status.** For the nontrivial Artin factor of Q(i), independently certify the complete critical-strip divisor through \(|\Im s|\le145/8\): four distinct simple positive critical-line zeros and their conjugates. This closes the radius-12 guard at the first positive ordinate, and an independently evaluated compact prime-power statistic through norm 106,697 gives order 1 from this guard and the target bracket. This is a finite benchmark of the shared Euler-data transfer, not a new Dirichlet GRH verification range beyond [Platt](https://arxiv.org/abs/1305.3087), whose zero tables and code are not used; no global Artin, GRH or Beal conclusion.

## 1. Guard without imported zero tables

Use the fixed Q(i) Frobenius law \(\chi_4(n)\) and the archimedean completion established in the previous first-line certificate. Put \(z=s-1/2\),
\[
 F(z)=\tfrac14\Lambda(1/2+z,\chi_4)=
 \int_0^\infty W(x)\cosh(zx)\,dx,\qquad
 W(x)= e^{3x/2}\sum_{n\ge1} n\chi_4(n)e^{-\pi n^2e^{2x}/4}.
\]
The earlier Poisson computation gives the exact completion and gamma factors for this same local Euler system. Evenness and conjugation give \(F(-z)=F(z)\), \(F(\bar z)=\overline{F(z)}\). The simple gamma factor does not create or remove any zeros in the closed critical strip.

The checker constructs a rational even polynomial \(P(z)\) with
\[
 \left|F(z)-P(z)\right|<10^{-11}
 \qquad(|\Re z|\le3/2,\ |\Im z|\le20).
\tag{1}
\]
Here is the analytic error accounting, independent of its integer-arithmetic operations.

* Split \(x\in[0,2]\) into 128 intervals, each of width \(1/64\), using the 16 equally spaced rational Lagrange quadrature nodes and weights on each. Their total absolute weight on the unit interval is below 9. On \(|\xi-x_0|\le1/4\) about any panel midpoint, \(\Re(e^{2\xi})>1/2\) by \(e^{1/2}<7/4,\ \cos(1/2)\ge7/8\). The absolute theta sum is bounded by \(\sum_{n\ge1}ne^{-3n^2/8}<4\): use \(n^2\ge2n-1,\ e^{3/8}<2,\ e^{-3/4}<1/2\). Thus \(|W(\xi)\cosh(z\xi)|<4\cdot3^{13}\) throughout the Cauchy disk, from \(e^{(3/2)\Re \xi}\le e^{27/8}<3^4\) and \(|\cosh(z\xi)|\le e^{67/8}<3^9\). The remainder after degree 15 on the panel is at most \(4\cdot3^{13}(1/32)^{16}/(1-1/32)\); multiply by 2 times one plus the absolute unit weight to bound the total quadrature error.
* For the discarded \(x=2+r\ge2\), the integrand is bounded by \(3^6(3/8)^{37}e^{-72r}\), using the first alternating theta-term upper bound, \(e^4>50\), and \(e^{2r}\ge1+2r\). At every retained quadrature node, sum the signed \(n=1,3,5,7\) terms and enclose the remainder by the next positive \(n=9\) term. Convert the chosen rational center into polynomial terms of \(\cosh\) through degree 190; since the argument has modulus at most 42, its tail is below \(2\cdot42^{192}/192!\). Bound the error of replacing \(W\) by its node center directly with \(|\cosh(zx)|\le27\), not by the sum of absolute Taylor coefficients. Coefficient rounding is separately bounded in the basis \((z/25)^{2j}\), where \(|z/25|<1\). Together the directed-integer checker verifies (1).

**Exact contour count.** Use the counterclockwise rectangle \(|\Re z|\le1/2,\ |\Im z|\le145/8\). On the larger box in (1), \(|P|<3\): indeed \(W(x)e^{3x/2}\le\exp(-3/4+3x/2-3x^2/2)<1\) on \([0,2]\), and the previous tail and (1) suffice. Unit disks around points of the small contour are inside the larger box. Compute the local Taylor coefficients of \(P\) through degree 11 rigorously by interval Horner. A forward arc of length \(h\) based at \(z_0\) then has the remaining polynomial Taylor tail at most \(3h^{12}/(1-h)\), by Cauchy. The checker uses at most \(h=1/8\) and halves it if needed. It encloses the \(F\)-arc in an open disk centered at the rational representative of \(P(z_0)\), with radius smaller than the center's modulus. It verifies the adjacent polygon endpoint is also in this disk, so the exact rational polygon computes the winding of \(F\) without approximating argument branches. The 620 certified segments give winding 8. Four disjoint opposite-real-sign brackets for \(F(i\tau)\) give at least one critical-line zero in each of
\[
 (6.020,6.022),\quad (10.2,10.3),\quad (12.9,13.0),\quad (16.3,16.4).
\]
By conjugation these supply all eight zeros with multiplicity from the argument principle. Thus all are simple, no off-line zero is possible in the rectangle, and neither its horizontal nor vertical boundary contains a zero. The root tune \(t=6021/1000\) has \(|\tau-t|<1/1000,\ |t|+12<145/8\); every other guard ordinate has distance \(>1\) from \(t\). This is the previously missing actual radius-12 hypothesis. The contour count, not the signs alone, is essential.

## 2. A small arithmetic observation that actually reads the order

Use the same normalized Alpöge band \(\varphi=\psi/(21\log6)\) on \([-\log96,0]\) and its transform \(J\). The normalization is obtained by the earlier distribution kernel identity:
\[
 J(s)=\frac{24}{21\log6}\,\frac{e^{s\log2}+e^{s\log3}-2}{s}
 \prod_{a\in(1,2,3,-1,-1)}
 \frac{e^{s\log2}-e^{a\log2}}{s-a}.
\tag{2}
\]
The Mellin values at the removable arguments are interpreted by continuity. The coefficient is the **full** prime-power \(\chi_4(p)^j\log p\), including zero at 2; pre-twist by \((p^j)^{-it}\) as in the general theorem. Let \(X_t(u)\) denote that theorem's observable. In place of its long worst-case averaging budget, use only the translates
\[
 T_{a,b}=64 (81/64)^a(289/256)^b,\quad
 C=\sum_{a,b=0}^8 2^{-16}\binom8a\binom8b\,X_t(\log T_{a,b}).
\tag{3}
\]
This is a nonnegative compact averaging measure, not an interpolation of zero positions. Its transfer on \(e^{zu}\) is
\[
 G(z)=e^{z\log64}\prod_{i=1}^2\left((1+e^{zh_i})/2\right)^8,
 \quad h_1=2\log(9/8),\quad h_2=2\log(17/16).
\]
The second width damps the first width's initial high-frequency alias. No rational primes larger than \(96\max T_{a,b}\), or prime powers of larger norm, are used.

Shift the Mellin contour to \(\Re s=-3/4\) in the unshifted L-variable, exactly as in the general Artin expansion. The shifted zeta integral has no pole on the two critical-strip boundaries, and \(L(s,\chi_4)\) is nonzero at 0 and 1; the first trivial zero is at \(-1\), outside the shift. Horizontal integrals vanish by the classical [Lagarias–Odlyzko local zero-count and log derivative bounds, Lemmas 5.4 and 5.6](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=22) and the sixth-order transform decay. The target contribution to \(\Re C\) is \(-n A\), where \(n\) is the order at \(1/2+i\tau\) and
\[
 A=\Re[J(-1/2+i(\tau-t))G(i(\tau-t))]\in(0.36,0.38).
\]
The checker bounds \(0.37<J(-1/2)<0.38\). The phase inside the averaged integral is \((\tau-t)(u-y)\); throughout the point/prime-band support \(|u-y|<13\), so its cosine is at least \(1-(13/1000)^2/2\). This bounds A without inserting the actual root or its multiplicity in (3).

**Explicit leakage budget.**

1. There are exactly seven other signed line points known in the rectangle from §1, even if the target multiplicity is not used. More formally, one uses the non-target certificates in those disjoint brackets, which are supplied by §1. With their brackets, directed interval evaluation of (2) bounds the sum of \(|J(-1/2+i(\gamma-t))|\) by \(1/25\). All \(|G|\le1\) on the line. The proof of the guard independently gives the target's multiplicity too, but this value is not supplied to the compact readout.
2. For every other zero the shifted height \(y=\Im\rho-t\) satisfies \(|y|\ge12\). For all \(b\le0\) formula (2), written as a product of the six mass-one transforms, gives \(|J(b+iy)|\le800/|y|^6\): the five interval-factor bounds before division by \(|y|\) are \(3,10/3,27/7,3,3\) and the first factor is bounded by \(4/\log6\), with \(\log6>7/4\). For \(|\Re(\rho-1/2-it)|\le1/2\),
\[
 |G(\rho-1/2-it)|\le
 8(9/8)^4(17/16)^4\!\prod_{i=1}^2
 \big(\cos^2(yh_i/2)+\sinh^2(h_i/4)\big)^4 .
\]
The prefactor is below 17. The checker verifies that the product of the remaining factors times \(3000(4+y^2)/y^6\) is below \(1/1250\) on \(12\le|y|\le45\) by an exact interval mesh, and beyond 45 by bounding both cosines by 1. The factor \(3000\) is deliberately loose; the actual contribution uses \(800/3000\) times that bound. The positive Hecke Hadamard budget at \(2+it\), from [Lagarias–Odlyzko Lemma 5.1](https://aareyanmanzoor.github.io/assets/articles/lagarias-odlyzko.pdf#page=19), is
\[
 \sum_{\rho}\frac{1}{4+(\Im\rho-t)^2}
 \le\Re\frac{\Lambda'}{\Lambda}(2+it)<4.
\]
The conductor term is \((\log4)/2<0.7\), the Euler derivative has modulus \(<2\), and the gamma derivative's real part is \(<1.05\). For the last bound, in the real part of the digamma series at \(3/2+it/2\) the first ten terms are bounded by \(H_{10}<3\). The remaining tail is bounded by \(\sum_{k\ge11}(0.5/k^2+10/k^3)\le0.1\), and \(\log\pi>1\). Thus the remote contribution to \(|C|\) is below \(17\cdot4\cdot(1/1250)\cdot(800/3000)\).
3. On the left line the functional equation moves the Euler derivative to \(\Re s=7/4\), where it is bounded by 20. The paired gamma derivatives are bounded by \(15+2\log(2+|t+y|)\), using the digamma series with real parts \(9/8,11/8\) and one shift from \(1/8\) costing at most 8, as in the explicit general contour estimate. Including the conductor, the bound is at most \(46+2\log(2+|y|)\). The checker verifies \(J(-7/4)<1/20\); for that vertical line the transform is bounded by both \(1/20\) (positivity) and \(800/|y|^6\). Split the integral at \(|y|=5\), use \(u\ge\log64,\ 64^{-5/4}<1/180\), and \(\pi>3\). The absolute error is below
\[
 \frac{25/2+800(252/5)/(5\cdot5^5)}{3\cdot180}.
\]
Combining all three errors gives \(|\Re C+nA|<278213/3375000<0.083\). Nothing about remote off-line zeros was assumed.

**Actual finite arithmetic.** The checker exactly sieves and uses 10,262 odd prime powers through norm 106,697. For each of the 81 translates it applies the rational compact difference identity of the original Alpöge kernel, not a replacement model. If \(K_v(n)=\Phi(v/n)/v\), the sampled kernel \(\psi(\log(T/n))/n\) is
\[
 \sum_{i=0}^5 b_i[K_{2^{i+1}T}(n)+K_{3\cdot2^iT}(n)-2K_{2^iT}(n)],\qquad
 (b_i)=(-16,78,-247/2,281/4,-15,1).
\]
Below \(n=v\) the source expression is \((25/12+\log(v/n))/v\); above it is the exact quartic-tail rational expression in \(1/n\). Prefix sums of the complex Frobenius logarithmic coefficients times \(1,\log n,n^{-1},n^{-2},n^{-3},n^{-4}\) evaluate each branch efficiently. Fixed-point logarithms use the atanh series after reduction to \([1,2]\), trigonometric values use period reduction with an exact Machin interval for \(\pi\) and Taylor remainders. There is no floating-point tolerance assumption.

The certified interval for \(\Re C\) lies strictly inside
\[
 (-0.378705508382093,\ -0.378705508382090).
\]
Using \(A\in(0.36,0.38)\) and error \(<0.083\), neither order 0 nor any order \(\ge2\) is consistent with the arithmetic. Thus the finite compact statistic recovers order 1 under this **independently proved** guard, including the actual finite readout rather than merely an eventual convergence estimate. The two scripts do not import external zero information. Their separation makes clear which input is the archimedean/analytic guard, and which input is the compact set of exact labelled primes.

[Exact winding and bracket checker](../../computations/check-beta-radius12-guard.py) · [independent compact readout checker](../../computations/check-beta-compact-prime-readout.py).
