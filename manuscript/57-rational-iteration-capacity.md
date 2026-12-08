# 57 — A different common A-analytic germ from rational iteration

**Status:** actual nonalgebraic integral common germs with a nonlinear iteration identity, adapted open continuation across the unit Gauss point at all bad primes, and exact capacity of the constructed domains. Their total capacitary tangent degree is strictly negative, approaching zero with increasing iteration degree. No positive global gain or abc proof. Track F0.5c-B. Independent review pending. Unlike the mirror stencils and nome products, the construction is based on the attraction of a rational self-map; no monodromy or Cartier primitive is used.

## RI1. A common arithmetic-dependent analytic germ

Let $A>1$ and $d\ge2$ be integers. In the abc benchmark take $A=abc$, but the construction works for any such integer. Define
$$P(t)=\frac{A t^d}{1-t^d},\qquad
G(t)=\sum_{n\ge0}P^{\circ n}(t),$$
where $P^{\circ0}(t)=t$. The sum defines a formal series in $\mathbb Z[[t]]$: every iterate has integral Taylor coefficients and its first nonzero term has degree $d^n$, so each coefficient receives finitely many contributions. In particular it is a single common characteristic-zero germ, satisfying the actual identity
$$\boxed{G(t)=t+G(P(t)).}$$
This identity follows by reindexing and holds in every domain where the right side is defined by meromorphic continuation. For each place the sum converges on a sufficiently small disk because $P$ strictly contracts there, as an analytic map with a superattracting fixed point. Its formal graph is smooth and integral over the standard smooth affine model (the first coordinate is the parameter). Thus it is A-analytic by Bost–Chambert-Loir, Proposition 3.8, whose actual hypothesis is a smooth integral formal extension and local analyticity everywhere. The proposition and the capacity formula below were checked in the PDF, pp.13 and 31.

**Nonalgebraicity.** Let $\tau\in(0,1)$ be the unique positive solution of
$$A\tau^{d-1}=1-\tau^d.$$
Existence and uniqueness follow from monotonicity of the left and right sides on that interval. It is a repelling fixed point of the real rational map, since
$$P'(\tau)=d/(1-\tau^d)>1.$$
For $0<t<\tau$ the iterates decrease to zero; on the complex disk $|t|<\tau$ they converge to zero uniformly and geometrically on smaller closed disks, by $|P(t)|\le A|t|^d/(1-|t|^d)<|t|$. This proves convergence of the series there. As $t\to\tau$ from below, its sum tends to infinity: for any fixed number of summands they tend to $\tau$.

On the other hand $G(t)=O(1+\log(1/(\tau-t)))$ along this interval. In a sufficiently small left neighborhood of $\tau$ the derivative is bounded below by some fixed $\kappa>1$. The distance from $\tau$ therefore increases by a factor at least $\kappa$ at every iteration still in that neighborhood, by the mean value theorem. The number of these iterations is at most a constant plus $\log(1/(\tau-t))/\log\kappa$. Their summands are bounded by $\tau$, and the remaining tail is bounded uniformly by the geometric contraction on the compact subinterval below the chosen neighborhood. An algebraic function unbounded at a finite point along this branch has a Puiseux pole with positive rational power of the inverse distance. It cannot have this slower unbounded growth. Consequently $G$ is nonalgebraic.

## RI2. Genuine open continuation through every bad unit boundary

For each finite prime $p$ let
$$
\Omega_p=\{t\in\mathbb P^{1,\mathrm{an}}_{\mathbb Q_p}: |1/P(t)|_p>1\}.
$$
Include zero, where $1/P$ has a pole. This is an open adapted domain. For a good prime $p\nmid A$ it is exactly the open unit disk: use the strict inequality $|1-t^d|>|t|^d$. At $p\mid A$ the complement consists of the inverse image of the closed disk $|u^d-1|\le |A|$ under $u=1/t$. Over the completed algebraic closure it is a finite union of closed disks, all in $|u|=1$, and hence also a finite union of closed disks in the $t$ frame. To see the disk description, choose a nearest root of $u^d-1$ and let $r$ be the distance to it. The distances to the other roots are the maxima of $r$ and the corresponding root-to-root distances, by the ultrametric inequality and the nearest-root choice. The inequality for the product of distances cuts out an initial interval of radii. Taking the finitely many resulting disks gives the asserted complement (the same description includes its Berkovich boundary points). This works also when several roots have the same residual value. Therefore the complementary open is connected, defined over the ground field, and contains both the mark and the Gauss point of the unit disk when $p\mid A$. At such primes it even contains infinity, where $P(\infty)=-A$.

On every $\Omega_p$ the map $P$ takes values in the open unit disk. The original germ $G$ converges on that disk since $|A|_p\le1$ and $|P(t)|_p\le |t|_p^d$ there. Consequently $t+G(P(t))$ is an actual meromorphic function on the whole adapted open, with at most the ordinary pole of $t$ at infinity. It agrees with the formal germ at zero by RI1. Thus the enlarged continuation does not rely on every iterate remaining in its initial Taylor disk; the first rational step supplies the common meromorphic identity across the old boundary.

## RI3. Exact capacity and the remaining deficit

The rational function
$$1/P(t)=A^{-1}(t^{-d}-1)$$
has just the one pole at zero, of order $d$, with leading coefficient $A^{-1}$. Bost–Chambert-Loir Example 5.12 (equation (5.13), p.31) gives the capacitary **radius**, the reciprocal of the norm of the tangent frame $\partial/\partial t$, as
$$
\rho_p=|A|_p^{-1/d}.
$$
At infinity use the actual disk $|t|<\tau$ from RI1; its capacitary radius is $\tau$. The complement is nonpolar and the disk is conjugation invariant. We make no assertion that these domains are the maximal meromorphic continuations of $G$.

Summing the logarithms of these radii with the rational adelic normalization gives the exact degree for this collection:
$$
\begin{aligned}
D_{\rm cap}
&=\frac1d\log A+\log\tau\\
&=-\frac{\log A}{d(d-1)}+\frac{\log(1-\tau^d)}{d-1}<0 .
\end{aligned}
$$
Since $A\tau^d=\tau(1-\tau^d)$ and $\tau<1$, one has $\tau^d\le1/(A+1)$, whence
$$
0<-D_{\rm cap}\le
\frac{\log A}{d(d-1)}+\frac{\log(1+1/A)}{d-1}.
$$
For each fixed $A$ this tends to zero as $d$ increases; for growing $A$ it is an explicit uniform deficit. It contains the **full** prime-power height $\log A$, not the reduced support. This genuinely different continuation mechanism therefore still has a nonpositive total degree. Neither the integer degree parameter nor nonalgebraicity proves a positive gain on exceptional abc triples. A successful extension would require additional arithmetic coupling that breaks this neutral budget without losing the verified A-analyticity or introducing a false exact global norm target.

The companion script checks the actual integral Taylor germ by two independent finite methods: summing truncated rational iterates and solving its triangular functional-equation recursion. All twenty tests for $A=2,6,30,210$ and $2\le d\le6$ through degree 32 passed. The open-continuation and capacity assertions are proved above, not inferred from these truncations.
