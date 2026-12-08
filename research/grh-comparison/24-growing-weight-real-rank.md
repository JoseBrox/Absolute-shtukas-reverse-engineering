# CP-054 / CB42–43 — Full real regulator rank on a growing weight family

**Scope:** D/main, F0.5c. New analytic estimate and its application to the actual indexed quotient of CB41. The proof uses the pinned AP24/CB9/CB36 Hodge formula and fixed nonzero normalization factors, and does not use higher p-adic period evaluations. All three channels are assumed active. No independent lower bound on the quotient degree, RAG-P1 or AP4. Expert review pending.

## CB42. A uniform large-weight full-rank theorem

Relabel so \(a\le b\), and use the rectangular lattice \(\mathbb Z+iY\mathbb Z\), \(Y=K(1-a/c)/K(a/c)\ge1\). Retain CB38's indexed classes, \(\eta,\xi_a,\xi_b\), and their actual AP24 polarized real regulators. For every even \(k\) with \(r=k/2+1\ge 2^{32}\), we prove
\[
 \log\|\eta\wedge\xi_a\wedge\xi_b\|_\infty
 =-h_\infty+O(k\log(2+k+Y)),\qquad h_\infty=\log(c/a).
 \tag{42.1}
\]
The constants are absolute. The threshold is deliberately coarse; it is not claimed optimal and no assertion about every smaller even weight is made (CB40 separately proves weight four). This gives a cofinite growing set of weights, which is sufficient for the asymptotic rank issue. The proof below also explains the transition near \(Y\asymp\sqrt r\), where applying CB40's fixed-weight large-\(Y\) inequalities without checking their weight dependence would be unjustified.

### Raw determinant in three actual Hodge coordinates

Use the central, adjacent and next-adjacent monomials with indices \((k/2+j,k/2-j)\), \(j=0,1,2\), in AP24. Put
\[
 F_j(m,n)=\frac{(n^2Y^2)^j}{(m^2+n^2Y^2)^{r+j}},
 \qquad j=0,1,2,
\]
with numerator one for \(j=0\) and omit \((0,0)\). The actual three real series are the sums of \(F_0,F_0-2F_1,F_0-8F_1+8F_2\) with the appropriate character. The triangular cosine-coordinate change is fixed and invertible. AP24 gives each row its factor \(Y^r\) times a nonzero normalization whose absolute log is \(O(k\log(2+k))\), including the polarized symmetric tensor factor; the same bound holds for the inverse of each scale and the normalization of the three class columns.

Use precisely the notation of CB40, now with exponent \(r\): \(s_0=2\zeta(2r)\), \(V_0=(s_0,0,0)\), \(c_r=1-2^{1-2r}\), \(R_o,R_e\) the untwisted odd/even nonzero-\(n\) row sums of the three \(F_j\)'s, \(H_o,H_e\) their \((-1)^m\)-twists, \(R=R_o+R_e\), \(V=V_0+R\), \(H=H_o\). CB40's character identity is independent of \(r\); the raw determinant up to a nonzero weight factor and sign is
\[
 D=\det(V,H,c_r V_0-2R_o-H_e).
\]
In subscripts denoting components (not row sets), set
\[
 E=H_2R_{o,1}-H_1R_{o,2}.
\]
Expanding the determinant, and using the repeated \(R_o\) column, gives
\[
 \begin{split}
 D={}&s_0(2+c_r)E\\
 &+s_0\{H_2H_{e,1}-H_1H_{e,2}
           +c_r(H_2R_{e,1}-H_1R_{e,2})\}
       -\det(R,H,2R_o+H_e).
 \end{split}
\]
All untwisted components are nonnegative and decrease pointwise with the component index. The twisted rows are nonnegative by the positive Fourier transforms below, and each is bounded in absolute value by the corresponding untwisted sum. Let \(H_*=\max_j H_j\). For all \(r\ge3,\ Y\ge1\) elementary integral comparison gives
\[
 R_0\le20Y^{1-2r},\qquad R_{e,0}\le20(2Y)^{1-2r},\qquad
 T_{\ge3,0}\le20Y^{1-2r}3^{1-2r},
 \tag{42.2}
\]
where \(T_{\ge3}\) is the sum of all rows with \(|n|\ge3\), without parity restriction. Indeed \(\sum_m(m^2+B^2)^{-r}\le B^{-2r}(1+4B)\le5B^{1-2r}\) for \(B\ge1\); use the integral bound on the decreasing \(n\)-sum. Since \(2\le s_0\le4\), \(1/2\le c_r<1\), we obtain
\[
 |D-s_0(2+c_r)E|\le 400 H_* R_{e,0}.
 \tag{42.3}
\]
For the last determinant use \(6H_*(2 R_{e,0}R_{o,0}+R_0 R_{e,0})\), since the term with repeated \(R_o\) is zero. For the other errors use \(16H_*R_{e,0}\). This proves (42.3) using \(R_0\le20\). We now give a positive lower bound on \(E\) dominating this error in three ranges.

### Range I: \(1\le Y\le\sqrt r/2\) (concentrated rows)

Let \(C_j\) and \(D_j'\) be the odd-n sums over even and odd \(m\), respectively. Thus \(R_{o,j}=C_j+D_j'\), \(H_j=C_j-D_j'\), and
\[
 E=2(C_2D_1'-C_1D_2').
\]
We use positive direct lattice sums, not a comparison of signed terms. The \(m=0,n=\pm1\) and \(|m|=|n|=1\) terms give
\[
 C_1\ge2Y^{-2r},\qquad D_1'\ge4Y^{-2r}(1+Y^{-2})^{-r-1}.
\]
In the \(n=\pm1\) rows the deficit \(1-F_2/F_1\) is \(m^2/(m^2+Y^2)\). The \(m=0\) term has zero deficit. Dividing the remaining even-m deficit sum by the lower bound for \(C_1\) and multiplying by \(Y^2+1\) bounds it by
\[
 4\sum_{m\ge2,\ m\ {\rm even}}m^2(1+m^2/2)^{-8}<1/64.
\]
Here \((1+m^2/Y^2)^{-r}\le(1+4m^2/r)^{-r}\le(1+m^2/2)^{-8}\) for \(r\ge8\). The elementary last bound follows from the \(m=2\) term \(16/3^8\) and the upper tail \(1024(4^{-14}+4^{-13}/13)\). The remaining \(|n|\ge3\) rows contribute at most \(20r^2 3^{1-2r}\) to the same scaled deficit, by (42.2). This is less than \(1/16\) for \(r\ge64\). Consequently \(C_2/C_1\ge1-1/[4(Y^2+1)]\).

For odd \(m,n=\pm1\), the ratio \(F_2/F_1\le1-1/(Y^2+1)\). The fraction of \(D_1'\) belonging to the other rows is at most \(30\sqrt r(2/9)^r<1/4\) for \(r\ge64\), from (42.2) and the lower bound on \(D_1'\). Thus \(D_2'/D_1'\le1-3/[4(Y^2+1)]\). Combining these,
\[
 E\ge\frac{C_1D_1'}{Y^2+1}
 \ge \frac{4\,2^{-r}}{Y^2+1}Y^{-4r}.
\]
Since \(H_*\le R_0\), (42.2)–(42.3) bound the error relative to \(E\) by \(160000r^2 2^{-r}<1\) for \(r\ge64\). Therefore \(D\ge E>0\). The lower bound, multiplied by \(Y^{3r}\), is at least \(\exp(-O(r\log(2+r)))\) on this range, since \(Y\le\sqrt r\). This estimate is sufficient even with the desired extra factor \(e^{-\pi Y}\) on the lower side of (42.1).

### Range II: \(\sqrt r/2\le Y\le\sqrt r\) (uniform Gaussian transition)

Put \(t_0=r/Y^2\in[1,4]\); this is a real scaling variable, not the Tate nome. For the two rows \(n=\pm1\), divide every component by \(2Y^{-2r}\). Write
\[
 U_j=\sum_{m\in\mathbb Z}(1+t_0m^2/r)^{-r-j},
 \quad V_j=\sum_{m\in\mathbb Z}(-1)^m(1+t_0m^2/r)^{-r-j},
\]
and
\[
 U_M=\sum_m m^2(1+t_0m^2/r)^{-r-2},
 \quad V_M=\sum_m (-1)^m m^2(1+t_0m^2/r)^{-r-2}.
\]
The exact normalized determinant of these two rows satisfies
\[
 r(V_2 U_1-V_1 U_2)=t_0(V_1 U_M-U_1 V_M).
 \tag{42.4}
\]
Indeed subtract the consecutive components and use \(1-(1+t_0m^2/r)^{-1}\).

Let \(U,V,U_M^\infty,V_M^\infty\) denote the corresponding Gaussian sums with \(\exp(-t_0m^2)\). We have \(U\le3,\ |V|\le3,\ U_M^\infty\le12,\ |V_M^\infty|\le12\) by comparison with geometric sums. Poisson summation for the Gaussian gives \(V\ge1/16\) on \(1\le t_0\le4\): retain the frequencies \(\pm1/2\) in the positive sum \(\sqrt{\pi/t_0}\sum_{\nu\in\mathbb Z+1/2}e^{-\pi^2\nu^2/t_0}\), using \(\pi^2<10\) and \(e^{-5/2}>1/16\). Also \(U_M^\infty\ge2e^{-4}>1/32\), and \(V_M^\infty<0\) by the alternating series for \(m\ge1\): \(m^2 e^{-t_0m^2}\) decreases strictly for the integer sequence since \(t_0\ge1\). Thus the limiting right side of (42.4) is at least \(1/512\).

For an explicit uniform estimate let \(\delta=2^{-18}\). Each of \(U_1,V_1,U_M,V_M\) differs from its Gaussian sum by at most \(\delta\) for \(r\ge2^{32}\). Here are bounds that do not presume numerical convergence: for \(|m|\le16\), write \(x=t_0m^2\le1024\). Then
\[
 |(r+j)\log(1+x/r)-x|\le(2x+x^2)/r,\quad
 \min(x,(r+j)\log(1+x/r))\ge x/2\quad(j=1,2).
\]
The mean-value estimate for the exponential, including the factor \(m^2\) for the weighted sums, bounds the total finite error by
\[
 \frac{2}{r}\sum_{m\ge1}(8m^4+16m^6)e^{-m^2/2}<8192/r.
\]
One can verify the constant by replacing the exponentials by \(2^{-\lfloor m^2/2\rfloor}\), summing \(m=1,\ldots,7\), and using a geometric tail from \(8\) with ratio at most \(1/2\). For \(|m|>16\) both the Gaussian and approximating terms are bounded by \((1+m^2/8)^{-8}\), also for the absolute twisted series. Including \(m^2\), the error tail is at most \(4\cdot8^8/(13\cdot16^{13})\). The sum of the two error bounds is less than \(\delta\) for the stated threshold. These rational constant inequalities are also checked in the accompanying script. The product error on the right of (42.4) is at most \(4(30+2\delta)\delta<1/1024\). Thus the \(n=\pm1\) contribution to \(E\) is at least \(Y^{-4r}/(256r)\).

Adding the other odd rows changes \(E\) by at most \(4R_0 T_{\ge3,0}\le1600Y^{2-4r}3^{1-2r}\), since both components of each row are bounded by its untwisted component zero. As \(Y^2\le r\), the error relative to the preceding lower bound is at most \(409600r^2 3^{1-2r}<1/2\) for \(r\ge64\). Therefore \(E\ge Y^{-4r}/(512r)\). In (42.3) the error relative to this bound is at most \(163840000r^2 4^{-r}<1\) for \(r\ge64\). Hence \(D\ge E>0\) and, as in Range I, \(Y^{3r}D\ge\exp(-O(r\log(2+r)))\).

### Range III: \(Y\ge\sqrt r\) (Fourier ratios)

For \(B=|n|Y\), \(\nu\in\mathbb R\), put \(z=2\pi B|\nu|\) and
\[
 J_s(z)=\int_0^\infty x^{s-3/2}\exp(-x-z^2/(4x))\,dx.
\]
The Fourier transform of \(B^{2j}(m^2+B^2)^{-r-j}\), regarded as a function of the real variable \(m\), is
\[
 B^{1-2r}\sqrt\pi\,J_{r+j}(z)/\Gamma(r+j).
\]
The formula follows by the Gamma integral and Gaussian Fourier transform; at zero frequency take the ordinary integral. All transforms are positive. Integration by parts gives
\(J_{s+1}=(s-1/2)J_s+(z^2/4)J_{s-1}\).
For \(s=r,r+1,\ r\ge8\), a nonzero half-integer frequency has \(z^2\ge9r\). The recurrence bounds
\[
 \frac{J_s}{J_{s-1}}\le s-\tfrac32+
                 \frac{z^2}{4(s-\tfrac52)},\qquad
 \frac{J_{s+1}}{sJ_s}
 \ge 1-\frac1{2s}
     +\frac{z^2}{s[4(s-\tfrac32)+z^2/(s-\tfrac52)]}
 \ge1+\frac1{2s}.
\]
For the first inequality use \(J_{s-1}/J_{s-2}\ge s-5/2\). For the last, \(z^2(1-1/(s-5/2))\ge 9r(1-1/(r-5/2))>4r\ge4(s-3/2)\). Hence by Poisson summation \(H_2\ge(1+1/(2(r+1)))H_1,\ H_1\ge H_0>0\). This estimates the Fourier ratios uniformly in the weight (the fixed-weight bound of CB40 is not used for large \(r\)).

Since \(R_{o,2}\le R_{o,1}\),
\[
 E\ge H_2 R_{o,1}/(2r+3).
\]
In the \(n=\pm1\) rows retain \(|m|\le Y/\sqrt r\). Every such \(F_1\ge Y^{-2r}/6\) using \((1+1/r)^{r+1}\le2e<6\), so \(R_{o,1}\ge Y^{1-2r}/(4\sqrt r)\). In (42.3) \(H_*=H_2\) and the error relative to \(E\) is at most \(192000r^2 4^{-r}<1\) for \(r\ge64\). Thus \(D\ge E\). The positive central Fourier term for \(n=1,\nu=1/2\), estimated exactly as AP24b by its saddle interval, gives
\[
 H_0\ge Y^{-r}\exp(-\pi Y-O(r\log(2+r))).
\]
For that estimate the integration variable before rescaling by \(B^2\) can be restricted to \([\pi/(2Y),(\pi/(2Y))(1+Y^{-1/2})]\); the exponent loss is bounded, and the Gamma denominator contributes \(O(r\log(2+r))\). Multiplying \(D\ge E\) by \(Y^{3r}\) now gives the lower bound \(\exp(-\pi Y-O(r\log(2+r)))\), since the extra factor \(Y\) is at least one.

All the exponential inequalities above, for instance \(160000r^2 2^{-r}<1\), follow by checking at \(64\) and decreasing successive ratios, with \((r+1)^2/r^2\le(65/64)^2<2\). No asymptotic sign assumption replaces the explicit determinant estimate. Finally multiply the raw lower bound in each range by the nonzero Hodge-coordinate and column scales from AP24, as at the start of the proof. The actual triple norm dominates this particular minor. For the matching upper bound use AP24's upper class norms and the moving difference's upper bound \(\log\|\xi_a\|\le-\pi Y+O(k\log(2+k+Y))\). Since \(\pi Y=h_\infty+O(1)\), this proves (42.1). Full real rank follows because the minor never vanishes.

## CB43. The actual common quotient comparison on a growing set

For each retained even \(k\) with \(k/2+1\ge2^{32}\), use the original indexed class lattice, rational plane \(B=\eta\wedge U\), marked kernel \(K=\mathbb Q(b e_a-a e_b)\) and quotient \(Q\) of CB38/CB41. No target is assigned from the desired inequality. CB42 gives full real rank, hence the actual positive exterior metric on \(B_\mathbb R\) and positive quotient metric on \(Q_\mathbb R\). The finite lattices \(M_\ell=\ell^{\mathbf1_{\ell\rm\,active}}\operatorname{im}(\eta\wedge\Lambda_\ell^U\to Q_\ell)\) are unchanged from CB41. The exact subspace-quotient lattice and metric sequence is retained.

By CB9 and (42.1), \(\log\|e_a\wedge e_b\|=-h_\infty+O(k\log(2+k+Y))\). CB36 and CB9 give
\(\|b e_a-a e_b\|\le a\exp(O(k\log(2+k+Y)))\).
The Euclidean quotient formula of CB41 and \(\|\bar e_a\|\le\|e_a\|\) then give both directions
\[
 \log\|b e_a-a e_b\|=\log a+O(k\log(2+k+Y)),
 \quad
 \log\|\bar e_i\|=\log(n_i/c)+O(k\log(2+k+Y)).
\]
Use the unchanged finite CB41.1–2. Consequently the same rational maps \(e_i\mapsto\bar e_i\) have two-sided all-place comparison cost
\[
 O(k\log(2+k+h)+\log D_k+\log G_*).
\]
This is now uniform at the growing retained weights \(K_*=O((1+h)^{1/5})\), omitting an absolute finite initial set. The omission is a deliberate asymptotic choice (the very conservative explicit threshold could be reduced substantially); CB40 retains a separate fixed weight-four comparison. For any growing subset of the range the common indexed quotient therefore inherits the matched full-height determinant and actual independent short carried columns on those same lines, with per-weight \(o(h)\) source error. In particular on the full cofinite growing family the retained rank differs from the original \(w\) by at most an absolute constant; for adaptive bands see CB45. No new assertion is made for triples with only two active channels.

The actual marked kernel still has log covolume \(\log a+O(k\log(2+k+h)+\log D_k+\log G_*)\), and the quotient degree is
\[
 \log\operatorname{covol}(M_k)
 =\log R_*-h+O(k\log(2+k+h)+\log D_k+\log G_*).
\]
Thus we close the growing real-rank/metric problem in this scope, **not** the independent lower-bound problem. This is the same indexed class quotient, not a newly descended higher filtered coefficient category. Its active-place arithmetic maps and their open inverse orders are still CB38–39. No conclusion of AP4 or RAG-P1 follows.

**Verification scope:** check_growing_rank_and_dwork.js checks the rational majorants and exponential thresholds used in the proof. The three-range theorem follows from the analytic inequalities, not tests of finitely many weights. AP24's actual Hodge formula and nonzero normalization factors, CB9, CB36, CB40 and CB41 are the pinned inputs. Independent mathematical review pending; no kernel verification or actual period computation.
