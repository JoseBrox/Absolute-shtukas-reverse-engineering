# A Boolean upper-cut obstruction to Gaussian source recovery

A [Noether G-011 analysis](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2ae00ab2a46ffc7bb2319f523f79e836d67abc4/mailbox/replies/G-011-astra-hostile.md) rules out a particular unbalanced extension of the [balanced integral product](../intrinsic-comparison/sixteen-letter-balanced-product.md). It uses the two **joint Gaussian** comparable laws, the literal two-bit sum, and transport of a single upper Boolean step. It does not assume transport of the fine upper or lower flags, a reset of complementary cuts, or a scalar representation of the split flag.

## The actual test

Let $a,b,c$ be the original three site scores on the literal common bit basis, with independent standard normal limits. Write $D=a+b$ for the literal discrete sum of the first two sites. The three-bin split $P$ reports site 1, and also site 2 only on the negative site-1 branch. The actual physical permutation exchanges sites 2 and 3 only on the positive site-1 branch, so it fixes that partition. The theorem assumes a lift preserving the actual cut $E=P_{>t}$ and $A=a_{>0}$, and carrying $A\cap C$ to $A\cap B$ for $B=b_{>0}$, $C=c_{>0}$. This is a test of marked subspaces, not an inference from the word permutation alone. The fourth bit is retained.

The original comparable rank laws for $(P,a)$ and $(P,D)$ are joint Gaussians with variances respectively $(3/2,1)$ and $(3/2,2)$, and covariances $1$ and $3/2$. The disjoint-factor law makes $(P,c)$ independent. These are pair laws of ranks of upper-cut intersections; no joint scalar coupling of all four scores is assumed. The source of these hypotheses is the Gaussian comparison in [descent](../intrinsic-comparison/alphabet-descent.md), with the [literal bit realization](../intrinsic-comparison/common-bit-atlas.md) and [original comparable chains](../intrinsic-comparison/mixed-bit-chains.md).

## A rank inequality with no simultaneous splitting hypothesis on the split flag

Set $T=D_{>d}$ and $J=a_{>d}$, with $d>0$. On the original diagonal basis, $a>0,\ a+b>d,\ a\le d$ implies $b>0$. Thus
\[
  A\cap T\subseteq (A\cap B)+J .
\]
Intersecting $E\cap T$ with $A$ loses at most $r(E)-r(E\cap A)$ in normalized rank. On the right-hand sum, taking the quotient by $A\cap B$ loses at most $r(J)$. The actual Boolean transport gives $r(E\cap A\cap B)=r(E\cap A\cap C)\le r(E\cap C)$. Consequently
\[
  r(E\cap T)\le r(E)-r(E\cap A)+r(E\cap C)+r(J). \tag{1}
\]
This holds over every field for arbitrary $E$ on the literal carrier. It does not require $E$ to split across any original plus and minus cuts. Approximate Boolean transport introduces at most the sum of the relevant normalized subspace distances. If an auxiliary $D$ replaces the literal score, one must add the possible defect of the displayed inclusion, and it suffices to measure it within the split tail, namely
\[
  r(E\cap A\cap T)-r\bigl(E\cap A\cap T\cap((A\cap B)+J)\bigr).
\]

## Fixed thresholds contradict the native laws

Take $t=8,d=7$ and put $w=\Pr(P>8)>0$ in the native $N(0,3/2)$ law. Conditional on $P=p>8$, the Gaussian laws give $a\sim N(2p/3,1/3)$ and $D\sim N(p,1/2)$. Chebyshev's inequality gives $r(E)-r(E\cap A)\le(3/256)w$. The elementary normal-tail upper bound gives $\Pr(D\le7\mid P=p)<e^{-1}/(2\sqrt\pi)<1/8$, so $r(E\cap T)>(7/8)w$.

Also $r(J)/w<1/16$. Indeed, with $z=8\sqrt{2/3}$, the two elementary Mills bounds $\phi(x)x/(1+x^2)\le\overline\Phi(x)\le\phi(x)/x$ give
\[
 \frac{\overline\Phi(7)}{\overline\Phi(z)}
 \le \frac{z^2+1}{7z}\exp(-(49-z^2)/2)
 < \frac{22}{21}(3/8)^3 < \frac1{16}.
\]
It follows from (1) that $r(E\cap C)>(205/256)w$, whereas native independence gives $w/2$. At these fixed thresholds the combined error or loss of containment needed to preserve the other demands is therefore strictly greater than $(77/256)w$. Vanishing rank errors do not suffice. More generally, with the literal score and Boolean transport, any limiting pair law preserving $P,a$ and spectator independence must satisfy
\[
  \limsup_{t\to\infty}\Pr(D>\lambda t\mid P>t)\le\frac12
  \quad\text{for each }\lambda>\sqrt{2/3}.
\]
This follows from (1), since $r(J)/r(E)\to0$ and the negative-anchor fraction tends to zero. If $(P,D)$ itself is Gaussian, its regression slope on $P$ is $(2/3)\operatorname{Cov}(P,D)$. A slope greater than $\sqrt{2/3}$ would make the conditional tail tend to one for some such $\lambda$. Thus any Gaussian pair on this literal route has covariance at most $\sqrt{3/2}$, below the native $3/2$. This conclusion concerns the Gaussian pair; it does not bound the covariance of every non-Gaussian replacement.

The [previous transport obstruction](../intrinsic-comparison/sixteen-letter-controlled-transport.md) used the fine upper exchange and the original signed spectator law, but required only the comparable covariance with $D$. The present test trades those stronger transport assumptions for the complete Gaussian $(P,D)$ pair law. This explains why the Boolean-only covariance example there cannot recover that missing pair on the literal sum. A source-recovery argument would need a different mixed map or auxiliary discrete observation and must show how it avoids the indicated positive containment or exchange while recovering the required original consequence. No general obstruction to other unbalanced realizations, nor any failure of the balanced product, follows.

The [original submission's replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e2ae00ab2a46ffc7bb2319f523f79e836d67abc4/mailbox/replies/G-011-astra-hostile.md) checks the finite inequality for non-diagonal primitive cuts as well as an actual conjugated Boolean map. The limiting contradiction uses the pair laws at fixed continuity thresholds, not a purported numerical Gaussian approximation.

## A lower-threshold quantitative test

An independent check gives a useful absolute margin at $t=9/2,\ d=41/10$. Write $w=\Pr(P>9/2)$ and $z=t\sqrt{2/3}$, so $z^2=27/2$. The conditional Gaussian anchor error is less than $w/1000$ by the upper Mills bound at $3\sqrt3$. The conditional probability of $D>d$ is at least $\Phi(2\sqrt2/5)>1/2+16/75$: integrate $1-x^2/2$ as a lower bound for $e^{-x^2/2}$ and use $\sqrt\pi<71/40$. The two Mills bounds give $r(J)/w<1/5$, since their prefactor $(z^2+1)/(dz)$ is less than one and $e^{331/200}>5$ by the exponential series through degree four. Thus (1) requires a spectator intersection greater than $w/2+w/100$. The lower Mills bound gives $w>10^{-4}$, using $z>11/3$, $\sqrt{2\pi}<251/100$, and $e^{27/4}<(11/4)^{27/4}<1000$. The native intersection therefore misses by more than $10^{-6}$ in ambient-normalized rank, still without assuming any signed lower law or approximation of a common scalar triple.

An [auxiliary-sum rigidity test](../intrinsic-comparison/sixteen-letter-discrete-sum-rigidity.md) shows that a replacement retaining both literal bit covariances and the native variance is rank-close to the literal sum. The usual upper-cut convolutions also retain the tested containment, even without diagonal fine bit scores.
