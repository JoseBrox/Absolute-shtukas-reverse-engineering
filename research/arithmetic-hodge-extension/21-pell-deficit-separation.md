# AHE36 — An explicit strict-deficit Pell cusp family with a fixed-logarithm lower bound

CP-H07 / H-005. Dependencies: AHE5, AHE14, AHE19, AHE34–35. This is a genuine new restricted full-minimum estimate **inside** the conductor-deficit domain. It does not assert that every member meets the additional shallow-deficit hypothesis in the lower-bound theorem.

## 1. Infinite strict-deficit families, high and low dyadic

Put \(\epsilon=3+2\sqrt2\), and define positive integers \(X_n,Y_n\) by
\[
X_n+Y_n\sqrt2=\epsilon^n,\qquad X_n^2-2Y_n^2=1.
\]
Use the primitive Frey triple
\[
L=1,\quad R=2Y_n^2,\quad H=X_n^2=L+R,\qquad
(a,b,c)=(-1,-R,-H).
\]
Here \(X_n\) is odd, \(Y_n\) even, and \(\gcd(X_n,Y_n)=1\). Introduce the power part \(Z_n=X_nY_n/\operatorname{rad}(X_nY_n)\). The two index sequences are
\[
n=105\cdot 2^j\ (j\ge1),\qquad n=105\cdot3^j\ (j\ge0).
\]
The first has high dyadic valuation \(k=v_2(R)=3+2v_2(n)\ge5\); the second has exactly \(k=3\). We claim
\[
Z_n\ge403n
\]
on both sequences.

Here are the divisibility details. Write \(\epsilon^m=X_m+Y_m\sqrt2\). The odd-prime lifting law for \(Y\) is \(v_p(Y_{m l})=v_p(Y_m)+v_p(l)\) whenever \(p\) is odd and divides \(Y_m\). It follows by applying binomial lifting to \((\epsilon^{2m})^l-1\) at primes of \(\mathbf Q(\sqrt2)\) above \(p\) (the extension is unramified at odd primes and \(\epsilon\) and \(2\sqrt2\) are units there). The corresponding law for \(X\) uses \(\epsilon^{2m}+1\) and odd \(l\) when \(p\mid X_m\). The relation \(Y_{2m}=2X_mY_m\), with \(X_m\) odd, and the expansion for odd powers give \(v_2(Y_n)=1+v_2(n)\). Indeed the term linear in \(Y_m\) is an odd multiple of \(Y_m\) for an odd power, and the higher terms have larger 2-valuation.

The exact seeds are \(Y_2=12,\ X_1=3,\ Y_3=70,\ Y_7=80782,\ Y_{15}=107578520350\). Thus the powers at 2,3,5,7 in \(Z_n\) contribute at least \(n\), using \(Y_2\) for even \(n\) and \(X_1\) for odd \(n\) at 3. In addition \(13^2\mid Y_7,\ 31^2\mid Y_{15}\), so \(13\cdot31=403\) contributes an extra factor. These are exact local arguments, not a prime-distribution premise or an assumption about the radical of a Pell number. The checker verifies the seeds and several indices in each sequence.

Let \(t=1/H\), \(K=K(t)\), \(K_c=K(1-t)\) in the squared-modulus convention of AHE14. For high \(k\) the actual rational conductor is \(N=\operatorname{rad}(XY)\), where \(X=X_n,Y=Y_n,Z=Z_n\). The real norm and height in AHE5 give \(e^{2h_F}=H/(16KK_c)\). Since \(16KK_c\sim8\pi n\log\epsilon\) and \(Y/X\to1/\sqrt2\),
\[
\limsup\frac{N}{e^{2h_F}}\le\frac{8\pi\log\epsilon}{403\sqrt2}<1.
\]
So the whole sufficiently large high-dyadic sequence is in the actual **strict** rational deficit domain \(\log N<2h_F\). For the low-dyadic sequence choose the single reference field of AHE34 with \(a_0=15,\ b_0=8\) modulo 16. Here \(R_{\rm odd}=\operatorname{rad}(XY)/2\) and \(e^{2h_F}=H/(4KK_c\,2^{5/3})\). Thus
\[
\limsup\frac{R_{\rm odd}}{e^{2h_F}}\le
\frac{2^{5/3}\pi\log\epsilon}{403\sqrt2}<1.
\]
In particular the normalized stable conductor degree is also strictly deficient. This last assertion is **before** adding the fixed field-discriminant charge; we do not claim a strict charge-inclusive deficit from this computation. All field costs are bounded by AHE34, not set to zero.

Both families have growing odd support: for the first, the doubling identity introduces the odd factor \(X_n>1\), coprime to \(Y_n\), at every step. For the second, \(Y_{3n}=Y_n(3+8Y_n^2)\); \(Y_n\) for these odd indices is prime to 3, so the new factor is coprime to \(Y_n\). Previous new factors persist in \(Y\). The two families are not bounded-support S-unit examples.

## 2. AHE19 with fixed algebraic logarithms instead of the growing support

On the high-dyadic sequence, the full actual splitting grid of AHE14 simplifies. The three effective radicals are \(d_L=1,\ d_R=4\operatorname{rad}(Y),\ d_H=\operatorname{rad}(X)\). Their product is \(M=4N\). Since \(d_R,d_H\) are coprime, the conditions on the integral shadow numerator \(u\) are exactly
\[
u=H-Mj,\qquad j\in\mathbf Z .
\]
This is the actual lattice progression, not merely a necessary shadow-denominator bound. Interior lifts satisfy \(0<j<H/M\), and AHE19 (or AHE14) bounds all exterior lifts by \(S_{\rm lift}>1\). In the following \(S=e^{s(U_{E/\mathbf Q})}\) is the minimum over the entire progression.

Set \(\ell_n=2n\log\epsilon+\log4\). Since
\[
R=(\epsilon^n-\epsilon^{-n})^2/4,\qquad
M/H=4(Y/X)/Z=2\sqrt2/Z+O(1/(HZ)),
\]
we have \(\log(16R)=\ell_n+O(H^{-1})\) and \(j/Z=O(1)\). The convergent complementary elliptic-integral expansions used in AHE19 therefore yield
\[
4KK_c/\pi=\ell_n(1+O(H^{-1})),\qquad
f(t)=\ell_n^{-1}+O(H^{-1}),\qquad
u/H=1-2\sqrt2 j/Z+O(H^{-1}).
\]
For every interior lift define
\[
\Lambda=(Z-2\sqrt2 j)(2n\log\epsilon+\log4)-Z .
\]
It is nonzero: a zero would make the real logarithm of the positive algebraic number \(4\epsilon^{2n}>1\) a nonzero algebraic number (the coefficient \(Z-2\sqrt2 j\) is nonzero), contrary to Hermite–Lindemann. Its constant and two logarithmic coefficients are algebraic integers in the **fixed quadratic field** \(\mathbf Q(\sqrt2)\), with multiplicative heights \(O(nZ)\). In particular no primes dividing the Pell gaps enter the logarithm list. The classical inhomogeneous linear-forms theorem, Baker–Stewart, §2 p.154 (as used in AHE19/24), gives absolute effective constants \(c>0,C>0\) such that
\[
|\Lambda|\ge c(nZ)^{-C}.
\]
It is essential to allow the algebraic constant term; a homogeneous linear form in two logarithms would not justify this step.

With \(S_{\rm lift}=(4KK_c/\pi)|f(t)-u/H|\), the preceding expansions give
\[
|\Lambda|/Z\le C_1(S_{\rm lift}+n/H).
\]
Therefore, after adjusting absolute constants, **the full actual minimum** obeys
\[
\boxed{S\ \ge\ c_2\,n^{-C}Z^{-(C+1)}-C_3 n/H.}
\]
The exterior-lift case obeys the same inequality by shrinking \(c_2\) if necessary. This argument imposes no upper bound on the shadow denominator and no fixed-support hypothesis.

Here is the quantitative scope. Whenever \(Z\le H^\theta\) for fixed \((C+1)\theta<1\), the negative error is absorbed for large \(H\), and \(S\ge c_\eta H^{-\eta}\) for any \((C+1)\theta<\eta<1\). Thus it gives a fixed \(\delta<2\) lower-size exponent on that subdomain, since \(h_F=\tfrac12\log H+O(\log\log H)\). If \(Z\) is bounded by a fixed power of \(\log H\), then \(s\ge-O(\log\log H)\). More generally if \(\log Z=o(\log H)\) along a sequence, then \(s\ge-o(h_F)\) along it. With \(D=2h_F-\log N>0\), the exact relation is
\[
D=\log Z-\log n+O(1).
\]
In the range where the negative error is absorbed, the estimate can equivalently be written
\[
s\ge -(C+1)D-O(\log(2+h_F)).
\]
This is separation on a strict-deficit family, with a specified shallow-deficit condition, not an all-family height bound. The proof of an infinite strict-deficit sequence did **not** prove that the additional upper bound on \(Z\) holds infinitely often, much less always. Proving a sufficiently small upper bound on \(Z\), or removing that hypothesis from the separation argument, remains open. Also this particular fixed-logarithm reduction uses \(H=X^2,R=H-1\); it does not apply to arbitrary cusps or compact shapes.

On the low-dyadic sequence the AHE35 band in the one fixed reference field instead gives the exact order
\[
s=\log n-\log Z+O(1),
\]
using \(\log R_{\rm odd}-2h_F=\log n-\log Z+O(1)\). This is an explicit instance of the low-dyadic arithmetic barrier in a truly deficient family. It must not be discarded to promote the high-dyadic separation result.

## References and checks

Use AHE5/14/19 for the metric, grid and complementary-integral expansions. Baker–Stewart, *Further aspects of transcendence theory*, Astérisque 41–42 (1977), §2 p.154, https://www.numdam.org/article/AST_1977__41-42__153_0.pdf: the inhomogeneous bound with algebraic coefficients, here applied with just two fixed bases of degree at most two. The Pell recursions, prime-power certificates and conductor comparisons above are unconditional; no lower bound for a conductor is assumed. The exact companion checker does not estimate the unfactored part of \(Z_n\).
