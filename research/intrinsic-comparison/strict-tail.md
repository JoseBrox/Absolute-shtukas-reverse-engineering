# CP115-D. A strict Gaussian gap for the harmonic relation space

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-115-strict-harmonic-gap.md) · [Earlier upper bound](reflected-cuts.md) · [Arithmetic consequences](gap-prices.md)

**The proposed equality is false.** In the strictly low region the harmonic triple has strictly fewer rational relations than the equal-weight Gaussian triple. The gap holds even for the worst residue characteristic at each stage. The defect group of [CP113-T](three-cut-cost.md) measures the difference between two relation dimensions, so this conclusion by itself neither proves nor refutes the required torsion bound.

## 1. Statement

Use one raw balanced packet in the harmonic geometry of [CP112-G §1](gaussian-packets.md), with one common nonzero vector of amplitudes, the three distinct high lines on every position, and variance normalized to one. Write $a_1,a_2,a_3$ for the standardized thresholds. Suppose
$$
     m_{ij}=a_i+a_j>0\quad(i<j),\qquad s=a_1+a_2+a_3 .
$$
Thus $s>0$. The high case is read on the annihilators with the three negated cutoffs. For each field $K$ take $R_K$ to be the dimension of the kernel of the sum map from the three word marks to the common tensor space, after forming those marks over $K$. Write $b$ for the ambient dimension. Put $\phi(x)=e^{-x^2/2}/\sqrt{2\pi}$ and $F(x)=\int_x^\infty\phi(y)\,dy$. Set
$$
 \lambda=\frac{2(\sqrt2-1)(2-\sqrt2)}3,\qquad v=\frac{4-\lambda}{3}.
$$

**Theorem.** For each $0<t<1$,
$$
 \begin{split}
 \limsup_{n\to\infty}\mathbb E\,\sup_K R_K/b
 &\le B_t(a)\\
 &:=F\left(\frac{s}{\sqrt{1-\lambda t}}\right)
   +\frac{\sqrt{vt}}{\sqrt{2\pi(1-t)}}
     \sum_{i<j}\big[\phi(z_{ij})-z_{ij}F(z_{ij})\big],
 \qquad z_{ij}=\frac{m_{ij}}{\sqrt{vt}}.                         \tag{1}
 \end{split}
$$
In particular $\inf_{0<t<1} B_t(a)<F(s)$ for **every** fixed triple in this region. The same strict upper bound holds for every rational ultralimit in CP114-R. For equal weights the limit is $F(s)$ by [CP114-G (3)](flat-triples.md). On a boundary $m_{ij}=0$ with the other pair sums nonnegative the two corresponding marks fill the space. The limiting relation dimension there is $F(s)$, so strictness requires the open region.

The expectation is over the original harmonic samples. The supremum over fields amounts to the rational rank and the prime fields, since scalar extension does not change matrix ranks. On a low sample $\sup_K R_K=R_{\mathbf Q}+g(T)$, with $g(T)$ the generator number of the simultaneous saturation quotient. No choice of a prime before taking a limit is needed.

## 2. Passing a relation problem to a flag

On a free coefficient space $E$ over a field let the three decreasing scored flags be $A_i$. Take an auxiliary complete increasing flag $0=D_0<D_1<\cdots<D_d=E$. On $D_k/D_{k-1}$ the induced $A_i$ has a single score $T_i(k)$, the largest level for which $A_i$ meets $D_k$ in a vector outside $D_{k-1}$. Each list of scores is a permutation of the original one with multiplicities.

Tensor with any second space carrying three flags $C_i$, adding scores separately on each arm. For the normalized kernel dimension $r$ of the three cuts we have
$$
       r_{E\otimes L}(a)\ \le\ \frac1d\sum_{k=1}^d
                                 r_L(a-T(k)).                  \tag{2}
$$
Here $L$ denotes the second coefficient space and the flags on the left are the three tensor convolutions. Filter the target by $D_k\otimes L$ and each summand of the source by its intersection with that filtration. The induced map on associated graded pieces is the sum of the three indicated cuts on $L$. Indeed split $D$ with $A_i$ in a basis separately for each $i$. The $k$-th quotient then uses its single score $T_i(k)$, and its nonzero generator is a common quotient generator up to a scalar. The graded kernel of the original map injects into the kernel of the graded map. This proves (2), including cases with ties and empty cuts. The inequality need not be equality.

Apply (2) to successive disjoint groups of tensor positions. The right side becomes an average over independent uniform quotient indices, subtracting the **sum** of their score triples from the thresholds. If the score tables are field independent, we may take the supremum over fields on the left and inside the expectation on the right. All three arms use the same quotient index in a group.

## 3. Two unequal positions

Give two planes weights $A>B>0$, with high lines $e_0,e_1,e_0+e_1$ on each and opposite scores $\pm A,\pm B$. Denote the basis tensors by $00,01,10,11$. Filter the four-dimensional tensor by successive spans of
$$
                00,\quad 11,\quad 01+10,\quad 01 .
$$
This is an integral basis. Put $P=A+B$, $D=A-B$. The quotient scores, **in every characteristic**, are

| Quotient | First arm | Second arm | Third arm | Sum |
| --- | --- | --- | --- | --- |
| 1 | $P$ | $-P$ | $-P$ | $-P$ |
| 2 | $-P$ | $P$ | $-D$ | $-D$ |
| 3 | $-D$ | $-D$ | $P$ | $P-2D$ |
| 4 | $D$ | $D$ | $D$ | $3D$ |

For the first two arms use the individual words, noting that the first mixed quotient uses a sum with both coefficients units. For the third arm a decreasing adapted basis is
$$
 00+01+10+11,\quad 01+11,\quad 10+11,\quad 11.
$$
The first auxiliary line requires all four levels. The first two auxiliary directions meet the first three levels in the line generated by $00-11$ and do not meet the first two levels nontrivially. The high word lies in the third auxiliary space and the second word lies outside it. These computations use pivots $\pm1$, including at 2.

Under a uniform choice of row, each component has mean zero and variance $A^2+B^2$. The sum has variance
$$
 \frac{P^2+D^2+(P-2D)^2+9D^2}{4}
        = A^2+B^2-2(A-B)(2B-A).                                \tag{3}
$$
It is **smaller** than the one-arm variance when $B<A<2B$. At $A/B=\sqrt2$ its ratio to the one-arm variance is $1-\lambda$. This decrease disappears with identical weights. Permuting the three directions is allowed by a common unimodular basis change on the two planes, since swapping the axes and sending $e_0\mapsto e_0+e_1,\ e_1\mapsto-e_1$ generate all permutations of the three lines. Cycle the three arms equally in variance. The averaged covariance then has diagonal one and off-diagonal $-(2+\lambda)/6$ in units of one-arm variance. Each pair sum has variance $v$ in those units.

## 4. Finding a positive fraction of such pairs in the raw law

First use deterministic harmonic weights $w_j=(jH_N)^{-1/2}$ with $H_N=\sum_{j\le N}1/j$. This reduction from the raw Gaussian amplitudes is justified below. Take $M=\lfloor N^t\rfloor$. Pair $j$ and $2j$ inside $[1,M]$ whenever the exponent of 2 in $j$ is even. Each integer with odd exponent is used once as the second member. The unpaired indices have $j>M/2$, of total squared weight $O(1/H_N)$. The paired fraction of variance tends to $t$ since $H_M/H_N\to t$. Every pair has ratio $\sqrt2$. Assign the cyclic orientations by giving each successive pair to a currently lightest of the three classes in total squared weight. Their discrepancy is at most the largest pair mass, tending to zero.

Under the independent quotient indices of (2) the sum of the score triples converges to a centered Gaussian vector $X$ with
$$
 \operatorname{Var}(X_i)=t,\quad
 \operatorname{Var}(X_i+X_j)=vt,\quad
 \operatorname{Var}(X_1+X_2+X_3)=(1-\lambda)t .
$$
For each linear combination the summands are centered and bounded by a fixed multiple of the corresponding pair weight. The sum of third absolute moments tends to zero by the maximum-weight bound. The characteristic function expansion thus gives the asserted central limit law. The unused positions, including unpaired indices, have limiting variance $1-t$ in each arm and maximum weight tending to zero.

For the original samples, clear simultaneous line changes, sort absolute weights and use [CP114-H §2](pascal-boxes.md), based on [CP113-X §4](sixteen-letters.md). The mean squared Euclidean discrepancy from the deterministic list tends to zero, also for fixed finite packet amplitudes of squared sum one. For clarity about the supremum in (1), compare each cut separately in its own common word basis. The normalized rank distance of the marks is the word disagreement probability in every field. The mean square of the score difference under uniform word signs is the squared coefficient discrepancy. For a fixed positive buffer, use the probability of the original signed Gaussian lying in that buffer plus the mean square discrepancy divided by the squared buffer. Let the buffer decrease after the stage limit. Changing a single mark by normalized distance $\epsilon$ changes the normalized kernel dimension by at most $\epsilon$, by passing through its intersection with the other version. Hence the expected difference of the field suprema tends to zero. This argument uses no continuity of an untruncated determinant.

## 5. The remaining Gaussian packet

For a sequence of positive weights with squared sum tending to $\sigma^2>0$ and maximum tending to zero, the reflection proof of [CP114-R §1](reflected-cuts.md) gives for a fixed strictly low triple $b_i$ the upper bound $F((\sum_i b_i)/\sigma)$ on the limiting upper normalized relation dimension, uniformly over fields. Indeed the omitted signed path tail has cutoff $\sum b_i$ minus at most twice the largest weight. Uniform signs have a normal limit by the same third-moment estimate. If some $b_i+b_j\le0$, the corresponding opposite pair fills and the normalized dimension converges to $\sum_i F(b_i/\sigma)-1$. These bounds join continuously when the minimum pair sum is zero. They are valid for ties with the closed mark convention. The finite-stage field supremum is nonincreasing in each threshold, so on compact sets a finite grid and continuity give the same upper estimate with an error tending uniformly to zero.

Use (2) on the paired fraction and these bounds on the rest, with $\sigma=\sqrt{1-t}$ and thresholds $b_i=a_i-X_i$ in the limit. The functions are bounded, so tightness suffices outside compact sets. In the full-pair case choose one pair with $b_i+b_j\le0$. Since $F(x)+F(-x)=1$ and $F$ has derivative bounded by $1/\sqrt{2\pi}$ in absolute value, we have
$$
 \sum_i F(b_i/\sigma)-1
 \ \le\ F\big((\sum_i b_i)/\sigma\big)
           +\frac{(-b_i-b_j)_+}{\sigma\sqrt{2\pi}} .
$$
Indeed the remaining single tail is no larger than the tail at the sum. Bounding by the sum of the three possible excesses covers every case. The expected first term is $F(s/\sqrt{1-\lambda t})$ by adding an independent normal of variance $1-t$. The expected excess for pair $ij$ uses
$$
 \mathbb E(X_i+X_j-m_{ij})_+
       =\sqrt{vt}\big[\phi(z_{ij})-z_{ij}F(z_{ij})\big].
$$
This proves (1).

Finally, at $t=0$ the derivative of the first term is $-\lambda s\phi(s)/2<0$. Each excess term is $O(\sqrt t\exp(-m_{ij}^2/(2vt)))=o(t)$ because the initial pair sums are strictly positive. Taking a small **fixed** $t>0$ before passing to the stage limit gives the strict gap. The argument does not depend on a conjectural convergence of the harmonic relation dimensions.

## 6. Consequence for the proposed shortcut

For the normalized rational relation mass $\rho$ of CP114-R the desired inequality $\rho\ge F(s)$ is impossible throughout the open low region. At the same time (1) sharpens the upper estimate for the actual torsion. Subtract the rational relation dimension, at least $(\sum_i F(a_i)-1)_+$ in the limit, from the left-hand field supremum. [CP115-A](gap-prices.md) works out the uniform modulus consequences. A strict gap from the flat model is not a gap between characteristics. The remaining comparison must address the latter.
