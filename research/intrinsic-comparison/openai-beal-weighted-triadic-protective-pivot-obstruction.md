# A weighted triadic Beal receiver missing from the pure root tower

**Result (outstanding, scoped).** On an actual paired \(X\) chart of [OpenAI's Beal comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex), a pure \(3\)-power protective tower loses the normalized unit second-coordinate port of the lower weighted first cut. The exact following lower conormal pivot rises from \(-11/18\) to \(1/9\) under that field restriction, an error \(13/18\). This is one lower marked receiver, not an estimate of the full paired integrand or of the source theorem.

## The physical chart, paired slots, and missing port

Use the primitive source triple \(A=271^3,\ B=-9\cdot438^3,\ C=919^3\), with \(A=B+C\), \(\gcd(A,C)=1\) and \(v_3(B)=5\). On the source [quartic/cube \(X\) cover and row](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L722-L747), take
\[
 t^4=-B/C,\qquad U^3=i(1+t)/(1-t),\qquad L(U)=(1-U,\zeta-\zeta^2U)
\]
with \(\zeta\) primitive cubic. The [actual flags](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L807-L829) include \(P_{-\zeta}=[1:1]\). Take the rational unimodular basis \((1,1),(0,1)\), and let \(s\) be the resulting slope after dividing by \(1-U\). With \(g=(1-(1+\zeta)U)/(1-U)\), we have \(s=(\zeta-1)g\). The reduction of \(U\) is \(-i\) in \(\mathbf F_9\), so both the numerator and denominator of \(g\) are units. Thus \(v_3(s)=1/2\), and \(v_3(t)=5/4\).

For every pure refinement depth \(H\), even adjoining the flag constants gives \(K_H=\mathbf Q_3(3^{1/3^H},i,\zeta)\) of ramification index \(2\cdot3^H\). Eisenstein gives the pure degree, \(i\) is unramified, and \(\zeta-1\) has valuation \(1/2\). Consequently \(t\notin K_H\). If \(s\in K_H\), the nondegenerate marked row could be inverted to recover \(U\), hence \(t=(U^3-i)/(U^3+i)\), a contradiction.

At \(p=3,u=1\) the [actual \(X\) slot profile](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1155-L1170) is \(2\mathbf1_{[1,4)}\); the \(z=1,3\) receivers have widths \((2,2)\) and \(9\) is absent. Use the [literal independent input and common-kernel definition](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510) with \(w=x=2/9\) at the lower receiver, \(T=\langle3^{1/9}\rangle\), \(r=\theta(T^2)\). The chosen bracket is present by depth 2; replacing it by another of that valuation changes the input ideals only by a unit. The [lower cut calculation](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1653-L1695) reads \(r\theta(y_1)+s\theta(y_2)\) after removing the common factor \(T^{-1}\). The actual integral pair \((-\langle s/r\rangle,1)\) lies in its kernel and gives a nonzero physical \(Y_2\) value of valuation \(-1/9\). The bracket quotient is integral because \(v(s)>v(r)\). In contrast, if both normalized coefficient reads are in \(K_H\), the equation \(ru+sv=0\) makes \(u=v=0\). Conversely the **value** port in a field containing \(r\) is restored precisely by including \(s\), by the integral solution \((-s/r,1)\). This does not repair the next conormal layer by itself.

## Exact conormal discrepancy

Use the source's [first-order rules](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1516-L1549), with \(\theta\)-kernel \(\xi A_{\inf}\). The unramified-unit formula applied to \(t^4=3^5a\) gives \(v(\partial t)=1/4\). Put \(G=(1+t)/(1-t)\). Its coherent roots satisfy \(v(G_n-1)=(5/4)/3^n\): in the expansion of \((1+z)^3-1\) the lowest valuation triples for \(v(z)<1/2\), while any root difference of valuation at least \(1/2\) would give at least \(3/2\). This holds for every root choice. Hence \(v(G^\flat-1)=v(t^\flat)=5/4\). The integral bracket error
\[
 N=(1-\langle t\rangle)\langle G\rangle-(1+\langle t\rangle)
\]
evaluates to zero, and its tilt valuation is at least \(5/4\), so \(v(\theta(N/\xi))\ge1/4\), using \(v(\xi\bmod3)=1\) and the first Witt digit. Expanding the identity at first order yields \(v(\partial G)\ge1/4\). Take the compatible \(\mu_4\) bracket for \(i\) and choose \(G_1=U/i_1\) with subsequent roots compatible with \(U^3=iG\). Then \(3U^2\partial U=i\partial G\) and \(v(\partial U)\ge-3/4\).

At the primitive cubic bracket, \(1+\langle\zeta\rangle+\langle\zeta\rangle^2\) is divisible by \(\xi\), with unit quotient: modulo 3 its tilt valuation is twice \(1/2\), calculated from the primitive compatible \(3\)-power roots. Using \(\langle\zeta\rangle^3-1\) as the product of that expression and \(\langle\zeta\rangle-1\) therefore gives \(v(\partial\zeta)=v(\zeta-1)-1=-1/2\). The source polynomial rule, applied with unit denominator, yields \(v(\partial g)\ge-3/4\). In the bracket-compatible product \(\partial((\zeta-1)g)\) the first term has valuation \(-1/2\), the second at least \(-1/4\); the additive error in \(\partial(\zeta-1)-\partial\zeta\) is integral by the same polynomial rule. Hence \(v(\partial s)=-1/2\) exactly. The source change-of-root formula changes \(\partial s\) by an element of \(s\mathcal O\), so the negative valuation is independent of the chosen coherent roots.

On the actual lower first kernel, the next reading is \(r\theta(y)+\partial s\,\theta(y_2)\) after removing \(T^{-1}\). Its actual adjusted pivot is \(\min(x,v(\partial s))-x/2=-11/18\), attained at \(y=0,y_2=1\). If the two normalized value reads are constrained to \(K_H\), both vanish on the first kernel, so \(y_1,y_2\) are divisible by \(\xi\). The next reading can then only see \(r\theta(y_1/\xi)+s\theta(y_2/\xi)\); its adjusted pivot is at least \(\min(x,v(s))-x/2=1/9\), attained in the restriction allowing the integral conormal input \((\xi,0)\). This is the asserted sharp error for the plain pure-root value restriction, and a lower bound for any smaller such domain. The calculation does not invoke the source paired-\(X\) numerical bound at \(w=0\). In addition, the negative \(v(\partial s)\) means declaring the algebraic slope to be its canonical integral order-two input is insufficient: subtracting its integral bracket from such a representative would yield an integral quotient by \(\xi\), contrary to that valuation. The paired lower companion lift is treated separately below; the subsequent paired layers remain open.

The [exact replay](../../computations/check_beal_weighted_three_pivot.py) checks the marked primitive triple, the literal slots, the residue-field units and the rational valuation arithmetic. The conormal proof uses the pinned bracket identities above.

## Finite-depth companion lifts on the literal opposite chart

**Result (outstanding, scoped).** Continue with the same primitive weighted \(X\) chart. Its [literal opposite mark](openai-beal-shared-opposition-chart-and-native-two-jet-boundary.md#1-the-projective-arithmetic-fibres-and-their-common-opposition-order) is obtained by \(t'=it\), so \(R=|C|t^2\) changes to \(-R\). This is the specified geometric opposition, not a claim for arbitrary Galois conjugates. With the same \([1:1]\) flag, the normalized lower companions have an actual simultaneous finite-depth lift after clearing at valuation \(1/2\); the physical \(T^{-1}\)-included reading needs clearing valuation \(11/18\). On separately parametrized first kernels their protected conormal record has Smith valuations \((0,35/36)\). Equality of their residue rows does not give equality modulo 3.

### The two conormal coefficients differ before reduction modulo 3

Use \(G=(1+t)/(1-t)\), and let \(G'\) be its opposite. Choose coherent roots matching the actual cubic sheets \(U^3=iG\), \((U')^3=iG'\) after a compatible root of \(i\). For all such choices the differences \(z_n=G_n-1\) have valuation \((5/4)/3^n\) by the cubic threshold used above. With coherent \(t_n\), reduction of \(z_n/t_n\) satisfies the cubic recurrence: in the cube expansion the extra terms after division by \(t_n^3\) have valuation at least \(1-2v(t_n)>0\) for \(n\ge1\). Since \((G-1)/t\) reduces to 2, the tilt ratio \((G^\flat-1)/t^\flat\) has residue 2; the same calculation holds on the opposite.

In the bracket error \(N=(1-\langle t\rangle)\langle G\rangle-(1+\langle t\rangle)\), the terms of tilt valuation \(5/4\) now cancel. Thus \(v(\theta(N/\xi))>1/4\) by the same tilt-valuation rule. Writing \(D\) for the source first-order coefficient, expansion gives
\[
           (1-t)D_G=(G+1)D_t-\theta(N/\xi).
\]
Here \(v(D_t)=1/4\) exactly since \(4D_t/t=5/3\) modulo integral elements. Choose \(t'\) brackets compatible with multiplication by the unramified unit \(i\); \(D_{t'}=iD_t\) up to terms of higher valuation. Hence both \(G\)-coefficients have valuation \(1/4\), and \(D_{G'}/D_G\) reduces to \(i\). The compatible cubic identity \(3U^2D_U=iD_G\) gives \(v(D_U)=v(D_{U'})=v(D_{U-U'})=-3/4\), since both \(U\)'s reduce to \(-i\) but their leading derivative ratio is \(i\).

Separately \(v(G-G')=5/4\), so dividing the cubic difference by units and using the cubic threshold gives \(v(U-U')=5/12\) for every sheet choice. Put \(a=\zeta-1,\ \kappa=\zeta-\zeta^2,\ \gamma=(1-U)(1-U')\). The exact slope identity
\[
                    \gamma(s-s')=\kappa(U-U')
\]
gives \(v(s-s')=11/12\). The derivative terms on the right, and the term moved from the coefficient on the left, have valuations
\[
 v(\kappa D_{U-U'})=-1/4,\qquad
 v((U-U')D_\kappa)=-1/12,\qquad
 v((s-s')D_\gamma)=1/6 .
\]
Indeed \(D_\kappa=(1-2\zeta)D_\zeta\) modulo integral error, and the leading terms of \(D_\gamma\) have nonzero residue factor \(1+i\) after removing the unit \(1-U\) and \(D_U\). The polynomial-rule error is integral, so \(v(D_s-D_{s'})=-1/4\) exactly. Each of \(D_s,D_{s'}\) separately has valuation \(-1/2\) by the preceding calculation (the terms from \(D_a g\) and \(aD_g\) have valuations \(-1/2,-1/4\)). Any change of coherent roots contributes only higher-valuation terms by the source rule.

### Keep the actual input port and the actual depth

Set \(r=\theta(T^2)\), \(b=\langle a\rangle\), \(q_s=\langle s/r\rangle\), and similarly \(q_{s'}\). The normalized lower first kernel on each sheet is parametrized by \(y_1=-q_s y_2+\xi y\) with the actual \(y_2\) retained. After multiplying the canonical normalized coefficient by \(b\), the bracket expansion is integral: its conormal part is represented by \(\xi\langle aD_s\rangle\). Multipliers of valuation less than \(1/2\) fail already at \((y,y_2)=(0,1)\). Restoring the physical factor \(T^{-1}\) raises the minimum clearing amount to \(1/2+1/9=11/18\), attained by \(bT\). Among powers of \(T\) this gives thresholds 5 and 6 respectively.

The actual opposite shear on the independently parametrized first kernels replaces \(y_1\) by \(y_1+(q_s-q_{s'})y_2\), preserving \(y,y_2\). The two protected conormals, evaluated on those same parameters, have matrix
\[
 \begin{pmatrix} ar & aD_s\\ ar & aD_{s'}\end{pmatrix}.
\]
It has a unit entry and determinant valuation \(13/18+1/4=35/36\). At the unit input \(y_2=1\) no integral adjustment of \(y\) can remove the difference, even modulo 3: the adjustment would need valuation \(-1/4-2/9=-17/36\). A unit change of \(y_2\) would change the physical mark and is not ruled out by this argument. If instead both *raw* variables are held literally equal, the distinct first equations force both value reads to vanish. The common raw conormal pair then has rows \((r,s),(r,s')\), with Smith valuations \((2/9,11/12)\) before restoring \(T^{-1}\). These are different comparisons, not two copies of the same kernel.

For each bounded maximal ordinary depth \(H\), choose a finite local field \(F\) containing the literal algebraic slope and bracket values and integral algebraic approximations to \(aD_s,aD_{s'}\) modulo \(3^H\). In \(A_{\inf}/(\xi^2,3^H)\) take the subring generated by the actual brackets used above, \(\langle aD_s\rangle,\langle aD_{s'}\rangle,\xi\), and lifts of generators of \(\mathcal O_F/3^H\). The evaluation image is exactly \(\mathcal O_F/3^H\). Its kernel is square-zero; a monic polynomial for the image of each generator has square annihilating the generator, so this finitely generated integral algebra over the finite coefficient ring is finite. The first Witt exact sequence is 3-torsion-free at the evaluation quotient, so multiplication by \(\xi\) in this square-zero extension depends on the evaluation class. For each \(h\le H\), reduce the **parametrized exact kernels** into the corresponding quotient. This gives an actual finite-depth marked lift, without assuming that \(F\) embeds integrally into \(A_{\inf}\), or that one finite \(F\) works for all \(H\).

The [exact replay](../../computations/check_beal_weighted_opposite_companion.py) checks ten ramified mixed-characteristic quotient models with the derived valuations, including depth one where the determinant is nonzero modulo 3. It tests the Smith arithmetic, not the leading-valuation proof. Neither this calculation nor the earlier obstruction treats the full paired integrand.
