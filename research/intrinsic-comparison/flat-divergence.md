# CP116-D. Four flat Gaussian cuts have infinite arithmetic cost

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-116-ordered-paths.md) · [Elementary binary case and rational calculation](fourth-cut.md) · [Positive range](ordered-paths.md)

**Theorem.** On the flat plane packets with the logarithmic averaging of [CP114-X §2.1](random-flags.md), the ordinary comparison [CP111-D (2)](column-degree.md) fails for **four starting rows and two integral columns**. The cost in CP111-D (1) is infinite already using squarefree moduli. The same failure occurs on the balanced signed plane of CP114-X §4, and along a single deterministic subsequence of unaveraged flat lengths. On these models the actual weighted determinant comparison fails too, even for affine regradings. We use a second cut on just one arm. This excludes the extension with those particular integral labels. It does not exclude other arithmetic realizations of the rational geometry.

## 1. The test and the quantifiers

Use the notation of [CP116-X (1)–(3)](fourth-cut.md), but now take arbitrary large lengths $n$, $b=2^n$. In raw signed-sum units take $Y$ strictly positive on the first axis, $Z$ nonnegative on the second axis, $U$ strictly above $4\sqrt n$ on the diagonal and $U'$ at least $-4\sqrt n$ there. Thus $Z$ is exactly complementary to $Y$ and $U'$ has codimension $\dim U$. Changing strict to closed affects a vanishing fraction of dimensions by the central binomial bound, including at the endpoints. Use the same scalar array
$$
 B=\begin{pmatrix}1&-1&-1&0\\0&1&0&-1\end{pmatrix},\qquad
 G_n=\operatorname{coker}\big(B:U\oplus Y\oplus Z\oplus U'\to E^2\big).
$$
The map is square and rationally invertible by CP116-X §2. For even symmetric degrees in that calculation use $m=\lfloor(d-1)/2\rfloor$ and the largest $\ell$ with $d-2\ell>4\sqrt n$. When there are inputs we have $\ell\le m$, $2\ell<d$ and $m<d-\ell$, so the same alternating sum and Cauchy argument apply. In particular
$$
     \delta_p(n)=b^{-1}\dim_{\mathbf F_p}G_n/pG_n
$$
is the normalized kernel dimension of $P:U\to E/U'$ in characteristic $p$, with $P$ projection onto $Y$ along $Z$. Extension to the algebraic closure does not change it.

We prove the following estimate with one absolute $c>0$. For every prime $p\ge101$, whenever a power $L=p^j$, $j\ge1$, satisfies
$$
                2.9\le L/\sqrt n\le3.1,                          \tag{1}
$$
one has $\delta_p(n)\ge c$ for all sufficiently large $n$. The threshold $4\sqrt n$ can be varied throughout $[3.95\sqrt n,4.05\sqrt n]$ with the same conclusion. This is a fixed-prime estimate on a recurring set of lengths. The argument will **average or take a subsequence first at each fixed prime**, then sum.

## 2. The modular representation input

Work over $\overline{\mathbf F}_p$ with the algebraic group $\mathrm{SL}_2$ and its natural plane $V$. We use the tilting module decomposition and Donkin tensor product and character formulas in [Sutton, Tubbenhauer, Wedrich and Zhu, *SL2 tilting modules in the mixed case*, Example 2.2(d), Remark 2.11, Propositions 3.3(a), 3.4(a)](https://arxiv.org/pdf/2105.07724#page=12), specializing to $q=1$, $\ell=p$. In detail, $V=T(1)$ is tilting, tensor powers are direct sums of indecomposable $T(v-1)$, and for $v=a p^k+r$ with $1\le a<p$ and $0\le r<p^k$, put $M=a p^k$. Use the following two consequences.

1. With $[m]=z^{m-1}+z^{m-3}+\cdots+z^{1-m}$, the character is
   $$
        [M]\prod_{i<k:\ r_i>0}(z^{r_i p^i}+z^{-r_i p^i})
           =\sum_\sigma [M]z^\sigma,                            \tag{2}
   $$
   where $r_i$ are the digits of $r$ and $\sigma$ runs over signed sums of its nonzero digit terms. Indeed the Weyl characters are $[M+\sigma]$ with all these signs. Pair opposite signs to obtain (2), counting a lone zero once. Thus under dimension weighting a summand's torus score is uniform on the $M$ weights of $[M]$ translated by an independent uniform signed sum.
2. When $M=2L$ with $L=p^j$, there is an actual module decomposition **as a tensor product**
   $$
                    T(v-1)\simeq V^{(j)}\otimes R ,
          \qquad \operatorname{ch}R=[L]\sum_\sigma z^\sigma .     \tag{3}
   $$
   Here $V^{(j)}$ is the $j$th Frobenius twist, with scores $\pm L$. The leading digit in the tensor product theorem gives $T(1)^{(j)}$ and the remaining character follows by cancelling $z^L+z^{-L}$. Character equality alone would not justify (3).

All three flags on $V^{\otimes n}$ are weight filtrations for the standard torus or conjugates by determinant-one changes of basis. The chosen opposite projection is a sum of the standard weight projections. Consequently every actual module splitting used here respects those filtrations and that projection, and a tensor product splits total weights as sums. The diagonal line is still the diagonal in the twisted plane since its coordinates are $1,1$. We use no semisimplicity in positive characteristic.

## 3. Enough summands have a leading twisted plane

Call a summand selected if $M=2L$ and $r<L/8$. Let $w_0,w_1$ be the least integers of parity $n$ at least $2L,2.1L$ respectively. Write $a_n(w)=2^{-n}\binom n{(n-w)/2}$ for the weight mass in the full tensor. Every nonselected summand contributes at most twice as much to $w_0$ as to $w_1$ for large $L$.

* If the leading power is below $L$, its highest weight is below $L$. If $M=L$, its highest weight is below $2L$. Neither reaches $w_0$.
* If $M\ge3L$, at least half the translates in (2) contain $w_1$. Indeed the nonnegative shifts suffice, since each shift is smaller than $M$ in absolute value and the parity is correct. All translates have the same size.
* The remaining case is $M=2L$ and $r\ge L/8$. At least half the shifts are at least $r-2L/p$, by taking the $p^{j-1}$ digit with positive sign. It is nonzero and the lower remainder is less than $L/p$. Since $1/8-2/101>0.1$, these intervals all reach $w_1$ for large $L$.

By the central binomial asymptotic, uniformly in (1),
$$
 a_n(w)=\sqrt{2/(\pi n)}\exp(-w^2/(2n))(1+o(1)),\quad w=w_0,w_1.
$$
This follows immediately from Stirling's formula with the two arguments $n/2+O(\sqrt n)$. The ratio $a_n(w_1)/a_n(w_0)$ is at most $\exp(-(2.1^2-2^2)2.9^2/2)+o(1)<1/4$. Thus selected summands contribute at least $a_n(w_0)/2$ at $w_0$. Each contributes at most its dimension proportion divided by $2L$. Their combined dimension proportion is at least $L a_n(w_0)$, bounded below by an absolute positive constant. No distribution theorem for indecomposable multiplicities is required.

## 4. A kernel inside each selected summand

Let $t$ be the positive cutoff in raw units. Under (1) and the permitted variation, $1.27L<t<1.40L$. Each residual score in (3) has absolute value at most $9L/8$. Therefore the upper diagonal cut $U$ on this summand is the high line of the twisted plane tensored with the residual diagonal scores $>t-L$. Its dimension is at least $(0.23-o(1))\dim R$. Indeed even the leftmost translate of $[L]$ has proportion at least $(1-0.40-1/8)/2-O(1/L)$ above that threshold. The quotient by $U'$ sees only the bottom twisted coordinate and residual diagonal scores $<-(t-L)$.

In the standard residual weight splitting, except at scores of absolute value at least $L$, $P$ acts as the first-axis projection of the twisted plane tensored with the identity. That latter map sends the whole input into $U'$ because it leaves the positive residual diagonal scores unchanged. The exceptional part of $R$ has dimension at most $(1/16+O(1/L))\dim R$ by (3), since any interval shifted by at most $L/8$ sticks out at just one end. On the input with its fixed twisted line, the difference map factors through these exceptional residual coordinates. The kernel of (3) of CP116-X on this summand thus has dimension at least $\dim R/10$ for large $n$, at least a twentieth of the summand. Combined with §3 this proves the estimate of §1. Unlike the binary calculation of CP116-X, the central projection on the twisted factor need not vanish. Its residual identity action is what the quotient kills.

## 5. Infinite cost after the rank limit

First take $n$ equal to the number of grid slots on the unit interval at precision $s$, so $n=e^s+O(1)$, as in CP114-X §2.1. Average $s$ uniformly on $[0,H]$ and let $H\to\infty$ in any of the prescribed common limits. For each fixed prime the admissible intervals of $\tfrac12\log n$ have length $\log(3.1/2.9)$ and period $\log p$. The bounded rounding error in $n$ changes the logarithm by $o(1)$, so the limiting fraction is $\log(3.1/2.9)/\log p$. Hence
$$
         \liminf_{H\to\infty}\frac1H\int_0^H\delta_p(n(s))\,ds
                 \ \ge\ c\,\frac{\log(3.1/2.9)}{\log p}.         \tag{4}
$$
This also applies, with a smaller positive numerator, on the signed balanced subdiagram of [CP114-X §4](random-flags.md). In the coordinate splitting there the active length $n$ is binomial with mean half the slot count, and inactive factors merely repeat the maps. Use $[2.95,3.05]$ for $L$ divided by the square root of the mean length. With probability tending to one the random ratio is in (1) and the raw cutoff is in the allowed range. Indeed an active sign has magnitude $2\sqrt{\log 2}$ before the grid normalization and the limiting standard deviation is $\sqrt{2\log 2}$, so four standard deviations correspond to $4\sqrt{e^s/2}$ in word units. The constant translation of the log scale changes no frequency.

Alternatively, on unaveraged plane lengths choose $x\to\infty$ approaching a simultaneous multiple of each of the first finitely many $\log p$ with errors tending to zero, exhausting the primes. Such returns follow by pigeonholing integer times on the product of the circles, with multiples of a common period if a return is exact. Take $n$ the nearest odd integer to $e^{2x}/9$. Every fixed $p\ge101$ then eventually satisfies (1). This gives a **single** subsequence on which every such prime has lower limit at least $c$. It gives no assertion about every unaveraged subsequence.

For the ordinary test start with the four marks in separate rows and add
$$
                 (1,1,0,1)^t,\qquad(1,0,1,0)^t .
$$
They span the integral kernel of the split surjection $B$. The final integral cokernel before intermediate saturations is $G_n$. Both columns add full normalized rank one, since the four marks have total rank two and their images span under $B$. The first successive quotient injects into the final cokernel and the quotient by it is the second successive quotient. Indeed the second column is rationally independent modulo the preceding span, and replacing that span by its saturation kills precisely the first defect. Right exactness modulo any prime now gives
$$
               \delta_p(n)\le b^{-1}\sum_{i=1}^2\dim Q_i/pQ_i.
$$
For any fixed finite prime set take the squarefree product, average and pass to the rank limit. The resulting normalized log cost is at least the sum of (4) times $\log p$ over the included large primes. These sums are unbounded. The ordinary allowance is bounded, for example by $8\log 2$ from four initial and at most four residual binary entropies. The strict-cut convention is harmless also for the individual $Q_i$ by [CP111-D §1](column-degree.md) at each fixed modulus. The obstruction is in the very order of limits required for a degree. It is not an escaping determinant height.

## 6. Failure of the actual weighted comparison

In (1) of CP116-X change the sign of the last column to exhibit both identity columns. Give the four groups the original Gaussian scores in standard units minus their cutoffs $(4,0,0,-4)$, all multiplied by a common $A>0$. The high columns in unimodular adapted frames form a rational basis and maximize the geometric score. Their rank modulo $p$ is deficient by $b\delta_p(n)$. If another basis uses $k$ low columns, its determinant order is at least $(b\delta_p(n)-k)_+$ by the rank modulo $p$. Its geometric sacrifice is at least $k$ less the number of low entries of scaled score in $[-1,0]$, since every other low entry costs at least one. Thus $J-\Delta_p$ is at least $\delta_p(n)$ less the normalized band count. The latter tends to zero as $A\to\infty$ **after** the label limit, by continuous Gaussian marginals. This also handles equality at a cutoff. In the thinned model the same argument applies on the integral direct sum of the active-length cells, with the corresponding actual scores.

Choose a fixed finite prime set large enough to beat the maximum possible transport price, then a single finite $A$ large enough for that set. There are only unit nonzero entries and the row entropy is at most $2\log4$. This contradicts even the existential subgradient version of the star inequality on these placed matrix readings. The test uses two shifts of the same flag, which is exactly what [CP116-P](ordered-paths.md) excludes. No contradiction with the programmes of Alpöge, Anonymous and Claude or OpenAI follows, since they do not prescribe these integral word labels.

**Removal and next question.** Removing the external tilting facts leaves the elementary binary obstruction of CP116-X and all of CP116-P and CP116-L. It removes the proof of the all-prime divergence. The harmonic law does not split into equal-weight torus gradings in the way used here. On that law test the same projected map (3) of CP116-X and its fixed-prime rank deficits. Even perfect control of every three-cut saturation group would not by itself supply this four-cut comparison.
