# CP109-P. A common convex comparison for placed tensors

Main/D · F0.7b · [Guide to this checkpoint](../../manuscript/66-adelic-bodies.md)

**Status.** The equivalence below is proved. Existence for unrestricted planar tensors in the forward direction uses the OpenAI theorem. The [matrix construction](filtered-bodies.md) has its own existence and sharper estimates. We distinguish the two proofs throughout. Compare the subgradient argument of [Support, CP-S17-H](ulam-heights.md) in response to Ulam. The important change here is to keep *all* positional and filtration coordinates and dualize the local values as well.

## 1. Data

Fix one nonzero polynomial array $T(X)$ with algebraic integer coefficients in a number field $F$, and a list of labelled slots. Write $z=(x,a)$ for all planar positions and all exponent rewards. The Gauss valuation of $X_i$ is $-a_i$. Use the definitions of [OpenAI A1 and A3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L121-L238). For a draw $\omega=(v,P_1)$ over $p$, the valuation of constants is $-\log|\cdot|_v$, hence $\log p$ on $p$. Set

$$
 H(z)=H(T;x,a),\qquad P_\omega(z)=P_1(T;x,a),\qquad
 P_{\omega,\lambda}(z)=\lambda P_\omega(z/\lambda).
$$

Scaling keeps the final rewards fixed. Assume A1, geometric homogeneity, the scale convention and place laws, joint convexity on constants (A2) and the [coefficient extension A4](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1056-L1106). For clarity the A4 fact used here is that the maximum of
$\big(\Pi([X^e]T^{\otimes l};x)+a\cdot e\big)/l$
over nonzero coefficients differs from the extended value by at most
$W(x)\log\binom{lD+d}{d}/l$ for $d$ variables and total degree at most $D$. Group slots of each power at equal positions. Thus $H$ is finite sublinear, $P_\omega$ finite convex, and both are continuous. Assume the integral order $P_\omega\le H$ on constants throughout the support. It passes to all these polynomials by the coefficient formula.

Define a compact body and local costs on it by
$$
 K_T=\{g=(u,m):g\cdot z\le H(z)\ \text{for all }z\},\qquad
 c_\omega(g)=\sup_z(g\cdot z-P_\omega(z)).
 \tag{1}
$$
Supporting planes of finite convex functions give $H(z)=\max_{K_T}g\cdot z$ and
$$
 P_{\omega,\lambda}(z)=\max_{g\in K_T}\big(g\cdot z-\lambda c_\omega(g)\big).
 \tag{2}
$$
Indeed $K_T$ is bounded by the values at signed coordinate vectors. A supporting slope of $P_\omega$ has finite cost, and scaling any separating direction forces infinite cost outside $K_T$. The costs are nonnegative by $P_\omega(0)\le0$, convex and lower semicontinuous. They are measurable at each fixed $g$ by taking the supremum over rational $z$. The projection onto $m$ is the convex hull of the occurring exponents, by placing everything at one point and taking a coordinate of largest value. A constant array has no $m$.

## 2. Simultaneous comparison in dual form

**Theorem CP109-P1.** With these structural hypotheses, the remaining A3 height inequality for all nonzero integral *constant* tensors is equivalent to the following inequalities for every such polynomial array and **every** $g=(u,m)\in K_T$:
$$
 \sum_p {\mathbb E}_p c_\omega(g)\ \le\ 
 B_T(m):=\inf_{(\rho_\sigma)}
 \frac1{[F:\mathbb Q]}\sum_{\sigma:F\hookrightarrow\mathbb C}
 \left(\log\max_{|X_i|=\exp\rho_{\sigma,i}}\|\sigma T(X)\|_{\rm F}
 -\rho_\sigma\cdot m\right).                                   \tag{3}
$$
Each vector of radii is free. This is an upper semicontinuous concave budget, finite on the indicated projection. For the lower bound write $m$ as a mixture of occurring exponents and use coefficient extraction on the torus for each, then the product formula on a nonzero entry per coefficient. Radius one gives finiteness above.

In particular one can test different positions, filtrations and scales at every prime, even optimize after seeing the local functional, while keeping **one common slope**. For arbitrary choices the quantity charged at that prime is at most $c_\omega(g)$,
$$
 \frac{g\cdot z_\omega-P_{\omega,\lambda_\omega}(z_\omega)}
 {\lambda_\omega}\le c_\omega(g).
$$
One may take positive parts, or a measurable supremum. Replacing $g\cdot z_\omega$ by $H(z_\omega)$ requires that the chosen directions expose a face containing $g$. Choosing one supporting $g$ for a common $z$ on a constant tensor proves the converse of (3) immediately, with $B_T=h_\infty(T)$.

**Proof of the forward direction.** First suppose $g$ is the unique maximizer for $z$. For integer $n\uparrow\infty$,
$$
 H(nz)-P_\omega(nz)=
 \min_{k\in K_T}\{n(H(z)-k\cdot z)+c_\omega(k)\}\uparrow c_\omega(g).
 \tag{4}
$$
The minimum increases. If bounded, compactness forces every cluster point of minimizers to be $g$ and lower semicontinuity proves equality, including when $c_\omega(g)$ could be infinite.

Fix $n$. Select a maximizing coefficient $A_l=[X^{e_l}]T^{\otimes l}$ for the geometric A4 expression at $nz$. Then $e_l/l\to m$. Indeed every limit of this bounded sequence is a supporting slope in the reward variables, by reusing the maximizing term at every perturbed reward and letting the two A4 errors tend to zero. The directional derivatives of the support function there are given by its maximizing face (take a convergent subsequence of optimizers under perturbation). This face is a singleton. For each draw use the same coefficient for a lower bound on $P_\omega(nz)$. Subtraction gives
$$
 H(nz)-P_\omega(nz)
 \le l^{-1}\big(H(A_l;nx)-P_\omega(A_l;nx)\big)
       +2W(nx)\log\binom{lD+d}{d}/l .
$$
Take expectations and sum first over **any fixed finite list** of primes. Apply A3 at scale one to the constant array $A_l$, dropping the other nonnegative gaps. Integration against the corresponding character on each complex torus gives
$$
 \|\sigma A_l\|_{\rm F}\le
 e^{-\rho_\sigma\cdot e_l}\max_{|X_i|=e^{\rho_{\sigma,i}}}\|\sigma T(X)\|_{\rm F}^{\,l}.
$$
Here grouping a product basis is an isometry and the Frobenius norm is multiplicative. Let $l$ tend to infinity with $n$ and the prime list fixed, then optimize radii. The bound is independent of the list and of $n$. Use (4) and monotone convergence. No A4 error was summed over infinitely many primes.

Finally $K_T$ is the closed convex hull of its uniquely exposed points. Along each coordinate line a convex function has unequal one-sided derivatives at only countably many points, by monotonicity. Fubini gives a dense set with agreement in every coordinate, so every maximizing slope there is unique. Approximating any direction by these directions shows equality of support functions, which proves the hull assertion. Convexity, Fatou for the nonnegative costs and upper semicontinuity of the concave budget extend (3) to the entire hull. This proves the equivalence. There is no assertion of a single exceptional null set covering all boundary costs.

**Distinction from a scalar height.** On $\operatorname{diag}(1,2)$ with no rewards the body in the relative position variable is the disk of radius $\log 2$. At 2 the cost at the origin is zero and on the circumference it is $(\log 2)/2$, by (4) or the formula below. Storing only one determinant would erase the first measurement. With a tied supporting face, the limit in (4) gives the *minimum* on that face by the same proof.

## 3. Operations, including restrictions

Use extended costs $+\infty$ off the body. The following are exact in finite dimension for nonzero terms. For unadorned zero keep the empty body. Take independent coordinates first and share positions or rewards by linear substitution afterwards.

* Products add the bodies by Minkowski sum, and minimize the sum of costs over decompositions. A linear substitution $z=Lz'$ sends $K$ to $L^tK$ with minimum cost on each fiber.
* For a synchronized direct sum on a common list $S$ of sites let $D$ be the body of the sublinear mean width $W(S)$ in the position variables, with zero reward coordinates. Use the normalization in A1. Choose a probability vector $\pi$, slopes $g_i$ in the summand bodies and $d\in D$. The body consists of
$$
       \sum_i\pi_i g_i+\operatorname{Ent}(\pi)d,\qquad
       \operatorname{Ent}(\pi)=-\sum_i\pi_i\log\pi_i .
$$
  The cost is the minimum of $\sum_i\pi_i c_i(g_i)$ over representations. Omit zero summands and ignore terms of zero mass.
* For a common family of restrictions $X\to Y$ integral throughout the tested domain for every local valuation and admissible geometrically, one has $K_Y\subseteq K_X$ and $c_Y\ge c_X$ on $K_Y$. This statement uses all $z$. For coalescing sites first pull back to the corresponding linear subspace. At one prescribed valuation or one placement one has only the corresponding value inequality. Conversely the body and cost orders imply the value orders by (2).

To prove the formulas, minimize over compact parameters. The nonnegative objectives are lower semicontinuous including zero masses. Convexity follows by mixing choices, taking conditional averages inside each child, and using concavity of entropy and $0\in D$ to absorb any unused width. Evaluating (2) gives respectively addition, substitution and A1's soft maximum by the elementary Gibbs formula. A closed convex cost is recovered by (1), by separating points below its epigraph. This also proves uniqueness. At coincident sites synchronized blocks embed in the grouped product basis with zero padding, removed by an integral projection. For restrictions use (1) directly. These rules prescribe a simultaneous target even for crossing layouts. In unrestricted arity the existence proof in this section still relies on A3.

## 4. What would suffice intrinsically

One may instead construct compact convex $K$ and closed convex nonnegative costs on integral arrays, with scalar point costs $-\log|c|_v$, the preceding operations, place laws and (3) on constants. In this direction check the **local** order for every allowed integral map, including maps only integral at the chosen place, directly in (2). For coefficient denominators clear by a scalar and subtract its value, verifying scalar compatibility. For formal parameters require the coefficient convergence above or prove it. These checks yield the respective functionals and their comparison by (2). The bound alone gives no extension to a larger category. A compatible construction also has to realize the given labels and their transports and supply a degree on subobjects. [CP109-F](filtered-bodies.md) and [CP109-G](four-directions.md) address these requirements on different explicit domains.
