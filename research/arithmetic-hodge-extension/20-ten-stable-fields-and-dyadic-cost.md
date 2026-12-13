# AHE34–35 — Ten bounded-degree stable fields and the exact low-dyadic cost barrier

CP-H07 / H-005. Dependencies: AHE1–2 (accepted on the stated rational semistable domain), AHE5–7, AHE30; local extension of the primitive Čech lift as in AHE6/30. No conductor-height conjecture or conditional Vojta input.

## AHE34. A fixed list of ten good-model changes of degree at most 24

Let \(a+b=c\) be the signed primitive Frey parameters with \(b\) even, \(a\equiv-1\bmod4\), and \(k=v_2(b)\in\{1,2,3\}\). Set
\[
E:y^2=x^3+Ax^2+Bx,\quad A=b-a,\quad B=-ab.
\]
At odd primes the raw equation is minimal and good or multiplicative (AHE5). At 2 we construct a good model directly rather than adjoining the full 3-division fields of all reference curves.

For \(k=1,2\), choose the residues \(a_0,b_0\) modulo 8, and for \(k=3\) choose them modulo 16. The ten representatives \((k,a_0,b_0)\) are
\[
(1,3,2),(1,3,6),(1,7,2),(1,7,6),
(2,3,4),(2,7,4),
(3,3,8),(3,7,8),(3,11,8),(3,15,8).
\]
Primitivity of the reference pair at odd primes is not required: these are references for the local good model at 2 only. Write \(A_0=b_0-a_0,\ B_0=-a_0b_0,\ F(x)=x^3+A_0x^2+B_0x\).
Choose a root \(r\) of
\[
3r^4+4A_0r^3+6B_0r^2-B_0^2=0.
\]
This is the 3-division abscissa polynomial; the necessary identity is also checked directly:
\[
4F(r)(3r+A_0)=F'(r)^2.
\]
With \(u^6=4F(r)\), put \(q=F'(r)/u^3\) and \(v_0=u^3/2\). The root \(r\) has normalized dyadic valuation \(k/2\) by the single Newton segment. The unique lowest term of \(F(r)\) is \(A_0r^2\), of valuation \(k\); thus \(F(r)\ne0\) and \(v_2(u)=(k+2)/6\). The identities
\[
q^2=3r+A_0,\qquad v_0^2=F(r),\qquad 2qv_0=F'(r)
\]
give, under \(x=u^2X+r,\ y=u^3Y+u^2qX+v_0\), the reference model
\[
Y^2+\frac{2q}{u}XY+Y=X^3.
\]
Here \(q\) is a dyadic unit and \(v_2(2q/u)=(4-k)/6>0\). These identities hold at every dyadic embedding.

**The same coordinate change works for the entire class.** Let \(m=3\) or \(4\) be the residue exponent used above, \(\delta A=A-A_0,\delta B=B-B_0\), both divisible by \(2^m\). The transformed equation for the target has unchanged \(a_1,a_3\) and remaining coefficients
\[
a_2'=\delta A/u^2,\quad a_4'=(2r\delta A+\delta B)/u^4,\quad
a_6'=(r^2\delta A+r\delta B)/u^6.
\]
Their normalized valuations are at least \(m-(k+2)/3,\ m-2(k+2)/3,\ m-2-k/2\), respectively. All are nonnegative in the ten classes. The original discriminant has valuation \(4+2k\), and its transformed valuation is \(4+2k-12v_2(u)=0\). Thus the equation is integral with good reduction. Away from 2 use the original minimal equation over the extension; a good or multiplicative rational equation remains minimal there. This proves semistable reduction at every place.

### Explicit field cost

Put \(\rho=3r,\ U=3u\). The two monic equations are
\[
P(z)=z^4+4A_0z^3+18B_0z^2-27B_0^2,\qquad
U^6=C(\rho),\quad C(z)=108(z^3+3A_0z^2+9B_0z).
\]
The field \(K=\mathbf Q(\rho,U)\) has degree at most 24. In fact the ten quartics are irreducible, certified by the reduction primes in the companion exact checker. Write \(K_0=\mathbf Q(\rho)\), and let \(e=[K:K_0]\). The absolute discriminant of \(K_0\) divides \(|\operatorname{disc}P|\). A monic minimal factor of \(X^6-C(\rho)\) has integral coefficients over \(K_0\), and its relative polynomial discriminant divides the full polynomial discriminant (use the discriminant product formula and the integral resultant). The relative field discriminant divides that factor discriminant. For \(e\ge2\) this gives
\[
\mathrm{rd}(K)\le |\operatorname{disc}P|^{1/4}6^3
|\operatorname{Res}(P,C)|^{5/8}.
\]
For \(e=1\) the same upper bound is immediate. The exact integer test for all ten reference pairs is
\[
|\operatorname{disc}P|^2\,6^{24}|\operatorname{Res}(P,C)|^5<2^{640}.
\]
Consequently one may always choose one of ten fixed fields with **degree at most 24 and root discriminant less than \(2^{80}\)**. These are explicit upper bounds, not computed maximal-order discriminants or a minimal-degree claim. Each field is specified by the two equations and a choice of roots; every choice works at every dyadic embedding. Choose one field per reference class once and for all. No compositum is needed for uniformity; if a single common field is required, its cost must be charged separately.

### Exact splitting lattice in these charts

Use the AHE6 generic primitive coefficient \(m_0\), not the residue exponent \(m\). Over the above field the actual good-model condition is
\[
m_0\in-r+u^2\mathcal O_{K,\mathfrak P}\quad(\mathfrak P\mid2).
\]
This is the actual translated good lattice from \(w_{\min}=uw,\ x=u^2X+r\); in particular the coefficient in the primitive normalized lift is \((m_0+r)/u^2\). At odd \(p\) the original node conditions are unchanged: \(m_0=0\bmod\mathfrak P\) if \(p\mid ab\), and \(m_0=-a\bmod\mathfrak P\) if \(p\mid c\). The difference ideal of the nonempty affine coset in \(\mathcal O_K\) is
\[
J=\prod_{\mathfrak P\mid2}\mathfrak P^{e_{\mathfrak P}(k+2)/3}
   \prod_{p\mid R_{\rm odd}}\prod_{\mathfrak P\mid p}\mathfrak P,
\qquad R_{\rm odd}=\operatorname{rad}_{\rm odd}(abc).
\]
The fractional valuation notation for \(u^2\) is integral in the value group of \(K_{\mathfrak P}\). Even if the reference \(r\) has an odd denominator, it is dyadically integral, and CRT gives integral global coefficients. Use the actual AHE6 RMS formula for the size, with raw norm factor \(A_{\rm raw}/\pi\); stable height is
\[
h_F=-\tfrac12\log A_{\rm raw}-(k+2)\log(2)/6 .
\]
This keeps both the good-model scaling cost and the normalized root-discriminant cost; the local coordinate change does not rescale the real norm by an arbitrary factor.

The dyadic coset contains no rational coefficient. For \(k=1,3\) the root \(r\) has half-integral valuation \(k/2<(k+2)/3\). For \(k=2\), if a rational local \(m_0\) canceled the root to valuation \(4/3\), then \(m_0=2z\) with \(z\) an odd dyadic integer. Evaluating the reference 3-division polynomial at \(-2z\) has valuation exactly 5: after division by 16 the result is
\[
3z^4-2A_0z^3-6a_0(b_0/4)z^2-a_0^2(b_0/4)^2
\equiv2\bmod4.
\]
But distinct 3-division abscissae differ by valuation \(4/3\) in the raw model. Indeed in a common good extension the nonzero prime-to-2 torsion specializes injectively, and the four distinct pairs of opposite points have distinct integral abscissae after reduction. The reference coordinate scaling then gives this valuation. If one root were within \(4/3\) of \(-m_0\), all four would be; the polynomial value would have valuation at least \(16/3>5\), contradiction. This is the AHE6 obstruction now in the ten smaller charts. For any other stable field the obstruction remains by going to a common extension: an integral rational lift would remain integral on base change, and good-reduction models there are isomorphic.

## AHE35. Low dyadic size with an explicit field-charge band

For any number field \(K\) of semistable reduction of a rational Frey curve with \(1\le k\le3\), use \(d=[K:\mathbf Q]\). The proof of AHE30.2 applies to every admissible nonrational coefficient, since its polynomial conjugates meet the odd node congruences. The preceding dyadic obstruction excludes rational coefficients. Hence
\[
S_K\ge\frac{A_{\rm raw}}{2\pi}
\max\{R_{\rm odd}^{1/d},R_{\rm odd}/\mathrm{rd}(K)^2\}.
\]
For Galois \(K/\mathbf Q\) one may use exponent 1 on the root discriminant by the difference-of-conjugates argument of AHE30. The normalized reduced-conductor degree \(\bar n\) of this stable curve is at most \(\log R_{\rm odd}\), since there is good reduction at all dyadic primes. The AHE0/5 upper size inequality gives \(2h_F+s_K\le\bar n+\log\mathrm{rd}(K)-\log(2\pi)\). Together,
\[
\log R_{\rm odd}-2\log\mathrm{rd}(K)-\frac{k+2}{3}\log2-\log(2\pi)
\le 2h_F+s_K
\le \log R_{\rm odd}+\log\mathrm{rd}(K)-\log(2\pi).
\]
The exponent 2 in the lower inequality becomes 1 for Galois fields. These inequalities are for the full extension minimum, not only a selected coefficient.

In the finite reference list the cost is absolutely bounded. More generally the explicit width of the band is \(O(1+\log\mathrm{rd}(K))\). In particular when \(\log\mathrm{rd}(K)=o(h_F)\), a lower size estimate with some fixed \(\delta<2\) on a family is equivalent, allowing strict slack in \(\delta\), to a positive power lower bound on \(R_{\rm odd}\) in height. This uses \(h_F=\tfrac12\log H+O(\log(2+\log H))\) from AHE5. Quasi-period analysis alone cannot remove the low-dyadic barrier by making the scalar approximand more explicit. The new inexpensive stable coordinates remove a field-construction overhead, not the remaining arithmetic degree inequality. The Galois/non-Galois distinction is retained.

Reproduce the exact polynomial, valuation-bound and discriminant tests with computations/CP-H07/check.py. The checks use resultants and irreducibility over a finite field, not a purported computation of the fields' rings of integers. All infinite statements above follow from the displayed identities and valuation arguments.
