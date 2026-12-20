# The full copying gain in the height bound

**AP-007.8g · Outstanding, scoped.** The **entire** geometric increase per unit width from copying labels is deductible from the log squared norm in the arithmetic bound. This holds for arbitrary tensors, with any dependence between their labels. Moreover one can use the derivative at a **single common shape for all tensors**.

The extra tensor in the proof is just
$$
                          U=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$
Its two labels together have four choices, every fixed entry has norm one, and its arithmetic loss is exactly half the log of two. This allows us to use a copying gain of the original tensor without having to read any of its labels in the slice argument. The optimization over functions of words in [AP-007.8f](arithmetic-loss-from-separate-labels.md) is unnecessary for the resulting arithmetic inequality.

## 1. Statement

Use [AP-007.8d](construction-of-the-joint-prime-prices.md) and [AP-007.8e](signed-contractions-and-the-starting-volumes.md) over a number field or over $\overline{\mathbf Q}$. Write $H$ for the homogeneous geometric price and
$$
 \mathcal L(T)=\sum_{v\nmid\infty} n_v\,\mathbb E_v
                 \lim_{\lambda\downarrow0}\frac{H(T)-P_\lambda(T)}{\lambda},
 \qquad h_\infty(T)=\sum_{v\mid\infty}n_v\log\|T\|_{{\rm F},v}.
$$
Over the closure use the corresponding place distributions. Both functions are additive on products. Use natural logs.

Let $T$ be nonzero and integral. For a finite nonempty set $K$ repeat each index at all translates by $K$, retaining the coefficient just once. Denote the result by $C_KT$. Extend $H(C_KT)$ to compact convex $K$ by continuity. Write $W$ for half perimeter, normalized as length on segments. Put
$$
       g_T(K)=\lim_{t\downarrow0}
                 \frac{H(C_{tK}T)-H(T)}{t}.
$$

**Theorem.** If $H(C_KT)\ge H(T)+cW(K)$ for every finite $K$, then
$$
             \boxed{\quad 2\mathcal L(T)+c\le 2 h_\infty(T).\quad}    \tag{1}
$$
In fact there exists a compact convex $K_*$ of width one, the same for every tensor, every choice of sites and every grouping into legs, such that
$$
                     2\mathcal L(T)+g_T(K_*)\le 2 h_\infty(T).      \tag{2}
$$
The best $c$ allowed by the hypothesis in (1) is $\min_{W(K)=1}g_T(K)$. Each inequality also holds for finite prime sets and individual positive scales by monotonicity of the normalized losses. The shape can be chosen for the whole field on which the laws are given. It may depend on the system of prices.

## 2. The binary calculation

Place the two indices of $U$ at distinct points $x,y$ of distance $l$. Over the integers it is equivalent under unimodular operations to $\operatorname{diag}(1,2)$. The two-site direct-sum rule gives
$$
 H(U)=l\log 2,\qquad P_\lambda(U)=l\log(1+|2|_v^{\lambda/l}).
$$
Consequently
$$
        \lim_{\lambda\downarrow0}
             \frac{H(U)-P_\lambda(U)}{\lambda}=-\tfrac12\log|2|_v,
                 \qquad 2\mathcal L(U)=\log2 .                    \tag{3}
$$
This uses the local degree weights and \(|p|_v=p^{-1}\), including at ramified places. The cancellation in §3 is carried out on the full finite-place sum. The version for a finite set of places, even a set omitting the places over two, then follows by discarding nonnegative losses. Also $h_\infty(U)=\log2$.

We claim that
$$
                       H(C_KU)\ge H(U)+W(K)\log2 .                 \tag{4}
$$
Here are details allowing the signs in this matrix. Translate $K$ to contain zero. Start with the two indices, adding new taps of either of their bits one at a time. If $S$ is the current set of sites and $b$ a new point for a tap of bit $i$, the increase is at least
$$
                   \big(W(S\cup\{b\})-W(S)\big)\log2 .
$$
This is the signed binary case of the [transitive tap proof](copying-from-the-hub-derivative.md#2-a-lower-bound-for-adding-a-transitive-tap). We give the short argument to check the sign explicitly.

Write $j$ for the other bit. Add an independent bit $z$ shared over $S$ and at $b$ record $i+z$ modulo two. At every old site with an $i$ tap one can rename $i$ by $i+z$, and at **one** old site with a $j$ tap multiply by $(-1)^{zj}$. Since the original coefficient is $(-1)^{ij}$ these changes identify the mixed construction with the desired new tap times the independent label on $S$. They are invertible integral maps.

For the comparison, choose an old $i$ site $a$ and include one extra $i$ tap at $a+\epsilon(b-a)$, $0<\epsilon<1$. Translate all the old bit taps including this extra tap by $t(b-a)$, leaving the independent $z$ copies and the mixed tap fixed. The resulting price is convex in $t$. For $1-\epsilon\le t\le1$ the bit $i$ can be copied to $b$ for free on the intervening segment. The mixed tap and a copy of $z$ there are then interchangeable. Thus on this interval the price is the constant value of the enlarged original tensor plus $W(S\cup\{b\})\log2$. Its value at zero is at least that constant. Removing the extra tap at zero costs at most $\epsilon\|b-a\|\log2$ by transport. The enlarged original price was at least the original by erasure. Letting $\epsilon$ decrease to zero proves the increase claimed above. This argument also allows coincident sites.

Sum the increases. The final hull is $[x,y]+\operatorname{conv}K$ and $W$ is Minkowski additive, proving (4).

## 3. Deducting the full amount

Choose an integer $r\ge1$ with $r\log 2\ge c$. Form $T U^r$ using independent labels, with the auxiliary pair away from the original sites. Copying commutes with this product, up to placement of identical copies at coincident sites. Thus the product has copying constant at least $c+r\log2$ by (4).

Use the [signed slice bound, AP-007.8e (2)](signed-contractions-and-the-starting-volumes.md#2-a-slice-inequality-over-the-base-field) on this product. Fix both auxiliary indices of each copy of $U$. The alphabet size is $4^r$. Every such slice is $T$ up to sign. Using (3) gives
$$
 \begin{split}
       2\mathcal L(T)+r\log 2
          &\le 2h_\infty(T)+(2r\log2-c-r\log2)_+\\
          &= 2h_\infty(T)+r\log2-c .
 \end{split}
$$
Cancellation proves (1). The argument works in every field of definition of the given tensor, or on the restriction of the full laws to that field. In the latter case the geometric and arithmetic rules needed in AP-007.8e still hold, even if the restricted geometry was not selected by a new minimization on that subfield.

In particular, for any choice of whole original indices of product alphabet size $a$ and maximum slice norm $b_v$, the right side for $2\mathcal L(T)$ is bounded above by
$$
                     2\sum_{v\mid\infty} n_v\log b_v+\log a-c .
$$
There is **no positive part** on the last difference. Indeed $\|T\|_{{\rm F},v}^2\le a b_v^2$. Both this consequence and (1) hold without symmetry assumptions on \(T\).

The improvement over the best separate-word deduction can be strict. For \(T=\operatorname{diag}(1,M)\) on two separated sites over \(\mathbf Q\), \(M\) an integer with \(M>1\), one has \(c=\log2\) and \(2h_\infty(T)=\log(1+M^2)\). The largest atom of the joint squared-entry distribution is \(M^2/(1+M^2)\); the AP-007.8f program can subtract only \(\log(1+M^{-2})\), attained by assigning all the rate to one label. It gives \(2\mathcal L(T)\le2\log M\). This theorem instead gives \(2\mathcal L(T)\le\log((1+M^2)/2)\), strictly smaller. The actual value here is \(\log M\), so the new bound is not asserted optimal.

## 4. A common shape

We include the compactness argument, since the optimizing shape for a single tensor need not have been chosen consistently. On nonempty compact convex sets the function $K\mapsto H(C_KT)$ is translation invariant and convex for Minkowski combinations. On finite lists use the product list of two sets, with duplicates at each endpoint, and joint convexity of the positions. Only the convex hull matters by free copying on segments. For continuity the [ordinary tap bound](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination) gives
$$
    H(C_KT)-H(C_LT)
           \le (W(\operatorname{conv}(K\cup L))-W(L))
                                  \sum_i\log |A_i|
$$
by adding all copies at $K$ before erasing those at $L$, with $A_i$ the leg alphabets. Interchange $K,L$ to bound the absolute difference by $\pi$ times the Hausdorff distance times the displayed log sum. This proves the continuous extension.

Since the value at a point is $H(T)$ and erasure gives a lower bound of $H(T)$, the right derivative $g_T$ exists, is finite, is nonnegative, and is bounded above by every positive secant slope along that dilation. It is convex for Minkowski combinations and positively homogeneous. The same Lipschitz bound holds by dividing the estimate for $tK,tL$ by $t$. It is additive in $T$ under products, since the copies can be regrouped at coincident sites. Consider the compact convex family
$$
             \mathcal K=\{K:\ K\text{ compact convex},\
                                   0\in K,\ W(K)=1\}.
$$
Indeed diameter is at most width, and one can use the uniform topology on support functions of sets contained in the closed unit disk. These functions are uniformly bounded and equicontinuous, and limits remain support functions of compact convex sets. Width is linear on this family. The secant assertion and finite approximation show that $\min_{\mathcal K}g_T$ is exactly the largest admissible $c$.

Set $d(T)=2h_\infty(T)-2\mathcal L(T)$. For any finite family of tests $T_i$ and nonnegative integers $m_i$, applying (1) to $\prod_i T_i^{m_i}$ gives
$$
               \min_{K\in\mathcal K}\sum_i m_i(g_{T_i}(K)-d(T_i))
                                                               \le0 .
$$
This holds for nonnegative real weights by division and uniform approximation. The upper closure of the vectors with coordinates $g_{T_i}(K)-d(T_i)$ is closed by compactness, and convex by Minkowski convexity. If it missed zero, strict separation would give nonnegative weights with a positive minimum, a contradiction. Thus there is a simultaneous admissible shape for every finite family. It need not minimize any one derivative separately. Intersect the resulting closed sets in $\mathcal K$ to obtain $K_*$ as in (2).

**Sharp cases.** For a label of size $a$ on any nonempty set of sites the loss vanishes, $2h_\infty=\log a$ and $g_T(K)=\log a$ on $\mathcal K$. For $U$ the nonzero loss in (3) gives $d(U)=\log2$. Thus (2) forces equality in the derivative of (4) at $K_*$ for **all** separated pairs simultaneously. The same conclusion holds on products of these examples.

**Scope.** This proof uses only the geometric rules and the simultaneous height inequality through the slice argument. It does not construct an initial plane or assert uniqueness of $K_*$. The result controls the whole arithmetic loss by the actual response to copying. All assertions are paper proofs.

**Provenance and audit.** [Persistent's original proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/aa4da3b25bff0e4370db394661c7647a64c960a4/research/foundations-rebuild/the-full-copying-gain-in-the-height-bound.md). Euler independently checked the signed relabeling, full-place normalization and cancellation, and the compact simultaneous-shape argument. It strengthens the proved bound while starting from the same supplied geometry.
