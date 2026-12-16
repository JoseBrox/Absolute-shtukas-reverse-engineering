# CP114-R. A reflection bound on the actual unequal-weight torsion

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-114-random-flags-flat-triples.md) · [Definition of the group](three-cut-cost.md) · [Flat theorem](flat-triples.md)

**Subsequent result.** [CP115-D](strict-tail.md) proves strict separation of the harmonic and flat three-arm relation dimensions throughout the open low region. The proposed lower bound at the flat tail therefore fails for harmonic weights. See [CP115-A](gap-prices.md) for updated arithmetic ranges.

For the original harmonic Gaussian cuts we bound the number of generators of $T$ **uniformly over primes**, by a single tail at the **sum** of the standardized cutoffs, less the rational relation mass. This strengthens the finite-modulus estimate and covers repeated low triples with arbitrary coefficients. Generator counts alone do not control the sum of all primary lengths.

## 1. A unit minor from paths above a barrier

At one sample write $w_i>0$ for the absolute position weights, $S=\sum w_i$, $\delta=\max w_i$ and $w(I)=\sum_{i\in I} w_i$. Use the low case, dualizing first in the high case. Write $\alpha,\beta,\gamma$ for the cutoffs with $\gamma$ largest. All pair sums are strictly positive. Exclude ties of word scores to cutoffs for the moment. The projected third mark in [CP113-T §4](three-cut-cost.md) has entries $\mathbf1_{\{J\subseteq I\}}$ on
$$
 \mathcal R=\{I:L<w(I)<U\},\qquad \mathcal D=\{J:S-2w(J)\ge\gamma\}.
$$
The indexing takes a one at the high position of the first arm, the low position of the second, and the low complement in the diagonal input. Thus the first two marks remove the two outer tails and
$$
      L=(S-\beta)/2,\qquad U=(S+\alpha)/2,\qquad
      W=U-L=(\alpha+\beta)/2>0 .                                \tag{1}
$$
With this convention all weights $w(J)$ in $\mathcal D$ lie strictly below both $L$ and $S-U$. In particular $w(J)<U$ and $S-w(J)>L$.

Fix an ordering of the positions, and for $J$ take the path $P_k=\sum_{i\le k} w_i(1-2\mathbf1_{\{i\in J\}})$ starting at zero. If $W>\delta$, keep the columns satisfying
$$
                 P_k> -W+\delta\quad(0\le k\le n).
$$
After unimodular row operations they have a square minor of determinant $\pm1$.

Indeed split the rows by the first bit. For each remaining word present with both bit values, keep its zero row and subtract it from its one row. For a singleton keep that row. Columns missing that bit have a copy of the shorter evaluation problem on the **union** of the two row sets and zeros on the differences. Columns containing the bit have the shorter problem on the **intersection** in the difference rows. If the current interval has length greater than $w_i$, the union is the interval $(L-w_i,U)$ and the intersection $(L,U-w_i)$, now using the current endpoints. These statements concern the remaining word weights and hold also when no word realizes part of an interval.

Recurse separately on the two diagonal problems. At every retained prefix the current length is $W+P_k>\delta$. At the leaf the endpoints are $L-(S-w(J))<0$ and $U-w(J)>0$, so the empty word gives entry one. This produces a unit triangular minor in the transformed rows. This suffices over every field.

Let $b=2^n$, $r$ be the rational dimension of relations in the triple and $g(T)$ the smallest number of generators of $T$. Since the first two marks are direct, $r$ is the kernel dimension of the projected matrix. Over any $\mathbf F_p$ its kernel dimension is $r+\dim_{\mathbf F_p}T/pT$ by Smith form. Every discarded path ends at or above $\gamma$ but crosses the barrier. Reflect the part **after** its first hit of $(-\infty,-W+\delta]$, changing all subsequent signs. The first hit is recoverable, so this is injective. The reflected endpoint is at most $-\gamma-2W+2\delta$. By symmetry, writing $\Pr_{\pm}$ for uniform signs,
$$
       \frac{g(T)+r}{b}
         \le \Pr_{\pm}\left\{\sum_i\pm w_i\ge
                          \alpha+\beta+\gamma-2\delta\right\}.    \tag{2}
$$
If $W\le\delta$, the trivial column count gives the same inequality. One bound serves every prime because $g(T)$ is the maximum of the prime generator numbers. Zero weights may be removed by direct-sum padding. The argument works with ties when the stated open interval and the leaf inclusions hold.

## 2. Passing to Gaussian weights

Normalize the raw harmonic packet to unit signed variance. For fixed cutoffs put $s=\alpha+\beta+\gamma$ and $F(s)=\Pr(Z\ge s)$ for a standard normal. The largest position amplitude $\delta$ tends to zero in probability. For instance its fourth moment is bounded by the sum of the fourth moments, which is at most a constant times $\sum_l (lH_n)^{-2}$ for a fixed finite packet. Uniform independent signs restore an exact standard normal before the $2\delta$ shift. Bound the shift by any fixed positive buffer plus the exceptional probability and then let the buffer decrease. In particular with $\rho=\lim_{\mathcal U}\mathbb E(r/b)$ we obtain
$$
  \lim_{\mathcal U}\mathbb E\,g(T)/b
  \ \le\ F(s)-\rho,\qquad
  \lim_{\mathcal U}\mathbb E\,b^{-1}\log|T/MT|
  \ \le\ (F(s)-\rho)\log M.                                   \tag{3}
$$
The second estimate is simultaneous on the factors of a single arbitrary modulus $M$. The first even allows the worst prime to depend on the sample and stage. One can condition on independent scalar cutoffs, taking the expectation of the Gaussian tail with the region indicator, and subtracting the corresponding indicated relation mass. The split region has zero extra cost. The dual case uses the negated cutoffs. The bound can be intersected with [CP113-T (4)](three-cut-cost.md) by using the smaller generator bound before averaging.

**A sufficient route to zero harmonic cost.** A rational lower bound $\rho\ge F(s)$ would already imply zero cost after truncation for all $M$, even with no rate or prime-tail exchange. Equality holds in the flat limit by [CP114-G (3)](flat-triples.md). We have no such lower bound for arbitrary harmonic cuts. In particular a finite-stage identity based just on the three word counts would be unsafe. For weights $(1,1,1,1,2)$ and cutoffs $(1,1,1)$ the three ranks are 12 in dimension 32, the projected matrix has rank eight, and the relation count is four. The signed tail at the sum three has five words. A limit argument or a different bound is needed.

## 3. Repeated low rows at finite modulus

Write $n'$ for the number of rows, $X_M$ for total truncated log index and $X_{\rm sp}$ for total full log index on the split lattice, as in CP113-T. In the low region,
$$
               X_M\le X_{\rm sp}+2n'\,g(T)\log M.                \tag{4}
$$
This is weaker than CP113-T (3) when that result applies. It allows **all** repetitions, coefficient sizes and column orders. We give the local argument because a full-order identity alone does not justify this truncation.

Work over $\mathbf Z_p$ in the split lattice $L_0$. Let $d=\dim_{\mathbf F_p}T/pT$ and use the $p$-primary part of $T$ throughout. Its image in each of the three single-color coordinate groups modulo the lattice is injective by CP113-T §1. In each of the three color blocks choose a basis putting that image in the first $d$ coordinates, by Smith form on its inverse image. The empty components are integral. We can also make **all plane components integral** by a shear. Indeed take the two axes of every marked plane along colors one and two. The first axis component modulo the lattice is a character of $T$ into $\mathbf Q_p/\mathbf Z_p$. Through the injection into color one it is represented on that subgroup by an integral linear form on the color-one block. This follows by choosing coefficients on generators $p^{-e_i}e_i$ in Smith coordinates. Subtract that linear form along the first axis, and do the same from color two on the second axis. The shears preserve every rational mark and the split lattice because each source single-color line belongs only to its own mark and its target direction belongs to that mark.

Consequently the enlargement from $L_0$ to $L$ changes only a direct summand of dimension $3d$, consisting of $d$ lines of each color in split coordinates. On it each rational row mark has dimension $d$. Its total rank increment on termination is $2n'd$. Each local successive index has at most as many generators as the corresponding rank increment, by projection to the primitive quotient by the preceding state. At depth $v_p(M)$ the truncated length of the changed summand is therefore at most $2n'd\,v_p(M)$. All other summands are unchanged. Sum over the primes dividing $M$ and bound $d$ by $g(T)$. This proves (4). In fact one can retain the separate $d$ for each prime.

## 4. Consequences for prices

For three differently colored rows, or the high case with repetitions, CP113-T (3) pays at most $k(F(s)-\rho)\log M$ in normalized expected extra cost. For general low repetitions use (4) with $2n'$ in place of $k$, retaining the zero excess of CP113-T when $k=0$. The split part always satisfies the ordinary price test with no initial entropy. Thus the original [CP111-R (3)](replicated-degree.md) follows whenever these excess bounds fit the sum of the initial binary entropies with multiplicities.

For example take all three standardized cutoffs equal to $1$. Then $H_{\rm bin}(F(1))>0.42$ and $F(3)<0.0014$. Hence even dropping $\rho$ the test holds for **every** $M$ with $\log M\le900$ on three differently colored rows and with $\log M\le150$ on arbitrarily repeated rows. The [exact check](../../computations/CP-114/check.py) records rational enclosures for these elementary estimates. As the common cutoff grows the sufficient range increases without a universal cap, but it is a finite range for each fixed positive cutoff by this argument. The all-modulus problem on a fixed harmonic triple remains open.
