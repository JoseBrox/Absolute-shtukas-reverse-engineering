# One Beal fibre chart for the real opposition marks and good-prime pivots

**Status.** One finite integral system carries the original arithmetic fibres and both real height marks, with a necessary opposition conductor. The actual good-prime tests pull back from this system over the good-prime open. At 2 and 3 there are exact failures of the raw geometric marking and of a monogenic attempt to carry the linked higher receivers. This does not replace the source arithmetic height comparison by a norm in the finite order.

**Sources.** OpenAI, *Beal's conjecture and primes of order three*, pin d8a83e95f2784780115951f4e26343f0de305676, raw SHA-256 186ac2dc0717c50f642fd5b5fdaaec4adc0c780364b2fba8fad68e2726288c8a. Use the [genuine fibres, rational flags and chart matrix L724–829](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L724-L829), [positive archimedean marks L935–1049](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L935-L1049), [source order profiles L1111–1217](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1111-L1217), [normalized Witt marks L1399–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1399-L1510), and [separated small-prime tests L1599–1610](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1599-L1610). Dependencies: the [archimedean companion readout](openai-beal-archimedean-companion-and-sharp-envelope.md) and [exact good-prime source pivots](openai-beal-good-prime-pivot-optima-and-marked-ramification.md). Unlike CP255/258's actual \(D\) order \((2,1)\), the second calculation here concerns the actual \(X\) order \((2,2)\), with a nontrivial native upper conormal.

## 1. The projective arithmetic fibres and their common opposition order

Fix a primitive signed rational sum \(A=B+C\), all nonzero, and use the source size restriction if using \(D\). Fix positive real square-root marks \(\beta=\sqrt{|B|}\), \(\chi=\sqrt{|C|}\), and the source \(\zeta,i\). Let \(\mathcal B=\mathbb Z[\beta,\chi,\zeta,i]\), a subring of a number field containing these chosen elements. Put \(\epsilon=\operatorname{sgn}(-BC)\), choose \(\lambda=1\) or \(i\) with \(\lambda^2=\epsilon\), and \(q=\lambda\beta\chi\), so \(q^2=-BC\). The original projective intermediate \(v^2=-B/C\) is a common degree-two fibre: \(v=r\) on \(D\) and \(v=t^2\) on \(X\). Its affine model, integrally over \(\mathcal B\) including 2 and 3, is
\[
 \mathcal V=\operatorname{Spec}\mathcal B[R]/(R^2+BC),\qquad
 R=|C|v .
\]
Indeed where \(C\) is a unit use \(v\) as the affine variable; where \(B\) is a unit use \(v^{-1}\) and \(R=-\operatorname{sgn}(C)B\,v^{-1}\). Both transformations use units on the respective chart. The opens cover because \(B,C\) are coprime. Thus the two opposition labels are not arbitrarily chosen scalars.

Likewise the source fourth-power fibre \(\mathcal T:t^4=-B/C\) is projectively finite locally free of degree four over \(\mathcal B\), using \(t\) on the \(C\)-unit chart and \(t^{-1}\) on the \(B\)-unit chart. The map \(\mathcal T\to\mathcal V\), given by squaring, is degree two and finite locally free. Over \(\mathcal B[1/2]\), the source Möbius transformations \((1+r)/(1-r)\) and \(i(1+t)/(1-t)\) are automorphisms of the target line. Their pullback cube maps therefore give actual finite locally free covers \(\mathcal M_D\to\mathcal V\) of degree three and \(\mathcal M_X\to\mathcal T\) of degree three. In particular their fibres over the primitive sum have degrees six and twelve, as in the source. On \(\mathcal B[1/6]\) the final matrix \(L(U)=(1-U,\zeta-\zeta^2U)\) is an integral projective automorphism. Hence the actual slope and contact tests in their local charts, and the already proved one-slot Witt pivots at all \(p\ge5\), are read on this one marked geometric base. The pivots still use the actual native lifts after completion; the finite scheme is not being substituted for \(A_{\inf}\).

**Why the opposition is genuinely shared, not split.** The map \(R\mapsto(q,-q)\) embeds the quadratic order in \(\mathcal B^2\), with exact image \(\{(a,b):a-b\in 2q\mathcal B\}\) and conductor \(2q\mathcal B^2\). This follows just by writing the two values of \(x+yR\). With the real metric marks \(\beta,\chi\) (and \(\lambda\)) fixed, one field-valued \(R\) is necessarily either \(q\) or \(-q\) in that field: two embeddings fixing the same marks cannot exhibit the other sign. The finite order, not a single field embedding, retains the two literal opposition choices; and integrally those choices cannot simply be split where \(2q\) is a nonunit.

There is also a precise overlap obstruction to using one *monic scaled* quartic as the same lattice at both types of divisible place. Set \(T=\chi t\) on the \(C\)-unit chart, \(V=q/T=\lambda\beta/t\) on the \(B\)-unit chart. Their monic equations are both \(T^4=q^2\) or \(V^4=q^2\), and \(T^2=V^2=R\). In the common rational algebra,
\[
 V=T^3/q,\qquad V^3=qT .
\]
At any DVR where \(q\) is nonunit, relative to \(1,T,T^2,T^3\) the two orders are the lattice with that basis and the lattice with basis \(1,qT,T^2,T^3/q\). Neither contains the other, and each quotient by their intersection is one copy of \(\mathcal O/(q)\). The sum is the minimal common overorder (use \(TV=q,\ V^2=T^2\)). Its use is a saturation change, not a proof that it preserves the old exact kernels. The projective \(\mathcal T\) uses the actual two primitive charts and agrees by units on their overlap. This calculation distinguishes two individually monic presentations from one literal normalized coefficient lattice.

## 2. The two actual archimedean height marks on that base

For either complex embedding of the source quadratic variable, \(\overline v=\epsilon v\), since \(v^2=-B/C\) is fixed real nonzero. Therefore define the integral positive readout on each of the two real opposition labels by
\[
 W=|B|+|C|-(1+\epsilon)R=|C|\,|1-v|^2,\qquad Q'=2(\beta+\chi).
\]
The equality on the right is at the marked archimedean embedding, not a polynomial absolute-value operation at finite primes. It follows by expanding \((1-v)(1-\epsilon v)\). The two values of \(W\) are strictly positive, as \(A\ne0\). Adjoin
\[
 \mathcal H=\mathcal V[Y,Z]/(Y^3-W,\ Z^3-3YZ-Q')
\]
as a monic degree-nine algebra over the opposition order. This may be viewed on either actual arithmetic cover by fibre product with \(\mathcal H\to\mathcal V\), finite locally free over the good-prime open. No factoring into disjoint real blocks at bad primes is needed. For each of the two archimedean opposition labels, choose \(Y\) positive and \(Z\) the unique positive root of its cubic. These real labels are *extra* to the abstract polynomial algebra. In particular, for opposite signs of \(B,C\) the larger \(W\) equals \(Q'^2/4\); there the cubic has a double **negative** root but the positive root is simple. One must not replace the monic algebra by one undifferentiated number field with all nine roots distinct.

For the normalization \(M=\max(|A|,|B|,|C|)\), these satisfy \(Y_\pm=M^{1/3}x_\pm^{1/3}\) and \(Z_\pm=M^{1/6}Z_Q(x_\pm^{1/3})\) in the source notation. Thus
\[
 \frac{H}{12}+R_X^*=\frac14\log(Z_+Z_-),\qquad
 \frac{H}{6}+R_D=\frac12\log(Y_++Y_-),\qquad H=\log M.
\]
This reproduces both opposition terms from integral equations with the original \(H\)-correction built in, without normalizing the geometric chart by the integer \(M\) at selected primes. The functions on the right supply only the named archimedean contribution. They do not implement the source Euler/flag charges or either the adelic comparison or the small-prime mixed pivots.

## 3. Sharp geometric boundary at 2 and 3

At 2 the Möbius determinant has normalized valuation one, so it is not a projective automorphism of the integral charts. This can cause a real dimension failure of the raw equation. For \(B,C\) odd and \(A\) even, the quartic fibre has only \(t=1\) in the geometric special fibre at 2. The relation \((1-t)U_0^3=i(1+t)U_1^3\) then vanishes identically in \(U\), giving a whole projective line in the raw special fibre; it is not a finite-flat arithmetic rank-twelve chart there. This happens on a genuine source triple: take \(A=9\cdot438^3,\ B=919^3,\ C=-271^3\). At 3 the projective cube morphism is still finite flat but inseparable on reduction, and the row \(L\) has determinant \(\zeta-\zeta^2\) of normalized valuation \(1/2\). Its Smith values are \(0,1/2\) (a unit entry first), so dropping the primitive-coordinate adjustment is impossible. These are boundary computations, not new versions of the paper's 2/3 height estimates.

## 4. Native \((2,2)\) Witt links and the exact monogenic obstruction

At \(p=2,3\) the original \(X\) profile has two order-two slots on the positive-measure paired base bands. In the source notation set \(\xi_0=p-\langle p\rangle,\ \xi_1=\varphi^{-1}\xi_0,\ E=p-p^p\). In the upper jet parameter \(Y=\xi_1\) the **actual** lower parameter is
\[
 \xi_0=f_p(Y)=p-(p-Y)^p ;
\]
this follows from applying \(\varphi\) and using multiplicativity of the compatible bracket. In particular \(\xi_0=E+p^pY\bmod Y^2\), not \(E+Y\). The superscript \(p\) in \(p^p\) is the ordinary integer power; it matters for the upper conormal.

More generally for declared lower width \(\ell\ge1\) and upper width \(u\ge1\), restrict the two actual receivers to rational canonical coefficients in \(\mathbb Z_p[X]/X^\ell\) and \(\mathbb Z_p[Y]/Y^u\), with \(X=\xi_0,\ Y=\xi_1\). The exact image of their shared \(A_{\inf}\) inside this rational pair is
\[
 (a(X),b(Y))\ \text{with}\quad b(Y)-a(f_p(Y))\in f_p(Y)^\ell\,\mathbb Z_p[Y]/Y^u .
\tag{1}
\]
For necessity, a representative with lower value \(a\) differs from the literal \(a(\xi_0)\) by \(\xi_0^\ell A_{\inf}\): successively use \(\ker\theta_0=\xi_0A_{\inf}\), so no illicit \(p\)-saturation is assumed. The upper quotient by \(f_p^\ell\) makes sense in the rational dual algebra since \(E\ne0\). Its rational coefficients are integral: an actual integral Witt element with rational upper coefficients has integral value, and after subtracting the value and dividing by \(\xi_1\) the same argument works inductively. Conversely any integral rational upper polynomial quotient has its literal polynomial in \(\xi_1\) in \(A_{\inf}\); multiply by \(\xi_0^\ell\) and add the lower polynomial. Formula (1) follows, with no independent choice of upper and lower coefficients. The widths other than source \((2,2)\) are for this arithmetical generalization, not assertions about added frequencies in the original proof.

For actual \(\ell=u=2\), \(f_p(Y)^2=E^2\) times an integral unit in the truncated upper ring, since \(p^p/E\) is integral. The additive quotient of the product lattice by (1) therefore has two elementary divisors of order \(2,2\). In contrast, the smaller algebra generated by \(\xi_0\) and rational integral constants has upper correction module \(f_p^2\) times the span of \(1,f_p-E\), giving Smith orders \(2,p+2\). It misses an exact quotient of order \(p^p\) from (1); e.g. \((0,E^2Y)\) occurs by \(\xi_0^2\xi_1\) up to an integral unit, but cannot come from the monogenic ring. This is not the order-\((2,1)\) conductor where the upper conormal is invisible.

In fact at general \((\ell,u)\) the monogenic envelope loses exact relative index \(p^{p u(u-1)/2}\): its upper multipliers are the span of \(1,f_p-E,\ldots,(f_p-E)^{u-1}\), with triangular leading powers \(p^{pk}\) at \(Y^k\). Multiplication by \(f_p^\ell\) is injective on both lattices over the rational field and leaves their relative index unchanged. After all lower readings vanish, the true kth upper pivot for the literal scalar first coordinate is \(\ell\) if earlier upper readings vanish; the monogenic one is \(\ell+pk\). Indeed \(f_p^\ell\) is triangular with constant \(E^\ell\), so vanishing below grade \(k\) kills all earlier multiplier coefficients, and the constant term controls the first surviving grade. For the genuine \(X\) order-\((2,2)\) test restrict to **\(Y_2=0\) and weight zero**: the measured row is literally \(Y_1\), independently of the algebraic \(s\). The true pivot list is \(0,0,2,2\) in lower-then-upper reading order; the monogenic list is \(0,0,2,p+2\). With the source slot weights this is a false extra \(1\) in the paired integrand, or \(1/3\) and \(1/6\) after integrating the \(X\) paired bands and dividing by \(R=3/2\) at 2 and 3, respectively. These are differences for the named **restricted test**, not asserted unrestricted X gains.

Finally one can tell exactly when the true upper link in (1) is the scalar ideal \(E^\ell\) on the whole width. For \(1\le j<p\), the coefficient of \(Y^j\) in \(f_p\) is divisible by \(p^2\), while its degree-\(p\) coefficient is a unit. Write \(f_p/E=A(Y)+cY^p\) with \(A\in1+Y\mathbb Z_p[Y]\) and \(v_p(c)=-1\). Define \(j_*\) as the least \(j\ge1\) with \(v_p(\binom{\ell}{j})<j\); it exists by \(j=\ell\). In
\[
 (f_p/E)^\ell=A^\ell\sum_{j=0}^{\ell}\binom{\ell}{j}c^jY^{pj}A^{-j}
\]
all earlier summands have integral coefficients, and the leading coefficient of the \(j_*\)-summand at \(Y^{pj_*}\) is not integral. Multiplication by the integral unit \(A^\ell\) does not change the first nonintegral degree. Thus the ideal equals \(E^\ell\mathbb Z_p[Y]/Y^u\) **if and only if** \(u\le pj_*\). At lower width \(2\) the sharp widths are \(4\) at \(2\) and \(3\) at \(3\); nonetheless the actual width two already sees the monogenic conormal failure. These calculations show why the shared geometric chart alone does not imply the original arithmetic height rules. It must be supplied with its actual linked native quotients and comparison.

Run **python3 check-openai-beal-shared-opposition-chart-and-native-two-jet-boundary.py** for exact cover identities, order indices, normalized archimedean relations, and native/monogenic jet Smith models. No finite checker is claimed to verify the source adelic height comparison.
