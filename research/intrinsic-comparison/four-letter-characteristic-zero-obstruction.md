# No finite-dimensional characteristic-zero approximation of the four-letter flags

**AP-006.11b.** The obstruction holds in **all** dimensions, with no bound on dimension along a sequence. Even the positive readings on four letters cannot have their required rank-flag distances approximated by flags on ordinary vector spaces in characteristic zero. In particular there is no sequence of finite free integral models whose rational readings recover the full comparison. This result uses neither a determinant allowance nor a choice of real degree.

We give a second version with an explicit finite grid of signed cuts. The failure there involves only ranks of single cuts and intersections of pairs, with a stated error tolerance. For bounded dimensions the obstruction also holds in all sufficiently large residue characteristics. The proof does not give a dimension-independent bound on the exceptional characteristics.

These are restrictions on approximation. The [construction from numerical tests](geometry-from-prime-power-tests.md) uses additive weights on systems of equations. It does not impose approximability by ordinary finite-dimensional ranks. In particular this argument does not contradict the [existence from the released input](balanced-tests-and-all-physical-flags.md). It rules out extending the [generic matrix construction](generic-flags-on-the-original-readings.md) by procedures which preserve such rational approximations.

## 1. Statement on positive readings

Use bits as units of squared distance. The four letters are
$$
                  S=\{t\in\{1,-1\}^3:t_1t_2t_3=1\}.
$$
Use the full reading $D$, the three pairwise independent bits $X_i$, the six three-class readings $C_{i,\sigma}$ which report $X_i$ and distinguish the two letters on side $t_i=\sigma$, and the four singleton indicators $U_t$. The trivial flag is the origin. Write $c$ for the second mixed moment of two scores, and $\|F\|^2=c(F,F)$.

**Theorem 1.** Suppose real-weight flags on one finite-dimensional characteristic-zero vector space at each stage have
$$
\begin{gathered}
 \|D\|^2\to2,\quad \|X_i\|^2\to1,\quad
 \|C_{i,\sigma}\|^2\to3/2,\quad \|U_t\|^2\to s,\\
 c(X_i,X_j)\to0\ (i\ne j),\qquad c(C_{i,+},C_{i,-})\to1 ,
\end{gathered}
$$
and each nested pair has pairing tending to the smaller prescribed squared norm. Then
$$
                              \boxed{s\le4/5.}                       \tag{1}
$$
Here nesting refers to the physical partitions. No joint splitting or prescribed behavior on incomparable singleton pairs is required. There is no assumption of actions on the models.

The required value is $s=2-\frac34\log_2 3>4/5$, since $3^5<2^8$. The distances used above follow from the chain law, independence and [conditioning](information-and-the-quarter-pairing.md) on the shared bit for the pair $C_{i,\pm}$. They also follow from the corresponding conditional product reblocking. This is a subdiagram on any one of the original two-bit factors. The [tree argument](four-letter-tree-obstruction.md) proves the same bound on a different class of spaces, and its equality example uses just real coordinates and three-ray stars. Realize a star by assigning high lines in a plane over $\mathbf Q$, with scores plus and minus the length. Take equal-dimensional direct summands for these and the scalar coordinates, multiplying the scores by the square roots of the required weights divided by the rank proportions. Thus (1) is sharp as a bound for the stated distances with variable $s$.

## 2. A simultaneous trace bound

All the needed facts are given here for finite flags. Use normalized rank and normalized trace $\tau=\operatorname{Tr}/n$ in dimension $n$. Decreasing filtrations give higher scores to smaller initial spaces. Two flags split in a common basis, and the rank of the intersection of two upper cuts is the mass of the upper rectangle. This defines $c$ and the distance
$$
                 d(F,G)^2=\|F\|^2+\|G\|^2-2c(F,G).
$$
Write $F*G$ for adding scores in a common splitting. The intrinsic cut is the sum of all the corresponding intersections. We use
$$
 c(Y,F*G)\ge c(Y,F)+c(Y,G),\qquad
 |c(Y,F)-c(Y,G)|\le \|Y\|d(F,G).                                   \tag{2}
$$
For the first inequality restrict the three flags to a subspace $W$. The restriction of each cut of $F*G$ contains the corresponding cut of the sum of the two restricted flags. Thus the sum of induced scores of $F*G$ on $W$ is at least the sum for $F,G$ there. Apply this to the successive cuts of $Y$, weighted by their nonnegative jumps, with equality on the whole space. The second follows from the first and two-flag Cauchy–Schwarz. Choose a splitting of $G,Y$, give the opposite $G'$ the negatives of the $G$ scores there, and use $c(Y,G')=-c(Y,G)$ in the first inequality. Since $c(F,G')\le-c(F,G)$, one has $\|F*G'\|\le d(F,G)$. Exchange $F,G$ for the other direction.

We also use the triangle inequality and
$d(F*H,G*H)\le d(F,G)$. Indeed (2) bounds the squared distance of $Y$ from $((1-t)F)*(tG)$ by $(1-t)d(Y,F)^2+t d(Y,G)^2-t(1-t)d(F,G)^2$. Nonnegativity and optimization over $0<t<1$ give the triangle inequality. For the contraction, (2) gives $c(F*H,G*H)\ge c(F,G)+c(H,G)+c(F,H)+\|H\|^2$ by expanding each side.

For any list of flags $B_1,\ldots,B_k$ there exists a flag $P$ with
$$
       \sum_j c(Y,B_j)\le c(Y,P)\quad\text{for all }Y,\qquad
       \sum_j c(P,B_j)=\|P\|^2.                                      \tag{3}
$$
In characteristic zero, for any additional finite list of tests one can further represent **all** the flags, including $P$, by vectors $a_F$ in one real Hilbert space with
$$
\begin{aligned}
 \|a_F\|&=\|F\|,\qquad
 \langle a_F,a_G\rangle\ge c(F,G),\\
 \langle a_P,a_F\rangle&=c(P,F),\qquad
                      \sum_j a_{B_j}=a_P.                            \tag{4}
\end{aligned}
$$
The sum identity is important. Taking arbitrary Hermitian projections only gives the first line.

### Proof of (3)

We can work over $\mathbf C$ in the characteristic-zero assertion. The finitely many bases and matrices descend to a finitely generated field admitting an embedding there, and intersection dimensions are unchanged. Use for a subspace $W$ the **unnormalized** degree $\deg(W)$ equal to the sum of all the restricted scores of all $B_j$. It is supermodular, by writing each degree as a bottom score times dimension plus nonnegative jumps times dimensions of intersections. The slope is degree divided by dimension.

Take the largest subspace of maximal slope and repeat in the quotient with the induced flags. The choice exists since the dimensions used take finitely many values, and the sum of maximizers maximizes by supermodularity. Successive slopes strictly decrease by lifting and additivity on subspace and quotient. Give the resulting flag $P$ these slopes. Each graded piece of slope $\lambda$ has every subspace of slope at most $\lambda$.

Passing all flags to the associated graded of $P$ preserves individual score distributions and all pairings with $P$. It can only increase any pairing, since the graded image of an intersection lies in the intersection of the graded images. This also follows for arbitrary signed weights by the upper rectangle rule and fixed marginals. On each graded piece the slope bound, applied to the successive cuts of the graded $Y$, bounds its summed pairing by its pairing with the constant $\lambda$. The whole piece gives equality for constants. This proves (3).

### The characteristic-zero step in (4)

Fix a graded piece. Subtract a total scalar $\lambda$ from the list on it, for instance by adding the constant flag $-\lambda$. Now the total degree is zero and every subspace has nonpositive degree. We show that Hermitian metrics make the sum of the associated Hermitian score operators arbitrarily small. For a metric $G$ the operator of a flag is its bottom score times identity plus its score jumps times the $G$-orthogonal projections onto the corresponding cuts.

Use a reference metric and let $G$ range over positive Hermitian matrices in an orthonormal basis. In dimension $m$ put
$$
 L(G)=\frac1m\sum_{W} b_W\log\det(G|_W).
$$
Use reference orthonormal bases on $W$. The $b_W$ here are the jumps of the flags in the adjusted list and the bottom scores on the full piece. Along $G=\exp(-tH)$ this function is convex in $t$, by Cauchy–Binet as a log of a positive sum of exponentials on each proper cut, with linear terms for the full piece. Its slope at infinity is minus the sum of the normalized pairings with the eigenflag of $H$. Indeed the least sum of eigenvalues on a nonzero coordinate minor of $W$ is exactly the restricted degree for that eigenflag. To see it, select independent coordinate rows greedily from low to high. At each threshold the number of selected rows above it is the dimension left in the upper eigenspace. The slope is therefore nonnegative by the subspace condition.

For any $\epsilon>0$ the function
$$
                    L(G)+\epsilon\|\log G\|_2
$$
attains a minimum, where $\|H\|_2^2=\operatorname{Tr}(H^2)/m$ on Hermitian matrices. Along each unit ray it eventually rises strictly above its value at identity. Convexity on the ray and a finite cover of the unit sphere by neighborhoods where the same strict rise holds give uniform coercivity for this fixed dimension. At a minimum, vary by $G^{1/2}\exp(tK)G^{1/2}$. The derivative of $L$ is the normalized trace against $K$ of the sum of the adjusted score operators in the orthonormal model. This follows by differentiating each restricted determinant. The norm penalty has directional derivatives bounded in absolute value by $\epsilon\|K\|_2$, by differentiating $\operatorname{Tr}((\log G)^2)$ or directly at identity. Thus the sum has norm at most $\epsilon$.

Use these metrics on all graded pieces and take the orthogonal sum with the original dimension weights. For any two graded flags the trace pairing dominates the rank pairing. For cuts this is $\operatorname{Tr}(P_W P_Z)\ge\dim(W\cap Z)$ for orthogonal projections. Expand by jumps, using equality on scalar terms. The norms and pairings with $P$ are exact. Letting $\epsilon$ tend to zero and taking a limit of the finite Gram matrices proves (4). The result requires no uniform rate in dimension.

## 3. A four-sign inequality and the limit

Apply (3) and (4) to the six $C$ flags with the other flags as tests. Write
$$
                 w_i=(a_{C_{i,+}}-a_{C_{i,-}})/2 .
$$
For any real $\gamma$ we obtain
$$
\begin{aligned}
 \sum_{t\in S}\sum_i c(U_t,C_{i,t_i})
 &\le \tfrac12\sum_t c(U_t,P)\\
 &\quad+\left(\sum_t
  (\|U_t\|^2-2\gamma c(U_t,P)+\gamma^2\|P\|^2)\right)^{1/2}
      \left(\sum_i d(C_{i,+},C_{i,-})^2\right)^{1/2}.                 \tag{5}
\end{aligned}
$$
Indeed the vector for the three chosen terms sums to $a_P/2+\sum_i t_i w_i$. In pairing with the latter sum subtract $\gamma a_P$ from each $a_{U_t}$, since each sign column sums to zero. Apply Cauchy–Schwarz. The sign columns are orthogonal, so the sum of squared lengths on the other side is $4\sum\|w_i\|^2$, bounded by the last sum in (5).

We next prove
$$
                              d(P,\tfrac92D)\to0.                     \tag{6}
$$
This avoids any continuity assumption on a choice of graded basis. Put $T_i=C_{i,+}*C_{i,-}$ and $B_{ij}=X_i*X_j$. By (2) and the given pairings,
$$
            d(B_{ij},D)\to0,\qquad d(T_i,X_i*D)\to0 .
$$
For the first both squared norms tend to 2 and the pairing has lower limit at least 2. For the second both squared norms tend to 5 and the pairing has lower limit at least $2+3=5$. In the second comparison replace $D$ by $B_{ij}$ at vanishing cost using the contraction in §2. Now $X_i*B_{ij}$ and $X_j*B_{ij}$ add to $3 B_{ij}$ in a single two-flag split. Thus
$$
                            d(T_i*T_j,3D)\to0 .
$$
There is no use of associativity for three unrelated flags.

For every $Y$, (2) gives
$$
 \sum_{i,\sigma}c(Y,C_{i,\sigma})
 \le\tfrac12\sum_{i<j}c(Y,T_i*T_j)
 \le\tfrac92 c(Y,D)+o(1)\|Y\| .
$$
The error is uniform by the second inequality of (2). Take $Y=P$ and use (3) to obtain $\|P\|\le(9/2)\|D\|+o(1)$. Also $c(P,D)\ge\sum c(D,C_{i,\sigma})\to9$ in the sense of a lower limit. This proves (6).

Consequently $c(U_t,P)\to9s/2$. In (5) take $\gamma=s/9$. The left side tends to $12s$ by nesting, the first term to $9s$, and each difference of operators in the first square root has limiting squared norm $s-s^2/2$. The final sum tends to 3. Hence
$$
                     3s\le\sqrt{12(s-s^2/2)},
$$
which proves (1).

## 4. A finite rank test with an error margin

Here the inputs are the thirteen **signed** scores obtained by subtracting $(1/2)D,(3/4)D,(s/2)D$ from $X_i,C_{i,\sigma},U_t$ respectively in their individual chains, with $s=2-\frac34\log_2 3$. For this section denote the resulting flags by $x_i,y_{i,\sigma},u_t$. Only the following entries are tested.
$$
\begin{array}{c|c}
 \text{entry}&\text{target}\\\hline
 \|x_i\|^2,\ \|y_{i,\sigma}\|^2,\ \|u_t\|^2 &1/2,\ 3/8,\ q=s-s^2/2\\
 c(x_i,x_j)\ (i\ne j)&-1/2\\
 c(y_{i,+},y_{i,-})&-1/8\\
 c(x_i,y_{i,\sigma})&1/4\\
 c(u_t,y_{i,t_i})&s/4
\end{array}                                                          \tag{7}
$$
For the full signed comparison these entries follow from the common discrete-score translation in [AP-006.3 §5](balanced-tests-and-all-physical-flags.md#5-the-split-bit-overlap-and-the-signed-quarter). The bivariate laws are Gaussian. No simultaneous Gaussian coupling is used.

**Theorem 2.** On finite-dimensional characteristic-zero flags even absolute error $\epsilon=2\cdot10^{-6}$ in each entry of (7) is impossible.

Indeed (2) gives
$$
 \|x_i*x_j\|\le 2\sqrt\epsilon,\qquad
 d(y_{i,+}*y_{i,-},x_i)\le3\sqrt\epsilon .
$$
For the six $y$ flags, (3) now gives $\|P\|\le12\sqrt\epsilon$. The three replacements by $x_i$ cost $9\sqrt\epsilon$, and half the sum over the three pairs costs $3\sqrt\epsilon$, per unit norm of the test. Apply (5) with $\gamma=0$. It would imply
$$
       3s-12\epsilon\le24\sqrt{\epsilon(q+\epsilon)}
                               +\sqrt{12(q+\epsilon)(1+4\epsilon)} .
$$
The left side exceeds $2.4337$ while the right side is below $2.4292$, using $0.81127<s<0.81129$.

**Cuts only.** Standardize each target marginal to variance one. In these units use all thresholds
$$
                  j/256,\qquad -1536\le j\le1536.                   \tag{8}
$$
On every flag require the nested upper cuts. Test their normalized ranks and, for the distinct flags paired in (7), the normalized ranks of all intersections at two thresholds. The targets are the ordinary Gaussian tails with correlations from (7). No such arrangement over characteristic zero attains absolute error $10^{-9}$ on all these ranks.

To check the constants let $Z$ be standard normal and $M$ its conditional mean on the bins of (8), including the two tails. Write $e=\mathbb E(Z-M)^2$. Then
$$
                     e<1.31\cdot10^{-6}.
$$
Indeed compare to bin midpoints. On an interior bin of width $h=1/256$ the density ratio is at most $\exp(6h)$, giving mean square error at most $e^{6h}h^2/12$ there. Using $\pm6$ on the tails adds at most $4\phi(6)/6^3$ in total by bounding $\phi(6+u)\le\phi(6)\exp(-6u)$ for the standard normal density $\phi$.

Use scores $M/\sqrt{1-e}$ on the standardized bins, then restore the target marginal deviations. For two standard normal variables of correlation $\rho$, linear conditional expectation gives $\mathbb E[(Z_1-M_1) Z_2]=\rho e$ and the analogous identity in reverse. The resulting correlation differs from $\rho$ by at most $2e/(1-e)$, by Cauchy–Schwarz on the two residuals. After scaling this costs at most $e/(1-e)$ per target, since every target variance is at most $1/2$. The second moments themselves are exact.

The absolute bin scores after scaling are below 5. For the positive tail the conditional excess above 6 is at most $1/6$ by the Gaussian tail ratio bound, and the negative tail is symmetric. Each score is thus a bottom constant of absolute value below 5 plus positive jumps totaling at most 10. On actual nested finite subspace cuts give the resulting finite flag these same numerical scores. Expanding a pairing by the jumps costs at most $(2\cdot5\cdot10+10^2)10^{-9}$ more, also for a self-pair by nesting. The combined error is below $2\cdot10^{-6}$, contradicting Theorem 2.

This test uses a fixed finite collection of ranks. Approximating the named cuts by subspaces with only asymptotic nesting cannot fix the problem. For a finite chain replace each step by its sum with all the higher steps. Its excess rank is at most the sum of the individual excess ranks modulo that step. This tends to zero if the same-flag intersection ranks converge. Pair intersection ranks change by at most the sum of these errors.

**Bounded dimensions in residue characteristic.** For each fixed dimension bound, only finitely many prime characteristics can pass the cut test with the stated tolerance. Otherwise pass to one dimension and one table of integer dimensions and intersection dimensions on an infinite set of primes. The conditions on bases are matrix rank conditions with integer coefficients, including the nesting conditions. Choose the same nonvanishing minors after a further subsequence. By adjoining inverses to these minors one obtains polynomial equations. An empty complex locus would give an integer nonzero constant in the ideal by the Nullstellensatz and clearing denominators, impossible over infinitely many prime fields or their extensions. This argument places no bound on a model with unbounded dimension in varying positive characteristics.

## 5. Consequence for the construction problem

Any common system extending the stated chain, independence and conditioning laws must leave the class of ordinary characteristic-zero rank approximations. The obstruction already applies before comparing different primes. A finite-dimensional calculation for a proper subdiagram remains useful, but a full system of measured lengths cannot be obtained by merely making such characteristic-zero grids larger. In particular a candidate numerical construction must distinguish validity of the additive equation tests from finite-dimensional representability of their simultaneous ranks.
