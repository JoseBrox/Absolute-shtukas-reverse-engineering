# Two mixed edges cannot share one first score

On a four-bit word with one positive site and three negative sites, the [native positive-root construction](sixteen-letter-full-native-positive-root-mixed-star.md) preserves the full native Gaussian score pair on each mixed edge and the joint law of the three literal second scores. In any comparison satisfying these requirements, the actual first scores on any two edges must differ with positive probability. Equality of their *laws* remains possible and is part of the native construction. The obstruction already uses two mixed edges; it does not require the negative edge of a triangle or an additive formula for the first score.

## The native marginal laws

Use variance-one normalization. The [four-cell native law](sixteen-letter-four-cell-native-complete.md) is a standard bivariate normal pair \((X,Y)\) with correlation
\[
\rho^2=1-\frac{3\log 3}{8\log 2},\qquad \rho>0.
\]
The two mixed cells and the negative cell have the same normalized first-score distribution. Each of the four cells has mass \(1/4\), and the positive cell \(Q\) is supported on \(Y\ge0\). Thus the conditional mass of either mixed cell at \(X=x\) is \((1-m_Q(x))/3\), where \(m_Q(x)=\Pr(Q\mid X=x)\).

For two mixed edges on the actual sign word, their joint literal second scores have the law of \((P-N_1,P-N_2)/\sqrt2\), with \(P,N_1,N_2\) independent standard half-normal variables (the absolute values of independent standard normal variables). If both second scores are at most \(-100\), then both \(N_i\) are at least \(100\sqrt2\), since \(P\ge0\). Writing \(\overline\Phi\) for the standard normal upper tail, we get
\[
\Pr(Y_1\le-100,\ Y_2\le-100)
 \le [2\overline\Phi(100\sqrt2)]^2
 \le e^{-20000}.
\]
The last inequality follows by writing the shifted Gaussian tail integral as \(e^{-s^2/2}\int_0^\infty e^{-su}\phi(u)\,du\) for \(s\ge0\), where \(\phi\) is the standard normal density.

## A fixed cut detects the contradiction

Suppose the first scores on these two edges are one random variable \(X_*\). Put \(I=(-503/3,-500/3)\). Since \(3^5<2^8\), we have \(\rho^2>2/5>(63/100)^2\). For \(x\in I\), the native conditional law \(Y\mid X=x\) therefore has mean less than \(-105\) and variance less than \(1\). Chebyshev's inequality gives
\[
\Pr(Y>-100\mid X=x)<1/25,\qquad
m_Q(x)\le\Pr(Y\ge0\mid X=x)<1/4.
\]
The conditional mass of either mixed cell is greater than \(1/4\). On that cell the probability of \(Y\le-100\), conditional on \(X=x\), is consequently greater than \(21/25\). The same is true conditional on \(X\in I\). The normalized first-score measure on the mixed cell has density \(4(1-m_Q(x))\phi(x)/3>\phi(x)\) on \(I\). It follows that
\[
\Pr(X_*\in I)>\frac{1}{3}\exp\!\left(-\frac{(503/3)^2}{2}\right).
\]
On the common event \(X_*\in I\), the union bound gives conditional probability greater than \(17/25\) that both second scores are at most \(-100\). No conditional independence of the proposed scores is used. Hence the probability of this simultaneous cut is greater than \((17/75)e^{-14057}>e^{-20000}\), contradicting the literal two-edge law.

The proof also rules out convergence from finite models that identify the two first scores exactly and converge to the native two one-edge laws and the literal joint second-score law. It only uses the two one-edge rectangles, their first-score interval, and one rectangle in the joint second-score law. All their boundaries have zero mass for the limiting laws; weak convergence suffices.

This result does not require any particular coupling of the distinct first scores. It neither settles arbitrary mixed overlaps nor gives the joint first- and second-score comparison across the three original groupings. The earlier [common-score additive obstruction](sixteen-letter-common-score-additive-obstruction.md) is a different test, using both mixed scores together with the negative score on a triangle.
