# A uniform radius for the sharp mixed determinant

**AP-007.22b.** The entropy of the primitive determinant line pays for a whole neighborhood of the common reading, uniformly in the matrix, the number of columns and the physical alphabet. The end frames may change independently from column to column. The proof uses a single containing filtration in the geometric calculation and only basis tests at finite places.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/caee368c7df558a3ba36ebe7eacddd1a44ffaa12/research/foundations-rebuild/a-uniform-radius-for-the-sharp-mixed-determinant.md).*

## 1. Statement

Use the actual signed two-ended word tests of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with geometric volume $J$, prime volume $f_p$, and scalar $p$ of value $-1$ at $p$. Keep the same realization and marks throughout. Let $B$ be an $m$ by $l$ rational matrix of full row rank, $m>0$. Write $\mathcal B$ for its bases, $d_I=\det B_I$ for $I\in\mathcal B$, $e_I$ for incidence vectors, and $P_B$ for their convex hull.

For each column there is a centered signed reading $X_i$. Use **one** centered reading $R$ such that each pair $(R,X_i)$ has a joint scalar geometric calculation with $X_i-R$ of law $N(0,\tau_i^2)$. There need be no joint frame for different pairs. The choice $R=0$ always works, with
$$
     \tau_i^2=(\log 2)\left(\sum_j (x^+_{ij})^2+\sum_k (x^-_{ik})^2\right),
$$
using the signed coefficients on the two ends before the common raise. This follows by separation and the single-frame calculation of [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). More generally take coefficient differences in any available frames for the pairs. For example arbitrary common weights on the two discrete readings can be subtracted, even when the frames vary.

Write $L_S=\sum_{p\in S}\log p$ for a finite set of primes including any denominator primes of $B$. Suppose
$$
                L_S\max_i\tau_i\ \le\ \frac{\sqrt{2\pi}\log 2}{4}.    \tag{1}
$$
Then for **every** shift vector $\beta$, every $a\in\partial J(\beta)$ and all independent prices $z_i>0$,
$$
  \boxed{\quad 2\sum_{p\in S}\log p\,(J(\beta)-f_p(\beta))
        \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z .\quad}  \tag{2}
$$
Thus the extra term of 11d (1) is absent. At two the uniform radius in standard deviation is $\sqrt{2\pi}/4=0.626657\ldots$. The result includes overlapping, nonscalar lists on both ends. For instance on four letters take the three contrasts of [22a](sharp-dyadic-comparison-for-opposite-gaussian-directions.md) with both ends multiplied by $3/8$. The middle cuts are unchanged, and $(3/4)\sqrt{\log 2}<\sqrt{2\pi}/4$. Here one can use **any** coefficient matrix and repeat the readings with any assignment to the columns.

Here is a finer test, allowing larger radii and unequal amplitudes. Define
$$
\begin{split}
 \mathcal M(a)&=\{\pi\text{ a probability on }\mathcal B:
                              \ \textstyle\sum_I\pi_I e_I=a\},\\
 c_p(a)&=\min_{\pi\in\mathcal M(a)}\sum_I\pi_I v_p(d_I),\\
 h(B,a)&=\tfrac12\inf_{z>0}
   \big(\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z\big)
                                       -\sum_p\log p\,c_p(a).
\end{split}
$$
These are the content and height of [13a](the-determinant-line-at-fixed-column-multiplicities.md). Set $g(u)=\varphi(\Phi^{-1}(u))$ for the standard normal density and distribution function, with $g(0)=g(1)=0$. Write $F^\star(a)=\sup_\gamma(a\cdot\gamma-F(\gamma))$ and
$$
 E_p(a)=f_p^\star(a)-J^\star(a)-c_p(a).
$$
For each $a\in P_B$,
$$
       0\le E_p(a)\le -J^\star(a)\le \sum_i \tau_i g(a_i).           \tag{3}
$$
In particular (2) holds at each supporting $a$ satisfying
$$
             L_S\sum_i\tau_i g(a_i)\le h(B,a).                       \tag{4}
$$
Both (1) and (4) are sufficient conditions. We do not assert necessity. The height term in (4) includes primitive content at **all** primes.

## 2. A comparison with one moving cut

Use the integrated rank formula in 11d §5. At level $t$ first include the $m$ copies of $R(t)$ in the image. Adding $B_i X_i(t-\beta_i)$ now raises rank by at most
$$
     r(X_i(t-\beta_i))-r(X_i(t-\beta_i)\cap R(t)).
$$
Indeed the common part is already available through the column $B_i$, and a zero column gives no increase. Integrating gives
$$
 J(\beta)\le \sum_i {\bf E}(\beta_i+\tau_i Z)_+,\qquad Z\sim N(0,1).
                                                                    \tag{5}
$$
The initial $m$ copies contribute zero by centering, and each summand integrates the length of the interval above the reference value and below the shifted score in its own pair. The pair laws in this argument concern only the geometric ranks. Taking the infimum of (5) minus $a\cdot\beta$ gives the last bound in (3). For $0<a_i<1$ and $\tau_i>0$ the minimizing shift has $\Pr(\beta_i+\tau_i Z>0)=a_i$. Endpoints follow by limits, and for $\tau_i=0$ take shift zero.

We record the other details of conjugacy in this setting. Keeping one basis and applying the row rule gives
$$
         J(\beta)\ge s_B(\beta):=\max_I e_I\cdot\beta,\qquad
         f_p(\beta)\ge \max_I(e_I\cdot\beta-v_p(d_I)).
$$
Hence $J^\star\le0$ and $f_p^\star\le c_p$ on $P_B$, the latter by taking any mixture with marginals $a$. Also $J-s_B$ is bounded independently of $\beta$. Replacing $X_i(t-\beta_i)$ by the step at the constant $\beta_i$ changes the integral by at most $\mathbf E|X_i|$ per column, by the rank bound on changing a summand. With constant steps the integral is $s_B$ by the greedy basis rule. Thus every supporting $a$ belongs to $P_B$, by testing rays. The row, column and local integrality rules used in [13b §§2–3](prime-modifications-of-the-weighted-determinant-line.md#2-retaining-local-samples) apply unchanged to 11d. Explicitly one clears denominators at $p$, scales columns by powers of $p$ and left-normalizes by a minimizing basis so that the entries are integral at $p$ and $c_p(a)=0$, as in 13a §2. Both the conjugate difference and $c_p$ change by $v_p(\det A)+a\cdot v_p(s)$ under $B\mapsto AB\operatorname{diag}(s)$. At the normalized matrix $f_p\le J$ by the integral coefficient bound, proving $E_p\ge0$. This proves (3).

In fact the two inequalities of (3) involving $E_p$ apply also with the mean replaced by individual samples in a jointly retained limit law as in 13b §2. No canonical identity of samples between different limiting constructions is assumed. One may use the finite-word hub limit first as in [11b](the-hub-and-word-limits-commute.md), keeping the joint laws at every finite stage. The basis, scaling and integral upper bounds pass to the limits since they hold uniformly for each fixed test, with row errors tending to zero by the same forced hub proportions as for the mean. For signed scores use the common raise and retain the law in that limit too. The coordinates on each fixed test stay bounded by the basis and geometric bounds after clearing denominators. These inequalities are closed on finite lists of values, hence hold also on the support of the limiting joint law. In particular no exchange of expectation with the conjugate is required.

For $a\in\partial J(\beta)$,
$$
                   J(\beta)-f_p(\beta)\le c_p(a)+E_p(a).
$$
Sum this inequality, using $c_p\ge0$ at omitted primes. Under (4) the resulting bound is (2), even with the infimum over $z$ on its right.

## 3. Paying for all columns at once

Use natural logarithms and the continuous endpoint conventions. Put $b(u)=-u\log u-(1-u)\log(1-u)$. We claim
$$
     2h(B,a)\ \ge\ \max_{\pi\in\mathcal M(a)} H(\pi)
    \ \ge\ \max\left(\sum_i -a_i\log a_i,\sum_i -(1-a_i)\log(1-a_i)\right)
    \ \ge\ \tfrac12\sum_i b(a_i).                                    \tag{6}
$$
The first step is 13a (10), or use any one mixture in the Cauchy–Binet log-sum formula and then the product formula for its minors. We include the argument for the second step since an arbitrary mixture need not give it.

In the relative interior choose $z$ with
$$
         \pi_I=\frac{d_I^2\prod_{i\in I}z_i}{\det(B\operatorname{diag}(z)B^t)}
                 \quad\text{of marginals }a .
$$
Indeed minimize the logarithm of the denominator minus $a\cdot\log z$ on the span of the differences $e_I-e_J$ in log coordinates. On each unit direction the largest pairing with $e_I-a$ is strictly positive, uniformly by compactness, giving coercivity unless the span is zero. At a minimum differentiation gives the assertion, which is immediate also in dimension zero. Orthonormalize the rows of $B\operatorname{diag}(\sqrt z)$ and complete to an orthogonal matrix. The square of the first $m$ rows' minor on $I$ is $\pi_I$, also the square of the complementary minor in the last $l-m$ rows. The squared column lengths in the first block are $a_i$, by differentiating the determinant, and in the last block $1-a_i$. Hadamard gives both
$$
           \pi_I\le\prod_{i\in I} a_i,\qquad
           \pi_I\le\prod_{i\notin I}(1-a_i).
$$
Take negative logs on the support and average. Passing to any limiting mixture along an interior sequence gives the boundary statement as well.

The Gibbs law used here need not minimize the content at a prime. For example, take columns \((1,0),(0,1),(1,1),(1,2)\) and prices \((1,1,1,1/D)\) with \(D\ge4\). In the order \(12,13,14,23,24,34\) the Gibbs numerators over \(3D+6\) are \((D,D,4,D,1,1)\). Only \(14\) has even minor. The numerators \((D+2,D+2,0,D-4,3,3)\) give the same marginals and avoid that minor, so the optimized dyadic content is zero even though the Gibbs average is positive.

The elementary sharp single-variable bound is
$$
                   g(u)\le\frac{1}{\sqrt{2\pi}\log 2}\,b(u).         \tag{7}
$$
Here are details. On $(0,1)$ the ratio $g''/b''=u(1-u)/g(u)$ is increasing up to $1/2$. Indeed its reciprocal, for $z=\Phi^{-1}(u)$, is $\lambda(z)+\lambda(-z)$, where $\lambda(z)=\varphi(z)/(1-\Phi(z))$ is convex. To see the convexity, write
$$
             M(z)=1/\lambda(z)=\int_0^\infty e^{-zx-x^2/2}\,dx .
$$
For the probability density proportional to this integrand write $S_z$ for the survival function. Then $S_z(x+y)=S_z(x)S_{z+x}(y)\le S_z(x)S_z(y)$ for $x,y\ge0$, since the density ratio is decreasing in the variable. Integration over the quadrant gives $M''/(2M)\le (M'/M)^2$, precisely convexity of $1/M$. The sum with its reflection is even and convex. Thus the claimed monotonicity follows. Integrating both negative second derivatives back from $1/2$ shows $g'/b'$ is increasing on $(0,1/2)$, as a weighted average over a shrinking right interval. Integrating the first derivatives from zero shows $g/b$ is increasing there. Symmetry gives (7) with equality at the midpoint.

Now (1), (7) and (6) imply (4). In particular all comparisons include the boundary of the basis polytope without perturbing the input shifts. No dimension-dependent bound is incurred. The factor $L_S$ in this argument still limits the usable radius when the prime set grows. Paper proof.
