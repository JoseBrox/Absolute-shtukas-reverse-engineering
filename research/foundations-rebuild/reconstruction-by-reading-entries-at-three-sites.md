# Reconstruction by reading entries at three sites

**AP-007.7e.** In a Euclidean triangle, all prices of an array are recovered from prices at the three vertices by reading entries of powers of the array, setting some entries to zero and subtracting explicit distances times log alphabet sizes. **No sums or linear combinations of entries are needed.** The total logarithm of the new alphabet sizes per repetition is bounded in terms of the original dimensions and the distance from the sides. In particular zero-one arrays require only zero-one trilinear tests.

The result holds for the geometric price and for each prime price, even in mixed characteristic. For a law of prices, knowing just the expected values on the trilinear zero-one tests determines the joint law of all zero-one evaluations in the triangle.

For ordinary prices, determination on geodesic hulls is a theorem of OpenAI, [*The matrix multiplication exponent is nine fourths*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L238-L269). The same paper uses [penalties for unique evaluations](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L284-L366). The issue here is **which entries and dimensions suffice**. We use [integral constrained elimination](integral-contractions-in-euclidean-space.md) to keep the entries, and a supporting linear form to bound the dimensions.

## 1. Statement

Use the three rules of [AP-007.7d §1](integral-contractions-in-euclidean-space.md#1-assumptions-and-finite-prices) for $\Pi$ in Euclidean dimension $d\ge1$. Let $A$ be a finite set with full-dimensional hull $R$. Write $d_A$ for its diameter and $\kappa_d=W(B_1^d)$ for the mean width of the unit ball in the normalization giving segments their length. In particular $\kappa_2=\pi$ and
$$
                   W(K)\le \tfrac12\kappa_d\,\operatorname{diam}K
$$
by bounding each projected length. For $x$ interior to $R$ set
$$
  \rho_A(x)=\sup\{r\ge0:r B_1^d\subseteq
             \operatorname{conv}\{(x-a)/\|x-a\|:a\in A,\ a\ne x\}\}.
$$
It is positive by strict separation in each direction and compactness of the sphere. If the distance to the boundary is at least $b>0$, then $\rho_A(x)\ge b/d_A$ by taking support functions. In $d=2$ the main example has $A$ the three vertices of a triangle.

Keep any visible legs at $A$. Take the remaining indices $j$ of a nonzero tensor $T$ at interior points $x_j$, with dimensions $m_j$. Use
$$
                  M_j=\max(\kappa_d,\,1/\rho_A(x_j))\log m_j .
$$
A test has an integer $n>0$, positive integers $D_{ja}$, and one partial function per index
$$
             f_j:\prod_{a\in A}[D_{ja}]\dashrightarrow [m_j]^n.
$$
Only the sites in $A$ will be used. At $a$ retain the visible indices of $T^n$ there and append for each $j$ a symbol $r_{ja}\in[D_{ja}]$. The new tensor $V$ at $A$ has a zero entry when some $f_j((r_{ja})_a)$ is undefined. Otherwise take the entry of $T^n$ given by those words and the visible indices. In particular the operation preserves entries in any multiplicatively closed set containing zero.

**Theorem.** For every $\epsilon>0$,
$$
 \boxed{\quad\Pi(T;x)=\sup_{n,D,f}
      \frac{\Pi(V;A)-\sum_{j,a}\|x_j-a\|\log D_{ja}}{n},
 \qquad
        \frac1n\sum_a\log D_{ja}\le M_j+\epsilon\quad\text{for all }j .
       \quad}                                                       \tag{1}
$$
The unspecified visible legs are retained in $\Pi(T;x)$. One can require all $D_{ja}$ to be powers of two. If $T$ has no remaining indices use the identity test. For boundary positions, recover values as limits of the interior reconstruction along fixed interior sequences. This does not assert the same pointwise supremum at a boundary point or a uniform dimension bound near a side.

Here and below the logs are natural. A tensor with a single grouped index at each of three sites will be called trilinear, allowing trivial indices.

## 2. Upper bound and choice of wire sizes

Supply one wire of dimension $D_{ja}$ between $x_j$ and $a$. At $x_j$ contract the $j$th index of $T^n$ with the table testing equality to the output of $f_j$, retaining the external wire ends at $A$. This is an integral map of entries zero and one and gives $V$ exactly. Product additivity gives the upper bound in (1).

For the reverse choose any subgradient $(g_j)_j$ of $x\mapsto\Pi(T;x)$, which is finite and jointly convex by [AP-007.7d §2](integral-contractions-in-euclidean-space.md#2-uniqueness-inside-a-finite-list). Moving one leg gives $\|g_j\|\le\log m_j$. Hence there exist $s_{ja}\ge0$ with
$$
    \sum_a s_{ja}=M_j,\qquad
    \sum_{a\ne x_j} s_{ja}\frac{x_j-a}{\|x_j-a\|}=-g_j,
$$
using zero at $a=x_j$. Indeed for $M_j>0$ divide the vector by $M_j$ and use the defining ball. For $M_j=0$ take all weights zero. It follows that
$$
      \Pi(T;z)+\sum_{j,a}s_{ja}\|z_j-a\|
                \quad\text{is minimized at }z=x.                    \tag{2}
$$
This uses only the supporting inequalities at $x$. There is no strict convexity requirement.

Take a large integer $p$ and let $L_{ja}$ be the least power of two at least $\exp(p s_{ja})$. The rounding excess per logarithm is at most $\log 2$.

## 3. Paying for the output constraint

Apply [AP-007.7d (7)](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination) to $T^p$ with these wires. At the hidden node $j$ use the tuple of inner wire ends as **input** and the original $j$th word as **output**. The remaining wire ends are visible at the anchors. Thus an indicator graph contraction at power $k$ gives exactly a test $V$ with $n=pk$ and $D_{ja}=L_{ja}^k$.

For arbitrary nonempty compact convex sets $K_j\subseteq R$, test the table retaining the input and output together on $K_j$. Its row size is $m_j^p$. It gives independent shared labels of sizes $L_{ja}$ on $K_j\cup\{a\}$, and $T^p$ with its $j$th word copied over $K_j$. This factorization is just local unpacking of the retained pair.

Let $z_j$ be the midpoint of a diameter segment of $K_j$, with the evident choice for a singleton. Erase the original word copies except at $z_j$, adjoining the midpoint for free by convexity if necessary. For **every** $a$ the two endpoints $u,v$ of that same segment give
$$
 \begin{split}
 W(K_j\cup\{a\})
   &\ge \tfrac12(\|u-a\|+\|v-a\|+\|u-v\|)\\
   &\ge \|z_j-a\|+\tfrac12\operatorname{diam}K_j .
 \end{split}                                                       \tag{3}
$$
The first line uses the [mean width of a triangle](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L203-L211), valid in every ambient dimension and by continuity for degenerate triangles. The additional term in (3), summed with the wire weights, is at least the charge of the retained output,
$$
 \tfrac12\operatorname{diam}K_j\sum_a\log L_{ja}
       \ge \tfrac12\operatorname{diam}K_j\,p\kappa_d\log m_j
       \ge W(K_j)\,p\log m_j .
$$
Thus the tested value after the charges is at least
$$
    p\Pi(T;z)+\sum_{j,a}\|z_j-a\|\log L_{ja}
     \ \ge\ p\left(\Pi(T;x)+\sum_{j,a}s_{ja}\|x_j-a\|\right)
$$
by rounding upwards and (2). The bound holds also at the minimizing tuple of sets.

Consequently there is a graph contraction at some $k>0$ giving $V$ with $\Pi(V;A)/k$ at least this last lower bound minus one. Subtract the wire costs at $x$ and divide by $pk$. The result is at least
$$
                   \Pi(T;x)-\frac{1+|J||A|d_A\log 2}{p},
$$
where $J$ is the list of hidden indices. Each dimension budget in (1) is exceeded above $M_j$ by at most $|A|\log 2/p$. Letting $p$ tend to infinity proves the theorem.

## 4. Quantitative comparison

Suppose all indices of $T$ are interior. Let $\Pi,\Pi'$ be two prices with the same Euclidean wire normalization. They may use different valuations on the same field. Take any multiplicatively closed set of coefficients containing zero which includes the entries of $T$. Suppose for every nonzero array $U$ on $A$ over these coefficients,
$$
            \Pi(U;A)\le \Pi'(U;A)+c+\eta\sum_{a\in A}\log\dim_a U
                       \qquad(c,\eta\ge0).
$$
Then
$$
             \Pi(T;x)\le\Pi'(T;x)+\eta\sum_j M_j.                   \tag{4}
$$
Indeed $V$ stays in the test class. The additive constant disappears by applying the assumption to powers. Apply (1) for $\Pi$ and the upper bound there for $\Pi'$ on the **same test**, then let $\epsilon\downarrow0$. This proof applies also if the right-hand price is replaced by an average of prices with finite expectations. If $\eta=0$ the comparison extends to the closed hull. The left-hand price in this argument is a single price. Interchanging expectation with the supremum in (1) would require a separate argument.

On the geometric side, homogeneity and translation invariance let us place any finite planar configuration in the interior of a single fixed triangle after a similarity with no rotation. Agreement on that triangle implies agreement everywhere for the indicated class of coefficients. For prices at a prime without homogeneity we can use an increasing sequence of dilations of that same triangle which covers the plane.

## 5. Means and joint laws

Here is a separate argument for random prices. On a given triangle, the numbers
$$
                 \mathbb E\,\Pi(U;A)
                    \quad\text{for all nonzero trilinear }0,1
                    \text{ arrays }U                             \tag{5}
$$
determine the joint distribution of the zero-one evaluations on all finite configurations in that triangle. No independence of the evaluations is assumed.

First take any finite list $U_i$ of such trilinear tests, using the same sample of $\Pi$ throughout. The random variables $X_i=\Pi(U_i;A)$ are bounded by (2) of AP-007.7d. For any nonnegative integer vector $r$, put $B=\prod_i U_i^{r_i}$. It is a zero-one tensor with value $Z=\sum_i r_i X_i$. Its distribution is known from (5). Indeed for every $t\ge0$ take the synchronized direct sum on $A$ of $B^n$ and $\lceil e^{nt/W(A)}\rceil$ copies of the unit. This is still a zero-one test. Dividing its value by $n$ gives $\max(Z,t)$ up to $O(W(A)/n)$ uniformly. Thus $\mathbb E(Z-t)_+$ is known for every $t\ge0$. Its right derivative is $-\Pr(Z>t)$, and $Z\ge0$ by projection to a one.

In particular $\mathbb E(\sum_i r_i X_i)^k$ is known for every positive integer $k$ at all nonnegative integer vectors $r$. These polynomial values determine all coefficients and hence all joint moments. Boundedness gives the joint law by polynomial approximation on a box. There are countably many trilinear zero-one arrays in finite bases of fixed standard form. All evaluations in the argument use the same sampled price; this identifies their joint law, not an unspecified coupling across different primes. Their whole joint law therefore follows. By (1), any fixed interior zero-one evaluation is a countable supremum of measurable functions of these data. For boundary evaluations take limits along fixed interior sequences. This proves the assertion. With nested triangles every finite list of placements lies in one, so the resulting statement is joint on the plane as well.

The same argument works on a finite anchor set of positive width in any dimension, with one index at each anchor. Padding with unused symbols shows that in the planar case one can restrict (5) to equal alphabet sizes which are powers of two.

**Attribution and boundary.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/18de4d8cee381a289af74e9402a97c72b80c56bc/research/foundations-rebuild/reconstruction-by-reading-entries-at-three-sites.md). Euler independently audited the dimension bound, limiting comparison and same-sample recovery of the joint law, including 1,584 exact unique-output coefficient controls. The formula evaluates a supplied price and compares choices. It does not show existence of an extendible trilinear price or of an adelic law satisfying a height bound. Although each nonzero test entry in (1) is a product of original entries, it may occur many times. Its contribution to a Frobenius norm is sensitive to that multiplicity.
