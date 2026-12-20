# Three retained sites for the height comparison

**AP-007.8b · Outstanding, scoped.** We construct the geometric input to the arithmetic comparison with **exactly three retained sites**, independent even of the accuracy or configuration being tested. The entire retained information is a neighborhood of one trilinear price. No positions of a fine mesh need be supplied as boundary data.

The role of the two estimates is that in [OpenAI's adelic comparison, A4](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L928-L985) and [CP110-B §4](../intrinsic-comparison/planar-obstruction.md#4-why-simultaneous-small-errors-would-give-a-forbidden-comparison). We replace the line constraints by three shared labels per small square. Their sizes are set by a weighted sum of distances which singles out the center of the square. We retain the ideas of averaging the placement and passing to a minimal price at small scales. The proof here uses a moving comparison distance for the small scales and finite barycenters for the averaging. It does not import either square estimate.

## 1. Statement

Work over a countable field, with ordinary spectral prices. We call a chosen subclass of them modular. We require that the class be preserved by restriction to sublists, grouping, multiplication of price and distance by a common positive number, and limits of prices on bounded finite configurations. Require also that modular prices have complete geodesic extensions in the class. These hypotheses hold for the [blocked modular prices](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L741-L830) used below. They are the only extra hypotheses about the modular class in this proof. Ordinary metric facts and geodesic determination are as in [AP-007.7i §2](when-a-three-site-price-is-euclidean.md#2-valued-geometry-on-the-necessary-finite-lists). In particular we use joint convexity on simultaneous geodesics, the $\mathrm{CAT}(0)$ inequality, and the bound on moving each index by its log dimension times the distance moved.

Suppose $H$ is a homogeneous modular Euclidean plane price, minimal among homogeneous modular plane prices under pointwise order. Then any modular plane price $P\le H$ equals $H$. Indeed $P(T;tx)/t$ decreases to a homogeneous modular price as $t\downarrow0$, by convexity from coincident positions and the transport bound. Its limit is below $P$ and hence below $H$. Apply minimality. All plane prices use mean width as the scale of a finite set.

Fix three vertices $A$ of an equilateral triangle containing $[-1,2]^2$ in its interior. Normalize the ordinary spectrum on $A$ with scale $W(A)$. A full extension of a price there retains its values on those three sites. It may have larger scale on the full list and unrestricted locations for all the other sites. We use neighborhoods in the topology of pointwise convergence on trilinear tensors.

Let $T\ne0$ have its legs at a finite list $S$ of offsets in $\mathbf Z^2$, including zero, and let $\mathcal L$ be a finite list of nonzero alternative arrays with the same positions. Fix $W_*$ strictly greater than the length of a chosen tree on the offsets, allowing repeated positions. For an integer $J>0$ take hidden sites at the formal grid indices
$$
     X_J=\{0,\ldots,J-1\}^2,\qquad
     I_J=\{x\in X_J:x+S\subseteq X_J\}.
$$
Place one copy of $T$ at $x+S$ for each $x\in I_J$. These indices merely specify which legs coincide. A spectral extension decides the actual metric.

**Theorem.** For any $\epsilon>0$ there is a number $B\ge0$, a neighborhood $\mathcal U$ of $H|_A$ in the ordinary spectrum, and for all sufficiently large $J$ a product $D_J$ of shared labels on the vertices and grid sites. Each label touches one vertex. Their total log size is $O(J)$. Put
$$
                    G_J=D_J\prod_{x\in I_J} T_{x+S}.
$$
Then the following hold.

1. Every modular full extension of a price in $\mathcal U$ satisfies
$$
                            p(G_J)\ge J(B+H(T)-\epsilon).           \tag{1}
$$
2. Every ordinary price in $\mathcal U$ has an ordinary full extension with $p(D_J)\le J(B+\epsilon)$, the scale of every tile at most $W_*/J$, and simultaneously
$$
       J p(L_{x+S})\le H(L)+e_x\qquad (L\in\mathcal L),
              \qquad e_x\ge0,\quad\frac1{|I_J|}\sum_x e_x\le\epsilon .
                                                                    \tag{2}
$$

The hidden list can grow quadratically. The number of shared labels in $D_J$ is bounded independently of $J$. Their log Frobenius norm is $O(J)$ as well.

## 2. Three anchors and their interpolations

Consider any sequence of prices on $A$ tending to $H|_A$ and any extensions in complete geodesic spaces. For $x$ in the model triangle let $a_n(x)$ be the point obtained by the two successive geodesic interpolations with the barycentric coordinates of $x$. Interpolate first on one side and then towards the opposite vertex. For the vertex itself use the endpoint. As $n\to\infty$ the distances of these points converge uniformly to the model distances, and the values of any fixed tensor on configurations of these points converge uniformly to its model values.

Indeed, in an ultralimit the anchor prices agree with $H$ on all trilinear arrays. By geodesic determination their filled hull has the prescribed distances and prices. Each interpolation with convergent parameters passes to the limit by continuity of geodesics. Compactness of the parameter sets gives the uniform assertions by contradiction. This argument also applies if a bounded number of points at bounded distance from the anchors is carried along without prescribing their mutual distances. Only bounded configurations in the extensions are used. Their scales are bounded by tree lengths, so normalized prices on each fixed tensor have compact bounds.

Write $\lambda_i(x)$ for the barycentric coordinates with respect to the three vertices $a_i$, and for $x\in[0,1]^2$ put
$$
       s_i(x)=\lambda_i(x)\|x-a_i\|,\qquad
       b(x)=\sum_i s_i(x)\|x-a_i\| .
$$
The weights are uniformly bounded above and away from zero. The function $\sum_i s_i(x)\|z-a_i\|$ is strictly convex, since the anchors are noncollinear, and its gradient vanishes at $x$. In any exact extension of $H|_A$ its unique minimum is still $b(x)$ at the corresponding point. Project to the closed convex triangle, using the squared projection inequality to get a strict decrease outside it.

Consequently, for the sequences above,
$$
             f_{n,x}(z)=\sum_i s_i(x)d(z,a_i)-b(x)\ \ge\ -o(1)       \tag{3}
$$
uniformly in $x,z$. For any fixed $\eta>0$ there is $c_\eta>0$ such that, eventually,
$$
             d(z,a_n(x))\ge\eta\quad\Longrightarrow\quad
                    f_{n,x}(z)\ge c_\eta d(z,a_n(x)).               \tag{4}
$$
For distances tending to infinity both conclusions follow by the triangle inequality and the positive lower bounds on the weights. At bounded distances take an ultralimit as before, allowing $x$ to converge as well, and use uniqueness of the minimum. The same proof allows (3) with any prescribed positive accuracy throughout a sufficiently small neighborhood of $H|_A$.

## 3. Averaging placements

We give details of the regularization used on the hidden positions. A probability measure of finite support in a complete $\mathrm{CAT}(0)$ space has a unique barycenter minimizing mean squared distance. Existence and the variance inequality follow from the midpoint argument of [AP-007.7h §2](a-trilinear-test-for-the-modular-plane.md#2-a-formula-for-each-array). It belongs to the closed convex hull by projection. For a finite joint distribution, evaluating a Lipschitz geodesically convex function at the componentwise barycenters gives at most its expectation. To verify this take independent draws of the tuple and update each component towards draw $k$ at fraction $1/k$. For each component the expected squared distance to its barycenter is at most its variance divided by $k$, by the squared-distance inequality and the variance inequality conditional on the previous tuple. Geodesic convexity bounds the expected function along these averages by its original expectation, and convergence in mean proves the assertion. This applies to distances and to any fixed tensor price.

Let $f$ be a finite-image measurable placement on a planar region, and $\rho$ a nonnegative Lipschitz radial nonincreasing probability density supported on a disk of radius $t$. At interior points $x$ at distance more than $t$ from the boundary, let $g(x)$ be the barycenter of $f(u)$ under the density $\rho(x-u)$. Suppose for some nonnegative integrable $E$,
$$
             d(f(u),f(v))\le\|u-v\|+E(u)+E(v).
$$
Then
$$
                   \operatorname{Lip}(g)\le1+2\operatorname{Lip}(\rho)\|E\|_1 .
                                                                    \tag{5}
$$
For two centers couple the common part of their translated densities identically and the excess parts by reflection in the perpendicular bisector. All reflected displacements point from the first center to the second, so their expected length equals the distance of the centers. The excess density on either side is at most $\operatorname{Lip}(\rho)$ times that distance. Apply the barycenter inequality for distance.

Suppose $f=f_n$ satisfies $\int d(f_n(u),a_n(u))\,du=o(1)$ on a fixed bounded region within the triangle. Take $E$ to be this pointwise distance plus the uniform distance error of §2. For fixed $t$ the averages have Lipschitz constant $1+o(1)$ and are uniformly $o(1)$ from $a_n(x)$. For the latter assertion one may replace $a_n$ by a nearest mesh sample with uniformly vanishing error. Averaging $f_n$ or the mesh sample changes the result by $o(1)$ by the coupling bound and boundedness of the density. For the mesh sample, pair $u$ with $2x-u$. Their image midpoint has distance $o(1)$ from $a_n(x)$ by the squared midpoint inequality and the uniform comparison of distances. The mean squared distance to any point is at least the mean of one quarter the squared pair distance plus the mean squared distance to the pair midpoints. At $a_n(x)$ the first term alone accounts for the mean up to $o(1)$, proving the assertion for the minimizer.

## 4. Values at spacing $1/J$

Suppose $J=J_n\to\infty$ and $g=g_n$ has Lipschitz constant $1+o(1)$ on a fixed open square, staying uniformly $o(1)$ from $a_n$ on compact subsquares. For a fixed nonzero array $U$ on offsets $w_i$ and $x$ sampled by area on a compact interior subsquare, one has
$$
      \left(Jp_n(U;(g(x+w_i/J))_i)-H(U;(w_i)_i)\right)_+
                                    \ \longrightarrow\ 0
                   \quad\text{in mean}.                            \tag{6}
$$
In modular extensions the **absolute** difference tends to zero in mean.

Here is a proof using a common moving target distance. Choose $\delta$ independently uniformly on a small interval $[\delta_0,2\delta_0]$ so all positions below remain interior. Write $h=1/J$. For a fixed offset $w$ the function
$$
             F_n(x,\delta)=d(g(x),g(x+\delta w))
$$
is $\delta\|w\|+o(1)$ uniformly, including on a neighborhood of the integration region. Thus
$$
       h^{-1}\big(F_n(x,\delta)-F_n(x+hw,\delta-h)\big)
                                      \ \longrightarrow\ \|w\|       \tag{7}
$$
in mean. Indeed the integral of the difference of the two error terms cancels on the overlap of the two integration regions, with remaining measure $O(h)$. After division by $h$ the integral tends to zero. The expression is bounded above by $(1+o(1))\|w\|$ by the Lipschitz bound, proving convergence in mean. In particular the distance from $g(x)$ to $g(x+hw)$ divided by $h$ tends to $\|w\|$ in mean too.

Replace $g(x+hw)$ by the point at fraction $h/\delta$ from $g(x)$ towards $g(x+\delta w)$. The expected squared displacement is $o(h^2)$. In fact, putting $F=F_n(x,\delta)$ and $D$ equal to the left side of (7), the squared-distance inequality bounds it after division by $h^2$ by
$$
 (1-h/\delta)(1+o(1))\|w\|^2
       -2FD/\delta+(h/\delta)D^2+F^2/\delta^2 .
$$
Both $D$ and $F$ are uniformly bounded on the integration region: for $D$, use the two-sided triangle inequality since the two distances have the same target. Thus (7) and uniform approximation of $F$ give mean displacement squared $o(h^2)$ even if microincrements fail pointwise. For $w=0$ the replacement is exact. Use the same $\delta$ at all indices. By joint convexity from coincident positions, the scaled price at the replacements is at most $1/\delta$ times the price at the targets. By §2, homogeneity and translation invariance, this upper bound converges uniformly to $H(U;(w_i)_i)$. Transport proves (6).

To see the last assertion of the claim, suppose a fixed deficit persists on sets of area bounded below. For every finite list, (6) and the distance assertion apply also to shifted pairs, by enlarging the compact square slightly. Select points in those sets with vanishing upper errors and distance errors on growing lists of all rational placements and all tests over the countable field. Take the limit of prices multiplied by $J$ at those points. On bounded lists they are bounded by tree lengths times log rank. The result is a modular plane price on rational placements, hence on the entire plane by transport. It is below $H$ and strictly smaller on the chosen test, contradicting minimality. Include the particular offsets under test in the countable lists. The prices at this scale are uniformly bounded for each fixed test, so convergence in measure gives convergence in mean.

## 5. The shared labels

Here are choices of constants and neighborhoods that work in the theorem. Let $M\to\infty$ through integers, $m=M^3$ and partition $[0,1)^2$ into $m^2$ equal squares with centers $c$. For each $c$ and each vertex $a_i$, give a common label to that vertex and **all** hidden sites with $x/J$ in this square. Its dimension and the reference cost are
$$
     L_{ci}=\left\lceil\exp(JM s_i(c)/m^2)\right\rceil,\qquad
     B=B_M=\frac M{m^2}\sum_c b(c).                                 \tag{8}
$$
Their product is $D_J$. Take $J$ large enough at each $M$ that every square is occupied, the number of grid points in each is at most $2J^2/m^2$, and $m^2/J=o(1)$ along these choices. The total log size is $O_M(J)$.

We check the estimates along arbitrary sequences of extensions with $M$ growing and $J$ sufficiently large as above. Shrink the neighborhoods of $H|_A$ as $M$ grows to ensure convergence to that price, (3) with error $M^{-2}$, and the additional finite comparisons specified below. This is possible by §2 and countability of trilinear tests. The theorem fixes one $M$ and its neighborhood before taking all sufficiently large $J$. If no such pair works, choose violations along $M\to\infty$ with $J\ge M m^2$ and all the finite comparisons imposed. For the lower bound the smoothing radius $t>0$ is fixed along that sequence; take $t\downarrow0$ only after the limit. The locking constant in (4) is for fixed $\eta>0$, not uniform as $\eta\downarrow0$.

### Lower bound in modular extensions

Write $z_x$ for the location of each hidden site in any such extension, passing to its complete geodesic realization. The price per log size of a common label is at least any distance between its sites. Thus the group at $c$ costs at least
$$
         \frac{JM}{m^2}
                   \left(b(c)+\max_{x/J\text{ in the square}} f_{n,c}(z_x)\right).
$$
All the label groups together cost at least $J(B-o(1))$ by (3). If (1) fails, the tiles have nonnegative prices so the average over the squares of the displayed maxima of $f_{n,c}$ is at most $H(T)/M$. By (3)–(4) the mean over the squares of the **maximum distance** from their sites to $a_n(c)$ tends to zero. Indeed it is at most $\eta$ on squares where all sites are closer than $\eta$. On the rest use (4) and the vanishing mean of the positive parts of the maxima. Now send $\eta$ to zero.

Define $f_n$ to equal $z_x$ on the grid square with lower left corner $x/J$ and side $1/J$. Its mean distance from $a_n$ tends to zero by the count bound and §2. Use §3 at fixed small radius $t>0$. On a compact square $Q$ inside the region of averaging, the resulting $g_n$ has the hypotheses of §4. Hence
$$
    \int_Q Jp_n(T;(g_n(u+w/J))_{w\in S})\,du
                          \longrightarrow |Q|H(T).
$$
By the barycenter inequality for the price, the integral is at most the integral with the original step map averaged over common translations with density $\rho$. For each translation this is bounded by $J^{-1}\sum_{x\in I_J}p_n(T_{x+S})$, since the offsets are integral, the step map is constant on grid squares of area $1/J^2$, and all the terms are nonnegative. Let $Q$ fill the interior up to the strip needed for $t$, and then take $t$ arbitrarily small. This gives the required lower bound on the tile sum and contradicts failure of (1).

### Upper bound in an ordinary extension

Start from an arbitrary price in the chosen neighborhood and its complete geodesic realization. We may choose the hidden sites in that space. Approximate $a_n$ on a fixed neighborhood of $[0,1]^2$ by a nearest mesh sample as in §3. Average the sample with radius $1/m$. Choose the mesh so fine, and then the neighborhood so small, that (5) gives Lipschitz constant at most $1+1/M$. This uses the mesh spacing and the uniform distance error of §2 times the Lipschitz constant of the density at this **fixed** radius for each $M$. The averaged points $g_n$ stay uniformly $o(1)$ from $a_n$ since all sampled points lie within $1/m$ plus the mesh error in model coordinates.

At $x$ put the hidden site at $g_n(x/J+u)$, with $u$ uniform on $[0,1/J)^2$, common to the grid. For any one square centered at $c$, all its points lie in the closed convex hull of samples whose model positions are within $5/m$ of $c$, for $J$ sufficiently large. The scale of these points together with vertex $a_i$ is at most that of these finitely many samples together with $a_i$. Indeed a common label can be copied throughout a closed geodesic convex hull at zero cost by convexity, erasure and continuity. Require in the choice of the neighborhood above that the last finite scale be within $1/m$ of its model value, for every square and vertex. This is a finite list at each $M$. Its model value is at most $\|c-a_i\|+O(1/m)$ by containment in the segment plus a disk. Consequently, uniformly in $u$,
$$
            p_n(D_J)/J\le B+O(M/m)+O(m^2/J)=B+o(1).
$$
The scale on each tile is at most $W_*/J$ by the Lipschitz bound and our tree. Finally the expectation over $u$ of the mean of the maximum positive excess in (2) tends to zero by (6) for the finite list. The grid squares of origins have disjoint interiors, their area tends to one, and all are inside a fixed compact subsquare of the averaging region. Some $u$ therefore gives (2). Restricting to these positions gives the required extension. This proves the theorem.

**Scope.** The proof takes a minimal homogeneous modular plane as input. For the arithmetic application, the prices tested on the retained sites are always ordinary trilinear prices, while the lower estimate concerns modular extensions. No local prime laws enter these estimates.

**Provenance and audit.** [Persistent's original proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5c9b92baad328b4f11e1211d361ecf7e7cf11c9a/research/foundations-rebuild/three-retained-sites-for-the-height-comparison.md). The audit checked the locking inequalities, the common moving distance, the exact boundary-cell count and the order of smoothing and mesh limits. The lower estimate is universal in full blocked extensions, the upper existential in full ordinary extensions. Neither is a construction of the initial modular geometry.
