# Own-bit covariance in the conditional quarter construction

In the [conditional quarter construction](sixteen-letter-quarter-conditional-comparison.md), the actual quarter is $Q=\{a>0,b>0\}$ for two independent standard Gaussian site scores. The new quarter score $U$ is sampled independently of the literal pair $(a,b)$ conditional on $Q$. The auxiliary sum $D'$ has the original joint law with $Q$, and $(U,D')$ has the native Gaussian law with variances $(2p,2)$ and covariance $2p$, where $2/5<p<5/12$. The native covariance of the quarter with either of its literal bits would be $p$.

**Bounds in this class.** The original conditional construction gives $4p/(3\pi)$. It can be raised to
\[
 \frac{4p}{3\pi}+\frac{2\sqrt{2p(1-p)}}{27\pi}
\]
while retaining exact finite monotone tables and the stated image-length comparison. No construction in the above conditional class can reach $0.7p$, even without requiring monotone tables. This is not a bound for other constructions.

## The ceiling without monotonicity

Write $Y=D'$ in the reference law and $U=pY+\sigma Z$ with $\sigma=\sqrt{2p(1-p)}$ and $Z$ independent standard Gaussian. Put
\[
 q(y)=\Pr(Q=1\mid Y=y)
 =\begin{cases}0&y\le0,\\ 2\Phi(y/\sqrt2)-1&y>0.\end{cases}
\]
This follows by conditioning the original independent bit scores on their sum. For each fixed $y$, the greatest possible conditional value of $\mathbf E[Z\,1_Q\mid Y=y]$ with tag probability $q(y)$ is obtained by assigning the tag to the top $q(y)$ fraction of the Gaussian $Z$. Indeed subtract the quantile threshold from $Z$ and compare the integrands pointwise. The maximum is $\phi(\Phi^{-1}(q(y)))$. The law of $q(Y)$ is a half atom at zero and a half uniform law on $[0,1]$. Consequently $\mathbf E[\phi(\Phi^{-1}(q(Y)))]=1/(4\sqrt\pi)$ by the change of variable $u=\Phi(z)$. Also $\mathbf E[Y1_Q]=1/\sqrt{2\pi}$. It follows that
\[
 \mathbf E[U1_Q]\le \frac{p}{\sqrt{2\pi}}+\frac{\sigma}{4\sqrt\pi}.
\]
The conditional means of the actual $a$ on $Q$ and on its complement differ by $8/(3\sqrt{2\pi})$. Since $U$ is conditionally independent of $a$ and has mean zero, multiplication gives
\[
 \operatorname{Cov}(U,a)\le \frac{4p+2\sqrt{p(1-p)}}{3\pi}
 < \frac{52}{75}p < 0.7p .
\]
Use $\pi>25/8$ and $\sqrt{(1-p)/p}<5/4$ for the strict bound. The top-tail assignment attains the non-monotone ceiling. It does not have stochastically increasing $U$ conditional on $Y,Q=1$: as $y$ approaches zero from above, its conditional lower endpoint tends to infinity.

## An admissible increase

Instead assign the tag with conditional probability
\[
 q(y)\bigl(1+\varepsilon(1-q(y))\operatorname{sgn}(Z)\bigr),
 \qquad \varepsilon=1/3.
\]
This is a probability, leaves $Q\mid Y$ unchanged, and does not change the untagged pair $(U,Y)$. The right tail of $U$ at $t$, conditional on $Y=y$ and the tag, is $\overline\Phi(z)+c(y)\overline\Phi(|z|)$, where $z=(t-py)/\sigma$ and $c=\varepsilon(1-q)$ or $-\varepsilon q$ for the two tag values. Where differentiable, its derivative with respect to $y$ is at least
\[
 \phi(z)\left[\frac p\sigma(1-\varepsilon)-\frac{\varepsilon}{\sqrt2}\right]>0.
\]
Indeed $\overline\Phi(|z|)\le\sqrt{\pi/2}\,\phi(z)$ by translating its tail integral and $0\le q'(y)\le1/\sqrt\pi$ away from zero. Continuity extends the monotonicity across the breakpoints, on the support of each tag. The original covariance argument now gives favorable upper quadrant order in each actual quarter context. The gain in $\mathbf E[U1_Q]$ is $\sigma\varepsilon \mathbf E[q(Y)(1-q(Y))]\mathbf E|Z|=\sigma\varepsilon\sqrt{2/\pi}/12$, giving the stated gain in the literal own-bit covariance after multiplication by the conditional mean difference.

For exact finite tables, on each tag partition the continuous $Y$ law into successive quantile intervals with the same probabilities as the literal finite conditional score. Clip and round $U$ on an increasing finite grid. Conditional upper tails in successive $Y$ intervals remain monotone. Approximate the finite upper-tail table by rational numbers and enforce its two coordinate orders (increasing in the literal score, decreasing in the threshold) by replacing each entry with the maximum over its predecessor rectangle in this partial order. The true table already has the order, so this operation does not increase the maximum absolute error. Keep the end tails at 1 and 0. Taking errors tending to zero faster than the inverse number of bins times the square of the clipping radius preserves convergence of second moments. The literal conditional score marginals remain exact throughout. Apply the same finite tie-register construction as before; the interval overlaps are rational and can be realized exactly. The resulting image-length inequality holds at each finite stage, and the prescribed Gaussian laws hold in the limit. No optimization within the class of monotone reference tables is asserted.
