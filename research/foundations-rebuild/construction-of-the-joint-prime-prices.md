# Construction of the joint prime prices

**AP-007.8d · Outstanding, scoped.** From one minimal geometric plane for the blocked order over a number field we construct compatible arithmetic prices at **all** finite places. The plane on the given field can be kept fixed even when constructing the laws over $\overline{\mathbf Q}$. The resulting arithmetic volumes are expectations over actual local prices. Taking an expectation is not asserted to preserve the direct-sum identity itself.

The arithmetic inputs are the finite norm, matrix operations and the height obstruction of [AP-007.8c](a-three-site-height-obstruction-over-the-base-field.md). For the proof of that obstruction the starting plane is purely geometric in its values, but must respect a specified order involving integral maps and dyadic errors. We do not assume the simultaneous adelic comparison. We use the finite-place envelope and separation strategy of [CP110-P §§2–4](../intrinsic-comparison/planar-selection.md#2-a-finite-place-envelope), after [OpenAI's adelic comparison](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L1503-L1760). For the shared labels we give a short construction by triangular evaluation on the balanced grid. It needs neither a formula for the cut ranks of codes nor extensions by roots of unity.

## 1. What is constructed

Use the absolute values, weights $n_v$, coefficient norms $F_v$ and minimal homogeneous blocked plane $H$ of [AP-007.8c §1](a-three-site-height-obstruction-over-the-base-field.md#1-statement) over a number field $K$. Write $W(S)$ for half the perimeter of the convex hull of $S$, equal to length for a segment. Homogeneity in this note refers to spatial dilation. All logs are natural.

**Theorem.** For every finite place $v$ there is a probability law on functions $P$ of all placed tensors over $K$. Throughout its support the following hold.

1. Products add in price, $P(a)=\log|a|_v$ on scalars, and $P(0)=-\infty$.
2. An integral linear map at a site cannot raise the price. Grouping all indices at that site is allowed.
3. For the direct sum with a common summand tag on every site of a finite nonempty set $S$, the price is the soft maximum at width $W(S)$ of the summand prices. This means $w\log\sum_i e^{t_i/w}$ at $w>0$ and the ordinary maximum at zero.

For every nonzero $T$ at positions $y$, put $P_\lambda(T;y)=\lambda P(T;y/\lambda)$ for $\lambda>0$. For every sample in the support,
$$
        P_\lambda(T;y)\le H(T;y)+\lambda\log F_v(T).
$$
The three rules hold for $P_\lambda$ with scalar value $\lambda\log|a|_v$. For every nonzero integral $T$,
$$
  \boxed{\quad \sum_{v\nmid\infty} n_v\,
       \mathbb E_v\lim_{\lambda\downarrow0}
          \frac{H(T;y)-P_\lambda(T;y)}{\lambda}
           \ \le\ \sum_{v\mid\infty} n_v\log F_v(T).\quad}           \tag{1}
$$
Every term is nonnegative. One may replace the limit by any positive scale, chosen separately at each place. The same laws work for every placement, tensor, scale and integral map.

Moreover $H$ extends to a homogeneous geometric plane over $\overline{\mathbf Q}$ with a system of laws on pairs $(v,P)$ over each rational prime $p$, retaining $H$ on $K$. The place marginal on every number field is its local degree distribution. The extension fixes the given geometric price, not a preselected arithmetic law. Formula (1) holds over the closure, with the left side written as a sum over $p$ of the corresponding expectations and the right side evaluated in any field of definition. Thus one may obtain the laws on $K$ by restriction from the start. We do not prescribe a previously chosen arithmetic law on $K$.

## 2. Finite-place optimization

At $v\nmid\infty$ and a fixed finite set $S$ of sites use
$$
\begin{split}
   c_v(A)&=H(A)+\log F_v(A),\\
   r_v(A)&=\inf_{A=\sum_i A_i}
       \operatorname{soft}_{W(S)}(c_v(A_i):i),\\
   p_v(A)&=\lim_{n\to\infty}\frac{r_v(A^n)}n .
\end{split}                                                       \tag{2}
$$
The sums are finite ordinary sums over $K$, in the given format. Omit zero summands. Products of decompositions and the lower bound $\log F_v$ give the limit by subadditivity. Both $r_v,p_v$ lie between $\log F_v$ and $c_v$. In particular $p_v$ is exact on powers.

Equivalently, one can decompose $A^n$ into $e^{o(n)}$ terms with largest $c_v$ at most $np_v(A)+o(n)$, for all sufficiently large $n$. To see this, choose a near-optimal decomposition of one fixed power and expand repeated products by counts of the terms. All products with one count vector are related by simultaneous slot permutations, so have the same $H$ and $F_v$. Grouping a class of size $M$ costs at most $W(S)\log M$ in $H$ and nothing in the finite norm. Thus each grouped cost is at most the soft maximum for the full expansion. There are polynomially many count vectors for the fixed power. Use bounded remainders and a diagonal choice of the fixed powers. Conversely the count costs only $o(n)$ by (2). This description makes $p_v$ independent of unused sites. It is translation invariant and subadditive on arbitrary products.

A local matrix increases $p_v$ by at most the log of its largest entry modulus. Apply it in each copy to every summand, using the ordinary geometric restriction rule and the ultrametric inequality. This holds in the presence of arbitrary extra factors. Extracting a largest coordinate of $B$ gives
$$
   \log F_v(B)\le p_v(AB)-p_v(A)\le p_v(B).                          \tag{3}
$$
Here products group legs at each site. A scalar shifts every term of (2) by its log modulus, giving the left bound after extraction.

**Additive functions on a finite ambient set.** Let $\mathcal P_{v,S}$ consist of functions $P$ on the nonzero tensors on $S$, with $\log F_v\le P\le p_v$, additive on products, monotone under integral maps at each site, and obeying for ordinary sums
$$
               P(A+B)\le \operatorname{soft}_{W(S)}(P(A),P(B)).      \tag{4}
$$
Use $-\infty$ for zero. At present (4) uses the **ambient** width even if the summands occupy fewer sites. This space is compact in the product of the coordinate intervals. For every $A$ it has a point with $P(A)=p_v(A)$.

Here are details of the last assertion. For a finite list $A_1,\ldots,A_s$ define $f(x)=p_v(\prod_i A_i^{x_i})$ at nonnegative integer multiplicities. Power equality, subadditivity and (3) extend it to a convex positively homogeneous Lipschitz function on the nonnegative orthant. The coordinate slopes at interior differentiability points obey the bounds (3). Product equalities and matrix inequalities on listed tensors hold with any extra product, so pass to those derivatives by taking one-sided differences.

If $C=A+B$ is listed with $A,B$, then, writing $[C]$ for its coordinate direction and $h_2$ for binary entropy,
$$
 f(x+t[C])\le
 \max_{0\le u\le1}\{f(x+tu[A]+t(1-u)[B])+t W(S)h_2(u)\}.             \tag{5}
$$
Indeed first take rational multiplicities, scale by a large common multiple and expand by binomial counts. Use $r_v$ on each product before taking limits. Its ordinary sum inequality follows by concatenation of decompositions. The multiplicity loss is at most the displayed entropy charge and the log number of counts is negligible. For clarity, if vectors of integer counts divided by $n$ tend to $z$, their $r_v$ divided by $n$ has upper limit at most $f(z)$. Approximate $z$ from below by rationals strictly smaller in each positive coordinate. Use repeated copies of one fixed common multiple of this approximation with $r_v$ per unit arbitrarily close to its $f$ value. By subadditivity the leftover factors cost at most a fixed constant each, and their upper density tends to zero as the approximation improves. This handles varying maximizing counts in (5). Continuity gives real multiplicities.

At a differentiability point divide the increment in (5) by $t$ and let $t\downarrow0$. The linearization is uniform over the displayed segment. Maximizing the linear part plus entropy gives (4). Take differentiability points approaching the coordinate ray of the tensor to be maximized. Boundedness of slopes and Euler's identity for $f$ force the corresponding slope to tend to $p_v$ of that tensor. For any finite family of required identities include their tensors in the list and take a cluster of the slopes. Compactness gives a point satisfying all requirements and the specified maximum.

## 3. Shared labels at zero cost

For every nonzero integral $T$ and every finite set $\Lambda$ of finite places, [AP-007.8c](a-three-site-height-obstruction-over-the-base-field.md) gives
$$
      \sum_{v\in\Lambda} n_v(H(T)-p_v(T))
               \le h_\infty(T):=\sum_{v\mid\infty} n_v\log F_v(T).   \tag{6}
$$
First include the places above two. If the inequality fails, use the short decompositions of §2 on $T^n$ at those finite places. Put the terms with $H$ below $n(H(T)-2\delta)$ in $Z_v$ and the rest in $E_v$. By the count bound $H(Z_v)\le n(H(T)-\delta)$ for large $n$. Ultrametricity gives $\log F_v(E_v)\le n(p_v(T)-H(T)+3\delta)$. At infinity take $E_v=T^n$, $Z_v=0$. Sufficiently small $\delta>0$ contradicts the height obstruction. Omitted integral losses are nonnegative.

We will need the following stronger version. For every product $D$ of independent common binary labels, with each label on any finite nonempty subset of sites,
$$
      \sum_{v\in\Lambda} n_v(H(TD)-p_v(TD))\le h_\infty(T).          \tag{7}
$$
This includes $T=1$. The crucial point is to prove (7) **before** imposing any direct-sum rule on the local functions.

Consider first one common label $D_0$ with one leg at each site of $V$. When all its indices are copied by a finite set of translations $K'$, it is still a common label, on the sum of the two sets. The increase in its price is exactly $W(K')\log 2$ by Minkowski additivity. Choose one leg $j$ as output and the rest as inputs. Use the [balanced grid of AP-007.7c §2](balanced-contractions-and-adelic-loss.md#2-the-arithmetic-grid) and the [whole-word graph certificate](the-price-of-a-constrained-contraction.md) with no extra input, $c=\log 2$ and $\eta=1$. There are $N=(m+1)^{|V|}$ cells and $M=m^{|V|}$ nodes. Each node $q$ receives leg $i$ from cell $q+\mathbf 1-e_i$. At some power $\nu$ it prescribes the output word as a function of its input words, with an indicator on those inputs. The contracted tensor $B$ satisfies
$$
                        H(B)\ge\nu(N H(D_0)-1).
$$
It is a zero-one tensor. Indeed, given the boundary, solve for the common word in each cell in **decreasing** order of its $j$th coordinate. Its output leg is on the boundary or is prescribed by a node whose inputs come from cells one layer higher. Thus at most one assignment can survive. All indicators take only the values zero and one. The number of boundary bits is $\nu |V|(N-M)$, so
$$
             \log F_w(B)\le\tfrac12\nu |V|(N-M)\log2
                                  \qquad(w\mid\infty).
$$
This proof needs no evaluation of the rank of the resulting boundary tensor.

For several labels take the Cartesian product of their cell sets and a common repetition count divisible by all their powers $\nu$. Denote the resulting total copy count by $L$. Translate each copy of **the entire product** $TD$ by the sum of its cell translations. For each label, hold the other cell coordinates fixed and apply its node maps on the corresponding grid in groups of $\nu$ repetitions. It is the same construction up to common translation, even if some sites coincide. These integral maps on separate factors can all be applied together. Leave the $T$ factors at their translated sites. Call the result $U$. Then
$$
 \begin{split}
      H(U)/L &\ge H(TD)-\sum 1/N,\\
      h_\infty(U)/L &\le h_\infty(T)+\sum\tfrac12 |V|(1-M/N)\log2,\\
      p_v(U)/L &\le p_v(TD).
 \end{split}                                                       \tag{8}
$$
In the first two lines sum over labels with their respective grid parameters, using additivity and translation invariance. The third line follows by §2 because before contraction each **whole** copy has one translation. Separate translations of its different factors would not suffice, since $p_v$ need only be subadditive. Apply (6) to $U$, divide by $L$ and let $m\to\infty$ to obtain (7).

## 4. Obtaining prices with the exact sum rule

On finite sets $S$ of sites and $\Lambda$ of finite places take probability measures on $\prod_{v\in\Lambda}\mathcal P_{v,S}$. For every $(T,D)$ on these sites impose (7) with $\mathbb E_v P$ in place of $p_v$. The resulting simultaneous constraints are feasible. In fact for a finite family take any nonnegative integer linear combination. The product test with these multiplicities has exactly the combined right side, since $h_\infty$ is additive on products. At each $v$ take an additive function attaining $p_v$ on the whole product by §2. Its point mass meets the combined constraint by (7). By rational approximation the minimum of every nonnegative real combination of the excesses is nonpositive. Otherwise there would be a strictly positive minimum for a rational combination by compactness. Separation of the compact convex set of vectors of expected excesses from the closed negative orthant proves feasibility for the finite family. Compactness of probability measures gives all constraints.

Every common binary label now has its full geometric price on the support at every place, by (7) with $T=1$ and nonnegativity. The same holds for any size by comparing powers with binary labels using coordinate inclusions and projections. For a synchronized direct sum on any subset $S'\subset S$, take a large power and split by counts of the summands. One type projects out by integral maps using the tags. A simultaneous reordering according to the word of tags at every site of $S'$ identifies this type with the corresponding product times a common label on $S'$ of multinomial size. The full value lies between the largest such price and that price plus the **ambient** width times the log number of types, by (4). Division by the power gives the exact soft maximum for $W(S')$ by entropy maximization. Zero summands may be discarded, with padding by unused entries. Thus the support consists of actual prices on this finite list.

These prices restrict to smaller sets of sites. The constraints for fewer places hold by nonnegativity. Take the compact limit over finite lists of sites and places, or impose the closed conditions on probability measures on the product of all coordinate intervals. In the latter argument fill any as yet unused coordinates arbitrarily within their intervals. Every finite subsystem holds by the construction. All support conditions are closed and hold everywhere on the support by the Radon property. This avoids any countable intersection requirement for the sites. Taking marginals gives the laws over $K$.

By [AP-007.7d §2](integral-contractions-in-euclidean-space.md#2-uniqueness-inside-a-finite-list), $P(T;y)$ is jointly convex in the positions. Transport by wires gives continuity. For $t>0$ the difference
$$
                            tH(T;y)-P(T;ty)
$$
is nondecreasing. Indeed the secant slopes of $P(T;ty)$ are at most $H(T;y)$ by convexity and the upper bound $tH(T;y)+\log F_v(T)$ for arbitrarily large $t$. Substitution $t=1/\lambda$ gives the normalized loss in (1). For integral $T$ the loss is nonnegative. Apply the expected version of (6) at $ty$, then monotone convergence and exhaustion of the finite places. This proves (1) with the stated simultaneous scaling.

## 5. Preserving the starting geometry in field extensions

The following descent for the blocked order lets us keep the specified $H$ throughout. Let $L/K$ be a finite extension and let $X,Y$ be defined over $K$. Then
$$
             X\preceq_b Y\ \text{over }L
                        \quad\Longleftrightarrow\quad
             X\preceq_b Y\ \text{over }K.                          \tag{9}
$$
The forward implication needs some care because a projection of the product must continue to respect the seeds.

Use integral representatives over $K$. There is an $\mathcal O_K$-linear projection $\pi:\mathcal O_L\to\mathcal O_K$ fixing $1$. Indeed the quotient by $\mathcal O_K$ is torsion-free since $K\cap\mathcal O_L=\mathcal O_K$, and finite torsion-free modules over a Dedekind domain are projective. Also choose a finite integral family $u_i\in\mathcal O_L$ and $\mathcal O_K$-linear forms $\ell_i$ to $\mathcal O_K$ such that $z=\sum_{i=1}^r u_i\ell_i(z)$. This follows by splitting a surjection from a finite free module onto $\mathcal O_L$. A free relative basis need not exist.

Take a comparison over $L$ with a margin in precision and rate. Applying $\pi$ coefficientwise fixes the target and preserves the high error divisibility. At each archimedean place its operator norm on the product of the extensions is bounded by a fixed constant. Thus the low error is still small enough. In each term first coarsen its blocks into chunks of length in $[d,3d]$ with $d$ large compared with the given block bound. For each of the $s$ sites and each chunk expand its product matrix in the $u_i$ with integral matrices over $K$. Pull all $u_i$ out before applying $\pi$ to the product with the exterior scalar. The resulting scalars are in $\mathcal O_K[1/2]$, with the same denominator bound and at most exponential sizes. This costs at most $r^{sn/d}$ terms per initial product. Choose $d$ so large that the rate fits the margin. The finite map list and the seed property are preserved. This proves descent. Ascent is immediate.

It follows that **every** blocked point over $K$ on a finite list extends to a blocked point over $L$. In fact the restrictions of the latter points form a compact subset of the former spectrum. If a point were outside, separate it from that subset by a continuous function, and approximate by a scaled difference of log evaluations on tensors over $K$, as in [AP-007.8c §4](a-three-site-height-obstruction-over-the-base-field.md#4-a-single-separating-comparison-on-three-sites). The resulting strict comparison over $L$ would descend by (9) and contradict the designated point. We use both directions of the spectral characterization in AP-007.8c §2 here.

Take unions of finite lists and apply compactness to obtain a plane over $L$ extending the prescribed one. Wires and scales are already fixed over $K$. A priori this extension may lack homogeneity. Shrink the positions by $t\downarrow0$ and divide prices by $t$. Convexity from the coincident configuration gives the homogeneous limit and leaves the restriction to $K$ unchanged. Choose a minimal homogeneous extension within this fiber. It is minimal among **all** homogeneous blocked planes over $L$, since a smaller one would restrict to a smaller one over $K$ or belong to the same fiber.

Take a nested exhaustion of $\overline{\mathbf Q}$ starting at $K$. At each step extend the minimal geometry in this manner. Its union is a single homogeneous geometry. At each level construct the finite-place laws by §§2–4 and mix them over each $p$ with weights $n_v$. Pass to a common subnet in the product over rational primes of the compact spaces of Radon probability measures on the place and tensor-price coordinates. This is a joint limiting choice of laws, not an independence or Galois-invariance assertion. More explicitly, the possible places on every finite field over $p$ form a finite discrete space, and the local degree formula gives consistent marginals on restriction. On any nonzero tensor the lower and upper bounds in §2 range over a bounded interval already on its field of definition. Missing early coordinates can be filled arbitrarily within enlarged compact bounds. All finite price rules are eventually closed constraints there, including the condition on an integral map since its integrality depends on a finite place coordinate. Each holds on the support of the limiting measure. For the expected inequality first use finite prime sums at fixed positions, where the geometric values are eventually constant. Then apply the scaling argument of §4. This proves the theorem over the closure while preserving the original $H$.

**Scope.** These are paper proofs. The theorem supplies the geometric and finite-place system of [simultaneous comparison](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L239), including the scaling on one law per prime. The geometric existence input is explicit in [AP-007.8c §2](a-three-site-height-obstruction-over-the-base-field.md#2-precisely-which-order-is-used). Using OpenAI's modular plane there gives actual laws. No independent proof of existence of the initial blocked plane is claimed here. The construction uses compactness and limits and gives no finite convergence rate.

**Provenance and audit.** [Persistent's original proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/73fb2e29f09461b95089e3e0a107eb135a63c14f/research/foundations-rebuild/construction-of-the-joint-prime-prices.md). The audit checked the compact support rules, degree-weighted prime sampling, and descent under extensions without a relative integral basis. Unequal residue degrees require the degree weights. For example, with \(\theta^3-\theta-1=0\), the prime \(5\) has degrees \(1,2\), and \(\theta-2\) has norm \(-5\) and vanishes only at the degree-one place. The expected log absolute value over \(5\) is \(-\log(5)/3\); uniform sampling instead gives \(-\log(5)/2\) and fails the scalar height bound. The split in §5 cannot be replaced by normalized trace: in \(\mathbb Q(\sqrt5)\) the integral element \((1+\sqrt5)/2\) has normalized trace \(1/2\).
