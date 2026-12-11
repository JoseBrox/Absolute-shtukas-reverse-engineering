# AP162 — Exact divisibility of the dyadic relative relation on the whole formal disk

C32 / C-033. Continue AP160 with the actual three unmodified Tate endpoints on AT-1. The higher Taylor coefficients individually lose divisibility, but there is an exact multiplicative cancellation. This strengthens the first-order obstruction to a simultaneous theorem at every finite infinitesimal order, not a construction of the unsupported higher cup comparison.

Let \(p=2\), \(x=96/215\) and set \(x(z)=x(1+z)\). The endpoints are \(x(z),x(z)^2,2x(z)-x(z)^2\); their half-nomes are \(t_i(z)\) and their Tate periods \(q_i(z)=t_i(z)^2\). By the actual FL4 product,
\[
 t_i(z)=\frac{x_i(z)}{16}f(t_i(z))^{-8},\qquad
 f(T)=\prod_{j\ge1}\frac{1+T^{2j}}{1+T^{2j-1}} .
\]
This holds in \(\mathbf Z_2[[z]]\) on these charts by the same coefficientwise contraction as AKS28/AP160. Write \(V_i(z)=f(t_i(z))/f(t_i(0))\). Each has constant term 1, and \(V_i(z)\in 1+2^{d_i}z\mathbf Z_2[[z]]\), with actual depths \((d_*,d_0,d_1)=(1,6,2)\). These statements follow since \(t_i(z)\in2^{d_i}\mathbf Z_2[[z]]\), the product is \(1+T\mathbf Z_2[[T]]\), and its specialized value is a unit.

Write the logarithmic principal-unit exponents of the half-nomes as \(l_i\) in base 5, ignoring sign which disappears upon squaring. Normalize the actual primitive relation
\[
 r=(6l_1-2l_0,\ 2l_*-l_1,\ l_0-6l_*).
\]
This is the cross product of the depth and log rows, hence both dot products vanish. The previously certified residues \((l_*,l_0,l_1)=(6741,5706,11489)\bmod 2^{14}\) give
\[
 (r_*,r_0,r_1)=(8370,1993,14412)\bmod 2^{14}.
\]
Thus \(r_0\) is odd, \(r_*\) and \(r_1\) are even, \(v_2(r_1)=2\), and
\[
 v_2(r_*+2r_0+r_1)=4.
\]
In particular this normalization is primitive; multiplying by an odd normalization factor changes none of the divisibility conclusions.

The actual relative unit of the fixed relation in AP160 has the exact product decomposition
\[
 U_r(z)=
 (1+z)^{2(r_*+2r_0+r_1)}
 (1-\lambda z)^{2r_1}
 \prod_i V_i(z)^{-16r_i},\qquad
 \lambda=\frac{x}{2-x}.
\]
Indeed the ratios of the three endpoint parameters are \(1+z,(1+z)^2,(1+z)(1-\lambda z)\), respectively. This uses all original endpoint unit variations, not an equal-contact endpoint replacement. Here \(v_2(\lambda)=4\).

There is an actual root with constant term 1 on the whole formal disk:
\[
 W(z)=
 (1+z)^{(r_*+2r_0+r_1)/16}
 (1-\lambda z)^{r_1/16}
 \prod_i V_i(z)^{-r_i/2}.
\]
Every factor belongs to \(1+z\mathbf Z_2[[z]]\). The first exponent is integral by the certified residue. The second exponent has valuation \(-2\); in its binomial expansion the degree-\(j\) coefficient has valuation at least \(4j-2j-v_2(j!)\ge0\). For the starred and last \(V_i\) factors the exponents are integral; the middle exponent is half-integral but \(V_0\in 1+2^6z\mathbf Z_2[[z]]\), so its binomial series has integral coefficients (each degree-\(j\) binomial term has valuation at least \(6j-j-v_2(j!)\ge0\)). The identities for formal rational powers hold in \(\mathbf Q_2[[z]]\) and preserve these integral series, giving \(W^{32}=U_r\). In fact \(W'(0)\) is a unit, since the actual derivative \(U_r'(0)\) has valuation 5 by AKS28. There is therefore no 64th root on any truncation of order \(m\ge1\): comparison of the linear coefficient in a putative root forces divisibility by 64. If a root has nontrivial root-of-unity constant term, dividing by that constant reduces it to the same test.

It follows that in \(R_m^\times/(R_m^\times)^{2^n}\), \(R_m=\mathbf Z_2[z]/z^{m+1}\), **for every \(m\ge1\) and \(n\ge1\)** the class of \(U_r\) has exact order \(2^{\max(n-5,0)}\). The upper bound follows from \(W^{32}=U_r\); the lower from the linear coefficient of \(U_r^{2^a}\), of valuation \(5+a\). The proof works in the saturated log unit group as in AP160: a root of a unit cannot have nonzero characteristic class. On the other matching places of AT-1, the actual derivative is a unit, so the same linear coefficient argument proves exact order \(p^n\) on every \(R_m\), without any higher Taylor information. The ordinary relative p-divisible extension on the formal disk is thus controlled by an exact level-five power at 2 and a primitive relative Kummer direction at the odd matching primes. No claim that the full extension splits at infinite level is made.

Executable supplementary test [check_c32_relative_relation.js](check_c32_relative_relation.js) computes the three actual nome series to degree 12 at coefficient precision \(2^{96}\), with principal-unit logarithms by digit lifting. It reproduces the pinned residues, verifies the valuation 5 of the linear coefficient and calculates the valuations of the coefficients of the unique rational \(2^n\)-th roots for \(1\le n\le5\). All those coefficients are integral. The direct coefficients at degrees \(1,\ldots,12\) have valuations \(5,4,5,3,5,4,5,2,5,4,5,3\): thus inspection of individual coefficients of \(U_r-1\) would give a strictly weaker bound. The root test uses a common denominator of valuation \(nj+v_2(j!)\) at degree \(j\), at most 70. The relation exponents modulo \(2^{94}\) determine the degree-12 binomial coefficients modulo at least \(2^{91}\) (use the integral binomial identity and \(\binom{2^{94}a}{j}=(2^{94}a/j)\binom{2^{94}a-1}{j-1}\)). Hence this precision suffices for all asserted integrality/valuation tests. The proof of the all-orders root is the explicit product, not the finite test. This remains a statement on actual Kummer/log Dieudonné coefficients; neither full FW–Nygaard supported gauge identification nor a global marked determinant lower bound follows.
