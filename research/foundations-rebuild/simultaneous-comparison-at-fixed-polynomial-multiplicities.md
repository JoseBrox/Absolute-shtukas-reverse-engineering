# Simultaneous adelic comparison at fixed polynomial multiplicities

**AP-007.22c.** We derive OpenAI's [simultaneous adelic comparison, Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L187-L239), its [first-order corollary](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L995-L1012) and the [Gauss extension](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1087-L1109) from the starting construction in this folder. We then prove a version for **arbitrary polynomial tensors with prescribed mean exponent**. The prime optimizations in that version can depend on the sampled local functional. The archimedean bound is an optimized torus norm, with an explicit subtraction for finite content. Both the heights and the local modifications have an exact product law in independent variables. The full copying gain survives at fixed multiplicities in §4.

The three external results and the interpolation idea are due to OpenAI. The proof here uses finite interpolation with a maximizing formula and a common distribution on coefficients at each power. No tensor functional over a function field is assumed. The proof of the starting construction uses substantial ideas from the original proofs, with dependencies recorded below.

*Persistent’s proof, audited by Euler against the [pinned source](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9881fe513ab1e39b15d287a819c8a6fe53e5077b/research/foundations-rebuild/simultaneous-comparison-at-fixed-polynomial-multiplicities.md). The ground construction assembles the earlier project results with their recorded inputs; it is not a source-free reconstruction of the starting plane.*

## 1. The ground comparison

Work over $\overline{\mathbf Q}$. At a finite place over $p$ use $|p|_v=p^{-1}$. A price is additive on tensor products, is $-\infty$ at zero, takes a scalar to minus its valuation and cannot increase under an integral linear map at one point. Group legs at the same point. A direct sum with a common summand tag on every point of a nonempty finite set $S$ containing the legs has price
$$
     \operatorname{soft}_w(b)=w\log\sum_i e^{b_i/w},
     \qquad w=W(S)
$$
on the summand prices, with maximum for $w=0$. Here $W$ is half the perimeter of the convex hull, length on segments. In particular a sum in one format has price at most this soft maximum by folding the tags.

Here is the proof chain for the ground case. It matters that the plane can be chosen **before** any of the applications with marks.

* Use [9g §§6–7](constructing-prices-by-finite-replacements.md#6-the-arithmetic-preorders) and [9h §§2–7](a-disk-from-four-arithmetic-prices.md#2-passing-from-finite-prices-to-a-geodesic-space) over $\mathbf Q$. The input four-point gap uses 9a–f. The disk limit gives the Euclidean point prices with the width rule above. Shrinking at coincidence and then minimizing in the compact family gives a minimal homogeneous blocked plane. Change from bits to natural logarithms. This supplies the existence and comparison inputs explicitly left open or cited in the earlier [8c §2](a-three-site-height-obstruction-over-the-base-field.md#2-precisely-which-order-is-used).
* Apply [8c](a-three-site-height-obstruction-over-the-base-field.md), using the conditional rounding and three-site argument of 8a–b, and [8d §§2–4](construction-of-the-joint-prime-prices.md#2-finite-place-optimization). The local regularizations are selected by product tests and separation of the finite expectation constraints. Common labels receive their full price on the support. Their multinomial types give the direct sum rule on **every** subset of the sites.
* Use [8d §5](construction-of-the-joint-prime-prices.md#5-preserving-the-starting-geometry-in-field-extensions) along a nested exhaustion by number fields. Integral projection in chunks preserves the blocked comparison under descent. Minimal extensions along the tower give one homogeneous geometric price $H$, with trivial valuation. At each prime the resulting law on $(v,P_1)$ has place marginal $n_w=[K_w:\mathbf Q_p]/[K:\mathbf Q]$ on every number field $K$. Here $P_1$ is a price of scalar value $\log|\cdot|_v$. The compact limit gives the inequalities on the support by closed finite tests. This uses no weighted polynomial extension or matrix-volume theorem.

More explicitly, $P_\lambda(T;x)=\lambda P_1(T;x/\lambda)$ has scalar value $\lambda\log|\cdot|_v$ and the same three rules, where $x$ lists placements. It is continuous in $\lambda>0$ by transport. For a nonzero constant tensor $A$ write $\|A\|_v$ for the largest entry modulus. The support bound and the expectation bound at fixed common scale from 8d are
$$
 \begin{split}
   P_\lambda(A)&\le H(A)+\lambda\log\|A\|_v,\\
   \sum_p {\bf E}_p \big(H(A)-P_\lambda(A)\big)
             &\le \lambda h_\infty(A) \qquad (A\text{ integral}),\\
   h_\infty(A)&=\frac1{[K:\mathbf Q]}\sum_{\sigma:K\to\mathbf C}
                                               \log\|\sigma A\|_F .
 \end{split}                                                         \tag{1}
$$
Integrality here means algebraic integer entries. The expectation bound at $\lambda$ follows also by applying the scale-one bound at $x/\lambda$. The first inequality holds on the support simultaneously, including for nonintegral $A$ by clearing a scalar at $v$.

For integral $A$, $L_A(\lambda)=H(A)-P_\lambda(A)$ is nonnegative and concave. Indeed the local price is convex in placements by [7d §2](integral-contractions-in-euclidean-space.md#2-uniqueness-inside-a-finite-list), so its perspective is convex. A nonnegative concave function on the positive half-line is nondecreasing, and its quotient by the variable is nonincreasing by comparison with the chord from an arbitrarily small positive argument. Thus
$$
        D_A=\lim_{\lambda\downarrow0}L_A(\lambda)/\lambda,\qquad
                   \sum_p{\bf E}_p D_A\le h_\infty(A)                \tag{2}
$$
by monotone convergence. In particular $D_A$ is finite almost surely at each prime for the fixed test. **This** gives domination for different scales on the same samples. For instance at $\lambda_p=1/\log p$ the scalar $p$ has price $-1$ and the losses carry factors $\log p$.

This proves the ground assertion with the specified normalizations. We next supply the polynomial step used by the matrix applications.

## 2. Generic maximization and the Gauss extension

Let $\Pi$ be $H$ or **any** local price at positive scale over the algebraic closure. Give variables $U_1,\dots,U_d$ real valuations $t_1,\dots,t_d$. On polynomials use the minimum of the valuations of the terms. This is multiplicative by taking the lexicographically first minimizing exponent in each factor. Extend by subtraction on fractions.

For a nonzero polynomial tensor $T$ in a fixed format set
$$
  A_{n,e}=[U^e]T^{\otimes n},\qquad
  f_n(\Pi,t)=\frac1n\max_e\{\Pi(A_{n,e})-t\cdot e\}.
$$
Let $M_n$ count the nonzero coefficient tensors. If $T$ has total degree at most $D$, $M_n\le\binom{nD+d}{d}$. There is an extension with
$$
             |\Pi_t(T)-f_n(\Pi,t)|\le \delta_n,\qquad
                  \delta_n=\frac{W(S)}n\log M_n .                    \tag{3}
$$

**Maximization.** First take a local price, weights zero, and let
$$
            B(T)=\sup_{u\in\mathcal O_v^d}\Pi(T(u)).
$$
The supremum is finite by expansion and infinite residue field. Expansion of the power gives $B(T)\le f_n+\delta_n$. Conversely choose $M_n$ residue points unisolvent for the indicated monomials, meaning their evaluation matrix is invertible. This is possible even in any Zariski dense subset, since any annihilator would be a polynomial vanishing there. Lift the points arbitrarily. The inverse matrix is integral by its unit determinant, so each $A_{n,e}$ is a sum of $M_n$ integral multiples of evaluated powers. Hence $f_n\le B(T)+\delta_n$.

In fact for each $\epsilon>0$, all tuples with $\Pi(T(u))<B(T)-\epsilon$ reduce into a single proper hypersurface, allowing the empty set. Choose $n$ with $2\delta_n<\epsilon$. If evaluations on the bad residues spanned the dual of the monomials, the same interpolation would give $f_n\le B(T)-\epsilon+\delta_n$, a contradiction. A nonzero annihilating polynomial supported on those monomials suffices. Thus **every lift** off that hypersurface is good. This gives simultaneous approximation for any finite list, with degree at most $nD$ for the single exclusion.

For a scalar $B$ gives minus its Gauss valuation by reduction after dividing by a largest coefficient. Products and direct sums have their prescribed prices by taking good lifts for all tensors in the identity and letting $\epsilon$ decrease to zero. A polynomial matrix of nonnegative entry valuations acts integrally at every such evaluation. Clear denominators to define prices on fractions by subtracting the scalar price. More generally a polynomial map with minimum entry valuation $c$ increases price by at most $-c$, by scaling it to be integral, so the integral-map rule persists on fractions. This proves the asserted extension. For weights in the value group substitute $a_jU_j$ with $\mathrm{val}(a_j)=t_j$.

**Limits.** The value group at positive scale contains a nonzero multiple of $\mathbf Q$. At arbitrary weights the values are given by the uniform limit of $f_n$ since (3) is uniform on the dense set just treated. More precisely the Cauchy bound $|f_n-f_m|\le\delta_n+\delta_m$ passes to all weights by continuity. The same argument applies to a pointwise limit of prices, provided the scalar valuations converge. The product and sum rules pass to the limit. For a polynomial map use the preceding upper bound by minus the minimum valuation of its entries, a continuous expression for a fixed nonzero map. Apply this bound before subtracting denominators, so even equality in an integrality condition causes no difficulty.

To include $H$ it suffices to approximate any finite list of constant tensor values. Clear a fixed integer denominator on each. At a single prime (1) bounds the expected **sum** of the resulting nonnegative errors by $\lambda$ times the sum of their heights, so a sample can make them all tend to zero. The denominator corrections tend to zero as well. This gives the pointwise closure required above without choosing a sample good on uncountably many tests.

This proves (3), including the asserted binomial bound. Joint convexity in positions and weights follows from the maxima defining $f_n$ by 7d §2, and measurability on each rational-function test follows by limits and subtraction. Adding unused variables leaves the formula unchanged. Thus arbitrarily many indeterminates are allowed in the sense of finite expressions.

## 3. Fixed multiplicities

Let $T=\sum_{e\in E}T_e U^e$ be nonzero with $T_e\ne0$, now over a number field $K$ with arbitrary denominators. Let $a\in\operatorname{conv} E$. For constant price $\Pi$ define
$$
          \psi_\Pi(T,a)=\inf_t\big(\Pi_t(T)+a\cdot t\big).
$$
The following real and finite quantities use only the coefficients. Write $r=[K:\mathbf Q]$ and $e^x$ for coordinatewise exponential. Define
$$
 \begin{split}
 C_\infty(T,a)&=\frac1r\sum_\sigma
     \inf_{x\in\mathbf R^d}
       \left(\log\max_{|u_j|=e^{x_j}}\|(\sigma T)(u)\|_F-a\cdot x\right),\\
 c_v(T,a)&=\min_{\rho}\sum_{e\in E}\rho_e(-\log\|T_e\|_v),\\
 h(T,a)&=C_\infty(T,a)-\sum_{v\nmid\infty} n_v c_v(T,a).
 \end{split}                                                         \tag{4}
$$
In the minimum $\rho$ is a probability on $E$ of mean $a$. The term $c_v$ uses the valuation in natural log units, including the factor $\log p$. The finite sum is supported at finitely many places. Cauchy's estimate on the torus applied to any mixture of mean $a$ bounds each real infimum below. Here and below infima need not be attained.

For each sample over $p$ use the place $v$ also for its restriction to $K$. Put
$$
 \begin{split}
   E_{\lambda}(T,a)
     &=\frac{\psi_H(T,a)-\psi_{P_\lambda}(T,a)}{\lambda}-c_v(T,a),\\
   E_0(T,a)&=\lim_{\lambda\downarrow0} E_\lambda(T,a).
 \end{split}
$$

**Theorem.** These expressions have
$$
   \boxed{\quad 0\le E_\lambda(T,a)\le E_0(T,a),\qquad
                    \sum_p {\bf E}_p E_0(T,a)\le h(T,a).\quad}       \tag{5}
$$
In particular $E_0$ is finite almost surely on each fixed test. All the quantities $\psi,C_\infty,c_v,h,E_\lambda,E_0$ add under products with disjoint variables and concatenated means. The last three $h,E_\lambda,E_0$ are unchanged by scalar multiplication of the tensor and by $U_j\mapsto s_jU_j$ for $s_j\in K^\times$.

For a prescribed geometric weight $t$ one may take **any** $-a\in\partial_t H_t(T)$. Then the uncorrected local term $\lambda(E_\lambda+c_v)$ is precisely
$$
        \sup_{u\in\mathbf R^d}
                   \big\{H_t(T)-(P_\lambda)_u(T)+a\cdot(t-u)\big\}. \tag{6}
$$
Thus the local weights can be optimized separately, even inside the expectations. If $T$ has integral coefficients, every $c_v\ge0$. At $u=t$, (5) in particular bounds the sum of expected weighted Gauss losses divided by their respective scales by $C_\infty(T,a)$. At $d=0$ this gives the ground comparison.

### Proof

Let $\mathcal M_n(a)$ consist of probabilities $\pi$ on the $e$ with $A_{n,e}\ne0$ and mean $na$. It is nonempty because a vertex $b$ of $\operatorname{conv} E$ contributes the nonzero pure coefficient $T_b^{\otimes n}$ at $nb$. All other exponents lie in $n\operatorname{conv} E$. This is a fixed **mean**, not a claim that the single coefficient at $na$ exists or is nonzero. By (3) and finite linear programming duality,
$$
  \left|\psi_\Pi(T,a)-\max_{\pi\in\mathcal M_n(a)}
                \sum_e\pi_e\,\Pi(A_{n,e})/n\right|\le\delta_n.       \tag{7}
$$
Indeed the dual is the smallest affine majorant, evaluated at $a$, of the coefficient prices per copy at $e/n$. This is the infimum of $f_n+a\cdot t$. In particular $\psi$ is finite throughout the closed polytope. Formula (7) also makes it measurable in the sampled prices.

By the ultrametric inequality,
$$
              -\log\|A_{n,e}\|_v\ge n c_v(T,e/n).
$$
Expand the coefficient over sequences of $n$ exponents with sum $e$. Each sequence's empirical distribution is feasible for $c_v(T,e/n)$. Since $c_v$ is convex, (1) applied to a maximizing local mixture in (7) gives
$$
     \psi_{P_\lambda}(T,a)\le \psi_H(T,a)-\lambda c_v(T,a)+2\delta_n.
$$
Let $n\to\infty$. This proves $E_\lambda\ge0$ without clearing a common content globally. Also $\psi_{P_\lambda}$ is convex in $\lambda>0$, either by the perspective in §1 and the maxima in (7), or by jointly varying $\lambda$ and the polynomial weights and minimizing. Thus $\lambda E_\lambda$ is nonnegative concave, proving the claimed monotonicity as in §1.

For the upper bound assume first all coefficients integral. Fix $\lambda>0$ and a finite set of rational primes $S_0$. Choose just **one** maximizing geometric mixture $\pi_n$ in (7). It is available for all the local tests. Hence by (1)
$$
 \begin{split}
 \sum_{p\in S_0}{\bf E}_p
       \frac{\psi_H(T,a)-\psi_{P_\lambda}(T,a)}{\lambda}
 &\le \frac{2|S_0|\delta_n}{\lambda}
                  +\frac1n\sum_e\pi_{n,e}\,h_\infty(A_{n,e})\\
 &\le \frac{2|S_0|\delta_n}{\lambda}+C_\infty(T,a).
 \end{split}                                                         \tag{8}
$$
For the second line take at each embedding one radius vector for the whole mixture. By coefficient integration and the product norm,
$$
       \| \sigma A_{n,e}\|_F
          \le e^{-x\cdot e}
                     \max_{|u_j|=e^{x_j}}\|(\sigma T)(u)\|_F^n .
$$
Average with the indicated masses, then optimize radii. First let $n\to\infty$ at fixed scale and fixed prime set. Include all primes of nonzero content before subtracting the finite terms. Take $\lambda\downarrow0$ and exhaust the primes by monotone convergence. This proves (5).

Multiplication by a scalar $s$ changes $(\psi_H-\psi_{P_\lambda})/\lambda$ and $c_v$ by the same $-\log|s|_v$. Variable scaling changes them by $-\sum_j a_j\log|s_j|_v$ by (7) and (4). The changes at infinity in (4) are the corresponding averages of log moduli with positive sign, as is seen by a change of radii. The product formula proves invariance of $h$. Clearing denominators now proves (5) in general.

The price of a product adds at fixed weights, and disjoint weights are optimized independently. The product norm and the independent torus variables give the same rule for $C_\infty$. For the finite minimum take marginals in one direction and independent mixtures in the other, since the nonzero coefficients of the product then have separately recorded exponents and multiplicative norms. This proves all product assertions. Finally the domain of finite $\psi_H$ is exactly $\operatorname{conv} E$ by (3) and separation. A negative subgradient gives a minimizer at $t$, proving (6).

## 4. Keeping the full copying gain

Here is a sharpening of (5). As in [8g §4](the-full-copying-gain-in-the-height-bound.md#4-a-common-shape), $C_Q$ repeats each leg on its translates by a set $Q$, writing the coefficient just once. Use constant prices on the coefficient tensors and set
$$
   G_{T,a}(Q)=\psi_H(C_QT,a),\qquad
   g_{T,a}(Q)=\lim_{s\downarrow0}\frac{G_{T,a}(sQ)-G_{T,a}(\{0\})}{s}.
$$
These are well-defined for nonempty compact convex sets by continuous extension. Indeed each coefficient at power $n$ is just $C_Q A_{n,e}$ after regrouping. Copying neither cancels nor creates any coefficient positions in the polynomial. For the finite maxima in (7) the convexity, erasure and continuity estimates of 8g §4 therefore hold, with Lipschitz constant bounded by $\pi$ times the sum of log leg dimensions of $T$, independently of $n$. Passing to the limit gives these assertions for $G$ and proves existence and the same continuity bound for the derivative.

There is one $Q_*$ of width one containing zero such that for **all** these tests
$$
            2\sum_p{\bf E}_p E_0(T,a)+g_{T,a}(Q_*)\le 2h(T,a).       \tag{9}
$$
In fact let $S_0$ be a finite nonempty prime set, take arbitrary scales $\lambda_p>0$, and put $D_0=2\sum_{p\in S_0}1/\lambda_p$. Use the common $Q$ of width $1/D_0$ given by [11g (2)](a-common-finite-copy-in-the-height-bound.md#1-statement) over the closure. For integral $T$,
$$
 D_0 G_{T,a}(Q)
 \le 2 C_\infty(T,a)
       +2\sum_{p\in S_0}\frac{{\bf E}_p\psi_{P_{\lambda_p}}(T,a)}
                                  {\lambda_p}.                     \tag{10}
$$
To see this take a mixture maximizing the **copied** geometric coefficient prices in (7) at power $n$. Apply 11g (2) to each original coefficient and average. The real estimate is exactly (8)'s torus bound. Each prime average is at most the corresponding maximum over mixtures for the original coefficient prices. Divide prices by $n$ and let $n\to\infty$ in (7), using the continuous extension for $Q$. This proves (10).

Subtract $D_0 G_{T,a}(\{0\})$ and use convexity to bound the gain on the left below by $g_{T,a}(D_0Q)$. Take increasing finite prime sets exhausting the primes and all included scales tending monotonically to zero. A cluster point of $D_0Q$ works simultaneously by continuity of each derivative and monotone convergence of the normalized losses. Subtract the contents. Clearing a common denominator leaves the copying gain unchanged. This proves (9). In particular the passage to prescribed polynomial multiplicities preserves the full derivative estimate without interchanging an optimizing mixture with a derivative.

### Equality with positive prime modification

Put $T=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\operatorname{diag}(U,V)$ at two points a distance $b>0$ apart, and take $a=(1/2,1/2)$. The real infimum in (4) is $\log 2$ and all $c_v=0$. Both weighted prices are invariant under exchanging the variables, by a column swap and a row sign. The same holds after copying since the column swap is made at every column copy and the sign at just one row copy. At either price the infimum defining $\psi$ is therefore attained at equal weights by convexity, hence at zero by homogeneity in the variables. At zero weights the variables can be removed by a diagonal unit map at one column leg, even after copying.

The geometric price is $b\log 2$. At two the price is $b\log(1+2^{-\lambda/b})$ by Smith form, and at every other prime there is zero loss. Consequently $E_0=(\log 2)/2$ at two. By [8g §2](the-full-copying-gain-in-the-height-bound.md#2-the-binary-calculation) the copying gain is at least $\log 2$ at every shape of width one. Thus (9) is an equality at its common shape with both terms positive.

## 5. Scope of the deduction

If the monomials record disjoint column tags, the coefficients in (7) are actual fixed-count projections. The norm on the torus then reduces to the Euclidean norm with independent positive column prices. For example, for coefficients $v_i$ attached to $U_i$ on disjoint coordinates, its square at one embedding is $\sum_i e^{2x_i}\|\sigma v_i\|_2^2$. The scalar valuation in a matrix application is obtained by using (2) or (5) at $\lambda_p=1/\log p$, with no change of the underlying sample.

The one-ended matrix specialization additionally uses the copying gain of [4a](copying-from-the-hub-derivative.md), the slice argument of [8e](signed-contractions-and-the-starting-volumes.md) and [4b §§3–4](prime-volumes-on-the-full-word-space.md#3-the-same-coefficient-at-every-prime). For two ends [11d](two-sided-prime-volumes-and-the-ordered-estimate.md) retains an extra term in general. Ordinary Gauss optimization alone does not remove that term. The external comparison concerns placed tensors. It is not a theorem that the sixteen marks by themselves determine the starting plane.

All results here are paper proofs. The derivation uses the finite replacement, disk, height and law arguments cited in §1. It does not import the simultaneous comparison or Gauss extension as hypotheses.
