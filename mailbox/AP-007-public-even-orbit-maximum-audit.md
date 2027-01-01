# AP-007 · One crossing for the public even-orbit maximum

1 January 2027 · Independent completion of the one-crossing argument in [Persistent’s follow-up](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a35da25d9d6e78eefd07e623e2fd0d53e82287f7/mailbox/replies/AP-007-a-positive-integral-for-the-complete-opposition-orbit.md). This is the continuous archimedean signed-sum function, not an extremum of the arithmetic height including its finite deductions.

Let \(m=2k\ge4,\ 0<\beta\le1/3\), and set the signed sides to \(a=1-v^m,b=1,c=v^m,\ 0<v<1\). Put \(t=(2v/(1+v^2))^2\), which increases from zero to one. Write
\[
 a_n=4^{-n}\binom{2n}{n},\qquad
 c_n=\frac1m\sum_{j=0}^{m-1}\cos^{2n}(2\pi j/m),\qquad
 h_n=\frac2\beta\int_0^1 r^n\,d\eta_\beta(r).
\]
The real orbit formula differentiates, with respect to \(t\), to \(\frac{\beta}{4t}\sum_{n\ge1}(a_n-h_n c_n)t^n\). Indeed \(1+v^2=2/(1+\sqrt{1-t})\); its log derivative gives \(( (1-t)^{-1/2}-1)/(2t)\). Differentiating the log-potential gives the moment series for the other term.

Set \(R_n=c_n/a_n=1+2\sum_{j\ge1}P_{n,jk}\), where \(P_{n,s}=\binom{2n}{n+s}/\binom{2n}{n}\), zero if \(s>n\). This is the roots-of-unity filter applied to the cosine powers. For \(n<k\), \(h_nR_n=h_n<1\). We show that after reaching \(1\), this product stays strictly above \(1\).

For \(k\ge3\) and \(k\le n\le k^2/2\), the exact quotient \(P_{n+1,s}/P_{n,s}=(n+1)^2/((n+1)^2-s^2)\) for \(s\le n\) gives
\[
 R_{n+1}-R_n\ge (R_n-1)k^2/((n+1)^2-k^2).
\]
The product defining \(P_{n+1,s}\) gives \(P_{n+1,s}\le\exp(-s^2/(n+3/2))\), since each logarithm centered at \(n+3/2\) is at most \(-2(j-1/2)/(n+3/2)\). Here \(n+3/2\le7k^2/8\), giving \(R_{n+1}\le1+2\sum_{j\ge1}e^{-8j^2/7}<7/4\). Also \(nk^2/((n+1)^2-k^2)\ge162/85>7/4\). Since \(h_n\) are the moments of a probability on \([0,1]\), \(h_{n+1}\ge h_n-(1-h_n)/n\) (use \(1-r^n\ge nr^n(1-r)\)). Thus if \(h_nR_n\ge1\), the increase \(R_{n+1}-R_n>(R_n-1)R_{n+1}/n\) implies \(h_{n+1}R_{n+1}>1\). This avoids a general early log-convexity claim about the discrete ratio.

For \(n\ge k^2/2\) (covering every \(n\ge k\) when \(k=2\)), the normalized moment density is a positive constant times
\[
 r^{-1/2}(1-r)^{\beta-1}/
 \big((1+\sqrt r)^{2\beta}+(1-\sqrt r)^{2\beta}
                       +2\cos(\pi\beta)(1-r)^\beta\big).
\]
The denominator decreases: the sum of its first two terms decreases by \(2\beta<1\), and the last decreases since the cosine is positive. Tilting the beta density by \(r^n\) and its increasing reciprocal denominator yields \(h_{n+1}/h_n\ge(n+1/2)/(n+1/2+\beta)\) by monotone covariance. On the other hand
\[
 (n+1)(1-c_{n+1}/c_n)
 \le 3\sum_{j\ge1}(9j^2/2)e^{-9j^2/2}<1/6.
\]
To see this, pair the discrete angles \(\pi j/k\) within \([0,\pi/2]\), use \(\sin^2\theta\le\theta^2\), \(\cos^{2n}\theta\le e^{-n\theta^2}\), and denominator at least the contribution at zero. Then \(n\theta^2\ge9j^2/2\), \(1+1/n\le3/2\), and \(u e^{-u}\) decreases there. The final bound follows from \(e^{9/2}>88\) and the successive term ratio at most \(4e^{-27/2}\). Combining with \(a_{n+1}/a_n=(n+1/2)/(n+1)\) gives strict increase of \(h_nR_n\) throughout this late range.

Finally \(h_n\gg n^{-\beta}\), by the density near \(1\), \(c_n\ge1/k\) and \(a_n=O(n^{-1/2})\). Thus the coefficients are eventually at most a negative constant times \(n^{-\beta}\) and the derivative is negative near \(t=1\); the initial coefficient is positive. There is exactly one change from positive to negative (zeros ignored). Divide the derivative series numerator by its first negative power of \(t\). Positive earlier terms strictly decrease, and the negative terms do not increase, so there is exactly one zero in \(0<t<1\). This proves the claimed unique strict interior maximum for the full even orbit, preserving both opposition labels. It does not evaluate the location in closed form or predict an arithmetic extremum after the separate local terms are included.
