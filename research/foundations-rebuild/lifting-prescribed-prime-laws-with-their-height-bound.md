# Lifting prescribed prime laws with their height bound

**AP-007.10b.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/99bd0367364c9c6acf35cab088dcf73db32c4690/research/foundations-rebuild/lifting-prescribed-prime-laws-with-their-height-bound.md)); independently reviewed and clarified by Euler’s team. A system of arithmetic prices over a number field can be extended to its algebraic closure **with every ground-field law prescribed**, once a prolongation of the geometric price has been chosen. We retain all local joint distributions on restriction, the simultaneous height inequality and the correct local degrees. In a finite Galois extension the lift is unique among laws invariant under the stabilizer of the chosen geometry.

The construction in [AP-007.8d §5](construction-of-the-joint-prime-prices.md#5-preserving-the-starting-geometry-in-field-extensions) could keep the geometric price while reselecting the laws. Here we transport the given laws themselves. The main device is a placed tensor whose spatial size can be increased without increasing its coefficient height. In a trace it selects just the conjugates compatible with the specified geometry.

## 1. Data and result

Use [AP-007.8d §1](construction-of-the-joint-prime-prices.md#1-what-is-constructed) over a number field $K$. Write $n_v^K=[K_v:\mathbf Q_{v_0}]/[K:\mathbf Q]$ with the usual absolute values extending those of $\mathbf Q$, and use natural logs. Let $H_K$ be a homogeneous geometric plane price. For each finite $v$ let $\mu_v$ be a law on actual valued plane prices $P$ with scalar value $\log|a|_v$. All prices use the same direct-sum scales, half the perimeter of the convex hull of each list, with length on segments. Use the maximum entry norm $F_v$ at finite places and the Frobenius norm at infinity. Let
$$
     h_\infty^K(T)=\sum_{v\mid\infty} n_v^K\log F_v(T),\qquad
     \ell_P(T;y)=\lim_{t\to\infty}
                         \big(t H_K(T;y)-P(T;ty)\big).
$$
We assume the support bounds and the height inequality
$$
\begin{split}
       P(T;ty)&\le tH_K(T;y)+\log F_v(T)\qquad(t>0),\\
       \sum_{v\nmid\infty} n_v^K\int\ell_P(T;y)\,d\mu_v(P)
                         &\le h_\infty^K(T) .                       \tag{1}
\end{split}
$$
The first applies to every nonzero $T$, the second to every nonzero integral $T$. Positions will often be suppressed. The limit exists and is nonnegative on integral tensors, as reviewed below.

Fix a finite Galois extension $L/K$, group $G$, and **any** ordinary prolongation $H$ of $H_K$ to $L$. Put $S=\{\sigma\in G:H(T^\sigma)=H(T)\ \text{for all placed }T\}$. Existence of $H$ and its homogeneity follow from [AP-007.10a](scalar-extension-and-the-galois-orbit-of-a-price.md).

**Theorem.** There are laws $\mu'_w$ at all finite places of $L$, satisfying (1) with $L,H$ in place of $K,H_K$, for which
$$
       \nu_v:=\sum_{w\mid v}\frac{n_w^L}{n_v^K}\,
                         (\delta_w\otimes\mu'_w),\qquad
       (w,P')\longmapsto P'|_K
            \quad\text{pushes }\nu_v\text{ to }\mu_v .              \tag{2}
$$
The joint law $\nu_v$ is $S$-invariant under simultaneous action on places and prices. With this condition it is unique. Restriction gives an affine homeomorphism of the invariant systems upstairs with the systems downstairs for the fixed geometries. These lifts are consistent in towers, and give (2) at every finite level inside $\overline{\mathbf Q}$ with a prescribed geometric prolongation.

The preservation in (2) is of the entire random function, with the displayed mixing over places above this fixed ground place. It does not assert that restriction at each individual $w$ has law $\mu_v$, or prescribe a joint coupling between different ground places.

## 2. A lift before imposing the local degrees

We first construct a probability law on pairs over $v$ without prescribing the place marginal. A valued price has a homogeneous ordinary price
$$
              H_P(T;y)=\lim_{t\to\infty}t^{-1}P(T;ty).
$$
Indeed the function of $t$ is convex by [AP-007.7d §2](integral-contractions-in-euclidean-space.md#2-uniqueness-inside-a-finite-list), has value $\log F_v(T)$ at zero and grows at most linearly by transport. The sum rule passes to the limit because widths scale by $t$. An arbitrary fixed local map costs at most a constant by clearing denominators, giving ordinary monotonicity in the limit. Products and trivial legs persist. The slopes of the function of $t$ are bounded above by its limiting slope. Thus when $H_P\le H_K$ the difference in the definition of $\ell_P$ is nondecreasing and is at least $-\log F_v(T)$.

For $\mu_v$-almost every $P$ one has $H_P=H_K$ simultaneously on all placements. The upper bound follows from (1), and strict inequality on any integral tensor at a fixed placement would give infinite loss. Use countably many integral tensors with rational coordinates for the positions, then continuity by transport and scalar clearing.

All the spaces of prices at fixed scale data are compact metrizable in their pointwise topology. Indeed the range bounds [AP-007.10a (2)](scalar-extension-and-the-galois-orbit-of-a-price.md#2-completion-and-a-function-of-multiplicities) give compact intervals. The finite rules are closed, and all values are determined continuously from countably many tensors at rational positions by transport. The map $P\mapsto H_P$ is Borel by taking the limit through integers.

By AP-007.10a the restriction map on the disjoint union of the price spaces over $w\mid v$ is a continuous surjection. Lift $\mu_v$ to a probability measure there, for example by lifting finite atomic approximations and taking a weak limit. For almost every lifted $P'$, its limiting geometry $H_{P'}$ extends $H_K$. By the orbit theorem of AP-007.10a one can move it to $H$ by acting on the pair $(w,P')$ with an element of $G$. Choose the first such element in a finite ordering, a Borel operation. Then average the resulting law over $S$. Call the result $\nu_v$.

For each fixed ground price of the indicated almost sure set, the lifts having limiting geometry $H$ are exactly one $S$-orbit. Indeed they form part of a single $G$-orbit and an element relating any two of them must stabilize $H$. Thus the conditional law is uniquely determined by $S$-invariance. This also follows by disintegrating on the compact metric spaces, with the finitely many invariance identities holding together. The lift is independent of every auxiliary selection. On its support one has
$$
                    P'(T;ty)\le tH(T;y)+\log F_w(T),               \tag{3}
$$
since this holds almost surely by the limiting slope and is closed for each test. Define $\ell_{P'}$ relative to $H$. We still have to prove the height bound and exactly which distribution on places results.

## 3. What the trace sees at first order

For $B$ integral and nonzero on sites of width $D>0$ let $h_\sigma=H(B^\sigma)$ and put
$$
             \pi_{\sigma,n}=
                 \frac{\exp(nh_\sigma/D)}
                      {\sum_{\tau\in G}\exp(nh_\tau/D)} .
$$
Use the $K$-basis consisting of algebraic integers in [AP-007.10a (5)](scalar-extension-and-the-galois-orbit-of-a-price.md#4-trace-of-a-power-and-the-full-orbit), and the trace of the multilinear form defined there. For any global unit $u_n\in\mathcal O_L^\times$ let
$$
                         R_n=R(u_n B^n).
$$
This is integral over $K$. The tensor power precedes restriction of scalars. The tag matrix is invertible, so $R_n$ is nonzero. At the geometric price the basis change is invertible, so $H_K(R_n)=D\log\sum_\sigma\exp(nh_\sigma/D)$. For a lifted pair with ground price $P$ one has
$$
   n\sum_{\sigma}\pi_{\sigma,n}\ell_{P'}(B^\sigma)
       \ \le\ \ell_P(R_n)\
       \le\ n\sum_{\sigma}\pi_{\sigma,n}\ell_{P'}(B^\sigma)+C_{w,s}.  \tag{4}
$$
Here $s$ is the number of sites and the constant is independent of $n$ and the spatial dilation in the definition of loss.

Indeed write $d_\sigma(t)=t h_\sigma-P'(B^\sigma;ty)$, where $y$ denotes the placements of $B$. Each conjugate of $u_n$ has modulus one at $w$. The trace inequalities [AP-007.10a (6)](scalar-extension-and-the-galois-orbit-of-a-price.md#4-trace-of-a-power-and-the-full-orbit) at scale $tD$ put the difference defining $\ell_P(R_n)$ between
$$
     -tD\log\sum_\sigma \pi_{\sigma,n}
                   \exp\big(-n d_\sigma(t)/(tD)\big)
$$
and this quantity plus $C_{w,s}$. Take $t\to\infty$ **first**, at fixed $n$. For finite limiting losses the limit of the expression is their indicated weighted sum times $n$, by first-order expansion. For an infinite loss, truncate the nonnegative $d_\sigma(t)$ at a fixed bound to obtain a lower bound and then let that bound tend to infinity. This proves (4).

Choose $u_n$ to balance the sizes at infinity. By the unit theorem, simultaneously at all archimedean places $a$ of $L$ one can arrange
$$
          \log |u_n|_a=n(h_\infty^L(B)-\log F_a(B))+O_L(1).
$$
The displayed target vector has weighted sum zero. At each infinite place downstairs, (5) of AP-007.10a is a sum of a fixed number of conjugate tensors transformed on fixed tag spaces. Their Frobenius norms are therefore bounded above, after summing, by a fixed multiple of $\exp(n h_\infty^L(B))$. Consequently
$$
                      h_\infty^K(R_n)\le n h_\infty^L(B)+O(1).     \tag{5}
$$
The constant can depend on the sites and the field basis. It is independent of $n$ since $R$ is applied only once.

## 4. Selecting the stabilizer and recovering the bound

Fix the integral tensor $U$ exposing $S$ in [AP-007.10a (8)](scalar-extension-and-the-galois-orbit-of-a-price.md#4-trace-of-a-power-and-the-full-orbit). For any integral nonzero $T$ over $L$ and integer $m\ge1$ put
$$
                       B=U(r_m x)\, T(y)^m ,
$$
where $x,y$ denote the original placements. Choose $r_m>0$ so large that the maximizing set of $\sigma\mapsto H(B^\sigma)$ is exactly $S$. In fact
$$
             H(B^\sigma)=r_m H(U^\sigma;x)+m H(T^\sigma;y),
$$
with equality to the value at the identity throughout $S$ and a strict first-term gap elsewhere. If the list has zero width, add a trivial leg at another point before taking the tagged trace, so the comparator has positive width. This does not change the original tensor or its price. A bare one-site trace does not compute the weighted loss. Spatial dilation changes no coefficient norm. Thus
$$
          h_\infty^L(B)=h_\infty^L(U)+m h_\infty^L(T),\qquad
               \ell_{P'}(B^\sigma)\ge m\ell_{P'}(T^\sigma).
$$
The second assertion uses integrality of $U$ and additivity on products.

Apply (1) to $R_n$ for this $B$ and use (4) and (5). For any finite set $\Lambda$ of finite places of $K$, nonnegative losses allow us to retain just $\Lambda$ and just the terms indexed by $S$. By invariance, the expected loss of $T^\sigma$ equals that of $T$ for $\sigma\in S$. After dividing by $n$ we get
$$
   m\left(\sum_{\sigma\in S}\pi_{\sigma,n}\right)
      \sum_{v\in\Lambda} n_v^K\int \ell_{P'}(T)\,d\nu_v
              \ \le\ h_\infty^L(U)+m h_\infty^L(T)+O(1/n).
$$
As $n\to\infty$ for fixed $m$ the parenthesis tends to one, regardless of the possibly large width of this configuration. Divide by $m$ and send $m\to\infty$. Exhausting the finite places proves
$$
             \sum_{v\nmid\infty} n_v^K\int\ell_{P'}(T)\,d\nu_v
                             \le h_\infty^L(T).                    \tag{6}
$$
The three limits in this argument concern spatial dilation for a loss, the exponent inside the trace and the multiplicity of $T$ relative to $U$, in that order.

## 5. The place law is forced

For a fixed $w\mid v$ choose $a\in\mathcal O_L$ with $(a)$ a positive power of its prime ideal, possible by finiteness of the class group. Apply (6) to this scalar. At finite places its loss is zero except at $w$, where it is $-\log|a|_w>0$. By the product formula $h_\infty^L(a)=n_w^L(-\log|a|_w)$. It follows that
$$
                      n_v^K\,\nu_v\{w\}\le n_w^L .
$$
Sum over $w\mid v$. The sums are equal, so every inequality is an equality. Disintegrating $\nu_v$ by the place gives exactly (2), and (3), (6) give the required inequalities. In particular selection by the geometric price in §2 has retained the prescribed place degrees, even if $S$ fails to act transitively on the places.

Conversely, restriction of any system satisfying (1) upstairs, mixed as in (2), satisfies (1) downstairs. For a tensor over $K$ the right side is unchanged by the local degree formula. The same applies to the support inequalities and scalar values. Uniqueness under $S$-invariance was proved in §2, because the limiting geometry of any such system agrees almost surely with the given one. Restriction is continuous and affine on systems of laws with their product weak topologies. These systems form compact convex sets. Indeed the support conditions are closed, and on that support each integral loss is the supremum of nonnegative continuous differences at positive integer dilations. Its integral is lower semicontinuous there. Use all finite subsums in (1). The continuous affine bijection from the invariant systems is thus a homeomorphism with affine inverse.

## 6. Towers

Fix a prolongation of the geometry to $\overline{\mathbf Q}$ using AP-007.10a. For finite Galois fields $K\subset L\subset M$ with $L,M$ normal over $K$, write $S_L,S_M$ for the stabilizers of the two geometries over $K$. Restriction maps $S_M$ onto $S_L$. In fact extend any $\sigma\in S_L$ to an automorphism of $M/K$. The transported geometry agrees with the original on $L$, so by the orbit assertion over $L$ one can correct this extension by an element of $\operatorname{Gal}(M/L)$ to preserve the geometry on $M$.

The canonical law over $M$ therefore restricts to an $S_L$-invariant law over $L$. Here, for each place of $L$, we condition on that place after restriction. The place degrees are the ones proved in §5. Uniqueness gives the prescribed canonical law at level $L$. Conversely the law over $M$ is invariant under the subgroup of $S_M$ fixing $L$ pointwise, so it is also the canonical lift from that intermediate system. This proves transitivity of the construction.

For each $v$ take the projective limit over a nested cofinal sequence of finite normal fields. The consistent laws give a probability on compatible places and prices over $\overline{\mathbf Q}$. Every placed array, restriction and sum relation is defined over some finite field. The support bounds and (1) hold there and hence on the union, with the local degree probabilities. For an arbitrary intermediate field $E$ finite over $K$, restrict from any normal field containing it. These restrictions agree by enlarging to a common normal field. If one starts the construction again at $E$ with this induced system and the same geometry, the result is unchanged. Indeed on a finite normal field over $K$ containing $E$ the law is already invariant under the stabilizer fixing $E$, and the uniqueness argument applies over $E$. This proves compatibility through nonnormal intermediates too.

## 7. Two consequences for choices

**Reading conditional losses in the ground field.** For a fixed $v$ and a fixed integral $T$ upstairs, let $B=U(rx)T(y)$ as in §4 with $m=1$. At $\mu_v$-almost every $P$, the conditional expectation of $\ell_{P'}(T)$ under the canonical lift is
$$
     \lim_{n\to\infty}
           \frac{\ell_P(R(B^n))-\ell_P(R(U^n))}{n}.                \tag{7}
$$
In the second trace use $U$ at the same dilated placement, padding to positive width if necessary. Indeed by (6) the finitely many losses being used are almost surely finite. In (4) the weights tend to the uniform probability on $S$ for both tensors. The bounded trace errors disappear, and the losses of $U$ cancel by additivity. Averaging over $S$ gives precisely the conditional expectation, including when there are stabilizers of individual lifted prices. The units of §3 are unnecessary for this identity.

**Information already present at split places.** The $S$-orbit of the place over $v$ is a measurable function of the ground price, almost surely, by the conditional orbit description. Its law assigns each orbit $O$ mass $\sum_{w\in O} n_w^L/n_v^K$. At a completely split $v$ this is a uniform factor with $[G:S]$ outcomes. Thus if even one such $\mu_v$ is concentrated on a single price, the geometry over $L$ is Galois invariant. More generally a system having at most $b$ atoms and no nonatomic part at each finite place has at most $b$ conjugate geometries over the algebraic closure. Indeed every finite Galois extension has completely split primes, and any $b+1$ distinct prolongations would already differ on a common finite normal field.

**Scope.** These are paper proofs. They use (1) on the ground field, available from [AP-007.8d](construction-of-the-joint-prime-prices.md) and [AP-007.9h](a-disk-from-four-arithmetic-prices.md) for a suitable starting geometry. The construction imposes no finiteness assumption on the ground laws. It does not show that they are point masses, that the geometric orbit is trivial, or that lifts without the stated invariance are unique.


**Audit.** Independent checks covered 4,320 selections on split-place fibers, 1,680 tagged-softmax first-order tests, and 96 exact scalar powers in a split quadratic completion. Removing the exposing factor, reversing the spatial and tensor-power limits, or using the bare one-site trace can give the wrong quantity. The exact local-degree marginals follow after recovering the height bound; they are not assigned by choosing an orbit representative. The uniqueness assertion is only for the stated stabilizer-invariant lift of a fixed geometric prolongation.
