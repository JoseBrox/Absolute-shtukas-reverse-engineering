# CP119-H. The phase law holds at every fixed primary depth

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-119-rational-and-primary-ranks.md) · [Residue law](prime-phases.md) · [Applications](persistent-loss.md)

## 1. Statement

Use planes with the two coordinate lines and the diagonal, with their ordinary integral word flags. A letter of weight $w$ has scores $\pm w$ and tensor scores add. Let $b$ be the packet dimension. In a fixed finite integer matrix replace each column $v$ by $v$ tensored with a word cut of any one of the three colors, using a fixed real threshold for that column. Allow constants by taking full or empty cuts. Denote the resulting map by $A$. At a prime $p$ and a positive integer $h$ put
$$
             J_{p,h}(A)=\frac{\log_p|\operatorname{im}(A\bmod p^h)|}{hb}.
$$
Thus the kernel reading $R_{p,h}$ is normalized input dimension minus $J_{p,h}$. At $h=1$ these are ordinary field readings. At general $h$ they measure lengths divided by $h$, including all orders up to $h$.

**Theorem.** Suppose $\max w\to0$, $\sum w^2\to1$ and
$$
                     \sum_{w>0} w^2\delta_{\log_p w\bmod 1}
                             \ \Longrightarrow\ \mu .
$$
For every fixed $p,h$ the readings converge and depend on the weight sequence only through $\mu$. This holds jointly for any finite list. Independent packets with their own phase limits can be tensored, using separate choices of color and fixed real multiplier per packet and column, provided the limiting variance of each nonconstant score is positive. For negative multipliers one must use the correspondingly specified reversed *split basis*, with the other high line also among the three, so the resulting flag is of the stated positive kind. Zero weights just repeat the system.

In particular the actual deterministic and random harmonic packets have the same limits in mean, with uniform $\mu$ as in [CP117-F §1](prime-phases.md). The sorted mean-square approximation there applies at every fixed depth by the word comparison below. No interchange with the supremum in the arithmetic price is used. A filtered isomorphism after reduction need not lift to a filtered isomorphism at the next precision. We control the loss in the cutoffs.

## 2. Two rules for a filtered comparison

We can extend the residue field to a finite field and lift its scalars using a monic polynomial lifting an irreducible polynomial over the prime field, over $\mathbf Z/p^h$. This ring is free of degree $f$ over the original ring, reduces to the field of size $p^f$ and every element nonzero in the residue field is a unit by nilpotence. Log cardinalities are then taken in base $p^f$. This leaves the original matrix readings unchanged by freeness. All residue decompositions over the algebraic closure at a finite stage need only a finite field of definition.

Use scored bases in each color separately. Changes below can be compared with a common shift of all cutoffs down by $\eta$ on the receiving side. A bound in both directions means the same comparison also holds with the roles exchanged.

1. If only scores change in the same bases, with mean squared error $v$ on a uniform word, then a shift $\eta$ suffices except on a fraction at most $v/\eta^2$ per cut. Every exceptional word column costs at most $1/b$ in $J_{p,h}$. Adding tensor factors with zero scores or repeating a whole packet by direct sum is free.
2. Suppose two descriptions of each tensor factor are isomorphic as three filtered spaces **modulo $p$**, preserving scores, each factor having all scores in $[-B,B]$. Lift the common isomorphism on the ambient space arbitrarily to an invertible matrix. In each of the three pairs of scored bases, entries decreasing the score are multiples of $p$. In the tensor product a term decreasing the total score by more than $2(h-1)B$ must decrease it in at least $h$ factors. The term is zero. Apply also to the inverse. Thus the shift $2(h-1)B$ suffices in both directions with no exceptional words, **independently of the number of factors**. The common ambient map commutes with the scalar matrix, so inclusion of shifted cuts gives the desired image inequality even for nonsplit images.

The shifts and the additive errors add under composition, because the rules apply uniformly to shifted thresholds. We use anti-concentration only at the two ends of a long comparison.

## 3. Matching many small planes over the residue field

Here and below constants may depend on $p$. Write $V$ for the natural algebraic $\mathrm{SL}_2$ plane, $S=T(p-1)$ for the Steinberg module and $T_v=T(v-1)$ for the indecomposable tilting module with highest weight $v-1$. Use [Sutton, Tubbenhauer, Wedrich and Zhu, Example 2.2(d), Remark 2.11, Propositions 3.3(a), 3.4(a,c)](https://arxiv.org/pdf/2105.07724#page=12) as in [CP117-F](prime-phases.md), with $q=1$ and their $\ell=p$. The twist $V^{(1)}$ represents a plane of weight $p$ in units where $V$ has weight one. Its three conjugating matrices are over the prime field. In particular these are simultaneous statements on the flags. For $k\ge2$ and $m=\lceil\sqrt k\rceil$ compare
$$
       S\otimes V^{\otimes m}\otimes (V^{(1)})^{\otimes k},
           \qquad S\otimes V^{\otimes m}\otimes V^{\otimes p^2 k}.             \tag{1}
$$
These are tilting by the cited tensor product formula, since $S\otimes T_v^{(1)}=T_{pv}$, and by closure under tensor product. After repeating to equal dimensions, they have isomorphic direct summands covering all but $O_p(k^{-1/8})$ of their dimensions. We prove the estimate, since an unquantified central limit assertion would not justify iterating the comparison over arbitrarily many powers of $p$.

### Inverting the characters

Write $[v]=(z^v-z^{-v})/(z-z^{-1})$. Let $b_j(v)$ be the coefficient of $\chi T_j$ when expanding $[v]$ in the triangular character basis, for $j,v\ge1$. The partial sums in $v$ are all zero or one. Here is a proof. Set $B_j(x)=\sum_{v\ge1} b_j(v)x^v$ and $B_0=1$. Then
$$
 B_{pu}(x)=B_u(x^p)\quad(u\ge1),\qquad
 B_{pu+r}(x)=\frac{x^r-x^{2p-r}}{1-x^{2p}}B_u(x^p)
                         \quad(0<r<p,\ u\ge0).                             \tag{2}
$$
Indeed $[pq]=[p][q]_{z^p}$ and
$[pq+r]+[pq-r]=[p][q]_{z^p}(z^r+z^{-r})$ for $q\ge1$. By the digit character formula the operations on the right send $\chi T_u$ to $\chi T_{pu}$ and $\chi T_{pu+r}$ respectively. With $[r]=\chi T_r$ for $0<r<p$, solving the recurrence gives (2). In the second equation all exponents of $B_u$ have parity $u$, by triangularity or induction. Thus $B_u(x^p)/(1-x^{2p})$ has successive coefficients on its progression equal to the partial sums for $u$. Each nonzero one produces a $+1,-1$ pair before the next pair begins. This proves the assertion including $p=2$.

### A quantitative estimate

Let $P(l)$ be the difference of the two dimension-normalized weight distributions in (1). The difference of their normalized Weyl coefficients is $y_v=P(v-1)-P(v+1)$. Uniformly in $v$,
$$
             |y_v|=O_p(k^{-2}),\qquad |y_v-y_{v+2}|=O_p(k^{-5/2}).          \tag{3}
$$
Indeed the Fourier transform of $P$ is the product of the normalized Steinberg character, $\cos^m t$ and $\cos^k(pt)-\cos^{p^2 k}t$. Near either multiple of $\pi$ in a period, at distance $s$, the last difference is bounded by $C_p k s^4 e^{-c_p k s^2}$ by the fourth-order Taylor bound on the difference of the two log cosines with matching quadratic term. The signs match by parity. Outside fixed small neighborhoods $\cos^m t$ gives exponential decay in $\sqrt k$. Fourier inversion with one or two step-two differences supplies one or two powers of $s$. Integration proves (3).

For $H=C_p\sqrt{k\log k}$ with sufficiently large constant, the total absolute mass of $y_v$ above $H$ is $O_p(k^{-10})$ by the exponential moment bound $\cosh x\le e^{x^2/2}$ and bounded Steinberg shift. All $v$ are $O_p(k)$. By (2), summation by parts along the occupied parity bounds each normalized tilting multiplicity difference by
$$
     \left|\sum_v b_j(v)y_v\right|
       \ll_p k^{-2}+H k^{-5/2}+k^{-10}
$$
for $j\le H$, and by $O_p(k^{-10})$ beyond. The character gives $\dim T_j\le 2j^2$ by counting the nonleading digits. Summing with these dimension factors gives $O_p(k^{-1/2}(1+\log k)^2)$, sufficient for the claimed bound. Match the common copies separately for every $j$ after repetition. The unmatched modules still have centered weight distributions in every color by symmetry.

## 4. One comparison with summable errors

For $a$ small set $k=\lceil a^{-1/2}\rceil$. At once replace all disjoint groups of $p^2 k$ planes of weight $a$ by $k$ planes of weight $pa$. The total variance of the collection is at most two. We show that both shift and additive error in §2 are $O_{p,h,A}(a^{1/96})$, where the subscript $A$ here refers to the fixed list of scalar columns.

Insert the common padding $S\otimes V^{\otimes m}$ per group with scores initially ignored, then turn on scores in units $a$. The extra variance is $O_p(k^{-1/2})$ in total, since the number of groups is at most $2/(p^2 k a^2)$ and the padding has variance $O_p(m+1)$ in integer units. Use any lifted scored bases for $S$. On each side of (1) lift the direct sum decompositions of §3 with exactly the same choices of three lifted bases on matched summands. These are auxiliary free modules with bases, requiring no lifting theorem for group representations. Rule 2 compares each side with its lifted decomposition using $B=O_p(ka)$.

Now ignore all scores on unmatched summands on each side. Their contribution to mean square error per group is $O_p(a^2 k\, k^{-1/16})$ by Cauchy–Schwarz. Indeed the dimension fraction is $O_p(k^{-1/8})$ and the fourth moment of the entire group in integer units is $O_p(k^2)$ by independent signs and the bounded Steinberg shift. The errors have mean zero, so their variances add across the tensor factors. The total is $O_p(k^{-1/16})=O_p(a^{1/32})$. With these scores ignored the two descriptions are exactly isomorphic, by identifying the matched summands and the trivial remaining spaces. Apply rule 1 with $\eta=a^{1/96}$ at each score change. Both claimed errors follow. In particular one has not multiplied a discarded fraction by the number of factors without controlling its effect.

## 5. Convergence

First use finitely many exact phases. In one phase fix a small top weight $t$ on its progression. For sufficiently late arrays every weight there is at most $t$. Process from the smallest upward to but excluding $t$, applying §4, leaving fewer than $p^2 k$ planes at each lower scale. The sum of the shifts and of the errors is $O_{p,h,A}(t^{1/96})$ by a geometric series. The leftovers have total variance $O_p(t^{3/2})$, so their scores can be ignored by the same comparison. If the bin variance tends to $v$, change the resulting number of planes of weight $t$ to $\lfloor v/t^2\rfloor$. By padding the shorter list with inactive factors the squared score error is at most the leftover variance plus $t^2+o(1)$. This gives the same shift and error estimates in the limit.

Do this for every bin. The resulting comparison system for fixed top weights depends only on the limiting bin variances. Compare any two late arrays through it, adding the errors. A net cutoff shift changes a reading on an original array by at most the sum of the individual word band masses. These tend to the corresponding Gaussian masses by the independent sign central limit theorem. Let the top weights tend to zero to prove the Cauchy criterion. Fixed multipliers just scale the shifts and the mean-square errors by bounded factors. For several independent packets apply this argument one packet at a time with the other factors unchanged.

Finally partition the phase circle into short arcs with boundary of zero limiting mass and round within each as in [CP117-F §2](prime-phases.md). The rounded bin variances have definite limits, and squared error is bounded by $(p^\delta-1)^2\sum w^2$ for mesh $\delta$. Rule 1 and the original Gaussian marginal let the mesh tend to zero after comparing the binned systems. This proves the theorem. The constants need not be uniform in a growing prime or depth. The use of a fixed $p,h$ here is precisely the order required for the truncated arithmetic comparison.
