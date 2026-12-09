# RA129. Two large levels give logarithmic local inverse cost at all active primes

On the three-active-channel CB16/CB38 domain, take two distinct primes $P_1,P_2$ with $100(1+h)\le P_i^2\ll1+h$, increasing the fixed lower cutoff for RA127 as necessary. Bertrand's theorem supplies such primes in two successive doubled intervals. In the actual direct sum of their RA108 elliptic packets use one pair of constant marked tops and the same two indexed classes in both projections, with the integral $P_i^4$ and fixed moment clearings of RA125. Then

\[
 0\le \sum_{p\ {\rm active}}\log [L_p^l:L_p^g]\ \ll\ \log(2+h).
\]

Thus the forward and inverse costs on the actual locally saturated moving quotient are both $O(\log(2+h))$, retaining the original two root cup rows under projection and trace. The finite estimate also holds for the two centered triplets with their own marked columns. An additional diagonal root summand, or the uncentered extension itself, retains the original root data in that description. The proof bounds a local divisibility obstruction of every primitive labelled vector in the genuine Kummer image.

## A Frobenius test after the first possible p-division

Fix a sufficiently large $p$ outside the fixed normalization primes and unequal to the Hecke prime under test. Write $N=P^2$, $d=d_p$, and choose an unramified field $F/\mathbb Q_p$ containing the needed roots of unity of order prime to $p$, including $\mu_N$. We may take the common Tate test field to be $K=F(\pi)$ with $\pi^e=p$, $p\nmid e$ and $N\mid e$, where $e=C N$ for an absolute bounded integer $C$. Here $F$ can be enlarged unramified as needed. Indeed the Tate parameter $q$ is in $\mathbb Q_p$ by its usual convergent expansion in $1/j$ and has valuation $2d$; $t=\sqrt q$ lies in an unramified extension since $p$ is odd. Adjoin the quadratic Tate splitting and nominal level-four data by enlarging $F$ and taking a fixed multiple of four in $C$. Roots of unramified units of order dividing $N$ or four are obtained over an unramified extension by Hensel. Thus the split chart contains $T$ with

\[
 T^N=t,\qquad T=\alpha\pi^r,\qquad \alpha\in\mathcal O_F^\times,\qquad r=ed/N.
\]

Integral restriction to this test field is legitimate. In particular $v_p(r)=v_p(d)$, $4r<e$ and the extension has no roots of unity of order $p^2$.

Let $z$ be a primitive triple of $\mathbb Z_p$ coordinates in the actual basis $X,Z,\eta^\circ$ of RA126, the same basis on both levels. The transverse chord of RA128 gives, up to its known scalar, the Kummer class of

\[
 u=U(\pi^r),\qquad U(X)=\prod_{i=1,2,4}\left(\frac{U_i(\zeta\alpha X)}{U_i(\alpha X)}\right)^{z_i}
 \in 1+X\mathcal O_F[[X]],
\]

where the three integral Euler products $U_i$ are those of RA128, and $\zeta$ is a primitive $P$th root of unity. Binomial powers with $\mathbb Z_p$ exponents preserve integral power series. The first nonzero coefficient of $U-1$ modulo $p$ occurs at $k=1,2$ or $4$, the first index with $z_k$ a unit. The leading coefficients of the three chord series are $-16\alpha(\zeta-1),384\alpha^2(\zeta^2-1),-126\alpha^4(\zeta^4-1)$; these are all units at the indicated primes. A $p$-divisible input exponent has no effect in positive degrees less than $p$ modulo $p$. Consequently $v_K(u-1)=kr$: terms with index below $k$ have valuations at least $e$, and $kr<e$. The same $k$ works on both levels even though $\alpha,\zeta,r$ vary.

A $p$th power of a principal unit, if its depth is strictly below $pe/(p-1)$, must have depth divisible by $p$. For an input of depth $s<e/(p-1)$ the last binomial term alone has lowest depth $ps$. For $s\ge e/(p-1)$ all terms have depth at least $pe/(p-1)$. Rational integral Kummer images allow a torsion factor: $p$-divisibility of the rational class gives $u=\epsilon v^p$ with $v$ a principal unit and $\epsilon$ a $p$-power root of unity. Any nontrivial $\epsilon$ has order $p$ by tameness, and depth $e/(p-1)$ prime to $p$.

If $p\nmid d$, the first depth $kr$ is prime to $p$. It cannot equal $e/(p-1)$ because $kd(p-1)=P^2$ has opposite parity on its two sides. Twisting by a nontrivial $\epsilon$ either preserves the prime-to-$p$ depth $kr$ or creates the prime-to-$p$ depth $e/(p-1)$. This contradicts the preceding power test, as does $\epsilon=1$.

Suppose $p\mid d$ and put $n=r/p$. Let $\sigma$ be arithmetic Frobenius of the **unramified coefficient field** $F$. Apply $\sigma^{-1}$ coefficientwise to $U$ to obtain $V$. Reduction modulo $p$ gives $V(X)^p\equiv U(X^p)$. Therefore

\[
 V(X)^p/U(X^p)=1+pB(X),\qquad B\in X\mathcal O_F[[X]].
\]

Below degree $p$, the coefficients of $B$ modulo $p$ are those of $\log V$ truncated below degree $p$. Indeed $U(X^p)\equiv1\pmod {X^p}$ and $\binom pj/p\equiv(-1)^{j-1}/j\pmod p$ for $1\le j<p$. Thus $B$ has first nonzero reduction in degree $k$, with the same nonzero leading reduction as $V-1$. Evaluating at $\pi^n$ gives an exact second depth

\[
 v_K\left(V(\pi^n)^p/u-1\right)=e+kn.
\]

The terms of degrees less than $k$ in $pB$ are divisible by $p^2$ and $kn<e/p$; terms above degree $k$ have strictly larger depth. The depth $e+kn$ lies strictly between $e$ and $pe/(p-1)$. If $u$ were divisible by $p$ in the rational integral Kummer image, the residual displayed above would be a $p$th power up to $\epsilon$. A nontrivial $\epsilon$ would force a $p$th power of depth $e/(p-1)$, which is impossible. The torsion-free case necessitates $p\mid e+kn$. Using $r=ed/N$ yields the obstruction

\[
 p\ \bigm|\ P^2+k\frac{d_p}{p}.
\]

In particular no $p$th division is possible if $p^2\mid d_p$. For $p\parallel d_p$ any division must satisfy this one congruence with the same label index $k$ at both levels. The argument does not assume that the first depth exceeds the torsion depth or that $\mu_p$ is absent.

## Common marked quotient and total cost

Let $B_i$ be a positive common scalar absorbing the weight-four normalizations and integral incidence extractions at level $P_i$, including $A_{P_i}=152P_i-100$. Their absolute sizes are polynomial in $P_i$, as in RA128. At $p\ne P_i$ outside the fixed set, if a primitive vector $z$ had $p^{-j}S(z)$ in the local integral image of the combined coefficient for $j>v_p(B_i)$, its projection to this level and the integral chord test would give $p$-divisibility of the above $u$. These statements apply equally to $W$, because the chord annihilates the diagonal class. If both $p\ne P_i$ and $j>\max_i v_p(B_i)$, the test rules out $p\nmid d_p$ and $p^2\mid d_p$, and for $p\parallel d_p$ it requires $p\mid P_1^2-P_2^2$. At such an exceptional prime RA128's original first-depth bound at either level allows at most **one** further division because $v_p(d_p)=1$. That bound also follows directly by twisting $u$ by torsion, using $kr\ne e/(p-1)$, and successively dividing the depth of a $p$-power whose depth is below $e$; a nontrivial twist either gives the same depth $kr$ or an impossible prime-to-$p$ depth. Thus the possible enlargement exponent of the combined three-dimensional local label lattice is at most

\[
 \max_i v_p(B_i)+\mathbf1_{p\mid P_1^2-P_2^2}.
\]

At $p=P_i$ use the other level (or RA128's own equal-prime harmonic estimate), at cost $O(\log(2+h))$ for each of these two primes by RA128. Each of the finitely many fixed exceptional primes has the same individual bound there. The image of the global lattice contains the standard common cleared labels. The actual local mixed lattice on the marked quotient line is the projection of the pure local labelled lattice, since $H^1$ of its constant free top is torsion-free and pure preimages differ by the two actual marked columns. Projection cannot increase the scalar enlargement exponent; the index on a one-dimensional quotient is controlled by this exponent without any factor of three. Finally

\[
 \sum_p\max_i v_p(B_i)\log p\le\log(B_1B_2),\qquad
 \sum_{p\mid P_1^2-P_2^2}\log p\le\log|P_1^2-P_2^2|.
\]

Both are $O(\log(2+h))$. The common cleared integral morphisms, polynomial archimedean norms on the labelled space, and two original global cup rows are those of RA110, RA125 and RA127–128. This proves the claimed two-sided comparison; its signed localized covolume is still $\log R_*-h+O(\log(2+h))$. No independent arithmetic lower bound for that moving line follows from the local saturation calculation.
