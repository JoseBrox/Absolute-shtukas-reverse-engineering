# The absolute Frobenius gate on the actual monic slot order

On the old marked slot order the only primes that admit absolute same-ring Frobenius lifts at depth two are those away from \(2,3,5,7\). The exceptional primes still support a relative unramified operation which retains the ramified marks, but it does not become an absolute Frobenius on the nonreduced special fibre. The old short, long and total slots detect these differences at different depths.

## 1. Full rings and quotient receivers

Use \(T=\mathcal O[U]/(U^7-6)\), \(\mathcal O=\mathbb Z[\zeta_{15}]\), and \(R_{p,h}=T/p^hT\). The cyclotomic basis of \(\mathcal O\) and the monic \(U\)-basis make this order free of rank \(56\) over \(\mathbb Z\). A lift means a unital endomorphism of \(R_{p,h}\) whose reduction on \(R_{p,1}\) is \(x\mapsto x^p\). It fixes the integer scalars. At \(h=1\) ordinary Frobenius exists at every prime.

If \(p\notin\{2,3,5,7\}\), both monic equations are étale. An explicit compatible lift is
\[
  \zeta_{15}\mapsto\zeta_{15}^{\,p},\qquad
  U\mapsto\eta_p U^p,\qquad
  \eta_p^7=6^{\,1-p},\quad \eta_p\equiv1\bmod p .
\]
The scalar root exists uniquely by the unit derivative \(7\). The two original roots are uniquely lifted from their residues, since \(15\) is invertible on the cyclotomic factor and \(7U^6\) is a unit. Thus these are the unique lifts at all depths. They are automorphisms: the reduced finite étale fibre has bijective Frobenius and the ring is finite free over \(\mathbb Z/p^h\).

At the exceptional primes the following residual equation defects are unchanged by altering the tentative Frobenius image by a multiple of \(p\):
\[
\begin{array}{c|c|c|c}
p&\text{generator}& \text{equation}&\text{residual at depth two}\\\hline
2,3 & U & U^7-6 & -6\\
3 & V=\zeta_3-1 & V^2+3V+3 & 3\\
5 & V=\zeta_5-1 & V^4+5V^3+10V^2+10V+5 &5\\
7 & V=U+1 &(V-1)^7-6&-7 .
\end{array}
\]
Here \(\zeta_3=\zeta_{15}^5,\ \zeta_5=\zeta_{15}^3\); these are actual integral generators, with \(\mathcal O=\mathbb Z[\zeta_3]\otimes_{\mathbb Z}\mathbb Z[\zeta_5]\). For \(U\) at \(2,3\) use the candidate \(U^p+pa\). Its seventh power is zero modulo \(p^2\): its leading term is \(6^p\), and the linear correction contains \(pU^{6p}\) with \(U^{6p}\in pR\). In the other rows the residue Frobenius kills \(V\), and substituting any image in \(pR\) into the displayed equations leaves the constant term modulo \(p^2\). At \(7\) all nonleading coefficients of \((V-1)^7-6\) are divisible by \(7\), with constant \(-7\). The indicated \(p\)-class is nonzero in the full monic order. Hence no exceptional prime admits the lift at \(h=2\), or at any larger depth.

More generally, on any \(p\)-primary quotient of this order at an exceptional prime, an absolute lift from its own special fibre forces \(p\in p^2R\) by the same residual equation. Nilpotence of \(p\) forces \(p=0\). Conversely, on a characteristic-\(p\) quotient ordinary Frobenius is available. This is a statement about installing an endomorphism on the **quotient itself**; it need not be the quotient of an existing upstairs endomorphism.

## 2. First obstruction in the actual marked slots

Let \(I_k=U^kR_{p,h}\) be the actual physical image. Its faithful scalar receiver is \(R_{p,h}/\operatorname{Ann}(U^k)\). On this receiver at an exceptional prime the absolute lift exists exactly when \(pI_k=0\), by the quotient test. At \(2,3\) one has \(pI_k=I_{k+7}\), so on a nonzero slot the criterion is \(k\ge7(h-1)\). It follows by the actual seven-slot wrap \(U^7=6\), without passing to a normalized order. For the short \(I_4\), long \(I_5\) and total \(I_7\), the first obstructed depths are respectively \(2,2,3\). The two CP-373 product corrections \(J_4,J_5\) first obstruct at depth \(3\): they are \(I_{11},I_{12}\) at \(2\) and \(I_8,I_{10}\) at \(3\). At \(5,7\), \(U\) is a unit, so all these faithful scalar receivers first obstruct at depth \(2\), despite the primes being good for the product correction comparison.

The residual equation multiplied into the marked slot generates exactly \(pI_k/p^2I_k\). At \(2,3\) its old short and long physical witnesses at depth two are \(-U^{11}\) and \(-U^{12}\), respectively; the analogous total witness \(-U^{14}\) has already vanished there and appears at the next depth. The normalized old reciprocal obtains the same \(-6\) class modulo \(\operatorname{Ann}(U^k)+p^2R\); multiplication back by \(U^k\) is the comparison, not cancellation of a nilpotent. This is an equation obstruction for a candidate *absolute-Frobenius-congruent* assignment. The next comparison asks a different question about what an otherwise valid upstairs endomorphism does to a rail.

## 3. Retain ramified marks, or quotient an upstairs map

In the completed local order, the unramified coefficient core is \(\mathcal O_p\) at \(2,7\), \(\mathbb Z_3[\zeta_5]\) at \(3\), and \(\mathbb Z_5[\zeta_3,U]/(U^7-6)\) at \(5\). On that core take its unique unramified Frobenius. Extending it by fixing the actual ramified generators gives a compatible **retaining automorphism** at every depth: at \(2\) fix \(U\), at \(3\) fix \(U,\zeta_3-1\), at \(5\) fix \(\zeta_5-1\), and at \(7\) fix \(U+1\). Their monic equations are over \(\mathbb Z_p\); at \(5\) the unramified \(U\) uses the same \(\eta_5 U^5\) scalar formula. These are genuine marked operations, inducing Frobenius on the reduced closed quotient, not absolute Frobenius on the nonreduced mod-\(p\) order or a relative jet return of CP-376.

For \(p=2,3\), every unital upstairs endomorphism at \(h\ge2\) has a sharper discrepancy on the actual primitive rails. In each normalized local factor put \(e=v(p)=7,14\), respectively. A representative \(w\) of the image of \(U\) satisfies \(v(w^7-6)\ge he\), so \(v(w)=e/7\) and \(a=w/U\) satisfies \(v(a^7-1)\ge e(h-1)\). The closed fields, of sizes \(16\) and \(81\), have no nontrivial seventh root of unity. Thus \(a\equiv1\) in the closed field, and the factorization of \(a^7-1\) gives \(v(a-1)\ge e(h-1)\). At \(2\) the order is a DVR. At \(3\) this bound also puts \(a-1\) in the **actual** order by the conductor calculated below. In both cases \(a\) is a unit there. Consequently
\[
        \phi(U^k)-U^{pk}=U^k(a^k-U^{(p-1)k})
\]
is an actual unit multiple of \(U^k\) for \(k\ge1\). In particular the ambient mod-\(p\) comparison fails already on the primitive short and long rails \(U^4,U^5\). Even when the ambient mod-\(p\) value of a total rail has vanished, this primitive discrepancy has not vanished in its own nonzero slot modulo \(pI_k\). Quotienting an upstairs comparison to force equality on \(U^k\) kills its whole ideal \(I_k\); that is not a statement about an arbitrary new endomorphism defined only on a quotient.

For the \(3\)-adic actual lattice, put \(V=\zeta_3-1\) and \(w_0=V/U^3\) in the fraction field. The independent Eisenstein degrees \(2,7\) give total ramification \(14\) over the unramified core. One computes
\[
      w_0^7=-V/8,\qquad
      64 w_0^{14}-24 w_0^7+3=0.
\]
Thus \(w_0\) is a normalization uniformizer. The actual basis \(U^i V^j\), \(0\le i<7,\ 0\le j<2\), has values \(2i+7j\), distinct modulo \(14\). The gaps are \(1,3,5\); the normalization adds their three coefficient layers and the conductor is \(w_0^6\) times the normalized order. For instance the shifted basis elements \(U^4V/3,U^5V/3,U^6V/3\) have exactly those three values and complete the normalization lattice after the three corresponding basis replacements. Conductor containment follows by complete successive leading-term subtraction from values at least \(6\). This verifies that high-valuation divisibility used in the rail test is divisibility in the old lattice, not just its normalization.

For a **full** congruence comparison of an upstairs endomorphism at depth \(h\ge2\) with the \(p\)-power functions, the largest possible quotient at \(2,3,5,7\), respectively, kills
\[
       (U),\quad (U,\zeta_3-1),\quad (\zeta_5-1),\quad (U+1).
\]
The retaining automorphism attains each. Necessity for \(U\) follows from the rail proof. At \(3\), an upstairs image \(\chi\) of \(\zeta_3\) satisfies \((\chi-\zeta_3)(\chi-\zeta_3^2)\equiv0\bmod3^h\). The roots have distance valuation \(7\); one factor therefore has valuation at least \(14h-7\). Dividing that close error by \(V\) puts it in the conductor, while \((\zeta_3^j-1)/V\) is a unit for \(j=1,2\). Hence \(\phi(V)\) generates \(V\) in the actual nonnormal order. At \(5,7\) the Eisenstein equations force the image of the ramified generator to have uniformizer value one (higher value leaves the constant term uncancelled). Since its \(p\)th power has higher value, its discrepancy generates the same ramified ideal. At \(3\) the old ideal \((U,V)\) extends only to \((w_0^2)\) in the normalization; carrying just the old tests there leaves the new \(w_0\) nilpotent, not absolutely Frobenius-compatible. In contrast, the whole char-\(p\) quotient \(T/p\) admits its own ordinary Frobenius without being such a comparison quotient.

## 4. The typed long-mark residue at \(2\) and \(3\)

In the [CP-374 repair](unsplit-long-residue-repair.md), write \(I_7/J_5\to I_7/J_4\) for the absolute-to-reduced long mark. At bad depth \(h\ge2\), the **faithful cyclic scalar** models of the two marks are \((\mathcal O/p)[U]/U^b\to(\mathcal O/p)[U]/U^a\), with \((a,b)=(4,5)\) at \(2\) and \((1,3)\) at \(3\). Multiply by the old \(U^7\) generator to return to the physical quotient. The typed Frobenius transfer is \([U^7 f]\mapsto[U^7 f^p]\), not the literal \(p\)th power of a physical element of the square-zero ideal quotient.

On the additional tail \(J_4/J_5=U^a(\mathcal O/p)[U]/U^b\), the typed transfer is zero at both primes. Its **intersection with the image** differs. At \(2\), the residual coefficient ring is reduced and two successive images still contain the last layer \(U^4\), as a power of \(U^2\) and of \(U\), respectively. The first image comparison is the length \(3\to2\) monic quotient in \(U^2\), still unsplit over that shift. The third iterate kills the image tail. At \(3\), the first application kills all positive \(U\)-powers and the ramified coefficient nilpotent \(\zeta_3-1\). The two images then coincide, with no tail. In contrast, the typed retaining automorphism that fixes the ramified marks carries the tail faithfully. These are different residue receivers, not an absolute Frobenius on the marked atlas at depth two.

**Reproduction.** Run [check_monic_frobenius_lift_gate.py](../../computations/check_monic_frobenius_lift_gate.py). It uses the full \(56\)-lane order, checks exceptional Taylor defects and all monic perturbation directions, compatible good and retaining maps at finite depths, the marked slot gates, typed scalar image tails and the actual \(3\)-adic Apéry controls.


[Lean verifies the five elementary equation residues](../../computations/formal/cp377/MonicLiftObstructions.lean) over arbitrary commutative rings with the named square characteristic. The monic basis proves nonvanishing here; the conductor and marked comparisons are separately justified in the written argument.
