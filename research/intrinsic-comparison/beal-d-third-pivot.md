# The third local reading on a ramified Beal D short flag

The pinned [Beal D contact calculation](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2047-L2083) uses the first two powers of the Fontaine parameter on its measured flags, with the [width-two quotient and weighted inputs](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1432-L1510) defined separately. We keep the original short flag and integral inputs, and declare a third local width. Unlike the [unramified X calculation](beal-x-third-pivot.md), an apparently harmless flag unit can cease to have an integral representative at this width. Its extra term nonetheless does not change the third numerical pivot on this flag.

## The exact flag unit and its first failure

Use a good prime \(p\ge5\), with measured term order \(m\ge3\), contact \(c=m/2\), and the [D short mark of CP-316](openai-beal-good-prime-pivot-optima-and-marked-ramification.md). In the marked cover take \(T_0^2=p^m u\) with \(u\) an unramified unit, \(U_0=((1+T_0)/(1-T_0))^{1/3}\equiv1\), \(\rho=\zeta-\zeta^2\), and the short basis \(\alpha=(0,1),\beta=(1,0)\). As a function of \(T=T_0\) the row parameter is \(s=T\,h(T)\), where
\[
 h(T)=\frac{(1-U_0)/T}{\rho-\zeta^2(U_0-1)} .
\]
The old implicit polynomial for \((U_0-1)/T\) has unit derivative at the chosen simple root. In particular \(h\) is a unit with \(h(0)=-2/(3\rho)\) and \(h'(0)=2/(9\rho^2)=-2/27\). These identities follow from \(U_0=1+2T/3+2T^2/9+O(T^3)\); the derivative stays a unit at the actual positive contact. This uses the named complement \(\beta\).

Write \(\mathscr A=A_{\inf}\), \(P=\langle p\rangle\), \(\xi=p-P\), and \(H_3=\mathscr A[1/p]/\xi^3\). For a bracket \(\tau\) of \(T_0\), use the compatible bracket \([u]=\tau^2/P^m\) of \(u\). The unramified unit has canonical integral lift \(\widehat u\); its ratio with \([u]\) is \(1\bmod\xi\). Its half-binomial expansion gives an integral unit representative \(C_u=(\widehat u/[u])^{1/2}\bmod\xi^3\). Hence the true algebraic lift is
\[
 \widetilde T=\tau C_u(1+\xi/P)^c .
\]
This follows also from the square equation and the nonzero evaluation of \(2T_0\). The unit adjustment is inside \(\mathscr A\) and must not be silently set to one.

If \(m\ge4\), \(\tau/P^j\) is integral for \(j\le2\), so Hensel on the old simple root gives an integral unit \(h(\widetilde T)\). If \(m=3\), set \(T_{\rm int}=\tau C_u(1+c\xi/P)\), which is integral since \(c-1>0\). The omitted width-three term is \(\xi^2 Q\), with
\[
 v_p(\theta Q)=c-2=-1/2
\]
since \(\binom{3/2}{2}=3/8\) is a unit. The old simple-root polynomial defines \(h(T_{\rm int})\) by integral lifting modulo \(\xi^3\); the exact difference in \(H_3\) is \(\xi^2 Q h'(T_0)\), understood with the evaluation of the last factor. Thus \(h(\widetilde T)\) has **no integral representative at width three**. If it did, its difference from \(h(T_{\rm int})\), already zero at width two, would belong to \(\xi^2\mathscr A\) modulo \(\xi^3\); applying the principal evaluation kernel twice shows the coefficient would have integral evaluation. Here it has valuation \(-1/2\). This nonabsorption statement is for the named short basis; it is not an invariant of every choice of complement.

## An integral change of complement repairs the unit

Replace \(\beta\) by \(\beta_k=\beta+k\alpha\) for \(k\in\mathbb Z\), keeping the same projective row. Its parameters become \(s_k=s/(1-ks)\) and \(h_k=h/(1-kTh)\), so
\[
 h'_k(0)=h(0)^2(k+1/2).
\]
At \(m=3\) the same integral comparison at \(T_{\rm int}\) shows that the new normalized unit has an integral width-three representative **if and only if** \(p\mid 2k+1\). If its derivative is nonzero modulo \(p\) the same negative valuation persists. If it vanishes modulo \(p\), the derivative at \(T_0\) has valuation at least one, since the special value is divisible by \(p\) and \(v_p(T_0)=3/2\); the residual then has nonnegative evaluation and can be lifted by \(\theta:\mathscr A\to\mathcal O_{\mathbb C_p}\).

This repair preserves the old weighted input module for \(x\ge0\). The basis change is a shear of the second input by \(k\) times the first, with \(T_{\rm weight}\mathscr A\subseteq T_{\rm weight}^{-1}\mathscr A\) for the weighted bracket \(T_{\rm weight}\). The projective rescaling by \((1-k\widetilde s)^{-1}\) is an evaluation unit, so it leaves every successive pivot unchanged on its preceding kernel. One can use \(k=(p-1)/2\) at a chosen prime. For a fixed integer \(k\), its repair congruence cannot hold at every good prime; any finite list admits a choice by the Chinese remainder theorem. The half-shear \(k=-1/2\) is not one integral source complement, but over \(\mathbb Z[1/2]\) it gives an even stronger control. In this chart
\[
 s_{\rm sym}=\frac{s}{1+s/2}=\frac{2(1-U_0)}{\rho(1+U_0)} .
\]
For \(v=(U_0-1)/(U_0+1)\), one has \(T_0=v(3+v^2)/(1+3v^2)\). Thus \(E=v^2\) is the small root of \(E(3+E)^2-T_0^2(1+3E)^2=0\), with simple derivative \(9\) on reduction. As \(T_0^2\) is unramified, \(E\) and \(h_{\rm sym}=-(2/\rho)(1+3E)/(3+E)\) are unramified. The symmetric-chart normalized unit therefore has a canonical integral lift at every width, not just width three. This gives another proof of the width-three repair criterion: \(h_k=h_{\rm sym}/(1-(k+1/2)T_0h_{\rm sym})\), and integrality is equivalent to integrality of \((k+1/2)\widetilde T\) in the named chart. The nonabsorption at \(k=0\) is a real fixed-chart distinction, not a basis-invariant obstruction. The repair concerns the **normalized unit**, not the ramified slope: at \(m=3\), an integral representative of \(\widetilde s_k\) would give one of \(\widetilde T\) by the inverse Möbius expression \(\widetilde s_k/[h_{\rm sym}(1+(k+1/2)\widetilde s_k)]\), whose denominator is an evaluation unit.

For odd \(m=2e+1\) the same marked-unit test extends to any finite width \(N\). Choose a compatible \(B_0^2=P\) and a canonical unramified unit \(\widehat a\) with \(\widehat a^{\,2}=\widehat u\) and sign fixed by \(\theta(\widehat a B_0)=p^{-e}T_0\). Then
\[
  \widetilde T=\widehat a\,p^e B_0(1-\xi/p)^{-1/2}\pmod{\xi^N}.
\]
The coefficient of \(\xi^j\) in \((k+1/2)\widetilde T\) has valuation
\(e+v_p(k+1/2)+\tfrac12-j+v_p\binom{2j}{j}\) under evaluation. This expansion uses literal \(p\) rather than the bracket, so it avoids extra carry terms. Sufficiency follows by taking the displayed integral terms. For necessity, subtract the preceding integral terms at the first failed coefficient and apply the principal kernel successively; the negative evaluated coefficient precludes an integral representative. Therefore the exact width-\(N\) requirement on an integer complement is
\[
 v_p(2k+1)\ \ge\ \max_{0\le j<N}\bigl(0,j-e-v_p\binom{2j}{j}\bigr).
\]
No fixed integer \(k\) works at every width even at one such prime: for \(j=p^a\), the central binomial coefficient is \(2\bmod p\) by expanding \((1+X)^{2p^a}\) in characteristic \(p\). A finite prescribed width does admit an integral shear, and the compatible limit is the local half-shear. This is an integrality test for a marked unit, not an assertion about pivots beyond the third.

## The extra term does not change the third pivot

In the width-three row absorb the integral units \(C_u\) and \(h(T_{\rm int})\) into the free second input when \(m=3\), or \(C_u\) and \(h(\widetilde T)\) when \(m\ge4\). The ratio on factoring out the better leading column is \(D(1+\xi/P)^n(1\pm\xi^2J)\), with \(n=c\) on \(x\le c\), \(n=-c\) on \(x\ge c\), \(r=|c-x|=v_p(\theta D)\). The residual \(J\) has valuation \(-1/2\) at \(m=3\) and may be taken zero otherwise. The leading column valuation is \(b=\min(x/2,c-x/2)\), as in the two-width comparison.

With \(t=v_p(n)=v_p(m)\), the [two-input elimination in CP-377](beal-x-third-pivot.md) is unchanged in the first two steps. The base third coefficient has valuation \(v_2=r+v_p(\binom n2+nt)-2\), and the residual term changes that coefficient by an element of valuation \(r-1/2\) at \(m=3\). This is strictly larger than \(\min(0,2r-2)\) for every \(r\ge0\), so it cannot change the minimum \(\min(0,2(r+t-1),v_2)\). The elimination applies because \(n\in\mathbb Z_p\) even at half-integer contact and uses the independent evaluated ideals in the same actual \(A_{\inf}\) inputs. Consequently the old width-two minima and the declared third minimum are exactly
\[
 I_1=b,\qquad I_2=2b+\min(0,r+t-1),\qquad
 I_3=3b+\min(0,2(r+t-1),r+v_p(\tbinom n2+nt)-2).
\]
Since \(\binom n2+nt=n(n+2t-1)/2\), the piecewise correction is the X table with \(n=\pm m/2\). In particular mirrored choices \(x=c-r,c+r\) have identical \(I_1,I_2\), and differ in \(I_3\) by \(\max(0,\min(r,2-r))\) exactly in the residue classes \(m\equiv\pm2\pmod p\) (else the difference is zero). The lower side is larger for \(m\equiv2\), the upper for \(m\equiv-2\). This is a distinction between the two numerical pivot outputs and the third one, not a proof of insufficiency of all labelled lower coefficients.

## Two controls on one actual marked family

Use the [CP-316 \(E_9\) progression and real D window](openai-beal-good-prime-pivot-optima-and-marked-ramification.md) at depth \(L=5\), naming \(B=-9h^3\) and \(A\) the smallest absolute term as required for \(D\). The same \(B\) has order fifteen at 13 and order three at 19 by the exact formal depth construction. At 13 choose original frequency \(z=3/2\) in the two-read band, \(w=13/3,17/3\), so \(x=13/2,17/2\). Both give \(I_1=13/4,I_2=13/2\), and the third cumulative minima are \(39/4,35/4\). At 19 the same prescribed cover has the nonintegral unit correction just proved, even though its third numerical pivot still obeys the formula. Neither comparison changes the original source gain, nor uses Beal's global inequality.

**Reproduction.** [The rational checker](../../computations/check_beal_d_third_pivot.py) verifies the signed half-integer corrections, mirrors and the named witnesses. The principal-kernel elimination and integral Hensel comparison are written arguments, not a simulation of \(A_{\inf}\).

[Lean verifies the half-shear algebra and rational clipping](../../computations/formal/cp378/RamifiedFlagIdentities.lean), independently of the valuation and Fontaine lattice arguments above.
