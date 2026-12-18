# A single actual Beal fibre with mixed dyadic and triadic weighted anchors

Uses [CP227's global finite patch at 4beb631](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4beb631aafcfbcda28c3971c1b3200834f0a4ae0/research/intrinsic-comparison/beal-cross-prime-algebraic-patching.md), the [exact weighted row kernel links](beal-weighted-row-receiver-kernel.md), and the [actual dyadic and triadic source shapes](beal-tail-continuity-and-triadic-family.md). Source: [Beal d8a83e95, the \(D\) fibre and six flags, lines 724–829](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L724-L829), its [actual slot profile](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1155-L1217), and [weighted readings](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510). The global order below is finite support and is not one joint height proof.

## 1. One rational sum, and one global algebraic slope

Take
\[
        (A,B,C)=(-23,\ 2^4 3^7,\ -(2^4 3^7+23))
                        =(-23,34992,-35015).
\]
It is primitive and obeys the source size condition. Put \(K_0=\mathbf Q(\zeta)\), \(\rho=\zeta-\zeta^2\), and take the actual \(D\)-fibre equations
\[
          q^2=B/(B+23),\qquad U^3=(1+q)/(1-q),\qquad
          s=(1-U)/(\zeta-\zeta^2 U)
\]
for the short flag at \(U=1\). These equations allow the following two actual local branches.

* At \(2\), \(q^2=2^4\eta\) with \(\eta=3^7/(B+23)\equiv5\bmod8\). Thus \(q\) belongs to the nontrivial unramified quadratic \(\mathbf Q_2(\zeta)\), with \(\sigma q=-q\). The unique principal cube root \(U\equiv1\bmod2\) satisfies \(\sigma U=U^{-1}\). The slope is fixed by \(\sigma\), and its denominator is a unit. Hence \(s_2\in\mathbf Q_2\), \(v_2(s_2)=3\), because \(v_2(U^3-1)=1+v_2(q)=3\).
* At \(3\), take \(v\in\mathbf Z_3^\times\) solving \((B+23)v^2+16=0\) by Hensel, with \(v\equiv1\bmod3\). Then \(q=3^3 v\rho\) is a root of the same equation in the ramified quadratic \(\mathbf Q_3(\rho)\). Solve \(d^3-d=9v(1-9d^2)\), \(d\equiv0\bmod3\). With \(U=(1-d\rho)/(1+d\rho)\), expansion yields the prescribed fibre relation, and the same short slope is \(s_3=2d/(1-d)\in\mathbf Q_3\), \(v_3(s_3)=2\). The ramified parameter was only used to verify the source branch; the slope that enters the weighted row is a rational \(3\)-adic scalar.

These are two embeddings of **one** global algebraic slope, not choices of unrelated \(D\) points. Over \(K_0\), \(q^2\) is nonsquare, for it is positive rational nonsquare and \(K_0\) is imaginary quadratic. At \(23\) choose the local root \(q\equiv1\), possible since \(q^2\equiv1\) and the derivative is a unit. Then \(v_{23}(1-q)=1\) because \(1-q^2=23/(B+23)\), and \(1+q\) is a unit. The extension from \(K_0\) is unramified at this chosen embedding of \(q\), so \((1+q)/(1-q)\) has valuation \(-1\), not divisible by three. The cubic is irreducible over \(K_0(q)\). Thus \([K_0(U):K_0]=6\), and the selected local branches are embeddings of one element. Equivalently for global \(d=s/(s+2)\) its primitive degree-six polynomial is
\[
             P(d)=35015d^6+34946d^4+11687d^2+1296.
\]
It follows from \(q^2=-27d^2(d^2-1)^2/(1-9d^2)^2\); the degree over \(K_0\) proves this is the polynomial over \(\mathbf Q\) up to scalar. Write \(F=\mathbf Q(s)=\mathbf Q(d)\). At the chosen places \(F\) completes to \(\mathbf Q_p\), and on each receiver the same scalar \(s_p\) has the constant canonical algebraic lift. The polynomial \(P\) has leading coefficient a unit and is separable mod 7; hence 7 is unramified in \(F\).

## 2. The exact mixed kernel data and a small genuine local conductor model

Use the source's actual orders \((2,1)\) at base frequency \(3/2\) at both primes; choose \(\tau_2=1,\tau_3=1/2\) (weights \(4/3,2/3\), respectively). In the normalized inputs \(Y_1=T x,Y_2=T^{-1}y\), the actual row equation has \((a_p,b_p)=(T_p^2,s_p)\). Take compatible pure brackets. The lower jet and upper value of \(a_p\) are
\[
\begin{array}{c|c|c|c}
 p& a_{p,0}&a_{p,1}&E_p=\theta_1(\xi_0)\\\hline
 2&4-4\xi_0&16&-2\\
 3&3-\xi_0&27&-24 .
\end{array}
\]
A small actual order available at both primes is
\[
 C_p=\{(x_0+x_1\xi_0,\ y)\in
       \mathbf Z_p[\xi_0]/(\xi_0^2)\times\mathbf Z_p:
                   y\equiv x_0+E_p x_1\bmod p^2\}.
\]
This is the literal shared Witt intersection with rational \(p\)-adic scalar/conormal components: first lift \(x_0+x_1\xi_0\) by its polynomial in the actual \(\xi_0\); corrections vanishing at the lower order-two slot are \(\xi_0^2 A_{\inf}\), whose upper evaluation ideal is \(E_p^2\mathcal O_{\mathbf C_p}=p^2\mathcal O_{\mathbf C_p}\). Thus the congruence is necessary and sufficient. The two constant/conormal component orders are \(p\)-saturated in their actual receivers, by value and integral conormal extraction; the shared intersection is also \(p\)-saturated. Its link is \(Q_p=\mathbf Z_p/p^2\), and the monic larger chart or full actual column yields the same primitive-line computation on their respective links.

Put \(s_2=8u_2,\ s_3=9u_3\) with units \(u_p\). At \(2\) the lower ratio \(s_2/a_{2,0}=2u_2(1+\xi_0)\), and the upper opposite ratio \(a_{2,1}/s_2=2/u_2\). At \(3\) the lower ratio \(s_3/a_{3,0}=3u_3+u_3\xi_0\), and the upper opposite ratio \(a_{3,1}/s_3=3/u_3\). In each \(Q_p\), both ratios are divisible by \(p\) (for the lower one use \(\xi_0\mapsto E_p\)). The reduced primitive lower and upper kernel lines \(g_0=(-s_p/a_{p,0},1)\), \(g_1=(1,-a_{p,1}/s_p)\) are transverse with unit determinant. Therefore either direction of deleting one receiver has the exact defect \(Q_p\) in the small actual order. This reaches the full conductor, and persists in the full actual Witt kernel as the corresponding \(\mathcal O_{\mathbf C_p}/p^2\) defect. Tensoring the physical graph gives 16 copies, or 15 after deleting one physical cell. This uses the genuine source rows at the same rational arithmetic point.

## 3. Literal preservation, a rational gauge, and a connected arithmetic gauge

These are three different meanings of a common normalized row.

**Literal pure brackets.** A CP227 global order with four rational field components can carry the literal input-normalized row, preserving \(a=T^2\), the native conormal and \(b=s\). Put one intended receiver on each component, prescribe its local scalar field \(\mathbf Q_p\), and global coefficients as above over \(F\) (using a dual-number factor at the lowers). Impose the true \(C_p\) shared congruences, not an unrestricted product at a prime. Four components are necessary: the four actual zeroth values \(4,16,3,27\) are distinct rational numbers, so no two can be images of a single element of one number field. Even if the fixed-flag row is read only as \((1,s/a)\), its four prescribed ratios are not conjugate: \(F=\mathbf Q(s)=\mathbf Q(s/a)\) for any of the four positive rational \(a\), and the absolute norms differ by the distinct factors \(a^{-[F:\mathbf Q]}\).

**Exact rational unit gauges.** The row is equivalent under a first-input integral unit change to one with only two rational types, a common lower \(12+44\xi_0\) and common upper \(432\), preserving even the same native jet parameter at the two primes. Indeed use
\[
 \mu_2=3+14\xi_0+13\xi_0^2,\qquad
 \mu_3=4+16\xi_0+(11/16)\xi_0^2 .
\]
They are units in the respective actual \(A_{\inf}\). Replacing \(a_p\) by \(\mu_pa_p\) is just an invertible normalization of the first input, not a change of weight or of primitive flag. Direct substitution gives the common lower derivative 44; the upper multiplier is 27 at 2 and 16 at 3. Thus two field components suffice after this rational gauge, and two are still necessary if requiring rational scalar values and preserving both distinct within-prime valuations: an algebraic element with any rational image is rational.

**One connected algebraic gauge, preserving marked precision.** There is an explicit single field \(L/F\) and its rational dual-number algebra carrying a common row after integral unit gauges congruent to identity modulo \(p^2\). Let \(\alpha\) satisfy
\[
       g(Y)=Y^2-5200445460\,Y-3978072000,\qquad
       \beta=8168444,\qquad a'=\alpha+\beta\epsilon,\quad b=s .
\]
The polynomial is 7-Eisenstein, also over \(F\) at places over 7 by the verified unramifiedness. At the selected places it is congruent to \((Y-4)(Y-16)\bmod 2^{12}\) and \((Y-3)(Y-27)\bmod 3^{10}\). Hensel at each indicated root gives two distinct local \(\mathbf Q_p\)-roots with errors at least \(2^{10}\), respectively \(3^9\) (subtract the valuation of the root difference, 2 at 2 and 1 at 3). The integer \(\beta\) agrees with \(-4\bmod2^{10}\) and \(-1\bmod3^9\). At the lower completions send \(\epsilon\mapsto\xi_0\), and at the upper completions send \(\epsilon\mapsto0\). Thus the images of \(a'-a_p\) are componentwise in depths 10, 9. Two powers pay for the \(C_p\) link, giving \(a'-a_p\in 2^8 C_2\), respectively \(3^7 C_3\).

For clarity the exact denominator exponents of \(a_p^{-1}\) in these orders are \(e_2=6, e_3=5\). For \(p=2\), after individual integrality \(e\ge4\), \(2^e/a\) has link difference \(5\cdot2^{e-4}\). For \(p=3\), after \(e\ge3\), \(3^e/a\) has difference \(64\cdot3^{e-3}\). Comparing with \(p^2\) gives the stated minima. Hence \(a'/a_p=1+p^2 u_p'\) in the actual shared \(C_p\), a unit. It carries the two normalized input lattices and all exact kernel/defect comparisons by a single linked first-coordinate gauge at each prime, equal to identity on all conductor-level marked residues. In the actual larger Witt column the same gauge preserves all readings and hence the exact local source pivots; any separately declared finite pivot witnesses can be included by the larger receiver-capture patch, without claiming that every such witness is already in this small \(C_p\).

Apply CP227 to \(L[\epsilon]/(\epsilon^2)\), all four selected completions (two distinct ones over each chosen place of \(F\)), and these actual \(C_p\). It yields one finite free global \(\mathbf Z\)-order with surjections on completed projections to \(C_2,C_3\). Its rational algebra is connected. The row coefficients are in that rational algebra and are **integral on the selected actual cores**; they need not be integral at unselected global places. If a global integral presentation is wanted, take the indicated rationally scaled free target lattice (or clear one common denominator before reading on the selected cores), which does not alter any of these characteristic-zero kernels. Thus the connected claim means one common measured row up to an explicit unit gauge, not one common literal bracket.

There is an extra kernel issue in the unused upper conormal coordinate and it can be solved in the same patch. Use upper preorders \(\mathbf Z_p+\epsilon p^{-m_p}\mathbf Z_p\) with \(m_2=1,m_3=2\), still finite orders because \(\epsilon^2=0\). For any actual linked kernel vector, the upper value coordinates already satisfy \(a_0x_0+s y_0=0\). Set the unused upper jet coordinates \(x_\epsilon=0,\ y_\epsilon=-\beta x_0/s\), in the indicated lattice (\(v_2(\beta/s)=-1,\ v_3(\beta/s)=-2\)). This kills the global row also on the unused upper grade without changing the receiver. At the lower completion the full exact jet equation is the actual kernel equation. At unselected factors choose zero. Consequently the lattice \(W\cap\Lambda^2\), \(W=\ker(a',s)\) in the global rational algebra, completes onto the **entire** actual linked \(C_p\)-kernels at both specified primes, by saturated rational-kernel base change. CRT in this kernel lattice gives common exact columns to arbitrary declared marked precision at both primes. Simply requiring unobserved upper jet coefficients integral would in general give the wrong inherited image.

There is a sharp limit to this globalization: after retaining a lower full jet alone, imposing the displayed row equation at that one completion already implies its global rational equality in \(L[\epsilon]/(\epsilon^2)\), since the coefficient-field embedding with the full conormal is injective. Thus using this same connected model the projected old exact global kernel is still the inherited submodule, not the enlarged separately recomputed lower kernel: its completed local projection differs by \(\mathbf Z_p/p^2\). The connected model carries the deletion **defect**, and does not erase the distinction between transported and newly recomputed exact kernels.

## 4. What can and cannot persist in towers

The fixed \(s\) and the fixed brackets \(T_p\) give coherent actual diagrams over \(D_{p,n}\), the shared Witt quotient on the lower jet and the first \(n\) upper ordinary receivers. These diagrams commute with literal receiver deletion. At 2 all high ratios \(a/b\) have values \(2^{i+1}-3\), and at 3 they have values \(3^i-2\). Each dominates its high-only isolated conductor bound \(<i\), so the lower/high kernel and defect profile filtration applies at both primes in the same arithmetic point, even when adding test slots beyond the original profile. For a fixed finite cutoff, products of their monic finite congruence diagrams give finite mixed models over the prime-power CRT bases. The actual shared Witt quotients form the genuine coefficient inverse system; no surjective inverse system between independently chosen monic generators is asserted.

There is an exact algebraic limitation: no single inherited algebraic coefficient \(a\), in any fixed finite field or in an increasing union of finite fields, can preserve the designated first-axis coefficient up to integral units at all these slots. At either fixed \(p\) the native valuations \(2\tau_p p^i\) are strictly increasing. Every value of the scalar part of one algebraic element at a \(p\)-adic embedding is a valuation at one of finitely many places of its finite original field. Enlarging that field does not change the normalized valuations of the old element. In a finite model of \(m\) such receivers a connected field already needs at least \(m\) distinct places over the selected \(p\)-place (and degree at least the sum of their local degrees). This obstruction preserves the specified first axis and its input normalization; it does not apply after arbitrary mixing that forgets that weight. It also does not constrain a tower of newly chosen unrelated \(a\)'s that is only compared by local changing gauges.

A connected **nonfinite** ambient ring can carry the literal row and all evaluations: take \(\mathbf Z[s,Y]\subset F[Y]\), with \(Y\mapsto T_p^2\) in each actual inverse limit and the chosen \(s\)-embeddings. It even injects separately into each limit after rationalizing the coefficient field: a polynomial vanishing there would vanish at infinitely many distinct scalar values at one prime. To generate the whole fixed-prime monic cores, adjoin formal generators \(Z_0,\ldots,Z_n\) at the \(n\)-th chart, with \(Z_j\mapsto\varphi^{-j}\langle p\rangle\). After choosing the actual \(p\)-adic branch and completing, \(Z_n\) maps to the literal monic generator; all earlier \(Z_j\)'s are its \(p\)-power monomials. The charts commute in the actual receiver quotients. The formal ambient ring is not a faithful quotient with all prime-specific relations: \(Y-Z_0^2\) vanishes in the dyadic image and \(Y-Z_0\) in the triadic image, so their product vanishes in both while neither individual factor does. If one imposes the full universal simultaneous evaluation kernel, the quotient has zero divisors.

Nor does the connected polynomial ring alone give inherited primitive kernels. On \(\mathbf Z_p[Y]\), the equation \(Y x+p^c u\,y=0\) forces \(x\) divisible by \(p^c\), by the monic indeterminate modulo \(p^c\). This remains true after adjoining independent polynomial labels. Its evaluated kernel cannot contain the primitive isolated upper-slot vector \((1,-a/b)\) at either selected prime. Thus the positive tower carries coherent labeled evaluations and their actual local kernels, but not a single finite algebraic normalized row or a polynomial descent that removes the conductor defects. Neither is asserted by CP227 or by the source.

[Exact checker](../../computations/check_beal_one_source_mixed_anchor.py).
