# Sharp dyadic comparison for opposite Gaussian directions

**AP-007.22a.** On the same four letters put the three binary partitions $x,y,x+y$ at **both** ends. In a column give the chosen partition weight $1$ and the remaining bit weight $-1$ on each end. Use all three choices, in any matching between the ends. For a single row of arbitrary nonzero integral coefficients the sharp determinant bound holds at two, with **every shift, every positive price and every supporting subgradient**. This includes the matrix $[1\ 1\ 1]$ with the identical matching. Each end separately has the three complementary middle cuts of [20d](rational-projective-heights-inside-one-row.md), so neither end has a joint scalar disintegration.

The result extends to arbitrarily many directions, repeated rays with different amplitudes, and matrices of corank one in the sense of a one-dimensional column relation. We give an estimate for any finite set of primes with an explicit range for the amplitudes. The method controls the interior of the determinant line by its two-direction restrictions. All the finite values are the original ones of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), including at two.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/41a2a432559c33ac71d268e0f3cd570691d7ce78/research/foundations-rebuild/sharp-dyadic-comparison-for-opposite-gaussian-directions.md). The separate prime-three consequence below uses the same three-direction bound.*

## 1. Statement

Use the signed two-ended scores and the one configuration of [11a](separating-opposite-readings-of-the-same-word.md). A direction below has standard normal law. Require any **two different directions**, in the separate-support description, to be opposite in a common frame. Thus in that frame the scores are $Z,-Z$ with $Z$ standard normal. The frame can depend on the pair. In particular we do not require a joint ordinary probability law.

Partition the columns into direction classes $g$. Their labels are $\sigma_i$ times the indicated direction with $0\le \sigma_i\le\sigma$. Constants are allowed. Shifts $\beta_i$ are additional and arbitrary. Use $J$ and $f_p$ as in 11d. Let $B$ be integral of full row rank $m$ with $l$ columns, where $m=1$ or $l=m+1$. Choose $a\in\partial_\beta J$. Use the following masses and integers.

* For one row, $b_i=a_i$ and $d_i$ is entry $i$.
* For $l=m+1$ one may instead use $b_i=1-a_i$ and $d_i$ the maximal minor omitting $i$.

Then $b$ is a probability vector supported on $d_i\ne0$. Let $p_g=\sum_{i\in g}b_i$, $H$ denote Shannon entropy in natural units, and put $C=17/40$. For **each** prime $p$ we have
$$
  0\le J-f_p\le
        \sum_{i:b_i>0} b_i v_p(d_i)+\sigma C H((p_g)_g).                \tag{1}
$$
With at most three positive direction masses one can take
$$
 C=C_3=\frac{3\varphi(\Phi^{-1}(1/3))-2\varphi(0)}{\log 3}
                 \quad(0.2666<C_3<0.2667),                           \tag{2}
$$
where $\Phi,\varphi$ are the standard normal distribution and density. With at most two one can take zero.

In particular let $S$ be any finite set of primes with
$$
             2\sigma C\sum_{p\in S}\log p\ \le 1.                   \tag{3}
$$
For all $z_i>0$ the determinant inequality is
$$
  \boxed{\quad 2\sum_{p\in S}\log p\,(J-f_p)
       \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z .\quad}  \tag{4}
$$
In fact the price-optimized right side is
$$
       2\sum_{i:b_i>0}b_i\log|d_i|+H(b).
$$
This follows by Cauchy–Binet and the scalar log-sum formula, using $1/z_i$ in the second case. If a mass vanishes on a nonzero minor, take the indicated boundary limit of positive prices; an interior minimizer need not exist. Thus (1) gives (4), with an additional saving of at least $H(b)-2\sigma C H((p_g)_g)\sum_{p\in S}\log p$. This uses the actual primitive content at the specified multiplicities as in [13a](the-determinant-line-at-fixed-column-multiplicities.md). There is no adjustment of the underlying prime tables.

### Actual overlapping examples

On $\mathbf F_2^2$ use $x_1=x,x_2=y,x_3=x+y$. Let $D_j$ have weights $(1,-1)$ in the frame $(x_j,x_k)$, $k\ne j$. The physical path depends only on $j$. For any permutation $\pi$ take
$$
                   (D_j,\ D_{\pi(j)}),\qquad j=1,2,3 ,
$$
on the right and left of **the same word**. Each pair is opposite in the two corresponding frames on separate supports. A unit bit has variance $\log 2$, so the common standard deviation is $\sigma=2\sqrt{\log 2}$. The passage to separate supports, for the full matrix with its common tags, is [11l (1)](separation-on-one-word-before-raising.md). For example with the identical matching and raise one, the same word reports $x_j$ at the two extreme sites of column $j$, the whole word at zero and the same whole word at the hub. No switch of alphabet is performed at a prime. Since
$$
             4\cdot(17/40)\,(\log 2)^{3/2}<1 ,
$$
(3) holds for $S=\{2\}$. The sharper three-mass constant also gives the same zero-excess estimate at the **singleton prime 3** on these full-amplitude three-direction examples: $C_3<27/100$, $\sqrt{\log 2}<5/6$, and $\log 3<11/10$ give $2\sigma C_3\log 3<99/100$. For the logarithm bounds the positive exponential series at $25/36$ and $11/10$ already exceeds $2$ and $3$, respectively, through degree five. This does not give the bound for $S=\{2,3\}$ at full amplitude. In the identical matching one may also put arbitrary nonnegative multiples up to one of these labels in the respective classes. The same holds for any fixed matching. The three half cuts on either end are pairwise complementary at every depth by [20d (1)](rational-projective-heights-inside-one-row.md). No three probability events of mass $1/2$ can be pairwise disjoint. The combined directions have this obstruction as well, by their pair calculations.

For unboundedly many classes take $\mathbf F_{2^r}^2$ and the $2^r+1$ parallel classes of lines, using a defining linear form for each. Any two forms identify the alphabet with two independent $r$-bit words. Give every bit of the selected form weight $1/\sqrt r$ and every bit of any complementary form weight $-1/\sqrt r$. The same path argument and the same value of $\sigma$ apply. One can use any injection of the classes into the directions at each end. In fact the two end amplitudes can be fixed unequal numbers, with the variance adjusted by adding the two separate variances.

## 2. Maximum on a line and exact two-direction restrictions

We first work in one row. Delete zero entries, whose shifts have derivative zero. The geometric value is unchanged by nonzero scalar rescaling of each column. At $p$ use the same normalized entries one and replace $\beta_i$ by $\beta_i-v_p(d_i)$ in $f_p$. These are the column rules on the actual tables. In particular it suffices to compare one row of ones at a fixed vector of multiplicities.

Put
$$
     g(u)=\varphi(\Phi^{-1}(u))\quad(0<u<1),\qquad g(0)=g(1)=0 .
$$
It is the integral of a standard normal over its upper fraction $u$. In each class $j$ order the amplitudes as $\sigma_{j1}\ge\cdots\ge\sigma_{jk_j}\ge0$, adjoining a terminal zero $\sigma_{j,k_j+1}$. On nonnegative masses $b_{ji}$ of total at most one set
$$
 L_j(b)=\sum_{t=1}^{k_j}(\sigma_{jt}-\sigma_{j,t+1})
                              g\left(\sum_{i\le t}b_{ji}\right),
               \qquad L(b)=\sum_j L_j(b).
$$
The functions are continuous and concave. This is the greatest integral of the assigned scores when assigning disjoint portions of one normal line **per class**, giving each column its indicated mass there. Indeed the union of the first $t$ portions has integral of the normal variable at most the corresponding $g$. Equality holds simultaneously by assigning those portions from the top down.

Let $J^\star(b)=\sup_\beta(b\cdot\beta-J(\beta))$. Then
$$
                     -J^\star(b)\le L(b)                             \tag{5}
$$
on the probability simplex. To see it, the geometric volume integrates the rank of the sum of the upper cuts at height $t$, subtracting $1_{t<0}$, by [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). In each class the cuts are nested, so their sum has the mass above $t$ of the envelope $\max_i(\beta_{ji}+\sigma_{ji} Z)$ in that class. The total rank is bounded by the sum of those masses clipped at one. Integration gives the integral of the top unit of mass on the disjoint union of the normal lines, splitting any tie. This is precisely $\max_b(b\cdot\beta+L(b))$ by the assignment calculation. Taking conjugates gives (5) since $L$ is continuous concave on the closed simplex. The geometric subgradients belong to the simplex by monotonicity and common translation.

On any two specified classes the prime table with entries one is **exactly** the expectation of the largest shifted score on one normal line with opposite signs in the two classes. This follows by the common-frame calculation on the two supports, or successive applications of [11e (2)](scalar-disintegration-from-residue-ranks.md) and the one-row scalar rule. In particular for any $b'$ supported there,
$$
                        f_p(\gamma)\ge b'\cdot\gamma+L(b').           \tag{6}
$$
Indeed allocate one class from the top of the line and one from the bottom. They meet at a common quantile, so both assignments give their optimal integrals. Other columns can only increase the value. The same proof with one class uses just its single line.

Take any convex combination $b=\sum_\alpha w_\alpha b^\alpha$ of such two-class probabilities. At $b=a\in\partial J(\beta)$, (5) bounds $J(\beta)-b\cdot\beta$. Apply (6) at the valuation-adjusted shifts and average. This gives
$$
 J-f_p-\sum_i b_i v_p(d_i)
        \le L(b)-\sum_\alpha w_\alpha L(b^\alpha).                    \tag{7}
$$
The argument even bounds the conjugate gap at each $b$ after removing content, since (6) holds at **all** shifts.

## 3. Paying for the difference between two directions and many

Decompose only the vector $p=(p_j)$ of class masses, keeping the conditional column proportions in each class fixed. Omit empty classes. For $0\le\lambda\le1$ the function $g(u)-g(\lambda u)$ is concave. Indeed $g''=-1/g$ in the interior, and $g(\lambda u)\ge\lambda g(u)$ by concavity, which gives the claim by differentiation for $0<\lambda<1$. Thus each Jensen difference in (7) for a partial mass $\lambda p_j$ is at most that for $p_j$. Summing the nonnegative coefficients in each class bounds (7) by
$$
     \sigma\left(\sum_j g(p_j)-
                    \sum_\alpha w_\alpha\sum_j g(p_j^\alpha)\right).
$$

If all $p_j\le1/2$, use pairs with equal masses. Indeed the vertices of the simplex cut by these upper bounds are exactly the balanced pairs, by varying any two coordinates strictly inside their bounds. The parenthesis is
$$
                        \Delta(p)=\sum_j g(p_j)-2g(1/2).
$$
If $p_1=1-q\ge1/2$, use pairs of masses $1-q,q$ on $1,j$ with probabilities $p_j/q$, $j\ne1$, treating $q=0$ separately. By symmetry of $g$ the parenthesis now equals
$$
                \Delta(p)=\sum_{j\ne1}g(p_j)-g(q).
$$
For fixed $r_j=p_j/q$ the ratio $\Delta(p)/H(p)$ is nondecreasing for $0<q\le1/2$. Indeed $H(p)/q=H(r)+H_{\rm bin}(q)/q$ is decreasing. The derivative of $\Delta(p)/q$ is
$$
  q^{-2}\left(A(q)-\sum_{j\ne1}A(qr_j)\right),\qquad A(t)=g(t)-t g'(t).
$$
Here $A(0)=0$ by continuity, and $A'(t)=t/g(t)$ is increasing. Hence $A$ is superadditive on this range. This proves the claimed monotonicity since the Jensen difference is nonnegative. It remains to estimate only the first case.

Put $F_c(t)=g(t)+c\,t\log t$. For $0<c<1$ its second derivative changes sign once from positive to negative on $(0,1/2)$, since $t/g(t)$ increases from zero to $\sqrt{\pi/2}$. The limit at zero also follows from $g(t)/t\ge-\Phi^{-1}(t)$. Any affine upper bound on the concave part that also dominates at zero is an upper bound on the whole interval, by the chord on the convex part.

For $c=17/40$ take $t_*=\Phi(-8/5)$, in the concave part. The tangent there has intercept $g(t_*)-t_*(8/5+c)<0$ and slope $8/5+c(1+\log t_*)<2\varphi(0)$. Thus $2\varphi(0)t$ dominates this tangent for $t\ge0$, and so dominates $F_c$ on the whole interval. For explicit bounds,
$$
 .054799<t_*<.054800,\qquad
 .110920<g(t_*)<.110922,\qquad
 \log t_*<-2.9,\qquad 2\varphi(0)>.797 .
$$
For example expand $\exp(-u^2/2)$ through orders 14 and 15 in $u^2/2$ at $8/5$ and integrate the same bounds from zero to $8/5$, using $3.1415926<\pi<3.1415927$. The logarithm bound follows from $.0548\,e^{2.9}<1$ by the exponential series through order 18 with the geometric tail. Summing the affine bound gives $\Delta(p)\le c H(p)$.

For three classes use $c=C_3$ and the tangent at $1/3$. It has positive intercept and is in the concave part. Indeed $0.4307<-\Phi^{-1}(1/3)<0.4308$, $.3635<g(1/3)<.3637$ and $.26<C_3<.27$ by the same series. Hence the tangent majorizes $F_{C_3}$ everywhere. Its sum on three probabilities is $3F_{C_3}(1/3)=2g(1/2)$, proving (2). Equality in this last scalar comparison holds at equal thirds. We make no optimality claim for the arithmetic loss. For two classes $\Delta=0$ directly.

## 4. Complementary rows and scope

When $l=m+1$ complete the rows to a rational invertible $P$. The complementary row of $P^{-t}$ has entries $\pm d_i/\det P$. Use the opposite-hub identity of [5a (1)](complementary-rows-on-the-physical-labels.md), in the two-ended form of [11d §6](two-sided-prime-volumes-and-the-ordered-estimate.md#6-ordered-additions-primitive-products-and-the-boundary-of-the-result). The adjustment $-v_p(\det P)$ cancels scaling this complementary row to the signed minors. Therefore at each place and geometrically the volume equals $\sum_i\beta_i$ plus that of the signed-minor row at shifts $-\beta$ with opposite hub. The latter geometric subgradient is $1-a$ by affine substitution. The one-frame laws and pair hypotheses hold with that hub as well. This gives (1) and (4) in the second case. Nonnegativity throughout is integral domination.

Only the original one configuration enters. All face estimates are restrictions at the same prime, with scalar $p$ priced at $-1$. Neither independent choices of local laws on the faces nor a rank approximation of the whole signed system enter the proof. In particular the middle cuts can have no simultaneous description as sets even though every pair can be used in (6).

**Scope.** This is a paper proof of the zero-error bound (4) on the stated family. It does not show that the actual loss of the three-column example is nonzero. The family has a quantitative size condition for a given finite prime set. This leaves open the unrestricted all-prime inequality for the same scores, as well as general two-ended matrices and flags. The sharp two-ended assertion is a project target extending the height comparison, not a quoted theorem from the OpenAI paper.
