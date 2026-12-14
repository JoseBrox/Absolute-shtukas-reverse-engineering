# AHE58 — Actual Pell trace progression and a three-index separation theorem

CP-H14 / H-012. H13 start daba25ea55c9b3ddc53587cd8bd8f6e0e92a3e4a; Main CP-092 bc3ed8065ee2aae44a5e3664b91531a2868f2654. Inputs the accepted rational semistable metric AHE1–2, actual low-dyadic stable chart AHE34–35, AHE14/19/36/39 and AHE48/53/55. New results on the actual Pell family and its rational trace grid; independent review pending. No lower radical-growth conjecture or conditional Vojta premise.

## 1. The actual relaxed trace grid

Put \(\epsilon=3+2\sqrt2\), \(X_n+Y_n\sqrt2=\epsilon^n\), with n odd, and take the actual primitive triple \(L=1,\ R_{\rm gap}=2Y_n^2,\ H_n=X_n^2=1+R_{\rm gap}\), signed \(a=-1,b=-R_{\rm gap}\). This is the low-dyadic depth-three family of AHE36, with one fixed reference class of AHE34 (15,8 modulo 16). Set
\[
 R_n=\operatorname{rad}_{\rm odd}(X_nY_n),\qquad
 Z_n=X_nY_n/(2R_n),\qquad \tau_n=A_{\rm raw}/\pi.
\]
Use n a multiple of 105 supported on {3,5,7}. Each of those primes belongs to X_nY_n (3 in X for odd n, 5 and 7 in Y). The seed and odd LTE proof of AHE36/39 gives \(Z_n\ge403 n\). Thus these are actual strict-deficit curves for all sufficiently large n **before** the fixed stable-field charge; no charge-inclusive deficit is inferred solely from this constant. All fixed-field costs remain those of AHE34–35/38.

The actual raw roots are -1,0,R_gap. Thus the real Hodge coefficient is \(\alpha_n=-1+H_n f(1/H_n)\), and a rational coefficient mean \(\mu\) has physical error \(\tau_n|\mu+\alpha_n|\). Suppose an integral degree-k symmetric section has rational total first coefficient \(t=k\mu\). At odd primes p the actual contraction satisfies \(t\equiv kr_p\bmod p\), where \(r_p=0\) at p|Y and \(r_p=1\) at p|X. Hence its shadow \(u=1-\mu\) obeys
\[
 ku=k H_n-R_n j,\qquad j\in\mathbf Z .
\]
This follows by the actual two odd node conditions and their coprimality, not by using a free rational approximant. Define the relaxed trace minimum \(D_{k,n}\) as the minimum of \(\tau_n|\mu+\alpha_n|\) over this progression. Ignoring the additional dyadic conditions only enlarges the grid, so any lower bound applies to the actual rational means. In particular AHE55's actual binomial mean distance \(D_0\) is at least \(D_{1,n}\). At depth three a rational total first coefficient of a degree-four tensor is divisible by 4, by AHE53; its mean is integral and in the odd grid for k=1, so that tensor's first component has physical norm at least \(2D_{1,n}\).

Write \(\ell_n=2n\log\epsilon+\log4\). The actual complementary elliptic-integral formulas give
\[
 \tau_n H_n=\ell_n(1+O(H_n^{-1})),\qquad
 f(1/H_n)=\ell_n^{-1}+O(H_n^{-1}).
\]
These are AHE19/36's convergent cusp asymptotics. Equivalently use \(K(t)=\frac{\pi}{2}(1+O(t))\), \(K(1-t)=\frac12\log(16/t)+O(t\log(1/t))\), \(g(t)=O(t)\) and \(f=g+\pi/(4KK_c)\). Since \(R_n/H_n=Y_n/(2X_n Z_n)=\sqrt2(1+O(H_n^{-1}))/(4Z_n)\), put
\[
 x_{k,n}=1-\frac{\sqrt2 j}{4kZ_n}.
\]
Whenever the error D of the selected mean is at most one, \(j/(kZ_n)=O(1)\), and
\[
 |x_{k,n}-1/\ell_n|\le C(H_n^{-1}+D/n).                 \tag{58.1}
\]
The bound and constants are uniform in k, n and j on that domain. No denominator restriction on the reduced shadow is used.

## 2. A fixed-logarithm single-index estimate

Consider
\[
 \Lambda=(4k Z_n-\sqrt2 j)(2n\log\epsilon+\log4)-4kZ_n .
\]
It is nonzero: otherwise either \(x_{k,n}=0\), which is impossible for a zero of Lambda, or \(\ell_n\) would be algebraic although its exponential is the algebraic number \(4\epsilon^{2n}>1\). Here we use Hermite–Lindemann only in this elementary nonzero test. The two fixed positive algebraic bases and all coefficients lie in \(\mathbf Q(\sqrt2)\), with coefficient multiplicative heights \(O(nk Z_n)\) by the bound on j. The inhomogeneous linear-forms theorem stated in Baker–Stewart, *Further aspects of transcendence theory*, Astérisque 41–42 (1977), §2, pp.153–154, permits an algebraic constant term and algebraic coefficients in a fixed-degree field. Applying it with these two fixed bases gives effective absolute c,C>0 with \(|\Lambda|\ge c(nkZ_n)^{-C}\). The original PDF at https://www.numdam.org/article/AST_1977__41-42__153_0.pdf, pp.153–154, was reopened and the pages checked. A homogeneous integer-coefficient logarithm theorem alone would not justify this step.

Combining with (58.1), and shrinking c to include the D>1 case, yields
\[
 \boxed{D_{k,n}\ge {c(nk Z_n)^{-C}\over k Z_n}-C' n/H_n.}       \tag{58.2}
\]
In particular for \(kZ_n\le H_n^\beta,\ (C+1)\beta<1\), it gives \(D_{k,n}\gg H_n^{-\eta}\) for any \((C+1)\beta<\eta<1\). For a degree-k minimizing tensor with nonrational first coefficient, the odd-residue dispersion of AHE30 gives \(S_k\ge\tau_n R_n/(2\sqrt k\operatorname{rd}(K)^2)\); otherwise the exact contraction gives \(S_k\ge\sqrt k D_{k,n}\). Thus the same \(H_n^{-\eta}\) lower estimate holds for the full \(S_k\) on this restricted domain, even with k varying, on the one fixed stable field and independently of the jumps. This is a lower estimate on the actual tensor minimum, not a proof of the required bound on its entire critical domain. The original size is already comparable to \(n/Z_n\) on this fixed low-dyadic family.

If \(c_{3,v}=\lceil3\theta_v\rceil\le2\) above the unramified rational primes, then the correct modulus \(Q_3\) of AHE55 satisfies \(Q_3\le R_n^2\). Consequently
\[
 \tau_n^3 Q_3\ll n^3/(H_n Z_n^2)\ll n/H_n .
\]
The estimate (58.2) with k=1 excludes the ultra-small quartic branch of AHE55 on the stated shallow-power-part domain, including the half-weight. This assertion is not made for jumps with \(Q_3\) of higher size. Nor have we proved that the shallow-power-part condition occurs infinitely often.

## 3. An elementary three-index gap, with a much larger shallow range

Fix three distinct positive odd integers \(m_1<m_2<m_3\) supported on {3,5,7}, and put \(n_i=m_i n\) for \(n=105\cdot3^j\). All three curves are the actual low-dyadic Pell curves above. Write \(Z_i=Z_{n_i}, H_i=H_{n_i}, \ell_i=\ell_{n_i}, D_i=D_{1,n_i}\), and \(D=\max_i D_i\). Choose j_i realizing their relaxed trace minima and \(x_i=1-\sqrt2 j_i/(4Z_i)\). If D is smaller than a sufficiently small fixed positive constant (depending on the fixed multipliers), then for large n the three x_i are positive, of order 1/n and pairwise distinct, by (58.1) and the distinct leading reciprocals \(1/\ell_i\). Otherwise the following lower bound is automatic after adjusting constants.

Put \(a=m_3-m_2>0,\ b=m_1-m_3<0,\ c=m_2-m_1>0\). Both \(a+b+c=0\) and \(a\ell_1+b\ell_2+c\ell_3=0\). The polynomial
\[
 P(x)=a x_2 x_3+b x_1 x_3+c x_1 x_2
\]
therefore vanishes at the three true reciprocal targets. The conjugation in the fixed real quadratic field sends \(x_i\) to \(2-x_i\), so
\[
 \overline{P(x)}=P(x)+2(a x_1+b x_2+c x_3).
\]
If P(x)=0, its conjugate also vanishes, and \(x_2=(a x_1+c x_3)/(a+c)\). Substituting gives \(P=ac(x_1-x_3)^2/(a+c)\ne0\), a contradiction. This proves nonzero without a transcendence estimate. Furthermore \(|\overline P|\ll 1/n\), and \(16 Z_1Z_2Z_3 P\) is an algebraic integer. Its nonzero integer norm gives
\[
 |P|\gg n/(Z_1Z_2Z_3)^2 .
\]
On the other hand (58.1), by subtracting the three reciprocal targets in the quadratic polynomial, gives \(|P|\ll n^{-1}(H_1^{-1}+D/n)\). Thus we have the genuine simultaneous bound
\[
 \boxed{\max_i D_{1,n_i}\ge
       {c_{\bf m} n^3\over(Z_1Z_2Z_3)^2}
       -{C_{\bf m} n\over H_1}.}                       \tag{58.3}
\]
If \(m=(1,3,9)\), the odd-index divisibility \(X_n|X_{3n},Y_n|Y_{3n}\) and monotonicity of power parts give \(Z_1|Z_2|Z_3\). Then \(16 Z_2Z_3\) is already a denominator clearing for P, so the first denominator in (58.3) improves to \((Z_2Z_3)^2\).

Since \(H_i\asymp_{\bf m} H_1^{m_i/m_1}\), whenever all three \(Z_i\le H_i^\beta\) and \(2\beta(m_1+m_2+m_3)/m_1<1\), (58.3) gives \(D\gg H_1^{-\eta}\) with any \(2\beta\sum_i m_i/m_1<\eta<1\). An explicit block is (625,675,729), with \(\beta=3/20\): the displayed strict inequality is exact. More generally, for any fixed \(\beta<1/6\) choose distinct powers \(3^a,5^b\) with ratio as close to one as needed, using irrationality of \(\log5/\log3\) and the elementary Dirichlet approximation theorem. Take the smaller square, product, larger square as the three multipliers. This gives the range \(\beta<1/6\) for the block theorem, independent of the large Baker exponent in (58.2).

In particular on such a shallow block, at least one of the three full quartic minima is \(\gg_K H_1^{-\eta}\) for a fixed \(\eta<1\). Indeed if a first coefficient is nonrational, its actual dispersion already gives a bound of order \(n_i/Z_i\); if all three are rational, their integral means lie in the relaxed k=1 grid and (58.3) applies. At half-weight the three ultra-small branches of AHE55 therefore cannot occur simultaneously in any sufficiently large such block. This is a blockwise gap theorem for actual rational trace progressions, not a density calculation or an individual bound for every member in the wider shallow range. We do not prove existence of infinitely many blocks satisfying the shallow hypothesis.

The original fixed-field low-dyadic minimum still has the AHE35 order \(S\asymp_K n/Z_n\); a uniform strict-exponent lower bound for it would require independent polynomial radical growth. Neither the single-index nor the blockwise trace result proves this growth. See AHE59 for exact field costs if the ultra-small branch does occur. The exact checker verifies the actual odd-node grid on seven small Pell triples, seed lifting on four larger indices, the conjugation and quadratic nonzero identities and the explicit block inequality. It does not factor huge Pell terms or infer any asymptotic radical premise.
