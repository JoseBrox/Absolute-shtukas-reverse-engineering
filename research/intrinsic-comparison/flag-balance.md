# CP115-B. A finite flag condition sufficient for zero harmonic torsion

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-115-strict-harmonic-gap.md) · [Two-position construction](strict-tail.md)

The flat tail cannot be used as a lower bound. Here is a different sufficient route using the same operation that disproves it. The reduction is proved. **CP-118 update.** [CP118-V](prime-balance.md) refutes the hypothesis at the symmetric point over every extension in characteristics two and three. The question remains open here in characteristic zero and for larger primes. It would give minimal relation dimension in each fixed characteristic, a stronger conclusion than an upper bound on the arithmetic cost. No implication in the reverse direction is asserted.

## 1. The finite question

Fix a field $K$. On finitely many planes use the three signed directions of CP115-D with positive position weights $w_1,\ldots,w_m$ normalized by $\sum w_j^2=1$. Take the tensor convolutions on $E=(K^2)^{\otimes m}$, and any complete flag of $E$. Use a uniform quotient of this flag and let $T=(T_1,T_2,T_3)$ be its three scores as in CP115-D §2. Each marginal has mean zero and variance one because its list is a permutation of the word scores. Let $F$ be the standard normal upper tail, $\phi$ its density and $z=F^{-1}$.

**Balance condition over $K$.** For every positive triple $u_i$ with sum one, put $\lambda_i=\phi(z(u_i))$. Is
$$
     \inf_{m,w,\text{ flag over }K}
                  \mathbb E(\lambda_1 T_1+\lambda_2 T_2+\lambda_3 T_3)^2
                  =0\,?                                        \tag{1}
$$
This infimum is about finite flags and one quadratic quantity. In particular it involves no asymptotic arithmetic lattice, primes in aggregate or putative degree. Testing a dense subset of the open simplex suffices, as the square root is Lipschitz in $\lambda$ with constant one for the $\ell^1$ distance, uniformly in the choices. One may approximate the weights by positive rational ratios: moving word scores uniformly by at most $\eta$ changes each induced quotient score by at most $\eta$ by shifted filtration inclusions. The Gaussian coefficients range over strict triangle triples because $I(u)=\phi(z(u))$ has $I'(u)=z(u)$, $I''(u)=-1/I(u)$ and is symmetric about $1/2$ with zero endpoints. Thus $I(u_i)=I(u_j+u_k)<I(u_j)+I(u_k)$. Any one position with auxiliary line an arm gives only the squared signed imbalance for the corresponding choice of signs. At equal $u_i$, CP115-D §3 decreases the one-position answer by the factor $1-\lambda$ of that note. It does not show convergence to zero.

**Conditional theorem.** If (1) holds over $K$, the original harmonic normalized relation dimension over $K$ converges in mean to
$$
                  \left(\sum_i F(a_i)-1\right)_+                \tag{2}
$$
for every fixed standardized triple of real thresholds. If (1) holds over an extension of $\mathbf F_p$ for each prime $p$, the [CP113-T](three-cut-cost.md) saturation quotient has cost zero in the [CP111-D](column-degree.md) order of limits. In particular arbitrary fixed repetitions of a triple satisfy the full ordinary estimate with no starting entropy. The flags can differ with the prime. No assertion about full finite-stage orders follows.

## 2. Realizing a finite choice in a logarithmic band

It suffices to work on the deterministic harmonic weights $a_j=(jH_N)^{-1/2}$ by CP115-D §4. In any fixed band $N^\alpha<j\le N^\beta$, $0\le\alpha<\beta\le1$, we can use any fixed finite choice from (1) on disjoint tuples of positions so that the sum of the resulting independent quotient scores tends in law to
$$
                  N(0,(\beta-\alpha)\operatorname{Cov}T).
$$
Here $N(0,\Sigma)$ denotes the Gaussian vector including the singular case. At the end of the band we resolve even the unused positions into one-dimensional quotients.

Indeed choose weights with $c_i=w_i^2$ rational, positive and summing to one by the approximation just noted. Use a periodic partition of the positive integers into $m$ classes of densities $c_i$. The $r$-th integer in class $i$ has the form $r/c_i+O(1)$. Form tuples with the same $r$ in each class and all members in the band. The uncovered ends have bounded harmonic sum before division by $H_N$, since they occupy only bounded multiplicative factors of the endpoints, up to fixed additive errors. Thus their variance is negligible. On the tuples the weights are
$$
              \frac{w_i+O(1/r)}{\sqrt{rH_N}}.
$$
The sum of the squared errors in the induced score triples tends to zero by the uniform score perturbation bound and $\sum r^{-3}<\infty$. Differences have mean zero, so this also holds for the sum in mean square. The squared common tuple weights sum to $\beta-\alpha+o(1)$ and their maximum tends to zero. The same characteristic function argument as in CP115-D proves the claim. Using arbitrary independent quotient choices on the unused positions contributes vanishing variance. The exceptional first position outside all bands can be treated this way too.

## 3. An adaptive upper bound

We give details because the admissible choices below depend on the residual thresholds. For a finite number of bands, choose the auxiliary flags on each band after observing the quotient choices from the earlier ones. This is only a tree of successive applications of CP115-D (2), an upper bound for a deterministic rank. No change of the original marks is being made.

In the limiting calculation let $x_i$ be the current residual cutoffs in units of remaining standard deviation. Spend a fraction $0<\delta<1/2$ of the remaining variance by choosing a band of that relative length in the logarithmic variable. Choose one of finitely many covariance matrices $C=\operatorname{Cov}T$. The new state is
$$
           x'_i=\frac{x_i-\sqrt{\delta}\,Z_i}{\sqrt{1-\delta}},
                         \qquad Z\sim N(0,C).                   \tag{3}
$$
At any node we may stop with the upper bound
$$
           h(x)=\sum u_i-\min(1,\sum u_i-\min u_i),
                         \qquad u_i=F(x_i).                    \tag{4}
$$
This is because the rank of the sum is at least the largest pair rank, and each pair is opposite in an integral splitting. Its normalized rank tends to $\min(1,u_i+u_j)$ by the central limit theorem. In particular $h(x)\le \min u_i+|\sum u_i-1|$.

For any fixed finite depth and finite menu the limiting upper bound can be taken to be the value of backward recursion from $h$, minimizing at each node over stopping and the expected next value in (3) for every choice in the menu. To see the limit rigorously, the initial stopping functions on the residual bands converge uniformly on compact cutoff sets by one-variable distribution convergence to continuous tails. At each prior step there are only finitely many choices. Convolution with the weakly convergent increment laws from §2 preserves convergence on compact sets to the bounded continuous limiting functions, by tightness and uniform continuity on enlarged compact sets. Taking the minimum preserves this conclusion. All remaining bands have positive limiting length for each fixed depth. This proves that the expected stopping value of **any** measurable policy on that finite menu bounds the limiting upper rank. In particular no discontinuity assumption about a switching rule on a singular Gaussian is needed.

## 4. Keeping the total mass close to one

Start with $S=\sum u_i=1$. Under (3) each $u_i$ is a bounded martingale, because the marginal variance of $Z_i$ is one. Fix $0<\epsilon<1/4$. For any $\eta>0$, (1), continuity and compactness give a finite menu such that at every point with $S=1$, $\min u_i\ge\epsilon$ at least one choice has $\|\sum_i I(u_i)Z_i\|_2<\eta$. The same holds for the rational squared weights in §2 by approximation. On $\min u_i\ge\epsilon$, $|S-1|\le\epsilon/2$, subtract $(S-1)/3$ from each coordinate to project to the simplex. To allow this displacement, use the menu constructed with lower cutoff $\epsilon/2$. All these coordinates stay in a compact subinterval of $(0,1)$, since the two other coordinates are bounded below. Choose a minimizing member of the finite menu, breaking ties by index. The triangle inequality and bounded derivative of $I$ there give
$$
             \Big\|\sum_i I(u_i) Z_i\Big\|_2
                     \le\eta+C_\epsilon|S-1|.
$$

Stop on leaving that region or after $J$ steps. Before stopping, Taylor expansion in (3) gives
$$
      S'-S=\sqrt{\delta}\sum_i I(u_i)Z_i+R,\qquad
                   \mathbb E(R^2\mid x)\le C_\epsilon\delta^2 .
$$
Indeed $x$ is bounded there, $F$ has bounded first two derivatives, and the standardized Gaussian fourth moments are fixed. The constants are independent of the menu. Using the martingale difference identity, the second moment $V_j$ of $S-1$ stopped up to step $j$ satisfies
$$
        V_{j+1}\le(1+C_\epsilon\delta)V_j
                     +C_\epsilon\delta(\eta^2+\delta).
$$
Consequently for $J=\lceil L/\delta\rceil$, $V_J\le C_{\epsilon,L}(\eta^2+\delta)$ by a geometric sum, starting at zero. The probability of stopping with $|S-1|>\epsilon/2$ is at most $4V_J/\epsilon^2$.

On paths stopped with $\min u_i<\epsilon$, (4) costs at most $\epsilon+|S-1|$. The remaining probability of being inside the region at depth $J$ tends to zero as $L\to\infty$, uniformly in the policy. Indeed continue (3) after stopping with any menu member. For each fixed coordinate its successive standardized innovations are independent standard normals, since the conditional marginal does not depend on the past. Thus $x_{i,J}$ has variance $(1-\delta)^{-J}-1\ge e^L-1$ and a Gaussian law. The probability of lying in the bounded interval associated to the region is at most its length divided by $\sqrt{2\pi(e^L-1)}$. The stopping cost is bounded everywhere by three. First choose $L$ large for fixed $\epsilon$, then choose $\eta,\delta$ small for that fixed $L$. This makes the initial upper bound at most $\epsilon$ plus arbitrarily small errors. Letting $\epsilon$ tend to zero proves vanishing relation mass at $S=1$.

If the starting sum is below one, enlarge the three marks by increasing their probabilities to an interior simplex point. The kernel only increases. If the starting sum is above one, shrink them to an interior simplex point. The kernel increases by at most the sum of the added dimensions when restoring the original marks. The opposite lower bound is the dimension bound alone. Thus (2) holds for the deterministic weights and, by the mean rank comparison in CP115-D, in mean for the original law.

## 5. Arithmetic consequence and the gap in this approach

For fixed $p$ on a low triple, $\dim_{\mathbf F_p}T/pT=R_{\mathbf F_p}-R_{\mathbf Q}$ where $T$ now denotes the finite group of CP113-T. The rational relation count is at least the dimension lower bound. The theorem over an extension of $\mathbf F_p$ therefore forces the normalized expected generator number at that prime to vanish. At any fixed modulus only finitely many primes and depths occur, so the normalized truncated length tends to zero. Take the supremum last. The dual case is identical. For repeated lists use CP113-T (1) in its exact-sequence version or, directly at fixed modulus, the prime-by-prime estimate in [CP115-A §4](gap-prices.md). This proves the claimed conditional comparison.

The missing statement is (1). In particular a strict variance reduction for one pair of positions cannot just be iterated as multiplication of the variance by a fixed factor. Independent scalar quotient scores add their covariances. New flags on tensor spaces of growing size, or a different argument for the difference between characteristics, are needed.

## 6. An unconditional obstruction at the balanced point

Take equal $\lambda_i$ and remove the common scalar. For every number of positions, in every field and for every auxiliary complete flag we have
$$
     \left\|T_1+T_2+T_3\right\|_2\ \ge\
       1-3\min_{\varnothing\ne J\subseteq[m]}
                    \|w-|J|^{-1/2}\mathbf1_J\|_2.              \tag{5}
$$
In particular at flat weights the minimum of the left side is **exactly one**. For the upper bound there, use the common word basis of the first two arms in any order. Their quotient scores cancel, and the third has unit variance.

First consider a weight vector flat on $J$ and zero elsewhere. If the norm were strictly below one, tensor many independent copies of this finite template, spending a small fixed fraction $t$ of the total variance this way. For the remaining fraction use ordinary individual flat positions of the same active weight as those in the copies, rounding counts to integers and normalizing the total variance. Globally this is still the flat model with inactive tensor factors, which merely multiply dimensions. Apply CP115-D (2) to the template copies. The three Gaussian shifts have marginal variance $t$ and sum variance strictly below $t$ in the limit. The calculation of CP115-D §5 applies without cyclic averaging: each pair-sum variance is at most $4t$, so the correction for strictly positive initial pair sums is still $o(t)$. Degenerate pair sums give zero correction. This would give a strict upper bound below $F(s)$ on the normalized flat relation dimension. But [CP114-G §2](flat-triples.md) gives exact unit pivots and hence the same relation dimension in every field, tending to $F(s)$. This contradiction proves the claim at the indicated weight vectors.

For a fixed auxiliary flag the $L^2$ distance between the induced quotient scores on **each** arm for two different weight vectors is at most their Euclidean distance. Interpolate on the straight segment of nonnegative weights. The order of word scores changes only at finitely many crossing points, ignoring permanent ties. Within each open interval the induced list is a fixed permutation of the word scores, since the order specifies all the steps. At crossings the values join continuously by shifted filtration inclusions. The $L^2$ speed is the Euclidean speed of the weights, by orthogonality of uniform word signs. Integrating proves the distance bound even at zero weights. Summing over the three arms proves (5).

Thus a sequence solving the balanced point of (1) must stay at distance at least $1/3-o(1)$ from **every** flat subcollection. The unequal two-position construction in CP115-D gives a strict improvement over the flat minimum, but does not approach zero on its own.
