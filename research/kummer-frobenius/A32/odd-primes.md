## The full zero-valuation lattice at large coefficient primes

Let \(p>k+2\), \(K=\mathbb Q_p\), and \(q=p^D w\), where \(D>0\) is an integer and \(w\in\mathbb Z_p^\times\). In the application \(q=t^2\) and \(D=2v_p(t)\). Use ordinary symmetric powers, \(T=\operatorname{Sym}^k H_q(1)\), and let \(L\) be the actual image of integral Galois cohomology inside the zero-projected-valuation rational space. Use the Hodge coordinates \(b_j^H\), \(0\le j\le k\), of A96. Write \(h=(k+1)(k+2)/2\). The determinant input from A97 is \(\det L=p^h\mathbb Z_p\) in these coordinates.

### When \(p\mid D\)

One has
\[
 L=\bigoplus_{j=0}^k p^{j+1}\mathbb Z_p b_j^H.
\]
There is no divisibility condition on the unit part. The same formula holds for \(D=0\).

Put \(X=[p^\flat]-p\), \(Y=[w^\flat]/w-1\), and \(\tau=\log[\epsilon]\). Both \(X,Y\) belong to \(\ker\theta\subset A_{\inf}\). For each \(z=X,Y\), the Witt Frobenius satisfies \(\varphi(z)\equiv z^p\bmod p A_{\inf}\), and \(z^p=p!\gamma_p(z)\in p A_{\rm cris}\). Thus \(\varphi(X),\varphi(Y)\in pA_{\rm cris}\). In the actual Hodge frame the numerator of the \(i\)-th integral monomial coefficient is
\[
 h_i=\sum_{j\le i}{k-j\choose i-j}u_j
  [-D\log(1+X/p)-\log(1+Y)]^{i-j},
\]
and its denominator is \(\tau^{i+1}\).

Take \(u_j\in p^{j+1}\mathbb Z_p\) and truncate to total degree at most \(i\) modulo \({\rm Fil}^{i+1}B_{\rm dR}\). Consider one term with \(n=i-j\) log factors, \(m\) of valuation type, total degree \(v\) in \(X\) and \(z\) in \(Y\). The logarithmic Taylor denominators are units since each positive degree is at most \(i<p\). Its scalar coefficient has valuation at least \(j+1+m-v\) since \(p\mid D\). We have \(z\ge n-m\) and \(v+z\le i\), so \(v\le j+m\). Each term is therefore integral. After Frobenius its divisibility is at least \(j+1+m-v+v+z\ge i+1\). These inequalities include the constant term \(n=0\). For \(D=0\) use the terms \(m=v=0\).

Consequently \(h_i\) has an integral representative \(y_i\) with \(\varphi(y_i)\in p^{i+1}A_{\rm cris}\). For \(M=i+1\), the absolute Fontaine–Messing sequence gives \(p^M A_{\rm cris}\subset (p^M-\varphi)({\rm Fil}^M A_{\rm cris})\). Apply this to \((p^M-\varphi)y_i\). Subtracting the resulting filtration correction gives \(x_i\in A_{\rm cris}^{\varphi=p^M}\) with the same de Rham residue. Thus the sum of monomial terms with coefficients \(x_i/\tau^{i+1}\) lies in \(V\otimes B_e\) and represents the required Hodge parameter modulo \(V\otimes B_{\rm dR}^+\).

Its Galois coboundary is rational by the fundamental exact sequence and lies in \(T\otimes\tau^{-(k+1)}A_{\rm cris}\). Since \(k+1<p-1\), the intersection with \(V\) equals \(T\), by A96's integral leading-term bound. Thus the classes constructed are integral. The included diagonal lattice has determinant \(p^h\), giving equality. The absolute surjectivity and kernel can be checked directly in Colmez–Nizioł, *Syntomic complexes and p-adic nearby cycles*, §2.4.3, printed p. 22. [Source PDF](https://webusers.imj-prg.fr/~pierre.colmez/logvanishing3.pdf#page=22)

### When \(p\nmid D\)

Write \(\omega(w)\in\mu_{p-1}\) for the residue-field lift and put
\[
 v=p\exp\!\left(\frac{\log_p w}{D}\right),\qquad q=\omega(w)v^D.
\]
Here \(v_p(v)=1\) and the exponential converges since \(D\) is a \(p\)-adic unit. For \(n=1,\ldots,k+1\), take the integral moment \(P_k(v^n)\in H^1(K,\operatorname{Sym}^k H_{v^n}(1))\) of AP34a. Its top Kummer class is \(1-v^n\), a unit. Identify \(H_{v^n}\) with \(H_q\) by the map which is \(1\) on the top and \(D/n\) on the Tate submodule. To verify the identification, choose roots of \(v\) and take their powers. The prime-to-\(p\) root of unity has a unique compatible root tower in \(\mu_{p-1}(K)\) and zero Kummer cocycle. The source and target upper-right cocycles are \(n c_v\) and \(D c_v\), respectively. Their logarithmic differences \(\ell_{v^n}-\log_p(v^n)\) and \(\ell_q-\log_p q\) have ratio \(n:D\), directly from the compatible towers. The Teichmüller lift of the latter root tower is \(\omega(w)\) itself. Therefore the \(j\)-th Hodge basis element maps to \((D/n)^j b_j^H\).

The columns of the following matrix form an integral basis of \(L\):
\[
 V_{jn}=(-1)^{j+1}(k)_j(D/n)^j\operatorname{Li}_{j+1}(v^n),
 \qquad 0\le j\le k,\quad 1\le n\le k+1.
\]
Here \((k)_j=k!/(k-j)!\). AP34a gives integral classes, and their displayed Hodge coordinates follow from the modern rational moment comparison AP63 (also A130). For \(\ell\ge2\) one has \(v_p(\ell)\le(\ell-1)/(p-1)\) and \(j+1<p-1\). Hence
\(n(\ell-1)-(j+1)v_p(\ell)>0\).
It follows that \({\rm Li}_{j+1}(v^n)/v^n\equiv1\bmod p\). Dividing column \(n\) by \(p^n\) thus gives modulo \(p\) an invertible row scaling, a nonzero column scaling and the Vandermonde matrix \((n^{-j})_{jn}\). Its nodes are distinct and nonzero modulo \(p\). Hence \(S=V\,{\rm diag}(p^{-n})\) belongs to \({\rm GL}_{k+1}(\mathbb Z_p)\). The determinant of the integral moment columns has valuation \(\sum_{n=1}^{k+1}n=h\). Equality with \(L\) follows from A97.

In particular the elementary divisors relative to the Hodge-coordinate cube are \(p,p^2,\ldots,p^{k+1}\) in both chambers. The uniform optimal inclusions are
\[
 p^{k+1}\mathbb Z_p^{k+1}\subset L\subset p\mathbb Z_p^{k+1}.
\]
There is an independent proof of these two inclusions in the primitive-valuation chamber using the diagonal result at \(q^p\). The Kummer maps \(H_q\to H_{q^p}\) with top 1 and bottom \(p\), and \(H_{q^p}\to H_q\) with top \(p\) and bottom 1, send the \(j\)-th Hodge coordinate to \(p^j\) and \(p^{k-j}\) times that coordinate respectively. This proof of the inclusions uses no rational polylogarithm comparison.

The moment basis simplifies to a closed finite matrix. Write \(M=k+1\), \(\eta=v/p\), and put \(g(m)_j=(-1)^{j+1}(k)_j(D/m)^j\). An exact square basis of \(L\) is
\[
 c_1=p\,g(1)+p^{p-1}\eta^{p-1}g(p),\qquad
 c_n=p^n g(n)\quad(2\le n\le M).
\]
To see this, reduce the original moment columns modulo the contained cube \(p^M\mathbb Z_p^M\). Column \(n\) is \(\sum_{m=n\ell} v^m g(m)/\ell\). For \(p\nmid m\), terms with \(m\ge M\) disappear. If \(p\mid m\), all but \(m=p\) disappear, since their coordinates have valuation at least \(m-Mv_p(m)\ge M\). In fact \(m\ge2p\) suffices when \(v_p(m)=1\), and \(p^h\ge (h+1)M\) when \(h\ge2\). The exceptional term occurs only for \(n=1\). Elimination in descending \(n\) removes all the ordinary multiples \(m>n\) with \(m<M\), using the unit coefficients \(1/\ell\) and the unit factors \(\eta^n\). This proves \(c_n\in L\) for \(n<M\), and \(c_M\in L\) by the cube. For \(M=1\) the vector \(c_1\) itself belongs to the cube. The correction in row \(j\) has valuation \(p-1-j\ge2\). Thus the column-normalized matrix still reduces to a Vandermonde up to row units, and its determinant proves the basis assertion. When \(p\ge2k+2\) the correction belongs to the cube and may simply be omitted. For the other primes the sole unit datum in the finite formula is \(\eta^{p-1}\) modulo \(p^{2k+2-p}\), whenever that exponent is positive. As \(\eta=(w/\omega(w))^{1/D}\), this residue is obtainable by finite modular exponentiation on the principal units.

For \(p\nmid D\), membership and orders use \(B={\rm diag}(p^{-n})S^{-1}\). For instance \(s=\min_i v_p((BH)_i)\), and if \(H,Z\) are independent then
\[
 b=\min_{i<j}v_p((BH)_i(BZ)_j-(BH)_j(BZ)_i)-s .
\]
This handles every actual ordered pair after specifying its genuine cohomological parameters. It gives a finite precision procedure for any nonzero vector or exterior vector by increasing precision until a nonzero residue appears. A rigorous truncation bound for each polylogarithm comes from \(n\ell-(j+1)(\ell-1)/(p-1)\to\infty\). An identified zero vector must be treated separately. The genuine parameter of any marked cyclotomic bottom still has to be provided or evaluated to the precision required.

### The two low positive valuation-exponent cases of A161

Under the marked good-normalization assumptions of A161, take \(q=t^2\), \(d=v_p(t)>0\), \(a=v_p(d)\ge1\), \(c_u=v_p(\log_p(t/p^d))-1\), and \(0\le c_u<a\). With \(H=X-r_pZ\), A161's mixed theorem now gives for all such \(a\)
\[
 e=a-\min(c_u,b),\quad b_{\rm mix}=\max(c_u,b),\quad
 w_2=s+\min(c_u,b),\quad w_3=s+c_u+b .
\]
Indeed \(p\mid 2d\), so the true lattices in degrees \(k\) and 2 are diagonal. The contraction and primitive independence argument in A161(c) applies verbatim; its former \(a\ge3\) restriction was only used to ensure the degree-two lattice is diagonal. Its projected coordinates give \(b\le 2d-2\). In that projection a lift of \(p^{-b}\bar Z\) and the saturated \(H\) both have first normalized row zero modulo \(p\), while \((R_{\rm ref}-dm_0)/p^{c_u}\) has first normalized row a unit. The reference congruence applies since \(2d-2k-1\ge a\), following from \(d\ge p^a\), \(p>k+2\). In particular when \(a=1,2\) and \(c_u=0\) the answers are \(e=a,\ b_{\rm mix}=b,\ w_2=s,\ w_3=s+b\), for every bottom.

Put \(s=d-k-1\), \(v_{\rm an}=2d-k-1\), and let \(\nu\) be the true normalized bottom order, allowing infinity. AP66.4 gives \(b=1+\min(\nu,v_{\rm an})\) except when \(\nu=v_{\rm an}\) and the first coefficient of the adjacent bottom minor cancels, in which event \(b=v_{\rm an}+2\). These orders apply to \(H\) since \(v_p(r_p)=d\), the bottom is integral and the perturbation \(r_pZ\) has order at least \(d>s\); also \(H\wedge Z=X\wedge Z\). For \(a=0\) the marked valuation coordinate is already a unit, so \(e=0,\ b_{\rm mix}=b,\ w_2=s,\ w_3=s+b\) by splitting that row.

Project inputs are A96–97 (absolute cohomology coordinates, integral intersection and Tate covolume), AP34a (integral moments), AP63/A130 (actual rational specialization), AP65–66 (marked minors), and A161(c) (primitive independence and the reference congruence). The proof of the diagonal case uses the absolute period sequence directly. The moment basis case uses the project's modern rational specialization theorem; it does not supply an independent proof of that theorem.

### A closed order formula on primitive valuation residues

Keep the marked good-normalization assumptions and \(p\nmid d\). Suppose \(\bar d\notin\{1,\ldots,k\}\) and \(\overline{2d}\notin\{1,\ldots,k-1\}\) in \(\mathbb F_p\). Then \(s=d-k-1\) and the same three cases of (66.4) hold, with critical cancellation tested in the new integral basis.

Indeed write \(A(x)=(1,x,\ldots,x^k)^t\), \(A(\infty)=e_k\), and first remove the raw row units \((-1)^{j+1}(k)_j D^j\). The basis normalized by \(p^{-n}\) then reduces to \(A(1/n)\), for \(1\le n\le M\), since the exceptional column correction is zero modulo \(p\). The AP65.1 formulas show that \(X/t\) and \(Z_{\rm an}/t^2\) now reduce to nonzero scalar multiples of \(A(1/d)\) and \(A(1/(2d))\). The raw bottom with its common scalar removed is \(A(\infty)\). In the Vandermonde coordinates the last coordinate of \(A(1/d)\) is a unit. Projection on the last two components makes both pairs \(A(1/d),A(1/(2d))\) and \(A(1/d),A(\infty)\) independent. Projection on the last three components makes all three independent. To see the projection criterion append the new points to the omitted initial columns \(A(1/n)\), and use the square Vandermonde determinant at distinct points of \(\mathbb P^1(\mathbb F_p)\), expanding on the last row for the point at infinity. Here \(k\ge4\).

Divide those integral coordinates by \(p^n\) to take orders in \(L\). The two largest indices give the unique largest denominator \(p^{2M-1}\) for a minor. The bottom has raw valuation \(M+\nu\) and the analytic vector raw valuation \(2d\). At unequal valuations, the leading minor of the shallower vector with \(X\) survives by the projected pair independence. Its order minus \(s=d-M\) is \(1+\min(\nu,2d-M)\). At equality, if the leading minor on the last two indices cancels, projection on the last three is still rank two by the triple independence. Since \(X\) has nonzero last coordinate, the minor on indices \(M-2,M\) survives at its leading order, giving \(b=2d-M+2\). The identity \(H\wedge Z=X\wedge Z\) and the higher order of \(r_pZ\) leave the argument valid for the marked \(H\). If the residue assumptions fail, the full finite basis and the exterior formula above still apply.

Numerical cross-check. The companion standard-library Python script compares the original normalized polylog columns with the elementary columns in both inclusion directions via modular elimination. Its tail bound is the one above. Across nine primes from 5 to 31, 297 parameter/degree choices passed, including \(k=p-3\) and several nontrivial unit parts. It also checked 2,053,072 instances of the scalar integrality and Frobenius divisibility inequalities through \(k=32\). These computations test the formulas over finite rings. The cohomological identifications use the proved arguments and the named project inputs.
