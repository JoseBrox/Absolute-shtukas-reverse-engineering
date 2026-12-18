# Actual \(D\)-fibre families with many prime places and sharp factors for common pivots

Uses the [mixed true-pivot/gauge calculation](beal-mixed-true-pivots-three-prime-gauge.md) and [CP227's finite global arithmetic patch, 4beb631](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4beb631aafcfbcda28c3971c1b3200834f0a4ae0/research/intrinsic-comparison/beal-cross-prime-algebraic-patching.md). Source: [Beal d8a83e95, the \(D\) fibre and six targets, lines 724–829](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L724-L829), its [actual finite frequency profiles, lines 1155–1217](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1155-L1217), and [weighted readings, lines 1483–1510](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510). These are actual selected local source measurements at fixed frequencies and weights, not a simultaneous optimization across frequencies or a Beal inequality.

## 1. Infinite rational \(D\) families at arbitrarily many specified prime places

Fix any finite set \(\mathcal S\) of primes \(\ge5\), \(Q=\prod_{q\in\mathcal S}q\), and \(B_\circ=2^4 3^7 Q^2\). Choose an auxiliary prime \(\ell\notin\{2,3\}\cup\mathcal S\). Pick a fixed positive integer \(a\) by CRT:
\[
 a\equiv7\pmod8,\qquad a\equiv2\pmod3,\qquad
 a\equiv (B_\circ/q^2)/\eta_q\pmod q\ (q\in\mathcal S),\qquad
 a\equiv\ell\pmod{\ell^2}.
\]
Here \(\eta_q\) is a nonzero square mod \(q\) for \(q\equiv1\bmod3\), and a nonsquare for \(q\equiv2\bmod3\). Take arbitrarily large positive integers \(M\) coprime to \(6Qa\) (e.g. \(M\equiv1\bmod6Qa\)) and the primitive \(D\) sums
\[
                        (A,B,C)=(-a,\ B_\circ M^2,\ -(B_\circ M^2+a)).
\]
They meet \(|A|\le\min(|B|,|C|)\) once \(M\) is large. Let \(q_f^2=-B/C\), \(U^3=(1+q_f)/(1-q_f)\), and let \(s=(1-U)/(\zeta-\zeta^2 U)\) in the actual rational short flag at \(U=1\), with primitive integral rows \(\alpha=(0,1),\beta=(1,0)\).

The selected \(2\)-adic branch has scaled square unit class \(5\bmod8\), \(v_2(q_f)=2\). Its quadratic unramified conjugation sends \(q_f\) to \(-q_f\) and the principal cube root \(U\) to \(1/U\); hence \(s_2\in\mathbf Q_2\) has value 3. At \(3\) the scaled square unit is \(-1\) mod 3 and \(v_3(q_f)=7/2\); the ramified quadratic construction with \(\rho=\zeta-\zeta^2\) and \(d^3-d=9v(1-9d^2)\) of the previous note gives \(s_3\in\mathbf Q_3\) of value 2. At an extra \(q\), \(v_q(q_f)=1\) and the unit square class of \(q_f^2/q^2\) is the class of \(\eta_q\). For \(q\equiv1\bmod3\), both \(q_f,\zeta\) are in \(\mathbf Q_q\). For \(q\equiv2\bmod3\), they are in the same unramified quadratic extension and its conjugation again sends \(q_f\mapsto-q_f,\ U\mapsto1/U,\ \zeta\mapsto\zeta^2\). In both cases the principal cube root exists by unit derivative, the short denominator is a unit, and \(s_q\in\mathbf Q_q\) has value 1. All these branches come from a single algebraic \(s\): \(q_f^2\) is a positive nonsquare rational, hence stays nonsquare over \(\mathbf Q(\zeta)\); at the auxiliary \(\ell\) choose a Hensel square root with \(q_f\equiv1\), where \(v_\ell(1-q_f)=1\). This selected completion of the intermediate field is unramified at \(\ell\), so the cube argument has valuation \(-1\) and cannot be a cube. The source sextic orbit is therefore irreducible over \(\mathbf Q(\zeta)\).

Use frequency \(3/2\) at the selected primes; use \(\tau_2=1\), \(\tau_3=\tau_q=1/2\). At 2 and 3 the actual profile is \((2,1)\); at each extra prime the actual profile is a single lower jet. The exact ordered pivots are
\[
            (1,1,1)\text{ at }2,\qquad
            (1/2,1/2,1/2)\text{ at }3,\qquad
            (1/2,-1/2)\text{ at each extra }q .
\]
This follows from the actual row computations in the previous note, since only these contact values and the fact the slope's algebraic lift is the same \(\mathbf Q_p\)-scalar are used. In particular at the extra prime \(a_{\rm row}=q-\xi_0\) and \(s=q u\): after lower value zero the ratio contributes \(u\,\theta(y)/q\) to the normalized first conormal reading, giving the negative minimum. At 2 and 3 the actual nonzero deletion defect is the entire conductor link of the shared finite core, \(\mathbf Z_p/p^2\). No extra prime has a published Beal upper receiver.

### Uniform two-piece rational gauge and common true witnesses

Choose an integer \(\Delta\) by CRT with
\[
     \Delta\equiv-12Q\pmod8,\qquad
     \Delta\equiv-Q\pmod9,\qquad
     \Delta\equiv-12Q/q\pmod q\quad(q\in\mathcal S).
\]
There are simultaneous integral first-coordinate units taking every lower coefficient to \(12Q+\Delta\xi_0\) and each actual upper coefficient at 2 or 3 to \(432Q\). In detail the lower multipliers are \(m_p+d_p\xi_0\) with
\[
\begin{array}{c|c|c}
p&m_p&d_p\\ \hline
2&3Q&(\Delta+12Q)/4\\
3&4Q&(\Delta+4Q)/3\\
q&12Q/q&(\Delta+12Q/q)/q .
\end{array}
\]
At 2, \(d_2\) is even; at 3, \(d_3\equiv Q\bmod3\). Thus the desired upper multipliers \(27Q,16Q\) agree modulo \(p^2\) with the lower multiplier evaluated by \(\theta_1(\xi_0)=p-p^p\). Add the unique constant multiple of \(\xi_0^2\) to reach the given upper value; the coefficient is \(p\)-integral by that congruence since the upper evaluation of \(\xi_0^2\) has value two. The multipliers are units in the actual shared rings (their lower constants are units, or view the polynomial in \(\xi_0\) in \(A_{\inf}\)). No native conormal scale is changed.

Take a lower rational jet component with \(a'=12Q+\Delta\epsilon\) and one upper rational component with \(a'=432Q\), with the same algebraic \(s\) on both. Use CP227 with the true prime conductor links, and the following rational witnesses; upper entries are used only at 2 and 3:
\[
\begin{array}{c|c|c|c}
\text{read}&x_{\rm lower}&x_{\rm upper}&y\\\hline
0&(1)&(1)&0\\
1&-s/(2Q)+\epsilon&-s/(2Q)+30&6\\
2&-s/12+(\Delta s/(144Q))\epsilon&-s(Q+2\Delta)/(12Q)&Q .
\end{array}
\]
The second row kills all lower scalar values, and \(30\equiv p-p^p\bmod p^2\) at 2 and 3, so that row glues. If \(r_1=-\Delta s/(12Q)^2\) denotes the first conormal of the lower ratio \(s/a'\), the row has \(1+6r_1\) as its measured normalized conormal coefficient. This is a unit at 2 and 3 because \(v_2(\Delta)=2,\ v_3(\Delta)=0\), and has value \(-1\) at every \(q\) because \(\Delta,6\) are units there. Thus it realizes every true second pivot. The third row kills the full lower jet exactly; the upper \(x\) minus the evaluated lower \(x\) is
\[
       \frac{\Delta s}{144Q}\bigl((3-3^3)-(p-p^p)\bigr).
\]
At \(3\) it is zero, and at \(2\) its value is at least two (the additional difference is \(-22\)). Its upper \(x\) has value one, and \(y=Q\) is a unit, so the true minimal upper contribution \(s/T_1\) wins strictly at both primes. All lower coordinates are integral also at each \(q\), since \(v_q(s)=v_q(Q)=1\). These rational formulas supply actual linked witnesses. For literal global integral columns in the patched order, use CRT in the saturated rational scalar-zero and full-jet-zero lattices on the lower piece respectively, with no row constraint on the upper piece; this preserves every preceding exact zero and every chosen nonzero valuation without making assertions about unselected primes.

This is a meaningful infinite family even for fixed \(\mathcal S\), and accommodates any finite number of actual source prime places. For these selected profiles **two field factors are sharp for one common sequence of true pivots**: a single connected full lower jet would propagate its exact row zero to every upper scalar value before the third measurement. This is stronger than the need for more than one component merely to write distinct rational pure weights, and coexists with connected local-completion models for the row and its defects.

## 2. The actual dyadic three-slot profile forces a third piece and ramified lower coordinates

Keep the same family and \(\tau_2=1\) but now take the actual \(D\) frequency \(u_{\rm freq}=9/8\) at 2 (\(w=16/9\)). It has orders \((2,1,1)\), not a synthetic extra slot. All other primes stay as above. Write \(f_0=X^4-2,\ f_1=X^2-2,\ f_2=X-2\). At 2 use the **source normalized inputs** and \(s_2=8u\), so \(a=X^8\), and the lower integral ratio is \(B_0=2u(1-f_0)\). For the first two lower reads use the same argument as before, giving 1 and 1. Killing the full lower jet gives exactly \(x=-B_0y+f_0^2z\). At the middle slot the normalized other coefficient is \(s_2/a_1-B_0(x_1)=5u/2\) and \(f_0(x_1)^2=4\), giving the true third pivot 1 after the \(T\)-factor. Killing that middle value gives
\[
                         y=-8z/(5u)+f_1 w .
\]
This is an exact shared-column description, not only an equation of valuations. At the final slot the normalized row then has the two coefficients
\[
              \frac{3087}{20}\,z_2+\frac{833u}{16}\,w_2 .
\]
Indeed \(f_0(2)=14,\ f_1(2)=2,\ s_2/a_2-B_0(2)=833u/32\). Their valuations are \(-2,-4\); after the last bracket factor of valuation 4 the final pivot is **zero**, attained by \(z=0,w=1\). Thus the four true source pivots are \((1,1,1,0)\).

There are **two separate sharp requirements** for common exact last-pivot witnesses.

* The lower, middle and last receivers must use three different rational field components. Killing the full lower jet kills every value read on that same component. Killing the middle scalar equation kills the scalar equation at every other value receiver on its component, by injectivity of the coefficient-field embeddings. The required nonzero middle and last reads are therefore on distinct components, both distinct from the lower one. This remains true for integral unit gauges of the native input coordinates.
* Every actual minimizing final witness has lower value \(v_2(\theta_0 y)=1/2\). Indeed the coefficient of \(z_2\) is too high to attain the final minimum; the formula forces \(w_2\) to be a unit. The Witt congruence \(\theta_2 w\equiv(\theta_0 w)^4\bmod2\) then forces \(\theta_0 w\) to be a unit. Since \(v_2(\theta_0 f_1)=v_2(\sqrt2-2)=1/2\), the displayed formula for \(y\) has that value at the lower receiver, with the \(z\)-summand of value at least three. In particular a model using only rational \(2\)-adic scalar values in its lower jet **cannot** attain the fourth source pivot. A finite coefficient field there needs even ramification index. The necessity is in the actual source coordinates, not in an arbitrarily altered physical flag.

Both bounds are attained. Use the same polynomial first-coordinate gauge at 2 as in §1 (it is a unit on the entire triple). The lower and middle gauges stay as before; the last coefficient is the actual \(2^8\mu_2(2-2^4)\), a nonzero rational, on its own third component. Use the three field factors \(F(\sqrt2)[\epsilon]/(\epsilon^2),F,F\), \(F=\mathbf Q(s)\), for lower/middle/last. At the selected dyadic lower completion the field is exactly \(\mathbf Q_2(\sqrt2)\) (the chosen place of \(F\) is rational). In the optimal last witness \(y=f_1,\ x=-B_0 f_1\) on the true source column, the lower canonical jet of \(f_1\) is
\[
                      \sqrt2-2-\frac{\xi_0}{2\sqrt2},
\]
by squaring \(X^2\) at the lower jet. Its coefficients are in that field despite the negative conormal coefficient, and the jet itself is actual integral. After dividing \(x\) by the polynomial unit gauge all its components are still in the indicated coefficient fields. The middle components of this witness are zero; its last components are rational \(2\)-adic scalars. At each non-dyadic receiver take zero for the extra fourth witness, so the preceding lower and middle equations propagate only where intended. CP227 captures these integral jets and their literal \(A_{\inf}\)-gluing, rather than taking independent \(p\)-adic local columns. For the first three witnesses retain §1 at all already present slots: the dyadic pair witness lifts to the triple by the literal quotient, and it can be chosen with rational ordinary-slot coefficients (lift its two prescribed polynomial lower-jet coefficients and adjust the middle value by a multiple of \(f_0^2\)). Then use the appropriate exact lower or lower-plus-middle kernel lattice in the three-piece global order for all four common columns. This gives sharp attainment in both factor count and lower ramification at a genuine source profile.

## 3. Scope: what extends and what cannot

The CRT arithmetic construction works for arbitrarily large **finite** sets of prime places, using genuine rational \(D\) points and one global algebraic slope for each point. It gives no arbitrary number of further true weighted reads at a fixed source prime: the source profiles have at most three slots at 2, two at 3, and one at \(p\ge5\). The extra primes cannot serve as further upper receivers by extrapolating the native monic diagrams. For synthetic extensions of a fixed profile in the actual shared Witt ring, the underlying quotients and their exact kernel restriction maps are coherent under literal receiver deletion; the previous conductor-profile filtrations still state exactly what is inherited. They are not inverse retractions of independently chosen finite monic orders.

Even in such extensions, a fixed literal first-axis bracket coefficient, up to integral units preserving its value, cannot be inherited in a finite algebraic field tower with infinitely many receivers at a prime. It would have the infinitely many different normalized values \(2p^i\tau\), whereas the scalar part of one algebraic element has only finitely many places over that prime in its original field. Common exact successive upper-pivot witnesses would additionally force separate rational field components whenever an earlier exact zero propagates to a later read. These obstructions do not contradict the exact finite CP227 arithmetic models or their coherent local Witt restrictions, and do not claim an all-prime arithmetic tensor geometry.

[Exact checker](../../computations/check_beal_source_family_sharp_pivot_factors.py).
