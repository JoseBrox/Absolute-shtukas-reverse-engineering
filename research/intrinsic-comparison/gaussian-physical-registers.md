# Gaussian physical registers from the full word space

**AP-007.3b.** From any geometric functional of simultaneous adelic comparison, we obtain the full positive rank input of [AP-006.14d](ordinary-reductions-from-positive-volumes.md). The construction takes all binary words, with no frequency constraints. It proves the Gaussian law for each pair of readings, in every starting ultrafilter. On these pairs normalized repetition needs no additional choice. Neither the generic realization in [M71855](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71855.lean) nor its linked local functionals are used.

The proof uses the wire calculation [AP-007.2a](two-clouds-and-the-dilute-exterior-power.md), the [complementary volumes](complementary-volumes-of-wire-presentations.md), and the [identification of copied registers](copied-registers-inside-wire-geometry.md). All conclusions concern the geometric side. The prime comparison requires a further estimate on the same arrays.

## 1. Uniform tails

Write $c=\log 2$. Consider products $X$ of the registers $R(b_i,t_i)$ of AP-007.3a, followed by any invertible hub change. Let $x$ be their scalar height in the reconstructed rank geometry. Then
$$
             \mathbb E x=0,\qquad
             \mathbb E x^2=\sigma^2=\frac c2\sum_i(b_i^2+t_i^2)
$$
by the metric theorem there. In the case $\sigma=0$ the height vanishes. For $\sigma>0$ the one-column excess at separation $h$ is $\sigma^2/(2h)$ by AP-007.3a (2). The bound by the two summands of the switch and monotonicity in hub distance in [AP-007.2b `2](complementary-volumes-of-wire-presentations.md#2-finite-operations-and-limits) give, for every $h>0$,
$$
          \mathbb E(x-s)_+=J([1\ 1];(0,X),(0,-s))
               \le h\log(1+\exp(\sigma^2/(2h^2)-s/h)).
$$
At $s>0$ take $h=\sigma^2/s$. The same bound holds for $-x$ because the point of parameters $(-b,-t)$ with the same hub change is opposite in the isometry (3) of AP-007.3a. Its height has the law of $-x$ by equality in the two-variable Cauchy inequality. Thus
$$
                 \mathbb E(\pm x-s)_+
                    \le \frac{\sigma^2}s e^{-s^2/(2\sigma^2)}.       \tag{1}
$$
In particular all third absolute moments are bounded in terms of $\sigma$ only, by integrating the tail bounds from level $s/2$ for $\Pr(|x|\ge s)$.

## 2. Splitting the words

In this section suppose a change of basis is a tensor power $G^{\otimes n}$ of a fixed change of basis on the $2^b$ letters, under the identification of $b$ registers with a word of $n$ such letters. Different labels may use different $G$, different temperatures and different subsets of the registers. Use the same word space after padding. The Walsh transforms already present in the definition of $R$ split in the standard bit coordinates.

**Pair theorem.** Every pair of such heights has a centered bivariate Gaussian law, possibly singular.

Fix $k\ge1$. Write $n=km+r$ with $0\le r<k$ and let $\mathcal U_k$ be the image of the word-length ultrafilter $\mathcal U$ under $n\mapsto m$. For any fixed finite list of labels, all its matrix volumes for $\mathcal U$ agree with those on $k$ disjoint copies of the list in $\mathcal U_k$, each copy scaled by $1/\sqrt k$ and the $k$ label heights added. Each column shift is used just once.

Indeed at fixed $h$ group word positions into $k$ blocks of size $m$ and the remainder. The temperatures on a size-$m$ block in its own convention are $\sqrt{m/n}(b_i,t_i)$. This gives the original positions and the original normalization scores upon addition over all blocks, including the remainder with its own normalization. Moving the bounded remainder to the origin and removing its scores costs $O_k(n^{-1/2})$ by wire transport. Any hub basis change on this factor can then be undone on its coincident cloud ends, controlled by the column tag. The factor is an unused wire and its value is canceled by its share of $h\log D$. Replacing $\sqrt{m/n}$ by $1/\sqrt k$ costs $O_k(n^{-1/2})$ as well, since the temperature change is $O_k(1/n)$, the log dimensions are $O_k(n)$ and the spatial scale is $m^{-1/2}$. The normalization scores obey the same bound. The column tags shared across the blocks are precisely those in a test on the enlarged list. These comparisons work on the whole array by using separate cloud legs on different branches. This proves equality first for $q_h$ and then for $J$.

By differentiation, the equality applies to ranks of the joint cuts. The sum of the $k$ heights is the flag convolution by AP-007.3a (3) and [AP-007.1a (6)](differentiating-homogeneous-volumes.md#5-families-of-labels). For a pair its distribution is that of a sum of independent pairs. To see the latter assertion, discretize both flags in each block. Their grid has nonnegative cell masses by modularity. The rectangles on the product grid are intersections of one rectangle per block. In any order extending the grid order, the rank gain of a new rectangle is bounded above by the product of its cell masses, since all its predecessor strips are already present and disjoint systems have product ranks. The bounds sum to one and the rectangles span the unit. This proves equality, first for every down-set and then for intersections by modularity. See [AP-006.1 `2](information-and-the-quarter-pairing.md#2-metric-hypotheses-and-extension-from-balanced-marks) for the strip calculation. Take limits of the grids.

Write $\rho$ for the pair law and $\rho_k$ for its version in $\mathcal U_k$. We have shown
$$
               \rho=\mathcal L\left(k^{-1/2}\sum_{a=1}^k V_{k,a}\right),
                     \qquad V_{k,a}\ \text{iid with law }\rho_k.      \tag{2}
$$
The means vanish and the covariance matrix of every $\rho_k$ equals that of $\rho$. The uniform third moments from (1) apply to each fixed linear combination. For such a combination of variance $v$, the characteristic function of one scaled summand at $\theta$ is $1-v\theta^2/(2k)+O_\theta(k^{-3/2})$. Its $k$th power tends to $e^{-v\theta^2/2}$ and by (2) is independent of $k$. This proves the pair theorem.

It follows also that the pair law is unchanged on passing to normalized disjoint copies in the **original** ultrafilter. For a pair splitting along disjoint blocks this holds with different repetition counts in different blocks, by the pair product calculation. There is no assertion of a simultaneous scalar probability model for three unrelated flags. In particular (2) does not by itself give repetition invariance for all systems with witnesses.

## 3. Physical readings

Take a frame, meaning a bijection from the $2^b$ physical letters to their $b$ output bits, with nonnegative real weights $a_j$. In its output coordinates use
$$
                            R(0,\sqrt2\,a_j)
$$
on the $j$th register, and take the hub permutation that converts back to the physical word. The height $X$ has variance $c\sum_j a_j^2$. Within this frame all heights are the sums $\sum_j a_j G_j$ of independent $N(0,c)$ coordinates in the flag sense. Indeed the coordinate flags have these laws by `2 and the metric theorem, and disjoint systems have the product rank by AP-007.3a `6. The convolution rule implies the upper-event calculation for all increasing events by grid approximation. An invertible hub change holds throughout the assertion.

For clarity the resulting matrix volume has a direct formula. Fix a finite list of columns, and take $E$ containing all distinct positive weights in the list. At zero use the label $(i,w)$, where $w$ is a full word of length $n$ in the physical alphabet. At positive $s\in E$ and position $(\sqrt2\,s/\sqrt n,0)$ use
$$
                        (i,[w]_{i,s})
$$
where $[w]_{i,s}$ records at each letter the bits of weight at least $s$ in column $i$. Use $(l,w)$ at the hub. Put coefficient $B_{li}$ on these assignments and give the zero label score
$$
                       \beta_i-\sqrt{n/2}\,c\sum_j a_{ij}.           \tag{3}
$$
Here $a_{ij}$ denotes bit $j Denote the scored array by $T_n$. For $m$ rows of full rank and $D=2^{nb}$ the formula is
$$
\begin{aligned}
  \int_{\mathbf R}\!\left[r\left(\sum_i B_i F_{X_i}(z-\beta_i)\right)
                                     -m1_{z<0}\right]dz
       &=m\lim_{h\to\infty}\lim_{n\to\mathcal U}
                    \big(H^*(T_n)-h\log(mD)\big).
\end{aligned}                                                        \tag{4}
$$
Indeed insert a tap at each listed temperature lying between zero and the given endpoint, using AP-007.3a `2. Relabel the readings at each site as indicated. Formula (3) is exactly the sum of their normalization scores plus the shift. Now apply AP-007.1a (2).

The description depends only on the partitions at the positive levels, with the full word retained at zero. Equal physical readings agree even inside arbitrary lists, by adding the common taps and renaming cells. In particular the switch of two equal readings is that of a repeated reading, so the two flags coincide. Common physical permutations act by changing the hub and zero labels and consistently relabeling the partitions. Padding by unused bits tensors by a common zero-temperature wire. All these identifications pass to every generated rank by differentiation. Addition of the same disjoint score to every column preserves the integral by product additivity and centering. Convexity in the shifts follows from the construction of $J$.

This proves precisely the positive geometric hypotheses used for [the signed grading](signed-grading-and-the-raised-volume.md#1-input-and-statement). The arbitrary signed matrix comparison still needs that grading or an equivalent argument. In particular simply reversing copied intervals in unrelated physical frames would introduce unrelated Walsh changes at the hub. We have used reversals for the metric and the tail estimate, with the physical comparison taken only on the positive arrays (4).
s weight in column $i$. Denote the scored array by $T_n$. For $m$ rows of full rank and $D=2^{nb}$ the formula is
$$
\begin{aligned}
  \int_{\mathbf R}\!\left[r\left(\sum_i B_i F_{X_i}(z-\beta_i)\right)
                                     -m1_{z<0}\right]dz
       &=m\lim_{h\to\infty}\lim_{n\to\mathcal U}
                    \big(H^*(T_n)-h\log(mD)\big).
\end{aligned}                                                        \tag{4}
$$
Indeed insert a tap at every temperature between zero and the given endpoint in the finite list, using AP-007.3a `2. Relabel the readings at each site as indicated. Formula (3) is exactly the sum of their normalization scores plus the shift. Now apply AP-007.1a (2).

The description depends only on the partitions at the positive levels, with the full word retained at zero. Equal physical readings agree even inside arbitrary lists, by adding the common taps and renaming cells. In particular the switch of two equal readings is that of a repeated reading, so the two flags coincide. Common physical permutations act by changing the hub and zero labels and consistently relabeling the partitions. Padding by unused bits tensors by a common zero-temperature wire. All these identifications pass to every generated rank by differentiation. Addition of the same disjoint score to every column preserves the integral by product additivity and centering. Convexity in the shifts follows from the construction of $J$.

This proves precisely the positive geometric hypotheses used for [the signed grading](signed-grading-and-the-raised-volume.md#1-input-and-statement). The arbitrary signed matrix comparison still needs that grading or an equivalent argument. In particular simply reversing copied intervals in unrelated physical frames would introduce unrelated Walsh changes at the hub. We have used reversals for the metric and the tail estimate, with the physical comparison taken only on the positive arrays (4).
