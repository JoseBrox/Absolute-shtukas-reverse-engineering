# CP120-R2. Persistent relations at every finite triple by successively merging rational chains

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Balanced bound](radial-loss.md) · [Phase law](primary-phases.md)

## 1. Statement

Use the original plane words of CP120-R. Weights are nonnegative, their squared sum tends to one and their maximum tends to zero. Write $R_0$ for the rational kernel dimension of addition divided by the ambient dimension, and $R_{p,h}$ for the kernel length modulo $p^h$ divided by depth and ambient dimension. These count all relations, before subtracting $R_0$ for the arithmetic test.

**Theorem.** For any three fixed finite thresholds $a_i$, at every prime $p$,
$$
       \inf_{h\ge1}\liminf R_{p,h}\ \ge\ c(a,p)>0.                         \tag{1}
$$
In particular this holds on the harmonic packet. There is **no balance hypothesis**. The interesting extension is to arbitrarily small input masses, where a positive kernel can be very small. Use [CP120-R](radial-loss.md) for the much better $1/\log p$ bound at balance.

In fact the limiting excess over dimension counting is strictly positive **if and only if all three pair sums $a_i+a_j$ are strictly positive**, with the same order of limits. In this case
$$
      \inf_{h\ge1}\liminf R_{p,h} >
                         \left(\sum_i F(a_i)-1\right)_+ .                 \tag{1a}
$$
This strengthens (1) when the left and right sides could both include relations forced by the total mass. The reverse implication uses the opposite pair calculation below.

There is also a rational theorem. If the ratio of largest to smallest positive weight is bounded by $D\ge2$ then $\liminf R_0\ge c(a,D)>0$. The same strict criterion (1a) holds for the bounded-ratio rational lower limit. More generally a positive fraction of the variance in a single multiplicative window of bounded ratio suffices for strict positivity of the **total rational kernel**, even when the remaining weights are arbitrary. The window assertion by itself says nothing about the cokernel.

Consequently, equality of a harmonic rational reading with the dimension count at **any** finite triple with strictly positive pair sums would force infinite depth cost at every prime for that triple by [CP119-P (1)](persistent-loss.md). The rational theorem does not rule this out. The harmonic variance in any one fixed-ratio window tends to zero. Conversely, different positive lower bounds do not separate the primary values.

Here is one choice of constants for $D=p$ in (1), or any real $D\ge2$ in the rational theorem. Let $G$ be a standard three-dimensional normal, and put
$$
 B=8(1+\max(0,a_1,a_2,a_3)),\qquad k=\lceil(512(1+\log D))^2\rceil,\qquad
 c(a,D)=\frac{9}{128}\min_{1/(2\sqrt k)\le\sigma\le2}
                     \Pr(B<\sigma|G|<2B).                                  \tag{2}
$$
This is positive by compactness, with $\log(1/c)=O_a((1+\log D)^2)$ by the Gaussian density on the annulus. We have made no attempt to optimize it.

## 2. Passing to finitely many levels

Put $\epsilon=(\log D)/k$. Divide $[0,\log D]$ into $k$ root intervals. Bisect each of them $J$ times, and label each node $C$ by $t_C$, the exponential of its midpoint. Assign endpoints consistently. We first prove the rational bound (2) for lists of weights $s t_C$ at the leaves, with common $s\to0$, fixed $J$ and arbitrary limiting variance shares $v_C$ of sum one. The bound will be independent of $J$ and the shares. Zero limiting shares can be deleted by mean square comparison, keeping the positions as dimension padding. For fixed $J$, positive shares give growing group lengths.

For general bounded-ratio rational lists divide by the smallest weight, round to the leaf labels and normalize. The Euclidean change in the weight list is $O(\epsilon 2^{-J})$. In a splitting of each color the mean square score change is the squared list distance. A threshold displacement test with a buffer and Chebyshev's inequality, followed by the marginal normal limit, makes the rank error tend to zero as $J\to\infty$. One may first pass to subsequences of converging variance shares at each fixed $J$.

For (1), pass at the prime in question to a subsequence of converging phase laws. Approximate the limiting law by the images of the leaf labels for $D=p$ under $\log_p$ modulo one. The shares are the corresponding bin masses, with a choice of endpoint at the seam. Realize these discrete laws with the common scale $s=p^{-n}$ and counts nearest $v_C/(s t_C)^2$. Take $n\to\infty$ at fixed $J$. Their fixed-depth readings dominate the rational ones by Smith form. As $J\to\infty$ the phase laws converge to the given law and the readings converge by [CP119-H](primary-phases.md). Explicitly choose one sufficiently late realization at each $J$ approximating its limiting reading and phase law within $1/J$, with maximum weight below $1/J$, and apply that theorem to the diagonal sequence. The same argument applies along every minimizing subsequence for each fixed depth. The bound is common to all depths. Boundedness and almost sure subsequences give the random version in mean.

## 3. A path through the chain decompositions

In each leaf use the rational plane decomposition of [CP114-H](pascal-boxes.md), with the three simultaneous scored flags. On a chain of degree $d$ and weight $s t_C$ each arm has scores $s t_C(d-2i)$ for $0\le i\le d$. When two children are merged, first replace their two weights by the parent weight. Every threshold in that tensor block costs at most
$$
                s\sum_{\text{children }C}|t_C-t_{\rm parent}|d_C
$$
in displacement, in each color. This is a deterministic containment of flags in the favorable direction, before any change of basis. A leaf or node with no active positions is the trivial chain.

With equal weights a pair of chains of degrees $d,e$ splits over the rationals into one chain of each degree
$$
                d+e,\ d+e-2,\ \ldots,\ |d-e|.
$$
For a direct proof use bihomogeneous polynomials in two pairs of variables. In bidegree $(d-i,e-i)$ polarize the symmetric power of degree $d+e-2i$ by taking that bidegree in a polynomial evaluated on the sum of the pairs. Restriction to equal pairs multiplies by a nonzero binomial coefficient. The kernel of restriction consists of multiples of the determinant of the pairs, since vanishing on equal pairs implies vanishing on proportional pairs by homogeneity, and the determinant is irreducible. Iterating gives the indicated splitting with determinant factors. These factors have score zero. All maps respect simultaneous basis changes and the weight grading, hence all three filtrations.

Keep the child labels when taking this direct sum. Repeat up to the $k$ roots. Each terminal summand has a history of degrees $d_C$, including those of the children used to form it. For each color separately the original upper cut contains the direct sum of the terminal cuts at threshold $a_i+E_s$, where on that history
$$
 E_s=\epsilon\sum_{\ell=1}^J 2^{-\ell}
                   \sum_{C\text{ at level }\ell} s t_C d_C.                 \tag{3}
$$
Indeed $|t_{\rm parent}/t_C-1|\le \epsilon 2^{-\ell}$ by the midpoint spacing. At each replacement the previous accumulated displacement is constant on the current block. The splitting after replacement takes place inside it. Applying these inclusions successively proves the assertion even though the original cuts need not split in the final basis. Using the full leaf endpoint sum in one replacement would give an error growing with refinement.

## 4. Conditional control of all the displacements

Weight histories by dimension. In the limit put independent isotropic Gaussian vectors $Z_C$ at the leaves with coordinate variance $v_C/t_C^2$. At each other node let $Z_C$ be the sum of its children. The joint limit of $s d_C$ over the whole forest is $|Z_C|$.

Indeed the leaf laws are the three-dimensional radii from [CP119-Q §4](two-scale-rank.md). Conditionally on child degrees $d,e$ the probability of a parent degree $f$ in the displayed progression is $(f+1)/((d+1)(e+1))$. For $sd\to x>0$, $se\to y>0$ the limit for $sf$ has density $z/(2xy)$ on $[|x-y|,x+y]$, by a Riemann sum. This is the norm of the sum of two independent uniform directions of lengths $x,y$ by the cosine rule. If one length vanishes use the triangle inequalities. Independent rotations of disjoint subtrees preserve their entire internal length data, so the same transition applies conditionally on all earlier lengths. Induction proves joint convergence for fixed $J$.

Write $X_i=t_i Z_i$ at root $i$, and $E$ for (3) with $s d_C$ replaced by $|Z_C|$. A root with variance mass $v_i$ has coordinate variance between $v_i/4$ and $4v_i$ for $X_i$, since all weight ratios in its interval are at most two. We claim
$$
              \mathbf E(E\mid (X_i))\le
                     2\epsilon\sum_i |X_i|+9\epsilon\sqrt k.                \tag{4}
$$
For a node below root $i$ the conditional mean of $Z_C$ is a nonnegative multiple of $Z_i$ given by the share of the raw coordinate variance. These shares sum to one per root at each level, by independence and Gaussian regression. Zero roots can be omitted. Multiplication by $t_C$ thus costs at most $2|X_i|$ per root in total expected norm of the mean vectors. The conditional centered parts have no more than the original variance. Their weighted expected norms sum to at most $2\sqrt{3k2^\ell}$ by Cauchy–Schwarz and total variance mass one at that level. Sum with the factors of (3), using $2\sqrt3(1+\sqrt2)<9$. This proves (4).

Take a root $j$ with share at least $1/k$. Require $B<|X_j|<2B$ and $\sum_{i\ne j}|X_i|^2<48$. The latter event has probability at least $3/4$ by the expectation bound $12$ and is independent of the first. On this event the right side of (4) is at most
$$
              4\epsilon B+23\epsilon\sqrt k\le B/32
$$
by $B\ge8$ and $\epsilon\sqrt k\le1/512$. Thus conditionally $E<B/8$ with probability at least $3/4$. Conditioning before estimating the displacement is essential, since the useful annulus can be much rarer than the unconditional error probability.

On these histories a uniform score in each terminal color tends to a sum of independent uniforms on $[-|X_i|,|X_i|]$. Its symmetric density is bounded by $1/(2B)$ by the $j$th summand. All three shifted thresholds are below $B/4$, so each input fraction is at least $3/8$. The dimension count on this summand forces at least $1/8$ relations in normalized units. To pass to the limit one can use the open event on the lengths just specified. Already on that event before the limit the $j$th discrete uniform has at most $1/8+O(s t_j/B)$ of the mass in any interval of length $B/4$. Symmetry gives the same lower bounds up to vanishing error. The lower limit of the probability of the event is at least its limiting probability by joint weak convergence. Multiplying the three factors gives (2).

## 5. The cokernel and the exact boundary

Suppose first $a_1\le a_2\le a_3$ and $a_1+a_2>0$. We prove a strictly positive lower bound for the normalized rational cokernel of the bounded-ratio representatives. The same inclusions in §3 work in reverse with terminal thresholds $a_i-E_s$, giving an **upper** bound on the image. Put
$$
       m=\max(0,-a_1),\qquad L=(a_2+m)/2,\qquad \delta=(a_2-m)/8>0 .
$$
Thus $L=m+4\delta$ and $a_2=L+4\delta$. For this argument increase $k$ if needed so that $2\epsilon(L+2\delta)+9\epsilon\sqrt k<\delta/2$, still independently of $J$.

With the same choice of root $j$ require
$$
         L-\delta<|X_j|<L+\delta,\qquad
         \sum_{i\ne j}|X_i|<\delta .
$$
The probability is uniformly positive for this $k$. Use the annulus minimum as in (2) and for the remaining roots require each of the independent standard normal vectors to have norm below $\delta/(2k)$, since their multipliers are at most two. By (4), conditionally $E<\delta$ with probability at least $1/2$.

On those histories all scores are below $L+2\delta$, so the second and third enlarged inputs are empty. In the first color a root $j$ score below $-L+2\delta$ gives total score below $-L+3\delta\le a_1-\delta$. This misses even the enlarged first cut. Its fraction is at least $\delta/(2(L+\delta))$ up to vanishing discretization error. This gives a positive normalized cokernel by the direct sum upper containment. As in §4 these are strict open events in the lengths.

For the bounded-ratio lists pass through the approximation in §2. For the primary comparison the normalized kernel minus the total input fraction plus one is the normalized cokernel length at the same precision. It dominates the rational cokernel fraction on the representatives by Smith form and passes through the phase comparison exactly as before. Thus both total relations and total cokernel have positive lower limits, proving (1a).

Finally if $a_i+a_j\le0$, these two flags split oppositely in one integral word basis since any two of the three high lines form an integral basis at each position. The closed cuts therefore cover every basis vector and the cokernel vanishes at every precision. The kernel is exactly the dimension count and the ordinary torsion is zero. This also handles equality on the boundary.

## 6. A necessary condition for rational vanishing

Suppose along a subsequence a block in $[x_n,Dx_n]$ has squared mass at least $\eta>0$. On all remaining positions intersect the three cuts at $-4$. Their common dimension fraction is at least $1-3(1+o(1))/16$ by the ordinary variance bound in each separate color and the dimension inequality. On the chosen block normalize and use a common threshold $A=(4+\max(0,a_1,a_2,a_3))/\sqrt\eta$. The rational theorem there gives a positive relation fraction. Tensor the relations with that common intersection on the remaining positions. Every resulting input meets its given threshold, so the original rational fraction has positive lower limit on this subsequence.

Thus a sequence with $R_0\to0$ must have $\sup_{x>0}\sum_{x\le w_j\le Dx}w_j^2\to0$ for every fixed $D$. This test applies to any proposed rational construction on the old letters. It leaves the deterministic harmonic weights $w_j^2=1/(jH_n)$ in play since the window mass is at most $(1+2\log D)/H_n$.

**Scope and removal.** This proof uses only rational chain splittings on the bounded-range representatives. No modular lift of their projectors is required. Removing CP119-H retains the rational theorem and the multiplicative-window obstruction, but loses the reduction of arbitrary primary readings to bounded-range representatives. The explicit estimates are mathematical bounds, without numerical extrapolation.
