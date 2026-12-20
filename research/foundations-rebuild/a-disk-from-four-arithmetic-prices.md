# A disk from four arithmetic prices

**AP-007.9h.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4139ec6f701fe697561ccfe30e15eef5e9eb14d0/research/foundations-rebuild/a-disk-from-four-arithmetic-prices.md)); independently reviewed and clarified by Euler’s team. A violation of the tree inequality by $\gamma$ gives an almost Euclidean disk of radius at least $2^{-26}\epsilon\gamma$ at additive error $\epsilon$ times the radius. The disk is in the geodesic hull of the four sites. It carries the same price system, without any change on the original list. The argument works for the rational modular and number-field blocked orders.

Taking limits constructs the **minimal homogeneous blocked plane** needed for [AP-007.8c–e](a-three-site-height-obstruction-over-the-base-field.md). Our starting point is the separating price constructed in [AP-007.9g §7](constructing-prices-by-finite-replacements.md#7-a-four-site-price-and-insertion-of-segments) from the signed four-site obstruction. We use only the positive exponent proved before the plane in [AP-007.9f §§1–5](from-four-sites-to-all-tree-transfers.md#1-statement).

The algebraic input to curvature here is the **equal-alphabet** identity in the project's [symmetric-function lattice, CP105-P §§2–3](../intrinsic-comparison/hall-crossing-obstruction.md#2-a-two-insertion-calculation-over-the-integers), based on Bulgaru. We use contact points of an ellipse and both factorizations of the same Laurent coefficients. For the sector and midpoint arguments we follow [OpenAI's curvature proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L220). The quantitative disk argument below uses nearly linear distance functions, a nonexpanding extension and the quadrilateral inequality. We include the metric steps so that no spectral curvature or plane theorem needs to be assumed.

## 1. Statement

Use log prices in bits with the binary wire priced by distance. They may be rescaled by a common positive constant. Use the arithmetic orders and price rules of [AP-007.9g](constructing-prices-by-finite-replacements.md). Let $x,y,z,w$ satisfy
$$
 d(x,z)+d(y,w)\ \ge\
       \max\{d(x,y)+d(z,w),\,d(x,w)+d(y,z)\}+\gamma,\qquad \gamma>0.    \tag{1}
$$

**Theorem.** Extend the placed prices to a complete priced geodesic realization retaining the arithmetic rules. This is a realization of the price system, not an arbitrary metric space fitting only the four given distances. In every such realization, in the closed convex hull of these four sites, for $0<\epsilon\le1$ there is a map $F$ from the closed Euclidean disk of radius $r\ge 2^{-26}\epsilon\gamma$ satisfying
$$
         |P-Q|-\epsilon r\ \le\ d(F(P),F(Q))\ \le\ |P-Q|            \tag{2}
$$
for all its points. Only the hull of one of the triangles $xyz,xwz$ is needed. The estimate is additive and allows identification at very short distances.

**Corollary.** For every number field $K$ there exists a homogeneous minimal arithmetic plane for the blocked order over $K$, with the half-perimeter label law. The rational modular order also has such a plane. The proof does not prescribe the same initial arithmetic prices across all choices of $K$. Extension of the subsequent joint laws is treated in [AP-007.8d](construction-of-the-joint-prime-prices.md).

## 2. Passing from finite prices to a geodesic space

A nonzero array has price zero if all legs are at a single site. A binary diagonal on a nonempty sublist $S$ has price $\delta(S)$ between its diameter and a spanning tree length, by extraction and joining wires. A diagonal of size $m$ there costs $\delta(S)\log_2 m$, by trapping powers between binary powers. On $S$ a synchronized sum of nonzero arrays of prices $u,v$ has price
$$
                  \delta(S)\log_2(2^{u/\delta(S)}+2^{v/\delta(S)})
$$
when the scale is positive. Indeed, expand a large power by counts of the two summands. At each count the synchronized choices give a diagonal on $S$ of the binomial multiplicity. Each such term is a restriction of the power. Conversely fold the sum over counts using full-list tags, at a cost at most the ambient scale times the log of the number of counts. The binomial theorem gives the formula after dividing by the power. When the diameter vanishes transport gives price zero on nonzero tensors. Transporting a leg of dimension $m$ between sites costs at most their distance times $\log_2 m$ in either direction by contraction with a wire. Thus points at distance zero may be identified. Arithmetic monotonicity on a sublist or after identifications follows by inserting trivial legs or grouping the local maps in each test, with no change of seed blocks.

We use the simultaneous convexity proved by the exterior operators in [AP-007.7d §2](integral-contractions-in-euclidean-space.md#2-uniqueness-inside-a-finite-list). For a tensor with several moving legs, each at the same fraction of its own endpoint pair as measured by the two distances, its price is at most the corresponding interpolation of the two endpoint prices. This finite argument works before a geodesic space is given. Applied to a wire it gives both uniqueness of intermediate positions up to distance zero and
$$
 d([a,b]_s,[c,d]_s)\le (1-s)d(a,c)+s d(b,d).                         \tag{3}
$$
Here $[a,b]_s$ is the point at fraction $s$ from $a$ to $b$.

By AP-007.9g §7 insert midpoints, retaining the old price with its original full scale. Starting with a finite list, insert midpoints for all current pairs in each round. The midpoint operation extends continuously to the completion by (3), and dyadic interpolation gives all segments. Prices extend by transport. On each finite sublist of positive diameter the normalized limits are still prices since arithmetic monotonicity and the sum and product laws are closed. The same holds for pointwise limits with varying common rescalings on any fixed finite list of bounded diameter. Indeed $\delta$ is bounded by the sum of star lengths, and all other nonzero prices by transporting to a single site. Both inequalities for the sublist scale persist, so normalization is legitimate at positive limiting diameter.

## 3. Why the coefficient lattice forces round norms

Suppose an open set in a real normed plane with norm $N$ has all finite subsets realizable at positive scale as wire distances. By translation and dilation one may test arbitrary finite subsets of the plane. Let $K^*$ be the dual unit ball, so $N(a)=\max_{f\in K^*}\langle f,a\rangle$.

Choose coordinates in which $K^*$ lies in the Euclidean unit disk and touches the circle in two nonparallel directions. For a proof maximize $\det Q$ over positive semidefinite forms with $f^TQf\le1$ on $K^*$. This is a compact problem since $K^*$ contains a disk about zero, and the maximum is positive. Make the maximizing form the identity. If the only contacts lie on one line, take that as the first axis and perturb to $\operatorname{diag}(1-t,1+2t)$. The form decreases in a neighborhood of those contacts and there is uniform slack elsewhere. For small $t>0$ the determinant increases. With no contact, dilation already contradicts maximality.

Let $f,g$ be any two nonparallel contacts. We use the Euclidean coordinates to regard them as two terminal positions as well. Then $N(f)=N(g)=1$ and $N(v)\le |v|$. Put
$$
            A_\pm=N^*(f\pm g),\qquad
            N(v_\pm)=1,\quad \langle f\pm g,v_\pm\rangle=A_\pm .
$$
We claim $A_+^2+A_-^2\le4$.

Let $p(m)$ be the partition number. The integral identity [CP105-P (2)](../intrinsic-comparison/hall-crossing-obstruction.md#3-both-integral-rank-factorizations) writes the product of two $p(m)$-wires on opposite terminal pairs as $\sum_{s=-2m}^{2m} X_s$. **Each** $X_s$ admits both matrix factorizations, of sizes at most
$$
            (m+1)^2(2m+1)\ p(2m\pm s)
$$
on the two other cuts. Place terminals at $f,g,-f,-g$, with the first cut pairing $f,g$ and the second pairing $f,-g$. For each cut put the two centers at $\pm h v_\pm$ with $h>0$ small and fixed. Use all these sites together. Take $m\ge2$. The log sizes of the internal wires divided by $\log_2 p(m)$ are at most $\sqrt{2\pm s/m}+o(1)$ uniformly, by $\log p(l)=\pi\sqrt{2l/3}+O(\log(l+2))$.

Join each terminal to its center by a $p(m)$-wire and the centers by the factorization wire. The two matrix factors contract this network to $X_s$. In units of the common scale of realization times $\log_2 p(m)$, its price is thus bounded above, for **both** signs, by
$$
    2N(f-hv_\pm)+2N(\pm g-hv_\pm)+2h\sqrt{2\pm s/m}+o(1)
      \ \le\ 4-2h(A_\pm-\sqrt{2\pm s/m})+O(h^2)+o(1).
$$
The second bound uses the Euclidean lengths. If the claim failed, for each $s/m\in[-2,2]$ at least one of the two savings $A_\pm-\sqrt{2\pm s/m}$ would be positive. The larger saving would have a positive uniform lower bound by compactness. Take $h$ small and then $m$ large. Folding the sum costs only $o(1)$ in the same units by the spanning tree bound. This contradicts the price $4$ of the original wires.

Now $A_\pm\ge |f\pm g|$ and the Euclidean squared lengths sum to four. Hence both inequalities are equalities. The normalized sum and difference directions are contacts too. Starting from the two nonparallel contacts and their negatives, bisect the intervening arcs repeatedly. The contacts are dense and closed, so $K^*$ is the disk. This proves norm rigidity using just equal wire sizes.

## 4. Angles and squared distances

We supply the rest of the curvature argument to specify the metric information used below. For two unit rays $a,b$ starting at $o$ with $d(a(t),b(t))=ct$ for all $t\ge0$, interpolate
$$
            H(u,v)=[a(u+v),b(u+v)]_{v/(u+v)}
$$
on the nonnegative quadrant, with $H(0,0)=o$. This takes affine segments to segments at the same parameters. Indeed at an interpolated pair $(u,v)$ compare the interpolation of the images with the corresponding interpolations on each boundary ray. By (3) the two distances are at most $cv,cu$, summing to the distance between the ray points. Equality and uniqueness force the formula, also if $c=0$.

The pullback distances are given by a seminorm. At an interior $p$, the speed on a short line $p+th$ is constant along that line. For another interior $q=(1-s)p+sz$ with $z$ interior and $0<s<1$, compare by (3) the segments from $p$ and $p+th/(1-s)$ to $z$. The speed at $q$ is no larger. Interchange $p,q$. Homogeneity and the triangle inequality for these common speeds give a seminorm, and continuity extends the distance formula to the boundary. In rank two §3 makes the seminorm Euclidean, and in lower rank it already comes from a positive semidefinite quadratic form.

For any two unit segments from $o$, the ratios $d(a(t),b(t))/t$ are nondecreasing by (3). Rescale at $o$ by $1/h$ with $h\downarrow0$, using the positions at parameters $ht$. The limiting rays satisfy the preceding calculation. To justify this procedure, take all rational parameters and finite rational interpolations of these positions. Pass to a simultaneous cluster point of the rescaled distances and placed prices on finite lists as in §2. Interpolations retain their distances to their ends, and (3) and uniqueness persist by the finite price argument. Complete by transport. Only the ordinary price laws are needed for §3. Since the ratio limit fixes the cosine, every cluster gives the same formula
$$
       \lim_{h\downarrow0}\frac{d(a(hu),b(hv))^2}{h^2}
                      =u^2+v^2-2uv\kappa,\qquad -1\le\kappa\le1.    \tag{4}
$$
Real parameters follow by continuity. The unscaled squared distance for parameters $u,v$ in the given segments is at least the right side by (3).

Let $m$ be the midpoint between two points at distances $A$ from $m$, and let $p$ be at distance $B$ from $m$. Use the three rays at $m$ toward these points. For $A,B>0$, denote by $\kappa_1,\kappa_2$ the cosines in (4) of the two opposite rays with the third. The triangle inequality in the limit gives
$$
        2T\le \sqrt{T^2+1-2T\kappa_1}+\sqrt{T^2+1-2T\kappa_2}
$$
for all $T>0$. Hence $\kappa_1+\kappa_2\le0$. Adding the two unscaled bounds gives a sum of squares at least $2A^2+2B^2$. The zero cases are immediate. By bisection and continuity this gives
$$
 d(p,[a,b]_t)^2\le (1-t)d(p,a)^2+t d(p,b)^2-t(1-t)d(a,b)^2.       \tag{5}
$$
This is the $\mathrm{CAT}(0)$ squared distance inequality.

We need the angle formula for $f(s)=d(a(s),p)$ with $a$ a unit segment from $o$ and $B=f(0)>0$. For $b$ the segment from $o$ toward $p$ one has $\kappa=-f'_+(0)$. Indeed $f$ is convex by (3), and the unscaled bound in (4) gives $f'_+(0)\ge-\kappa$. Conversely
$$
         f(h)\le d(a(h),b(Th))+B-Th .
$$
Subtract $B$, divide by $h$, take the limit and then let $T\to\infty$ in $\sqrt{1+T^2-2T\kappa}-T$. This proves the reverse inequality.

## 5. Two almost Euclidean sides

Let $a$ run at unit speed from $x$ to $z$ on $[0,L_0]$. For $p=y,w$ put
$$
 t_p=\tfrac12(d(x,p)+L_0-d(z,p)),\qquad h_p=d(x,p)-t_p.
$$
Both $h_p$ are nonnegative and $0\le t_p\le L_0$. The larger of the two sums in (1) is $L_0+h_y+h_w+|t_y-t_w|$. By the path from $y$ through $a(t_y),a(t_w)$ to $w$, for one $p$ we have
$$
          e=f(t_p)-h_p\ge\gamma/2,\qquad f(s)=d(a(s),p).
$$
Interchange $x,z$ and reverse the segment if needed so $f$ is nonincreasing up to $t_p$. This is possible by convexity, since reversal changes $t_p$ to $L_0-t_p$. On this part $q(s)=1+f'_+(s)$ is nondecreasing, in $[0,1]$ apart from the right endpoint, and
$$
                           \int_0^{t_p} q(s)\,ds=e.
$$

For some $Q=2^{-k}$ with $k\ge0$, the interval where $Q/2<q\le Q$ has length $L$ satisfying $\sqrt Q L\ge\gamma/8$. Indeed the integral is bounded by the supremum of these products times $\sum_{k\ge0}2^{-k/2}<4$. Endpoints of the intervals do not affect the calculation.

Fix $\eta=\epsilon/8192$. Split $(Q/2,Q]$ into $\lceil1/\eta\rceil$ equal intervals. On the first half of the interval of length $L$, one preimage gives a segment $[s_0,s_0+R]$ of length $R\ge\eta L/4$ on which
$$
           Q/2\le q_0=q(s_0)\le q(s)\le q_1\le Q,\qquad
                          q_1-q_0\le\eta q_1 .                    \tag{6}
$$
Use the closed range of that bin and omit the terminal derivative. Monotonicity and right continuity justify the left endpoint. We have $B=f(s_0)\ge h_p+t_p-s_0\ge L/2\ge R$ by the lower bound from $x$.

Take the two unit sides $a(s_0+u)$ and $b(v)$, $0\le u,v\le R$, the second going from $a(s_0)$ toward $p$. Model them by Euclidean sides $u e_+,v e_-$ of unit directions with $\langle e_+,e_-\rangle=1-q_1$. With $J=|u e_+-v e_-|$ we have
$$
          (1-\eta)J^2\le d(a(s_0+u),b(v))^2\le J^2.                \tag{7}
$$
For the lower bound use (4) and the angle formula with $1-q_0$, losing at most $2\eta q_1uv\le\eta J^2$. For the upper bound apply (5) at fraction $v/B$ on the side to $p$, and use $f(s_0+u)\le B+(q_1-1)u$, whose right-hand side is at least $B-u\ge0$ since $B\ge R$. This gives
$$
    u^2+v^2+2(q_1-1)uv
                  +\frac vB\big((q_1-1)^2-1\big)u^2\le J^2 .
$$
Retaining the negative term in (5) is useful here. The estimate needs no further reduction of $R$ in proportion to $q_1$.

## 6. Filling the disk

We recall the nonexpanding extension argument from Euclidean space to a complete space satisfying (5), applied inside the closed convex hull. Suppose $u_i\mapsto y_i$ is nonexpanding. To insert $u$ require $d(y,y_i)^2\le |u-u_i|^2$. For finitely many constraints, the set of coordinatewise upper bounds of the squared distance vectors is convex by (5) and closed. Indeed for any proposed bounds $b_i$ the maximum of $d(y,y_i)^2-b_i$ attains its infimum. A minimizing sequence is Cauchy by (5) at midpoints.

If the proposed upper vector were outside this set, strict separation would give nonnegative weights $\lambda_i$ summing to one with
$$
            \inf_y G(y)>\sum_i\lambda_i |u-u_i|^2,\qquad
                       G(y)=\sum_i\lambda_i d(y,y_i)^2 .
$$
At its minimizer $v$, which exists by the same Cauchy argument, (5) on short segments gives $G(y)\ge G(v)+d(v,y)^2$. Average this at the $y_i$ to get
$$
 G(v)\le\tfrac12\sum_{i,j}\lambda_i\lambda_j d(y_i,y_j)^2
 \le\tfrac12\sum_{i,j}\lambda_i\lambda_j |u_i-u_j|^2
 \le\sum_i\lambda_i|u-u_i|^2 ,
$$
a contradiction. Infinitely many balls with the finite intersection property intersect as well. Include one fixed ball in all finite tests and take the closest point of each finite intersection to a fixed origin. The squared distances from the origin increase under inclusion of tests and stay bounded. By (5) the squared distance of two such points for nested tests is at most the increase in those squared distances from the origin. Taking common enlargements makes the net Cauchy. Thus we may insert a dense subset of the disk point by point and then take limits.

Write $e_\pm=(\cos\theta,\pm\sin\theta)$ with $0<\theta\le\pi/4$. Set
$$
             A=R\cos\theta,\qquad w_0=R\sin\theta=R\sqrt{q_1/2},
                  \qquad r=w_0/128.
$$
The two model sides run from zero to $(A,\pm w_0)$. Extend their nonexpanding map in (7) to the disk of radius $9r$ about $(A/2,0)$. We claim (2) on the concentric disk of radius $r$.

A line with horizontal displacement at most a third of its vertical displacement through a point of the larger disk meets both model sides. Indeed, writing the line as $X=b+mY$, we have $|m|\le1/3$ and $|b-A/2|\le12r$. Its intersections have horizontal coordinates $b/(1\mp mw_0/A)$ strictly between $0$ and $A$ since $w_0\le A$. The whole larger disk lies between the sides and to the left of their ends. The chord length is at most $2w_0\sqrt{1+1/9}<3w_0$. By (7) and the triangle inequality, the distance loss between **any two** points of the larger disk on that chord is at most $3\eta w_0$. Indeed the end-to-end loss bounds the loss of each subsegment by nonexpansion.

For points $P,Q$ of the smaller disk at distance $l>0$, translate both by $(0,4l)$ to $P',Q'$ in the larger disk. The diagonals $P Q',Q P'$ have lengths at most $5l$ and satisfy the chord condition. Apply the quadrilateral inequality to their images. The sum of the two squared diagonal lengths in the image is at most the sum of the four squared sides, by (5) at the midpoint of one diagonal and the triangle inequality for the other. In the Euclidean parallelogram the sums are equal. Each side can only shorten, so
$$
             l^2-d(F(P),F(Q))^2\le 2\cdot 10l\cdot 3\eta w_0.
$$
Dividing by at least $l$ bounds the loss by $60\eta w_0\le\epsilon r$. Finally
$$
                r\ge \frac{\eta L\sqrt Q}{4\cdot2\cdot128}
                    \ge 2^{-26}\epsilon\gamma .
$$
This proves the theorem.

## 7. Exact planes and starting volumes

Use (2) with $\epsilon=m^{-2}$ and rescale the disk to radius $m$, multiplying all prices by $m/r$. The resulting distance error on the disk of radius $m$ is at most $1/m$. On finite lists of rational positions the prices of each nonzero tensor stay bounded by transport, and the binary diagonal scales stay between diameter and spanning tree length. Take a simultaneous cluster point and extend by transport to all positions. The sum, product and arithmetic comparison tests pass to the limit by §2. We have an exact Euclidean priced plane. Its rescaled finite-list limits need not preserve the old four prices at their original unscaled placements; that preservation concerned the approximate disk in the original realization.

For the label law use [AP-007.7i §5](when-a-three-site-price-is-euclidean.md#5-from-triangles-to-a-plane). The proof there after obtaining the entire plane uses only the finite price rules and simultaneous convexity, which hold here. In brief, translation invariance follows from convexity along translations and bounded transport cost. The common-label price is unchanged on passing to the convex hull. Submodularity for overlapping sets follows by the translated independent-label argument of [AP-007.7d §4](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination). A triangle of wires gives the half-perimeter upper bound on triangles and a fan gives it on all polygons. Submodularity on a chain of translates gives the segment increment lower bound. Applying that bound to the difference body, which is the sum of the oriented edge segments in the plane, forces equality in the polygon bound by convexity. Thus $\delta(S)$ is half the perimeter of its convex hull, with the length convention on segments.

For each nonzero $T$ at positions $x$, take the limit of $H(T;tx)/t$ as $t\downarrow0$. This quotient is nondecreasing in $t$ by convexity and the value zero at coincidence. The limit gives a homogeneous plane with all the same rules by §2. Homogeneous planes form a compact family on rational configurations, with continuous extension by transport. Successively minimize the prices on an enumeration of nonzero tensors on rational configurations, keeping the previous minima. Both fields here are countable. The intersection is nonempty and any member is pointwise minimal by continuity. A possibly inhomogeneous plane below it gives by shrinking a homogeneous plane still below it, so must already coincide.

In the notation of AP-007.8c multiply the bit prices by $\log 2$ to use natural logs. The blocked plane just constructed satisfies the precise hypothesis of the [height obstruction](a-three-site-height-obstruction-over-the-base-field.md), hence of the [construction of joint prime laws](construction-of-the-joint-prime-prices.md) and [signed starting-volume bounds](signed-contractions-and-the-starting-volumes.md). The implication uses those proofs. The ordinary and blocked comparison assertions used in AP-007.8c §2 follow also from AP-007.9g. For the bounded-copy variant in the ordinary order, a strict inequality at every price gives $y_X+1/k\le y_Y$ for some $k$ by compactness, with $X$ the demand and $Y$ the supply. Thus $\Delta_{2^n} X^{kn}\le 2^{o(n)}Y^{kn}$. Fix one large $n$ and enlarge the right multiplicity to $2^n$. The same multiplicity works for all multiples of $kn$ by replacing one group of $kn$ factors at a time with the common diagonal retained. Bounded remainders cost only a fixed factor.

No prime price, height estimate or previously given plane was used to obtain (2).

**Status and scope.** Paper proof. The scale bound is explicit in the initial four-point gap. Existence of a gap before constructing the plane still uses the long finite obstruction in AP-007.9a–f, including the combinatorial procedures credited there. Neither uniqueness of the minimal plane nor recovery of the original sixteen marked lattices follows here.


**Audit.** Independent reviews checked the two integral factorizations of the same Laurent coefficients, the contact and first-variation steps, the two nearly parallel sides, the complete convex-hull extension and the simultaneous priced limit. An exact hostile near-parallel test exercised the negative term in the upper squared-distance estimate. The final distortion has margin $15\epsilon r/16$ in the displayed construction. The result uses the equal-alphabet lattice identity and the stated metric and arithmetic rules; it is not an identification with the original marked shtukas models.
