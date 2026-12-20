# Opposite bit cuts in the corrected quarter comparison

**Status.** A corrected quarter comparison on the original bits needs a nonzero splitting defect for each literal opposite cut. The numerical bound uses AP-006.1; the finite module identities do not. No reconstruction of the original quarter mark is claimed. Source: [AP-006.1 at `d76ef319`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d76ef3192c25dd83bd8bad417481da89f4ee51aa/research/intrinsic-comparison/information-and-the-quarter-pairing.md), [CP123-B common bit atlas](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d76ef3192c25dd83bd8bad417481da89f4ee51aa/research/intrinsic-comparison/common-bit-atlas.md), and the [CP112-X modular convolution rule](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d76ef3192c25dd83bd8bad417481da89f4ee51aa/research/intrinsic-comparison/alphabet-obstruction.md).

## 1. Fixed labels and finite identity

Use the original actual quarter U reading i=k=1 and the original bit cuts i,k, carried in the same primitive coordinate basis. Let A,B be their finite real score profiles and D=A+B be the actual bit-pair sum profile on that basis. The symbol A⁻ denotes the opposite profile, obtained by negating those *same scores on that basis*. In a gap at a, the A-cut and the A⁻-cut at −a are actual complementary summands. A⁻ is not an abstract flag fitted to a chosen Gaussian covariance. Define B⁻ similarly.

Work over Q with dimension normalized by rank N, or over R_e=Z/p^e with composition length normalized by Ne, and always take literal submodule intersections. This dimension is modular. Denote by c(X,Y) the covariance of the two-flag rank coupling. For a finite score flag F (eventually the positive U flag), define
\[
  \delta_A(t,a)=d(F^t)-d(F^t\cap A^a)-d(F^t\cap(A^a)^c).
\]
Here complement means the other summand from the fixed literal bit basis. The two intersected summands have zero intersection, so the defect is nonnegative. It is also the normalized rank/length of the image of F^t under projection to A^a followed by the quotient by F^t. Consequently
\[
  \delta_A(t,a)\le \min\{d(F^t),1-d(F^t),d(A^a),1-d(A^a)\}.
\]
The bound by the opposite-summand dimension uses that the two projections sum to the identity, which is zero modulo F^t.

The exact finite layer-cake identity is
\[
  S_A:=\iint \delta_A(t,a)\,dt\,da=-c(F,A)-c(F,A^-). \tag{A}
\]
The integral means the sum over gaps of the products of the two score jumps times the defect. To check it, expand both scores in upper indicators. On a gap the literal opposite-cut indicator is the complement in its own marginal. Their covariance contributions with the F-cut therefore sum to
\(d(F^t\cap A^a)+d(F^t\cap(A^a)^c)-d(F^t)\).
The bottom scores do not contribute to centered covariance.

For two flags X,Y, modular length gives the convolution inequality \(c(F,X*Y)\ge c(F,X)+c(F,Y)\): inside each F-step, the convolution of the two restrictions is contained stepwise in the restriction of the convolution. The restricted first moment of a convolution is the sum of the two first moments by the finite two-flag rectangle formula. Summing with the jumps of F proves the inequality; global first moments cancel on centering. This proof works with submodules even when a sum is not primitive.

Because A,B,D all use the same literal score basis, the identities \(B=A^-*D\) and \(A=B^-*D\) hold as flags over every R_e, not just as distributions. Hence at every finite stage
\[
  c(F,A^-)\le c(F,B)-c(F,D),\qquad
  c(F,B^-)\le c(F,A)-c(F,D).
\]
In particular, writing \(\Delta=c(F,D)-c(F,A)-c(F,B)\), the two separate necessary bounds are
\[
     S_A\ge\Delta,\qquad S_B\ge\Delta. \tag{B}
\]
There is no common three-score probability law in the argument. Each integral uses the two literal opposite cuts and the same F-step.

## 2. Consequence for the corrected quarter covariance

Use \(h=\log 2\), \(s=H_{\rm bin}(1/4)\). AP-006.1 gives \(m=c(U,A)=c(U,B)\le s-h/2\) by mutual information, and the original comparable path gives \(c(U,D)=s\). Thus in any intended limiting comparison at the chosen depth,
\[
 c(U,A^-),c(U,B^-)\le m-s\le-h/2,\qquad
 S_A,S_B\ge s-2m\ge h-s>0. \tag{C}
\]
This excludes retaining the literal reflected new Gaussian pair of covariance −m, and even the old simultaneously split scalar opposite entry −s/2, if one tries to keep that entry. It does not assert that AP-006.1 demands either such signed entry. The result requires that D be the carried actual sum on the literal bit basis and that the opposite used be the actual complementary cut, not separately selected marginals. The same reasoning applies to a merged P,Q direct sum if the corresponding literal opposites and exact sum are supplied, but is unnecessary for the bit test.

For rigorous passage from finite stages, use convergence in second moments of the stated marginals (the usual Gaussian flag regime), with weak convergence of the named two-cut couplings at the chosen depth. The unsigned and signed pair couplings satisfy covariance convergence by uniform integrability of the marginal squares. A joint limit of the two pair tables may be selected by compactness if the opposite law was not yet prescribed. Complementary ranks and (A) pass to the limit at all continuity cuts. For the unbounded layer-cake formula an absolute Fubini bound follows by using two independent copies (X,Y),(X',Y') of an individual two-score coupling: the integral of the absolute indicator-difference product is \(|X-X'||Y-Y'|\), integrable by Cauchy–Schwarz. This does not posit a common law of three flags.

If only the Gaussian marginals are known, some finite thresholds already witness (C) for each bit. In the limit each \(\delta_A(t,a)\) is bounded by \(\exp(-(t^2+a^2)/4)\): use the marginal tail bound from §1, Chernoff, and \(s,h<1\). Outside \([-6,6]^2\) the double integral is less than \((16\sqrt\pi/6)e^{-9}<1/1500\), by a union bound and \(\int_6^\infty e^{-u^2/4}du\le (2/6)e^{-9}\). Since \(h-s=\tfrac14\log(27/16)>11/86\), the integral inside the box exceeds \(1/8\); some \(\delta_A(t,a)>1/1152\) there. The same applies to B. The log bound follows from \(\log((1+x)/(1-x))>2x\) with \(x=11/43\). For the elementary tail bound use \(\sqrt\pi<2\) and \(e^3>20\) by the Taylor sum through degree 8.

If both the positive and opposite bivariate score laws with $U$ are Gaussian, a specified witness is the *zero* cut of both flags. The standard Gaussian quadrant formula, or the angle of the overlap of two half-planes for isotropic planar Gaussian input, gives
\[
\begin{aligned}
 \delta_A(0,0)
 &\ge\frac{\arcsin((s-m)/\sqrt{sh})-\arcsin(m/\sqrt{sh})}{2\pi}\\
 &\ge\frac{h-s}{2\pi\sqrt{sh}}
 >\frac1{32}.
\end{aligned}
\]
The first bound uses (C), and the second uses derivative at least one for arcsine. If \((s-m)/\sqrt{sh}>1\), covariance Cauchy–Schwarz already excludes the model; the singular endpoints otherwise follow by continuity. The last bound is exact: \(h<7/10\), \(\sqrt{sh}\le h-(h-s)/2<547/860\), and \(\pi<22/7\) give \(770/24068>1/32\). This last zero-cut claim **does** assume bivariate Gaussianity of both pairs, unlike (B) and (C). Ordinary Gaussian two-cut monotonicity on its own does not assert that either modular intersection is the reduction of a rational meet.

## 3. Exact Smith correction and direction of loss

Let U,X be primitive cut sublattices of a free \(\mathbf Z_p\) lattice L. Write \(a_j\) for the finite Smith valuations of \(U\to L/X\). The actual modular meet is the kernel of its reduction, so for every e,
\[
  \ell(U_e\cap X_e)=e\,\operatorname{rk}(U\cap X)+\sum_j\min(e,a_j). \tag{D}
\]
The natural quotient of that meet by the reduction of U∩X is the \(p^e\)-torsion of \(L/(U+X)\), by reduction of the two kernel/image short exact sequences. Thus equality for this literal pair at every depth (equivalently depth 1) holds exactly when U+X is saturated. Individual primitivity and a primitive generic intersection are not sufficient. In normalized rank N stages, the supremum over \(e\ge1\) of the normalized correction in (D) is precisely \(\#\{j:a_j>0\}/N\), attained at depth 1. Therefore negligible rank fractions of nonsaturated pivots are necessary and sufficient for uniform normalized lifting of these *named pair meets*, at fixed p. Uniformity over primes additionally requires a uniform pivot-count bound. This statement does not assert saturation of further sums or any unmarked expression.

For a literal complementary X,Xᶜ, (D) subtracts *two* nonnegative corrections from the rational normalized split deficit. In particular \(\delta_{A,e}(t,a)\) is nondecreasing in e, and the rational defect can disappear at depth one. If a sequence preserves the positive and comparable covariances at depth one for this fixed prime, any threshold forced by the foregoing depth-one bound works with at least that limiting lower bound at every larger fixed depth of the same sequence. This is a genuine necessary all-depth test and distinguishes it from merely comparing rational covariances.

## 4. Small exact control, not a reconstruction

On four physical cells (++,+−,−+,−−) use A,B scores ±1 and D=A+B. Give U the centered scores ±1 with high step \(\langle e_{++}, e_{+-}+p^k e_{-+}\rangle\). Use an equal direct sum with the interchanged two heads, keeping the bit basis and D fixed. Every U-step is primitive and the entire rational score diagram is unchanged with k (scale the two mixed-cell coordinates in their respective copies). At depth e put \(\eta=\min(e,k)/e\). Directly,
\[
 c(U,A)=c(U,B)=\eta/2,\quad c(U,D)=1,\quad
 c(U,A^-)=c(U,B^-)=-1+\eta/2,\quad c(U,D^-)=-1.
\]
Thus both weighted signed defects equal \(1-\eta=\Delta\); (B) is sharp as a finite module inequality. At k=0 the tested pair meets are primitive at every depth. At e≤k the gaps vanish despite the same rational diagram and unchanged D. This is a small signed rank control, with neither the target quarter entropy nor a native comparison of the sixteen-letter marks asserted. The [standalone exact replay](../../computations/quarter-signed-depth-comparison.js) enumerates the actual cut intersections directly in 36 cases (p=2,3,5, k=0,…,3, e=1,…,3), and checks both sharp equalities and signed inequalities without floating point.
For the related positive convolution defect at an actual fixed cut, see the [quarter and third-direction restriction test](quarter-third-direction-restriction.md).

In the [balanced-to-signed realization](balanced-tests-and-all-physical-flags.md), the common reversible discrete direction gives equality in the opposite covariance bound and a pointwise positive defect. The inequalities here still apply without that additional direction.
