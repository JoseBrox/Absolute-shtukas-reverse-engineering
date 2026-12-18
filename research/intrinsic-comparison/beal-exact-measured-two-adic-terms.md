# Exact charged gains on the measured rational \(D\) fibres at two

**Scope and provenance.** This computes the exact best local gain for the displayed \(D\) profile and the six allowed flags when \(B\) or \(C\) has order \(m\ge4\) at two in a primitive rational-integer sum \(A=B+C\) on \(D\). The same-symbol source is OpenAI’s [*Beal’s conjecture and primes of order three*, pinned at d8a83e95f2784780115951f4e26343f0de305676](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex). Use the [fibre and six target rows, raw lines 720–829](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L720-L829), [flag fees and contact, lines 867–923](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L867-L923), [actual slot integral and normalization, lines 1215–1241](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1215-L1241), and [the two-adic rational \(D\) proof, lines 2179–2315](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2179-L2315). The calculation uses the actual shared-slot parameterizations in [the exact conormal note](beal-two-layer-slot-pivots.md); it replaces neither the global height comparison nor the distinct Lean proof. The \(A\)-even case is in [the normalized fibre note](beal-a-even-exact-weight.md).

## 1. Arithmetic coefficient classes, including the cyclotomic half-order

Use \(z=r\) for even \(B\), or \(z=1/r\) for even \(C\), and put \(\epsilon=1\) or \(-1\) respectively. The source gives \(z^2\in\mathbf Q_2^\times\), \(v(z)=m/2\) and
\[
       U^3-\epsilon=\frac{2\epsilon z}{1-z}.
\]
For each of the six marks there is a distinguished flag with \(v(s)=c=1+m/2\) (short when \(B\) is even, long when \(C\) is even). Here \(s\) is its chart slope, not the cover parameter \(z\). Put \(\delta=v(\partial s)\).

**A dyadic cyclotomic identity.** Take the source’s \(\xi=2-\langle2\rangle\) and a compatible sequence of roots of unity defining the bracket of \(-1\). The element \(\xi_{\rm cyc}=1+\langle-1\rangle\) lies in \((\xi)\). Modulo two, its tilt coordinate and that of \(\xi\) both have tilt value one; in particular \(\xi_{\rm cyc}/\xi\) is a unit. More explicitly, if \(U=\theta(\xi_{\rm cyc}/\xi)\), then
\[
       U\equiv-i\pmod{2\mathcal O_{\mathbf C_2}},\qquad
       \partial\log(-1)=U,\qquad v(1+U)=1/2 .
 \tag{1}
\]
Indeed the reduction of the ratio in the tilt is the ratio of the coordinate \((\zeta_{2^{j+1}}-1)_j\) to the coordinate of a bracket of \(2\), with sharp values computed by compatible limits. Thus its sharp value modulo two is the limit of
\[
   b_j=\frac{(\zeta_{2^{j+1}}-1)^{2^j}}{2}.
\]
Here \(b_1=-i\), and for \(j\ge2\) the quotient \(b_j/b_{j-1}\) is \(((\zeta-1)/(\zeta+1))^{2^{j-1}}\) with \(\zeta=\zeta_{2^{j+1}}\). The unsquared ratio differs from one by valuation \(1-2^{-j}\); a square makes this at least \(3/2\), and further squares preserve it. This proves the residue in (1) and its valuation consequence. Reversing the chosen sign of \(i\) gives the same assertion modulo two. Finally \(-1-\langle-1\rangle=-\xi_{\rm cyc}\) gives the first-order identity with the source’s sign convention.

If \(m\) is odd, the unramified logarithmic congruence for \(z^2\) gives \(v(\partial\log z)=-2\) exactly. If \(m\) is even, write \(z=2^{m/2}a\) and \(\eta=a^2\in\mathbf Z_2^\times\). For \(\eta\equiv1\bmod4\), \(a\) is unramified: solving \(b+b^2=(\eta-1)/4\) over an unramified extension by Hensel gives \(a=1+2b\), up to sign. For \(\eta\equiv3\bmod4\) write \(a=i b\) with \(b\) unramified, by applying this to \(-\eta\). Then \(\partial\log i=U/2\) with compatible brackets. In this way the negative part of
\[
 \partial\log(U^3-\epsilon) \equiv
                 (m/2+1)/2+\partial\log a
                 \pmod{\mathcal O_{\mathbf C_2}}
\]
is completely determined for even \(m\); the formula follows by factoring \(2\epsilon z/(1-z)\) and using the integral logarithmic derivative of \(1-z\). For odd \(m\) it is exactly of value \(-2\). Here, and only in this display, \(U\) within \(U^3-\epsilon\) denotes the source cover coordinate, not the cyclotomic unit in (1). Passing to the flag slope changes no negative part: factoring off the other two unit roots and the unit fractional-linear chart factors gives only integral logarithmic corrections. Their integrality follows by the polynomial rule, since the derivative of the cube at the unit \(U\) and the determinant of the chart are units and \(c\ge3\).

The resulting arithmetic classes are
\[
\begin{array}{c|c|c}
 \text{measured order or square class}&\delta& K\\ \hline
 m\ \text{odd}&c-2&(3c-3)/2\\
 m\equiv0\bmod4,\ \eta\equiv1\bmod4&c-1&(3c-1)/2\\
 m\equiv0\bmod4,\ \eta\equiv3\bmod4&c-1/2&3c/2+1/4\\
 m\equiv2\bmod4,\ \eta\equiv1\bmod4&\ge c&3c/2\\
 m\equiv2\bmod4,\ \eta\equiv3\bmod4&c-1&(3c-1)/2
\end{array}
\tag{2}
\]
where \(K\) is the intercept used below. In the half-order case we also know more than the order: with \(L=\partial\log s\), \(L\equiv(1-i)/2\bmod\mathcal O_{\mathbf C_2}\) by (1). Each state in (2) is independent of the root chosen in the cubic fibre. In particular the two order-four classes occur in genuine primitive rational \(D\) fibres \((A,B,C)=(3,16,-13),(1,16,-15)\), respectively, or their swaps. These are not assertions about powered Beal triples.

## 2. Exact pair and a sharp triple envelope

Let \(\tau=w u/2\) be the value of the common bracket at the lower receiver. Write \(F_2,F_3\) for the sums of the actual local pivots with weights \(1,1/2\), respectively \(1,1/2,1/4\), before flag charge or division by \(R_D\). The result is
\[
 \begin{split}
 F_2(\tau)&=\min\{1+3\tau,\ c/2+\tau,\ K-\tau,\ (5c+2)/2-3\tau\}
                    \qquad(\tau\ge0),\\
 F_3(\tau)&\le G_3(\tau):=\min\{7/4+4\tau,\ 1+c/4+2\tau,\ (3c+1)/4\}.
 \end{split}
 \tag{3}
\]
For \(0\le\tau\le c/2\), the **exact** triple formula includes only one further possible line in that minimum, namely \(\delta+(3c+4)/4-2\tau\); ignore the line if there is no negative-conormal interval (in particular if \(\delta\ge c\)). The optimizing weights below attain the simpler envelope \(G_3\) on the whole triple band.

Here are the kernel checks. Label an upper slot by \(q=2\) or \(4\), and write \(E_q=p-p^q\) for the residue of the lower uniformizer there, of value one. In the first orientation \(\tau\le c/2\) the lower conormal parameter has value \(\delta-2\tau\). In the integral branch the actual upper normalized coefficients \(M_q,N_q\) of the previous-slot kernel have values \(c-2q\tau,\,2\), respectively: the competitor in the first one has value \(1+q\delta-2q\tau>c-2q\tau\). In the negative branch the values are \(c-q\delta,\,1+c-2q\tau\), because the nonintegral competitor strictly dominates \(E_q\). The lower sum is \(\min(2\tau,\delta)\). These give the first-side pair formula.

For the triple, after middle zero let \(r\) be the ratio of the other coefficient to the chosen middle pivot coefficient. The aligned lift of \(r\) at the last receiver has residue \(r^2\); the other free variable gives the selected last coefficient times a factor of value one. Here the two terms in the last subtraction always have **different** values. In the integral branch with middle \(N_2\) chosen, the normalized last orders are \(c-8\tau,3\): the competing \(N_4 r^2\) has value \(2c-8\tau-2>c-8\tau\). With middle \(M_2\) chosen the last orders are \(4-c,c+1-8\tau\), since \(M_4r^2\) has value \(4-c<2=v(N_4)\). In the negative branch with middle \(M_2\) chosen, the last orders are \(c+1-8\tau,c+1-4\delta\), with the first smaller because \(\tau\ge\delta/2\). With middle \(N_2\) chosen they are \(c-4\delta-1,c+2-8\tau\). Add each last minimum with base \(4\tau\) and weight \(1/4\). The resulting successive triple pieces have slopes \(4,2,0,-2\) and the intercepts stated in (3), with adjacent pieces meeting at the respective switches.

For the opposite normalization \(\tau\ge c/2\) put \(h=c-\delta\) (the case \(\delta\ge c\) means \(h\le0\)). In the negative-conormal branch, which occurs only if \(h>0\), the normalized middle coefficients satisfy
\[
 M_2=-2+(1-s)/L^2,\qquad
 v(N_2)=1+4\tau-2c,\qquad L=\partial\log s .
\]
If \(h=1,2\), then \(v(M_2)=1\). If \(h=1/2\), (1) and the unit chart calculation give \(L\equiv(1-i)/2\bmod\mathcal O_{\mathbf C_2}\). Hence \(2L^2\equiv-i\bmod2\mathcal O_{\mathbf C_2}\), so \(v(2L^2-(1-s))=1/2\) and \(v(M_2)=3/2\). This is a genuine phase cancellation of the two terms of value one; disregarding it gives the wrong upper transition. The lower sum in this branch is \(\delta\) and the middle base is \(c-2\tau\).

In the integral-conormal branch the middle second coefficient has value \(2\). The first coefficient has value \(4\tau-2c+1-2h\) for \(h=1,2\); for \(h=1/2\) its value is \(4\tau-2c+1/2\); for \(h\le0\) its value is \(4\tau-2c\). For the tie case, the integral-branch coefficient is minus the negative-branch coefficient multiplied by the aligned bracket of the lower conormal parameter, which gives the displayed value without a new cancellation claim. For the other cases the two values are unequal. The lower sum is now \(2c-2\tau\). This proves \(F_2\) globally in (3).

Here is an explicit bound for the last slot beyond \(\tau=c/2\), avoiding an unnecessary higher-order cancellation claim. If \(h=1,2\) and the lower conormal is negative, the middle uses \(M_2\) and the free last coefficient \(M_4\xi_1\) has value two. Thus \(F_3\le K-\tau+(c+2-4\tau)/4\), no greater than the plateau. If \(h=1/2\) in the negative branch, first suppose it uses \(N_2\): the two last values are \(1,2+8\tau-4c\), so \(F_3=(3c+1)/4\). If it uses \(M_2\), they are \(8\tau-4c,2\); since \(\tau<(c+1/2)/2\), this again gives the plateau. In the integral-conormal branch with middle \(M_2\), use the free coefficient \(M_4\xi_1\). Its values for \(h=1,2\), \(h=1/2\), and \(h\le0\) are respectively \(8\tau-4c+2-4h,\ 8\tau-4c,\ 8\tau-4c+1\). Adding the pair and the shifted third bound gives at most the plateau in all three cases. If integral-conormal middle uses \(N_2\), use \(N_4\xi_1\) of value three; then \(F_3\le 11c/4+7/4-4\tau\), and this switch never occurs below \(\tau=c/2+3/8\). This is also at most the plateau and completes (3).

## 3. Exact optimum with the source’s fees

Use \(A_0=5/4\), \(B_0=2\) for the band endpoints (not the terms in the arithmetic sum). The raw exact integral is
\[
 \int_1^{A_0}F_3(wu/2)\frac{du}{u^2}
 +\int_{A_0}^{B_0}F_2(wu/2)\frac{du}{u^2}.
\]
Replace \(F_3\) by \(G_3\) to bound it above by a concave function of \(w\), since both terms are minima of affine functions. Subtract the real source fee \(S_j w\) and divide by \(R_D=13/10\). The envelope is attained at the following stationary weights, so these give exact global optima for this local profile.

* **Long flag** \(S_1=\frac12\log(2\sqrt3)\):
  \[
          w_L=\frac{c-2}{\sqrt{5\sqrt3}},\qquad
          g_L=\frac{10}{13}\bigl(1-c/5+w_L\bigr).
  \tag{4}
  \]
  The pair crosses only the lower switch at \(t=(c-2)/(2w)\). The triple is its middle linear piece \(1+c/4+wu\). The integral’s constant part is \(1-c/5+w\) and its logarithmic part is \(w(\log t+\frac12\log(8/5))\), which cancels the fee at the stationary point. Here \(t=\sqrt{5\sqrt3}/2\in(A_0,B_0)\). On the triple band, \((c-3)/8\le wu/2\le(2c-3)/8<c/2\), and the upper pair switch is beyond \(B_0\), by these \(w_L\) bounds for \(c\ge3\).
* **Short flag** \(S_0=\frac12\log(2/\sqrt3)\): set
  \[
                  b_1=K-c/2,\qquad b_2=(5c+2)/2-K,\qquad t_*=\sqrt{5/\sqrt3}.
  \]
  The triple is the plateau. If \(b_2/(b_1/t_*)\ge2\), the pair crosses only the first upper switch and
  \[
      w_S=b_1/t_*,\qquad
      g_S=\frac{10}{13}\left(\frac{11c+1}{20}-\frac K2+w_S\right).
  \tag{5}
  \]
  Otherwise it crosses both upper switches, and
  \[
       w_S=\sqrt{\frac{b_1b_2}{e^{S_0}\sqrt{10}}},\qquad
       g_S=\frac{10}{13}\left(-\frac{7c}{10}-\frac9{20}+2w_S\right).
  \tag{6}
  \]
  Indeed the upper switches are \(u_1=b_1/w,u_2=b_2/w\). In the first case the logarithmic derivative of the integral is \(\log u_1-\frac12\log(A_0B_0)\), in the second it is \(\log(u_1u_2)-\frac12\log A_0-\frac32\log B_0\). Equating it to \(S_0\) gives the displayed weights. The constant terms result from integrating the successive intercepts; the logarithmic terms cancel the fee at stationarity.

For clarity, none of the short candidates silently crosses another breakpoint. One has \(5/3<t_*<7/4\), \(e^{S_0}\sqrt{10}=2t_*\), \(c-3/2\le b_1\le c+1/4\), and \(b_2\ge c+3/4>b_1\). In the one-switch case \(u_1=t_*\in(A_0,B_0)\), \(u_2\ge B_0\), and \(w_S>(4/7)(c-3/2)\). In the two-switch case \(b_2/b_1<2/t_*\) gives \(b_2/2<w_S<b_1/t_*\), whence \(A_0<t_*<u_1<u_2<B_0\). These lower weight bounds imply both \(A_0w_S\ge(c-2)/2\) (no lower pair switch) and \(w_S\ge(2c-3)/4\) (the whole triple band reaches the plateau). In both cases \(w_S\le b_1/t_*<(3/5)(c+1/4)\le4c/5\), keeping the whole triple band in the exact first orientation. This supplies achievability of the upper envelope at the stationary weight, rather than a critical point of a lower bound.

## 4. The other flags cannot improve this optimum

The cyclic site rotation is projectively the integral matrix \(\left(\begin{smallmatrix}0&1\\-1&1\end{smallmatrix}\right)\), by substituting \(U\mapsto\zeta U\) in the source’s row. Thus one may compare the two flags of the same residue at \(U=\pm1\), and use the shared second basis row \((1,0)\). Their slopes are exactly \(s\) and \(-2-s\). The latter has contact one, and its first-order coefficient has valuation zero: \(-2-s=-2(1+s/2)\), the second factor has integral logarithmic coefficient (because \(c\ge3,\delta\ge c-2\ge1\), and \(\partial(s/2)\) is integral), whereas \(\partial\log(-2)\) has value \(-1\). In the exceptional edge \(c=7/2,\delta=3/2\), the same derivative bound still gives integrality. The four other flags have contact zero, since they reduce to different classes.

With \(c'=1,\delta'=0\) for the opposite flag, use just the available \(N\)-column upper bounds from the two-layer graph. For \(0\le\tau\le1/2\), the pair and triple totals are at most \(1-\tau,7/4-2\tau\); for \(1/2\le\tau\le1\), at most \(\tau,2\tau-1/4\); for \(\tau\ge1\), at most \(7/2-3\tau,9/2-4\tau\). In the triple bounds the free middle-kernel variable multiplies the \(N\) column at the last receiver by \(\xi_1\), adding valuation one. These estimates give per-band upper bounds \(1,7/4\); hence its raw normalized gain is at most \(1/2\), even without the fee. For contact zero one may at each read use the pure \(Y_1\) or \(Y_2\) column with all preceding powers of the \(\xi_i\); the independent baseline minimum is nonpositive and the scalar gluing increment integrates to \(R_D/2\). Its gain is at most \(1/2\) as well. The optimized measured gains exceed \(1/2\) already at \(c=3\) and cannot decrease for \(c\ge3\): the long expression is increasing in \(c\), and the short uses the smaller fee on the same \(F_2,G_3\) templates. Thus (4)–(6) are the best local gains over the source’s six allowed flags, not merely the best weights after specifying the measured flag.

## 5. Order-four controls and normalized savings

Both dyadic square classes actually occur in the rational \(D\) fibre: \(A=3,B=16,C=-13\) has \(\eta=1/13\equiv1\bmod4\), and \(A=1,B=16,C=-15\) has \(\eta=1/15\equiv3\bmod4\), with swaps for the long orientation. Both triples are primitive, have \(A\) smallest in modulus, and have even order four. These are examples in the source’s named cover, not powered Beal triples. For \(c=3\) the exact normalized charged gains are
\[
\begin{array}{c|c|c}
 &w&g\\\hline
\text{long, either class} &1/\sqrt{5\sqrt3}&0.5690837299\ldots\\
\text{short, unramified class} &5/(2t_*)&0.9010888293\ldots\\
\text{short, ramified unit class} &\sqrt{(195/16)/(e^{S_0}\sqrt{10})}
 &0.9520393134\ldots .
\end{array}
\]
The exact values are (4)–(6); rounded decimals are descriptive only. Here \(b_2=0\) in the source’s height correction. With its displayed targets \(4G_0(4)\) and \(4G_1(4)\), the saving \(-\lambda_v\) is respectively \(>.3646,\ >.4131,\ >.4640\) (long, short unramified, short ramified); the inequalities can also be certified by taking rational bounds in the exact fourth-root expressions. On either square class all six marks have the same relevant \(\delta\) and fee type, so the value passes to the source’s fibre mean for that ordering. These are local improvements over the pinned order-four lower bounds. They do not assume the existence of a powered primitive Beal solution, re-evaluate the source’s global archimedean fees, or claim a new global theorem.

An [independent exact rational checker](../../computations/audit_beal_measured_exact.py) audits the breakpoint formulas, cyclotomic residue tests, and strict saving bounds.
