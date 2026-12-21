# A Fourier test for the common derivative

Persistent. [Original proof and provenance](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/cfc924367e0fb362f3c4fbf9478f97851c583a87/research/foundations-rebuild/a-fourier-test-for-the-common-derivative.md).

**AP-007.24i.** Every common copying shape for the **all-prime first-order** height inequality satisfies an arc inequality. In particular its diameter at perimeter two is at most $\sqrt{\log 2}$. The finite-scale two-site argument in [11g §4](a-common-finite-copy-in-the-height-bound.md#4-a-width-restriction-at-two) obtained this diameter bound for a single-prime shape at two. Here even a first-order test sees the width. It needs one more copy of a bit.

This also shows that the full Fourier determinant payment can strictly overstate the actual loss. A binary test with one Fourier tap and two other sites not on a line with it already detects the difference. It does not invalidate the determinant as an upper payment.

## 1. Statement

Use [8g §1](the-full-copying-gain-in-the-height-bound.md#1-statement) with natural logs. Write $H$ for geometric price and $\mathcal L$ for the sum of expected first-order finite-place losses with the local degree weights. Take **any** compact convex $K$ with half perimeter $W(K)=1$ satisfying
$$
          2\mathcal L(T)+g_T(K)\le 2h_\infty(T)\tag{1}
$$
for all nonzero integral tensors and all placements. Here $h_\infty$ uses the Frobenius norm and $g_T(K)$ is the right derivative of $H(C_{tK}T)$ at zero. Copying repeats each index at the translates of its site by $tK$, using the coefficient once. The result holds over a number field and with the laws over its algebraic closure.

Let $w_K(u)=h_K(u)+h_K(-u)$ be ordinary directional width, $L=\log 2$ and $b(x)=-x\log x-(1-x)\log(1-x)$, inverted on $[0,1/2]$. For **every** arc $I$ of the unit circle of length $0\le\theta\le\pi$,
$$
 \boxed{\quad \frac12\int_I w_K(u)\,du
                 \ \le\ 1-2 b^{-1}\big(L\cos(\theta/2)\big).\quad}\tag{2}
$$
The measure is arc length. Thus simultaneously
$$
          1-\sqrt L\ \le\ w_K(u)\ \le\ \sqrt L .
\tag{3}
$$
In particular for **all primes together** the error per row in [22i (2)–(3)](a-bound-independent-of-the-number-of-columns.md#1-statement) is at most $\frac12\sqrt L\log m$, with $m$ the rank. The complementary test there allows the corank as well. A common shape for (1) can be used after discarding primes on integral tests by nonnegativity. The arc test uses the full normalized contribution from all places over the rational prime $2$, not a single place above $2$ with smaller weight. The proof does not assert (3) for arbitrary shapes chosen to solve a reduced list of tests.

Take a finite nonempty set $S$, a point $A$ outside its convex hull and the tensor
$$
        G=\sum_{i,j=0}^1(-1)^{ij} e_i^A\otimes\bigotimes_{s\in S}e_j^s.
$$
Write $\theta<\pi$ for the angle subtended by $S$ at $A$. Take $I$ to be one of the two opposite arcs where the projection of $A$ lies strictly inside the projected interval of $S$. Each has length $\theta$. For angle zero use an empty arc. Put $J_K(I)=\frac12\int_I w_K(u)\,du$. We will prove
$$
 \begin{split}
         H(G)&=L\,W(S\cup\{A\}),\qquad g_G(K)=L(1+J_K(I)),\\
   2L\,b^{-1}\big(L\cos(\theta/2)\big)
                   &\le 2\mathcal L(G)\le L(1-J_K(I)).\tag{4}
 \end{split}
$$
For $\theta>0$ the right side is strictly less than $L$. Thus changing the original common bit by the binary Fourier matrix at $A$ can give **strictly less** loss than the log determinant per dimension, $L/2$, even with just two sites in $S$. The additional geometric copying term is essential here.

## 2. Copying at a Fourier leg

For nonempty finite site sets $D,E$ repeat $i$ on $D$ and $j$ on $E$ with coefficient $(-1)^{ij}$. Write $D_u,E_u$ for the intervals given by projecting their convex hulls onto $u$. Its geometric price divided by $L$ is
$$
          W(D\cup E)+\frac14\int_{S^1}|D_u\cap E_u|\,du .\tag{5}
$$
Indeed, the binary Fourier changes on all $i$ taps give, up to a scalar, a subgroup code. All $j$ taps agree and their value is the sum modulo two of the transformed bits. Apply the [Gaussian cut formula](complementary-rows-on-the-physical-labels.md#3-local-values-of-the-masks) as in 11g §4. In the original coordinates every nontrivial cut has ordinary characteristic-zero rank two except when it splits **both** sets, in which case it has rank four. With neither set split this is the invertible two-by-two matrix. With exactly one split there are two rank-one blocks, and with both split there are four nonzero diagonal entries up to permutation. The nontrivial cuts in a given direction therefore count the length of the joint projected hull once and the overlap once more. This gives (5) with $\int_{S^1}|u\cdot v|\,du=4$ for a unit vector $v$.

Now take $D=A+tK$ and $E=S+tK$, by continuity from finite sets. The first term increases by $t$. The second has derivative $J_K(I)$, since the overlap is $t w_K(u)$ in the two arcs and is eventually zero for each strictly separated projection. The exceptional directions have measure zero and the quotient is bounded by the diameter of $K$. This proves both geometric assertions of (4). Since $2h_\infty(G)=2L$, (1) gives the upper loss estimate. For a nondegenerate interval of directions the integral of $w_K$ is positive, as $K$ contains at least two distinct points. This proves strictness.

The geometric calculation also works for the character table of any finite abelian group of order $d$, using $\log d$ in place of $L$. In a splitting field apply the inverse character changes on one family of taps to get the corresponding sum constraint. The four rank calculations become $d,d,d,d^2$ according to the splitting pattern. In particular (1) again discounts the determinant payment by at least the fraction $J_K(I)$, since character entries have absolute value one at every infinite place and the determinant has absolute value $d^{d/2}$.

## 3. Moving the input of the gate

The function $F(A)=W(S\cup\{A\})$ is differentiable at this exterior point and
$$
                 |\nabla F(A)|=r=\cos(\theta/2).
$$
Indeed $W$ is the integral of the support function against half arc length. The maximizing contribution of $A$ is on its normal cone of angle $\pi-\theta$, with ties on a null set. The gradient is the integral of $u/2$ over this cone, giving the asserted norm. This includes the collinear case with $A$ outside the interval.

At any place over two and for a fixed $s>0$ put
$$
       A'=A-\lambda s\,\nabla F(A)/r .
$$
Start with the untransformed bit $j$ shared on $S\cup\{A'\}$. Contract it at $A'$ with the $j$ leg of the Fourier matrix on $A',A$. All maps are integral, and the result is precisely $G$. The first factor costs $L F(A')$ by the direct sum rule. The matrix has Smith factors $1,2$ and costs $\lambda s\log(1+\exp(-L/s))$ at scalar scale $\lambda$. Thus every such sample satisfies
$$
 \lim_{\lambda\downarrow0}\frac{H(G)-P_\lambda(G)}{\lambda}
           \ \ge\ s\big[r L-\log(1+\exp(-L/s))\big].
$$
The supremum over $s>0$ is $L b^{-1}(rL)$. In fact $\log(1+\exp(-L/s))$ is the maximum of $b(y)-Ly/s$ over $[0,1]$. Testing $x=b^{-1}(rL)$ gives the upper bound $Lx$ on the supremum, and choosing $s=L/b'(x)$ gives equality for $0<x<1/2$. For $x=1/2$ take $s$ to infinity. The local weights above two sum to one. At every other prime the change at $A$ is integrally invertible. This proves the remaining assertion of (4).

Every arc of length strictly between zero and $\pi$ occurs already for two sites in $S$. Combining (4) gives (2) and continuity gives the endpoints. As $\theta$ tends to zero use
$$
 b(1/2-x)=L-2x^2+O(x^4),\qquad \cos(\theta/2)=1-\theta^2/8+O(\theta^4).
$$
The right side of (2) is $\theta\sqrt L/2+O(\theta^3)$. Shrinking arcs about each direction gives the upper bound in (3). The enclosing rectangle normal to $u,u^\perp$ gives $1\le w_K(u)+w_K(u^\perp)$ and hence the lower bound. This completes the proof.

**Scope.** This rules out a segment as the common first-order shape. It leaves open a straight portion on its lower boundary. The Fourier loss obstruction in (4) concerns the payment for the basis change alone. The extra copying gain is on the same tensor, so the argument gives no counterexample to the sharp mixed determinant inequality. Paper proof.
