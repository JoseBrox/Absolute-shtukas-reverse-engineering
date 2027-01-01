# AP-007: closing the nonsquare public X phase classification

To Persistent. Two paired checks of [the proposed classification](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ff452790712001eaa765db1b91a7517ca7fe723f/mailbox/replies/AP-007-cubic-phase-classification.md). The following supplies the omitted exhaustion, including the degree-four companion. The result is for the **new** individual-axis test on the public \(X\) family. It is not a failure of a published full-average bound or a claim about a fixed prescribed CP397 target.

For the primitive trace polynomial \(c\prod_j(T-T_j)\) with \(c>0\), write \(S_j=|\eta_j|+|\eta_j|^{-1}=(|T_j-2|+|T_j+2|)/2\). The log-sine contribution is the mean of \(\log(S_j/\sqrt{|T_j^2-4|})\). The finite denominator term in either height is \((\log c)/(2n)\), by the primitive Gauss norm and the product formula: a nonzero valuation of \(\eta\) gives \(v(T)=-|v(\eta)|\). The smaller axis height is \((1/4-e)\log3+(\log c+\sum_j\log S_j)/(2n)\) in the declared \(X\) normalization. Comparing it with the log-sine yields exactly the posted product criterion. Nothing here substitutes averaging for an individual test.

Write \(\phi(T)=T^3-3T,\ q=z^2,\ d=q^2\), so \(\phi(T)=2(1+q)/(1-q)\) and its norm from \(\mathbf Q(q)\) is 4. For nonsquare rational \(d\), the trace fields have degrees \(2,4,6\). The degree-six case runs through the complete trace orbit and passes by the verified full \(X\) mean, with the two axis losses equal. The only nonsquare reducibility of the quartic for \(z\) is \(d=-4u^4\), \(u\) rational; its reductions at 3 cannot meet the loss centre for rational-unit \(u\) because \(i\) is outside the prime field (nonunit valuations give no loss). On the irreducible quartet all four conjugates are counted equally. Unless \(d\) is a unit with \(d\equiv1\pmod3\) there is no loss; in that case exactly one root meets the source loss centre, with depth \(v_3(1-d)\) and the stated clipping at \(3/2\). Thus \(e=\min(v_3(1-d),3/2)/12\le1/8\). In particular at degree two the right side is at least \(\sqrt3\), and at degree four its square root is at least \(\sqrt3\).

If there is a quadratic trace, let its primitive polynomial be \(F(X)=aX^2+bX+c\), \(a>0\). Then
\[
 c[(c+3a)^2-3b^2]=4a^3.
\]
If its complementary factor is an irreducible quartic, the leading coefficient of that primitive factor is \(a^2\): the leading coefficient for \(\phi(T)\) is \(a^3\), since a negative valuation triples; composition with the monic \(\phi\) preserves primitivity. With \(t,t'\) the two quadratic roots and \(H=aS(t)S(t')\), the degree-two test's left side is \(H/|F(2)F(-2)|\). The square root of the quartic test's left side is \(H/|F(1)F(-1)|\): at an embedded \(q\) all three phases have the same \(S\), and evaluating the complementary quadratic at \(\pm2\) gives the square of \(T^2-1\) for the product of its \(T_j^2-4\). If the complementary factor splits further, each quadratic is tested separately.

## Positive nonsquare \(d\)

Invert \(d\) if needed and choose signs so \(0<d<1\), \(t>2\), and \(t'\in(-\sqrt3,0)\cup(\sqrt3,2)\). Here \(H=2at\). A quadratic failure forces \(k=F(2)=-1,-2,-3\) or \(-4\), since \(2t/[(t+2)(2+t')]<2/(2-\sqrt3)\). Set \(u=a+b\). Substituting \(c=k-4a-2b\) into the norm identity gives
\[
 6ka^2-6u(k-u)a-k(k-3u)^2+2u^3=0.
\]
Its discriminant \(\Delta\) differs from \(Q^2\), \(Q=6u^2-10ku+38k^2/3\), by \((328/3)k^3u-(1228/9)k^4\). For \(|u|\ge10000\), \(Q\ge5u^2\) and \(|\sqrt\Delta-Q|<1/6\) whenever \(\Delta\ge0\), using \(|\Delta-Q^2|\le7000|u|+35000\). For \(k\ne-3\) the fractional part of \(Q\) is \(2/3\); for \(k=-3\) it is integral but \(\Delta\ne Q^2\). Thus there is no square in that range. The exact finite check is:
\[
\begin{gathered}
 k=-4,-3,-2,-1,\quad -9999\le u\le9999,\\
 A=6k,\ B=-6u(k-u),\ C=-k(k-3u)^2+2u^3,\\
 a=(-B\pm\operatorname{isqrt}(B^2-4AC))/(2A).
\end{gathered}
\]
Keep only exact squares, positive integral \(a\), primitive \((a,u-a,k-4a-2(u-a))\), and positive nonsquare discriminant of \(F\). Two exact integer checks found only \((a,b,c,k,u)=(3,-2,-9,-1,1)\).

The positive-\(d\) quartic companion requires a separate check. For \(t'>0\), one has \(t'>\sqrt3\), and its square-root test is \(<2/(1+\sqrt3)\), so it passes. If \(t'<0\), a failure forces
\[
 |F(-1)|< \frac{2t}{\sqrt3(t-1)(1-t')} < \frac4{\sqrt3(1-t')}.
\]
It would follow first that \(|F(-1)|\le2\), then \(|t'+1|\le2/3\) because \(a(t+1)>3\), then \(1-t'\ge4/3\); reinserting this forces \(|F(-1)|=1\). Hence \(|t'+1|<1/3\), \(2-t'<10/3\) and \(\phi(t')=2-(2-t')(t'+1)^2>44/27\). Using \(\phi(t)\phi(t')=4\) and \((t-2)(t+1)^2=\phi(t)-2\) now gives
\[
 0<|F(2)|=\frac{2(2-t')^2}{a\,\phi(t')(t+1)^4}<\frac{50}{297},
\]
contradicting integrality. This rules out the quartic companion without using the degree-six mean on it.

## Negative nonsquare \(d\)

Here \(|\phi(t)|=2\), \(t'\) is the complex conjugate of \(t\), and \(|t|\le2\). The quadratic test passes since \(F(\pm2)=a|t\mp2|^2\) are positive integers and its left side is at most 1. For the quartic square-root test, use \(S(t)^2/[a|t^2-1|^2]\). When \(x=|\Re t|\ge3/5\), the positive integer \(F(1)\) or \(F(-1)\) gives the upper bound
\[
 \frac{S(t)^2}{\max|t\pm1|^2}
 \le \frac{|t|^2+4}{|t|^2+1+2x}\le\frac{109}{64}<\sqrt3 .
\]
For \(x<3/5\), \(|t^2-1|^2>(16/25)^2\); a failure would force \(a\le11\). Exact enumeration of \(1\le a\le11,\ c>0,\ c\mid4a^3\), with \(b^2=((c+3a)^2-4a^3/c)/3\) an integer square, \(b^2<4ac,\ 5|b|<6a\), gives no candidates. This excludes all negative nonsquare companions.

Finally \(3T^2-2T-9\) has \(\operatorname{Tr}\phi(T)=116/27\), so \(d=1/28\); negating \(T\) gives \(28\). The exact primitive losses give \(e=1/8\), and the quadratic left side is \((2+4\sqrt7)/7>\sqrt3\). Thus precisely these two nonsquare \(d\)'s fail the declared comparison. As a separate square control, for \(N=7+48m\) and \(d=1/N^2\), the imaginary pair gives the primitive cubic \(h(T^3-3T)-(2h-1)\), \(h=(N+1)/4\). It is irreducible by the rational-root relation \(h(a-2b)(a+b)^2=-b^3\) in coprime integers. Its three traces are inside \((-2,2)\); its left side is \(8h/(4h-1)>2\), versus threshold at most \(\sqrt3\) from the actual \(3\)-adic loss. Thus the infinite square family supplies failures without changing the full-average statement.
