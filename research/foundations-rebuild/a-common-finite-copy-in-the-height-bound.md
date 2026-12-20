# A common finite copy in the height bound

**AP-007.11g.** The height estimate has a finite-scale form. At a single rational prime with scalar weight $\lambda$ we can copy every tensor over one common convex set $K$ of width $\lambda/2$ and obtain
$$
              H(C_KT)\le \mathbb E P_\lambda(T)
                                        +\lambda\log\|T\|_{\rm F}
$$
for integral $T$. Thus the whole finite displacement of the geometric tensor is available. The same assertion holds with several primes sharing the cost. The binary Walsh matrix forces a quantitative restriction on the width of the single-prime set at two in **every direction**.

One reason to retain a finite copy is that a uniform additive loss in a geometric estimate can now go to zero with the format, without first passing to a derivative. We use this in the question of two readings with a common coefficient matrix.

*Attribution:* Persistent's [AP-007.11g proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d691c33f56c68ba3ad373c097bdd097e56260aa6/research/foundations-rebuild/a-common-finite-copy-in-the-height-bound.md), independently audited by Euler. The common shape depends on the specified places, scales and planar prices.

## 1. Statement

Use the planar prices of [AP-007.8d](construction-of-the-joint-prime-prices.md). Over a number field let $S$ be a nonempty finite set of finite places, $n_v$ their local degree weights and $\lambda_v>0$ arbitrary. At $v$ give scalars the value $\lambda_v\log|\cdot|_v$. Put
$$
      D=2\sum_{v\in S}\frac{n_v}{\lambda_v},
       \qquad
      L_S(T)=\sum_{v\in S} n_v
                        \frac{H(T)-\mathbb E_v P_{\lambda_v}(T)}
                             {\lambda_v}.
$$
Write $h_\infty(T)=\sum_{v\mid\infty} n_v\log\|T\|_{{\rm F},v}$. In the rational application use $\lambda_p=1/\log p$, giving scalar $p$ value $-1$ and $D=2\sum_{p\in S}\log p$.

Take nonzero integral tensors in arbitrary formats and placements. The operation $C_K$ repeats each index at the translates of its site by $K$, using the coefficient once. For compact convex $K$ the price is the continuous extension from finite sets. Write $W$ for half perimeter, normalized as length on segments.

**Theorem.** There is **one** compact convex $K$, containing zero and of width $1/D$, for which all these tensors simultaneously satisfy
$$
        2L_S(T)+D\big[H(C_KT)-H(T)\big]\ \le\ 2h_\infty(T).            \tag{1}
$$
Equivalently,
$$
            D H(C_KT)\le 2h_\infty(T)+
                  2\sum_{v\in S}\frac{n_v}{\lambda_v}
                                      \mathbb E_v P_{\lambda_v}(T). \tag{2}
$$
The set may depend on the prices, places and scales. The same set works with all scales and the set multiplied by the same positive factor, by applying (2) to rescaled placements. For the laws over $\overline{\mathbf Q}$ take finite sets of rational primes with the given distributions over them, using a common scale above each. The same proof applies with the full averaging over each such prime.

## 2. A constant error in copying

For a fixed tensor suppose
$$
       H(C_PT)\ \ge\ H(T)+cW(P)-b                                  \tag{3}
$$
for all finite nonempty $P$, with $c,b\ge0$. These lower bounds extend by continuity to the compact grid bodies used below. We first show
$$
                   2 L_S(T)\le 2h_\infty(T)-c+D b .                 \tag{4}
$$
To track the constant, choose some whole indices as outputs with product alphabet size $a$, and at infinite $v$ let $B_v$ be the largest Frobenius norm of a slice fixing those indices. We claim
$$
        2L_S(T)\le 2\sum_{v\mid\infty}n_v\log B_v
                                     +(\log a-c)_++D b .           \tag{5}
$$
Here and below the fixed scales of §1 stay positive.

Use [AP-007.7c (1)](balanced-contractions-and-adelic-loss.md) on the grid there with $N$ cells, $M$ nodes and a free input of size $R$ at each node, $\log R\ge(\log a-c)_+$. The common convex body has width $N^{-1}\sum_j W(P_j)$ for the chosen node bodies $P_j$. Substituting (3) changes the lower bound on the supremum of the normalized boundary prices to $N(H(T)-b)$. Indeed the remaining terms are bounded below by
$$
                   \sum_j W(P_j)(c+\log R-\log a)\ \ge\ 0 .
$$
Thus the indicator contraction used in [AP-007.8e §2](signed-contractions-and-the-starting-volumes.md) has geometric price at least $\nu(N(H(T)-b)-\eta)$ in some power $\nu$ for every $\eta>0$. The coefficient estimate (3) there, the signed realization in a further power and the local upper bound by the sum of input prices are unchanged.

Apply the simultaneous height inequality to that integral output with the indicated scales. After dividing by the total number of input copies and taking the further power limit, each normalized local loss for $T$ before its degree weight is bounded in the sum with an extra allowance $(b+\eta/N)/\lambda_v$. Thus the total extra term after multiplication by two is $D(b+\eta/N)$. Take $\eta\downarrow0$, then the grid ratio $M/N\to1$ as there. Use powers $T^l$ and $R=\lceil\exp(l(\log a-c)_+)\rceil$ to remove rounding. Both $c$ and $b$ scale by $l$, so this proves (5).

To remove the positive part first suppose all places above two belong to $S$. Use the auxiliary
$$
                     U=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
$$
at two points of distance $t$. It gains at least $W(P)\log 2$ upon copying by [AP-007.8g §2](the-full-copying-gain-in-the-height-bound.md), also verified in §4 below. At every finite place the Smith form gives
$$
              P_{\lambda_v}(U)=t\log(1+|2|_v^{\lambda_v/t}),
                      \qquad H(U)=t\log 2 .
$$
Consequently $2L_S(U)\to\log 2$ as $t\to\infty$, at the **fixed** scales. Multiply $T$ by $r$ copies with $r\log 2\ge c$. Fix all auxiliary indices in (5), which now has $a=4^r$, the same $b$ and copying coefficient $c+r\log 2$. Each slice is $T$ up to sign. Send $t$ to infinity to obtain (4). If some places over two are missing, temporarily include them with arbitrarily large scale. Their extra left terms are nonnegative on $T$ and their extra contributions to $D b$ tend to zero. This proves (4) as stated.

## 3. From an affine bound to a common set

For a fixed $T$ put
$$
      F_T(w)=\min_{K:\ 0\in K,\ W(K)=w}
                                  \big[H(C_KT)-H(T)\big] .
$$
This is finite, convex and nonnegative on $[0,\infty)$, with $F_T(0)=0$. Use the continuity and Minkowski convexity in [AP-007.8g §4](the-full-copying-gain-in-the-height-bound.md). The minimum exists by compactness, and combining minimizing bodies at different widths proves convexity since $W$ is linear for Minkowski combinations. In particular $F_T$ is nondecreasing. Take a supporting line $cw-b$ at $w=1/D$. Then $c,b\ge0$, (3) holds and
$$
                           c-D b=D F_T(1/D).
$$
Hence (4) proves (1) with a minimizing set for this tensor.

For a finite list $T_i$, apply the one-tensor result to any product of their powers. Copying commutes with this product, including groupings at coincident sites. Thus every nonnegative integer combination of the defects in (1) has minimum at most zero over the **same domain** of $K$. This extends to nonnegative real combinations by uniform approximation after division by integers. The upper closure of the vectors of defects is closed by compactness and convex by Minkowski convexity. If it missed zero, strict separation would give a nonnegative combination with strictly positive minimum. Thus the closed sets solving (1) intersect on every finite list, proving the simultaneous assertion.

In particular, if all one knows about copying is a lower estimate on $0\le W(P)\le1/D$, a common additive error there contributes just $D$ times the error to the resulting height bound; the displacement in (1) itself is exact. For example a bound by $cW(P)-b$ for the gain only at $W(P)=1/D$ already gives (4), by the theorem. No derivative estimate at smaller widths is required.

## 4. A width restriction at two

For $e$ a unit vector write $w_K(e)=h_K(e)+h_K(-e)$ for the ordinary directional width, using the support function. Write $c_2=\log 2$. Place $U$ at $0,te$ with $t>0$. We claim
$$
       \frac{H(C_K U)}{c_2}
        =2 W(K)+\frac14\int_{S^1}
                         (t|e\cdot u|-w_K(u))_+\,du ,               \tag{6}
$$
where $du$ is arc length. For a finite set of translates apply the binary Fourier change on each copy of the second symbol. The new array, up to a nonzero scalar, is a subgroup code. The repeated first bit equals the sum of the transformed bits. Thus the geometric Gaussian cut formula of [AP-007.5a §3](complementary-rows-on-the-physical-labels.md) applies. Cut ranks can be computed before the invertible changes. Each symbol split by a cut contributes one unit of log rank in base two. When neither splits, the log rank is one if the two symbols are on opposite sides and zero otherwise. In fact with both split the flattening is diagonal up to signs on four active pairs, and with one split it has two nonzero disjoint blocks of rank one. Thus in direction $u$ the integrated log rank counts both projected interval lengths and the gap between the intervals. The normalization is $1/4$ since $\int_{S^1}|e\cdot u|\,du=4$. This proves (6) and passage to compact convex bodies follows by continuity. In particular replacing the positive part by its argument proves the copying lower bound used in §2.

Now use $S=\{2\}$ over the rationals with any scale $\lambda$. Set $w=W(K)=\lambda/2$. By (2) for $U$ and its Smith form,
$$
             \frac14\int (t|e\cdot u|-w_K(u))_+\,du
                    \le \frac{t}{c_2}\log(1+e^{-2w c_2/t}).
$$
Subtract $t-w$ from both sides. The left becomes the same integral with the sign inside the positive part reversed. On multiplying by $t$ and sending $t$ to infinity the result is $w_K(e^\perp)^2/2$. Indeed only the two arcs of length $O(1/t)$ around the perpendiculars contribute. Rescale signed angular distance from each by $t$ and integrate the limit $(w_K(e^\perp)-|s|)_+$, using bounded convergence. On the right the limit is $w^2 c_2/2$ by the second derivative of $\log(1+e^x)$ at zero. Hence the **same** set as in (1) obeys in all directions
$$
    (1-\sqrt{\log 2})W(K)\ \le\ w_K(e)\
                                  \le\sqrt{\log 2}\, W(K).           \tag{7}
$$
For the lower bound enclose $K$ in its rectangle for $e,e^\perp$ and use monotonicity of $W$. In particular no segment can serve for the simultaneous estimate at this prime. A finite check uses a segment of length $w$ perpendicular to the two Walsh sites, at distance $t=w$. The reverse-part integral after subtracting the baseline is $w(\sqrt2-1)$, while the allowed remainder is $w\log_2(5/4)$. The inequality fails strictly, since $\sqrt2-1>2/5>\log_2(5/4)$. This restriction concerns the finite-scale assertion. It does not impose (7) on every set serving only the derivative inequality. Paper proof.
