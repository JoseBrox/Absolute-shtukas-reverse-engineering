# The third coefficient on an actual unramified Beal flag

The pinned [Beal profiles](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1135-L1174) and [Fontaine readings](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1432-L1510) use only orders one and two. Keep their actual \(X\) flag and its integral input column, but extend this one isolated local comparison to \(\xi^3\). This is not a new order profile or a substitution into the source height inequality.

## The marked flag and normalization

Take \(p>3\) and the [positive-contact \(X\) branch over the measured term \(A\)](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2097-L2114), with \(m=v_p(A)\ge3\). For the short mark take \(t\equiv-i\), \(r_0=i(1+t)/(1-t)\equiv1\), and the root \(U_0\equiv1\) of \(U_0^3=r_0\). At the [short flag \(P_1=(0,1)\)](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L809-L933), use \(\alpha=(0,1),\beta=(1,0)\), so \(s=(1-U_0)/(\zeta-\zeta^2U_0)\). Simple root lifting gives unramified coordinates; the previous [exact X contact calculation](openai-beal-good-prime-pivot-optima-and-marked-ramification.md) gives \(s=p^m u\) for an unramified unit \(u\). Equivalently, the intervening fractional linear maps have unit derivatives and the denominator above is a unit.

Write \(\mathscr A=A_{\inf}\), \(P=\langle p\rangle\), \(\xi=p-P\), and \(H_3=\mathscr A[1/p]/\xi^3\). The algebraic lift is the prescribed lift through the nilpotent thickening. In particular the unramified unit has canonical integral lift \(\widehat u\in W(\mathbb F_{p^f})^\times\subset\mathscr A^\times\). Replacing the second free integral input \(V\) by \(\widehat u V\) bijects the actual input domain, preserving the old weighted coordinate \(T^{-1}\mathscr A\). Keep a bracket \(T\) of valuation \(x/2\), \(x=zw\ge0\) rational. The row becomes \(T U+p^m T^{-1}V\) with \(U,V\in\mathscr A\) independent.

Put \(b=\min(x/2,m-x/2)\), \(r=|m-x|\), and take \(n=m\) on \(x\le m\), \(n=-m\) on \(x\ge m\). Factor \(T\) or \(p^m/T\), respectively. The relative row is \(A+D(1+\xi/P)^n B\), with independent integral inputs \(A,B\) and \(D=P^m/T^2\) or \(T^2/P^m\) respectively. This bracket lies in \(\mathscr A\) and has evaluation valuation \(r\). The leading factor has nonzero evaluation of valuation \(b\); it preserves the preceding kernels and shifts each output valuation by \(b\).

## The third pivot from the actual two remaining inputs

Write \(n=p^t a\) with \(a\in\mathbb Z_p^\times\). In \(H_3\) use the expansion
\[
  D(1+\xi/P)^n=D+\xi C+\xi^2 E,\quad
  C=aDP^{t-1},\qquad
  E=D P^{-2}\left(\binom n2+nt\right).
\]
Indeed the nominal linear coefficient \(nD/P\) is \(C(1+\xi/P)^t\), and the resulting second-order correction contributes the \(nt\) term. Denominators in this display mean inverses in \(H_3\), where \(P\) is a unit; for the coefficient of \(\xi^2\) only its evaluation matters. Set \(v_1=r+t-1,\ v_2=r+v_p(\binom n2+nt)-2\), using infinity at zero.

The first relative pivot is zero. Its kernel is exactly \(A=-DB+\xi A_1\) since the evaluation on \(\mathscr A\) has kernel \(\xi\mathscr A\). The divided row is \(A_1+CB+\xi EB\). If \(v_1\ge0\), bracket divisibility gives \(C\in\mathscr A\); the next kernel is \(A_1=-CB+\xi A_2\), leaving the divided evaluation of \(A_2+EB\). The two subsequent relative minima are \(0,\min(0,v_2)\). If \(v_1<0\), then \(t=0\) and \(C^{-1}\in\mathscr A\). The second relative minimum is \(v_1\), and its kernel is exactly \(B=-C^{-1}A_1+\xi B_1\). This leaves \(CB_1-EC^{-1}A_1\); the independent evaluated inputs give the two valuation ideals with minimum \(\min(v_1,v_2-v_1)\). Each minimum is attained by choosing one independent variable to be zero and the other a unit. The calculation uses division of the marked row on its actual kernel, not division in a residue field. For real \(x\) the displayed piecewise formulas give a continuous extension of the rational comparison.

The cumulative minima are
\[
 I_1=b,\qquad I_2=2b+\min(0,v_1),\qquad I_3=3b+\min(0,2v_1,v_2).
\]
Using \(\binom n2+nt=n(n+2t-1)/2\), the correction \(I_3-3b\) is
\[
 \begin{cases}
 \min(0,2r-2),& t=0,\ n\equiv1\pmod p,\\
 \min(0,r-2),& t=0,\ n\not\equiv1\pmod p,\\
 \min(0,r-1),& t=1,\\
 0,&t\ge2.
 \end{cases}
\]
The two chart choices at \(x=m\) agree (correction \(-2,-1,0\) for \(t=0,1,\ge2\)). No additional choice of bracket for the flag unit is used to improve a bound.

## Sharp information lost by retaining only the two pivot outputs

For \(0\le r\le m\), the mirrored weights \(x=m-r,m+r\) have identical \(I_1,I_2\). Their \(I_3\) differ by \(\max(0,\min(r,2-r))\) if \(m\equiv\pm1\pmod p\), and are equal otherwise. The lower side is larger for \(m\equiv1\), the upper for \(m\equiv-1\); the sharp maximum is one at \(r=1\).

On the actual [CP-316 marked \(E_9\) family](openai-beal-good-prime-pivot-optima-and-marked-ramification.md), take the prime-13 depth-nine branch so the term \(9h^3\), named \(A\) for this \(X\) comparison, has order \(m=27\). Here \(\mathrm v_{13}(t(7Q))=1\) in the source elliptic formal parameter, and imposing multiplier depth eight at 13 raises the parameter depth to nine. The valuation rules for the two other cleared cube bases give units at 13, as in CP-316. On the specified short mark choose source frequency \(z=3\) and weights \(w=26/3,28/3\). Then \(I_1=13,I_2=26\) on both, but \(I_3=39,38\): \(\binom{27}{2}=351\) is divisible by 13 while \(\binom{-27}{2}=378\) is not. This proves an obstruction to recovery from the two **numerical pivot outputs**, not from all exposed lower-jet coefficients; the latter can already distinguish the sides. There is no order-three slot in the original gain, and no global inequality is inferred.

For the named relabelling, the source explicitly restricts the least absolute term in \(D\) only, and allows \(X\) for any primitive sum in the named set ([cover domains](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L724-L726)). No extra real ratio requirement enters this local witness. “Order three” in the paper title concerns the prime order of a term, not the additional \(\xi\)-reading considered here.

## A formal integral slot comparison

At \(r=1\), absorb the integral unit \(D/P\) into the free second input. Set \(C_n=\binom n2\). The coefficient added by \(nt\) is irrelevant to the normalized image \(\mathcal O+(C_n/p)\mathcal O\), where \(\mathcal O=\mathcal O_{\mathbb C_p}\), since \(nt/p\) is integral. Model the two cleared output terms by \(\mathbb Z[Z]\cdot 1+\mathbb Z[Z]\cdot C_n/Z\) inside \(\mathbb Z[Z,Z^{-1}]\). Its exact relation is generated by \((-C_n,Z)\): \(Z\) is prime and does not divide the nonzero integer \(C_n\). On specializing \(Z\mapsto p\), the presented module maps onto the actual normalized evaluated ideal. If \(p\nmid C_n\) this map is injective; if \(p\mid C_n\), its kernel is exactly \(\mathcal O/(p)\), generated by \((-C_n/p,1)\). Indeed in the latter case the actual relation is primitive and the presented one is \(p\) times it. Thus the raw formal image does not commute with specialization in that branch. This is a declared two-generator slot comparison, not an identification of the formal coefficient ring with \(A_{\inf}\) or with the sixteen-letter order.

**Reproduction.** [The checker](../../computations/check_beal_x_third_pivot.py) verifies the valuation branches and mirrors, the named Hensel contact, and the cleared formal images. It does not simulate \(A_{\inf}\); the exact local image follows from the kernel calculation above.
