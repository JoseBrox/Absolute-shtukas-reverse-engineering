# When a three-site price is Euclidean

**AP-007.7i.** Start with a price of trilinear arrays over a valued field, of fixed scale, with three equal positive wire lengths. The price extends over an isometric Euclidean triangle exactly when one numerical upper bound is sharp. The test only uses trilinear zero-one arrays. It applies also in mixed characteristic.

This gives a construction on an entire plane from coherent three-site data at increasing sizes. With trivial valuation, one sharp triangle already gives a homogeneous plane by taking a tangent. To preserve the original trilinear price itself under this passage there is one further test at half size.

We use OpenAI's [valued price extension theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L69-L219), [geodesic determination argument](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L221-L269) and [curvature theorem and proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L220). We detail why the metric part works with integral operations even when the field contains no trivially valued subfield. No spectral flat existence theorem or adelic comparison theorem is used.

## 1. The test

Let $\nu$ be a real nonarchimedean valuation on $k$, possibly trivial. A price $p$ on three sites is a finite valued price as in [AP-007.7d §1](integral-contractions-in-euclidean-space.md#1-assumptions-and-finite-prices). It has a fixed scale $D>0$ for the synchronized direct sum. Wire prices are $d(a,b)\log m$ for dimension $m$. Use natural logs.

Let $A$ consist of the three sites, with $d(a,b)=l>0$ on distinct pairs. Identify them with the vertices of a closed equilateral Euclidean triangle $\Delta$ of side $l$. Define
$$
      b(p)=\lim_{n\to\infty}
        \frac{\max\{p(U): U\text{ is a zero-one array of side }2^n\}}
             {n\log 2}.                                          \tag{1}
$$
This is also the supremum by products and the finite format bound.

For now a priced metric space has compatible evaluations on finite lists, with the given wire distances. Every finite set of positive diameter carries a finite valued price, with scale the price of its full binary diagonal divided by $\log 2$. At one point the value is minus the least valuation of an entry. This description allows the scale to vary with the set. We will derive the Euclidean mean width law on a whole plane in §5.

**Triangle criterion.** One has
$$
                         b(p)\le \sqrt3\,l .                        \tag{2}
$$
Equality holds if and only if $p$ extends to a priced metric space on $\Delta$ with the Euclidean distances. In that case the prices on $\Delta$ are unique. In any complete geodesic realization the closed convex hull of $A$ is that same priced triangle.

The upper bound is a bound on a **specified** price. It differs from the maximization over all modular spectral points in [AP-007.7h](a-trilinear-test-for-the-modular-plane.md).

## 2. Valued geometry on the necessary finite lists

We justify three facts. They separate the valuation issue from the Euclidean assertions of the theorem.

**Geodesic extension.** A finite valued price admits a complete geodesic realization. First note that restricting to a sublist gives the appropriate soft maximum with the scale of that sublist. To see this take a power of its direct sum and group the choices by counts. Each block is a product of the original powers with a diagonal of multinomial size on the sublist. Its price is a lower bound by projection. Summing all blocks costs at most the maximum plus the ambient scale times the log number of count vectors. Divide by the power and maximize the limiting expression with the multinomial entropy. This gives the asserted soft maximum, with ordinary maximum for zero scale. All regroupings are integral. The diagonal price per log size is fixed by comparing powers, as for wires. It is at least the diameter and at most the total length of a spanning tree by integral restriction. Zero distances can be identified by transport.

To insert a site between two old sites, the two assignments at the endpoints are extensions of the same scale. The product test of the [extension theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L98-L109) gives an extension bounded on all tensors by their prescribed convex combination. Indeed each product after contraction is bounded separately by both assignments, hence by the combination. The two wire bounds force equality of the prescribed distances by the triangle inequality. One can insert finitely many sites in succession. Keep the original sites in the base when doing so. The scale of any list containing them is then the original scale, by restriction of diagonals in both directions.

The same operation is available over an infinite union of such lists. Impose agreement with the old values, the price axioms on finite lists containing the original sites and the wire bounds for finitely many new sites at a time. Every finite subsystem has the extension just described on its finite base, and the intervals [AP-007.7d (2)](integral-contractions-in-euclidean-space.md#1-assumptions-and-finite-prices) are compact for every nonzero tensor. Thus one may add all midpoints, repeat countably and complete. Prices extend by the transport bound. Joint convexity for equal fractions, including the distance inequality on simultaneous segments, is exactly [AP-007.7d §2](integral-contractions-in-euclidean-space.md#2-uniqueness-inside-a-finite-list). It gives uniqueness and continuity of midpoints, so the completion has midpoints everywhere and dyadic interpolation gives geodesics.

**Determination.** Geodesic constructions over the old sites have unique prices. For one step inserting finitely many sites at specified fractions between old sites, take two realizations. Keep the actual new sites in the first, and introduce duplicates whose endpoint wire bounds and prices on the old sites with the duplicates are bounded above by the second realization. These bounds pass the product test over the old sites because the second realization exists. They still pass over the enlarged base in the first realization. Contracting the duplicate indices leaves exactly the same tensor with trivial extra sites. The product test therefore supplies the desired extension. Each duplicate is at distance zero from its counterpart by AP-007.7d §2. Transport shows the first prices are at most the second, and swapping roles proves equality. Iteration and continuity prove the claim for the closed geodesic hull. This also explains how to compute its prices from the initial data alone, by taking the smallest admissible upper bound for a test together with the prescribed endpoint wire bounds.

**Curvature.** The complete geodesic realization is $\mathrm{CAT}(0)$. Here is the compatibility check with the [ordinary proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L87-L220). Its metric input beyond simultaneous convexity is the following inequality on eight sites. Write $x_+,x_-,y_+,y_-$ for four terminals. For each sign $\epsilon=\pm1$ take two centers $a_\epsilon,b_\epsilon$. For $t,u>0$, $S=t^2+u^2$ and $|\delta|<S$,
$$
\begin{split}
 t\,d(x_+,x_-)+u\,d(y_+,y_-)
 \ \le\ \max_{\epsilon=\pm1}\big\{&
 t(d(x_+,a_\epsilon)+d(x_-,b_\epsilon))\\
 &+u(d(y_\epsilon,a_\epsilon)+d(y_{-\epsilon},b_\epsilon))\\
 &+\sqrt{S+\epsilon\delta}\ d(a_\epsilon,b_\epsilon)\big\}.
\end{split}                                                       \tag{3}
$$
Indeed use the [integral shifted crossing](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L21-L38) on wires of log sizes asymptotic to $nt\log2$ and $nu\log2$. In each summand send the two terms of the matrix factorization from its two centers and use one internal wire for the factorization index. The factorizations are integral over the integers, hence integral for $\nu$. The cost of the ordinary sum is at most the maximum plus the finite scale times $\log 2$. Divide by $n\log2$ and take the limit.

Inequality (3) is purely metric and survives arbitrary rescalings and metric ultralimits. For the blow-up used in the sector argument one also needs uniqueness of geodesics in the limit; this does not follow from a chosen convex bicombing alone.

**Residue price in the blow-up.** Let \(\lambda_i\to\infty\) be the metric blow-up factors and choose representatives for a fixed finite set of points of the limit. The rescaled finite-list scales \(D_i=\lambda_i\delta(S_i)\) are uniformly bounded by the rescaled length of a spanning tree. For each nonzero array over the residue field \(\bar k\), lift its coefficients to a fixed integral array \(U\) with a unit entry. Take the ultralimit of \(\lambda_i p_i(U)\), which lies in \([0,D_i\sum_j\log\dim_j U]\). If two such lifts differ, their difference has fixed strictly positive minimum valuation. Its rescaled price tends to \(-\infty\) by the finite-format price bound. Apply the full soft-maximum bound for two summands in both directions: the effect of this difference tends to zero uniformly in bounded \(D_i\). For \(D_i=0\) the bound is the ordinary maximum. Thus the limit is independent of the lift. The product, integral restriction and synchronized-sum rules pass to the limit by choosing residue-compatible integral lifts of tensors and maps; if a residue result is zero the restriction inequality is automatic. Wire prices give the metric limit distances. This supplies a compatible price over \(\bar k\) with trivial valuation (over \(k\) itself if the valuation was trivial), not an extension of the original valued scalar prices. AP-007.7d §2 now gives actual uniqueness of geodesics in the blow-up. For precision, the norm rigidity argument in the cited proof applies (3) to unit differentiability points $x,y$ of a normed plane realized on an open set. After fitting by a similarity it uses terminals $\pm x,\pm y$ and centers $\pm h z_\epsilon$ maximizing $t f+\epsilon u g$, with $f,g$ the norm derivatives there. Letting $h$ tend to zero forces
$$
           \|t f+u g\|_*^2+\|t f-u g\|_*^2\le2(t^2+u^2).
$$
Otherwise $\delta$ could make both center costs strictly smaller for small $h$. The convex hull of these derivatives is dense in the dual ball, and the inequality and its reverse by substitution give the parallelogram law. The [sector and midpoint proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L180-L220) now applies unchanged. Simultaneous convexity makes two rays whose equal-time distances are linear span a seminormed sector, Euclidean by this norm test. In the metric blow-up at a midpoint the three rays to the two endpoints and a third point have just this linear separation by convexity. The triangle inequality through the third ray gives the squared midpoint inequality, hence $\mathrm{CAT}(0)$. This verifies the extra hypotheses of the ordinary argument for the valued geometry.

## 3. The sharp star

Give a single new site a binary wire to each of the three old sites. After contraction at the new site in power $n$ one obtains all trilinear arrays of side $2^n$ with entries integral for $\nu$. For the supremum per copy, indicators suffice. For any one integral contraction take its $m$th power and group the entries by counts of the original triples. The resulting array is a sum of only polynomially many zero-one arrays times integral scalars, for fixed $n$. The ordinary sum loss is $O(\log(m+1))$ and the scalar contributions are nonpositive. This proves the assertion by dividing by $m$.

The minimum-price part of the [extension theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/prices.tex#L78-L109) thus identifies $b(p)$ with the least sum of distances from the new site to the three old sites in any same-scale extension. In fact for the convex hull $K$ in any of the complete geodesic extensions of §2,
$$
                       b(p)=\min_{z\in K}\sum_{a\in A}d(z,a).         \tag{4}
$$
Every point in that hull supplies an extension. Conversely take a minimizing extension and complete it as in §2. Projection of the new point to the closed convex hull of $A$ does not increase its distances to the vertices, by the nearest point property in a complete $\mathrm{CAT}(0)$ space. The hull has the very same prices and distances by determination. This proves (4), including attainment.

Scale distances by $l^{-1}$ for the metric argument. Write $a,b,c$ for the unit-side vertices, $m$ for the midpoint of $bc$ and $z$ for the point at fraction $2/3$ from $a$ to $m$. Put $h=d(a,m)$. The squared-distance inequality gives
$$
     d(z,a)^2=\tfrac49 h^2,\qquad
     d(z,b)^2,\ d(z,c)^2\ \le\ \tfrac12-\tfrac29 h^2 .
$$
The sum of squares is at most one. Cauchy–Schwarz proves (2). At equality all three distances are $1/\sqrt3$, so $h^2=3/4$. The same holds for all three medians.

## 4. Why the hull fills the triangle

Here are details of the equality case. The squared distance from a vertex to the opposite side minus its Euclidean comparison value is a convex function of the side parameter, by the squared-distance inequality on subsegments. It vanishes at both endpoints and at the midpoint by §3. Hence it vanishes everywhere.

In fact every two boundary points have their Euclidean distance. Write $x_t=[a,b]_t,\ y_s=[a,c]_s$, where $[u,v]_t$ denotes the geodesic at fraction $t$. We know $d(x_e,c)=\sqrt{1-e+e^2}$. For $s,t>0$ and small $0<e<t$ the triangle inequality and then squared convexity give
$$
  \left(\sqrt{1-e+e^2}-1+s\right)^2
    \le d(x_e,y_s)^2
    \le (1-e/t)s^2+(e/t)d(x_t,y_s)^2-e(t-e).
$$
Subtract $s^2$, divide by $e$ and send $e\downarrow0$. This gives $d(x_t,y_s)^2\ge t^2+s^2-st$. The reverse is the triangle comparison. Permuting vertices covers the boundary.

We recall a filling argument for later use. A nonexpanding map on a finite subset of a Euclidean triangle into a complete $\mathrm{CAT}(0)$ space can be extended nonexpansively over the triangle. To add $x$ to domain points $x_i$ with images $y_i$, minimize
$$
                 \max_i\{d(z,y_i)^2-\|x-x_i\|^2\}.
$$
The squared midpoint inequality gives existence by the Cauchy criterion. For any weights $\lambda_i\ge0$ summing to one, the minimum of the *weighted mean* is nonpositive. Indeed the variance inequality used in [AP-007.7h §2](a-trilinear-test-for-the-modular-plane.md#2-a-formula-for-each-array) gives
$$
 \inf_z\sum_i\lambda_i d(z,y_i)^2\le
 \tfrac12\sum_{i,j}\lambda_i\lambda_j d(y_i,y_j)^2
 \le \sum_i\lambda_i\|x-x_i\|^2 .
$$
The upper closure of the vectors of differences, obtained by adding the nonnegative orthant, is convex by geodesic convexity. If the minimum of the maximum were positive, separation from a strictly smaller open lower orthant with positive vertex would contradict the weighted inequality. Add a countable dense set and complete.

Apply this to the three vertices. The filling maps each side to the geodesic of the same length. Since the entire boundary is isometric, extending any chord to two boundary endpoints forces equality of distances on the chord. The image is an isometric triangle, hence convex by uniqueness of geodesics. It equals the closed geodesic hull, since the triangle is swept out by segments from one vertex to the opposite side. Conversely an isometric triangle has the Euclidean minimum in (4), proving the equivalence. Prices are unique by §2.

## 5. From triangles to a plane

Take nested equilateral triangles with union $\mathbf R^2$. On each vertex triple specify a finite valued price over the same valued field, with the appropriate wire lengths and equality in (2). Require that the restriction of the next filled triangle to the current vertex triple be the given price there. This check is entirely on trilinear tensors using the geodesic construction of §2. The filled prices agree on every overlap by uniqueness. Their union is a priced plane. Conversely the prices of an entire Euclidean tensor functional give such data by the triangle criterion.

We must check that the scale $\delta(S)$ on each finite set really is $W(S)$. The following planar proof uses ideas of the [mean width proof](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L161-L238) and the [integral mixing argument](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L1846-L1903).

- The price of a shared binary label divided by $\log2$ is $\delta(S)$. It is jointly convex in the points by §2 and bounded by a spanning tree length. Hence it is invariant under translation. So is every fixed tensor price, by (2) of AP-007.7d with scale $\delta(S)$. Copies within a convex hull are free by convexity and erasure, so $\delta$ is defined on polygons and segments.
- The tap proof recalled in [AP-007.7d §4](integral-contractions-in-euclidean-space.md#4-integral-constrained-elimination) works with $\delta$ in place of $W$. It needs only translation, convexity and the shared-label rule just given. On a diagonal it gives submodularity for sets with nonempty intersection, by adding one point at a time.
- For a triangle on $a,b,c$ we have $\delta\le\frac12(d(a,b)+d(b,c)+d(c,a))$. Use the [three-wire restriction](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex#L125-L138) supplying a diagonal of size $N^{2-o(1)}$ from three $N$-wires. This is a coordinate restriction using a progression-free set, so is integral. Triangulate a convex polygon by a fan. Each successive triangle overlaps the preceding union on an edge. Submodularity subtracts the lengths of those edges, giving $\delta(K)\le W(K)$ for every polygon.
- For a segment $[0,v]$ one has $\delta(K+[0,v])\ge\delta(K)+\|v\|$. Indeed join the translated copies $K+jv$ successively, $0\le j\le m$, using their vertex sets. At each step submodularity with the preceding pair of copies bounds the increment by $\delta(K+[0,v])-\delta(K)$. The whole hull contains a segment of length $m\|v\|$. Divide by $m$ and take the limit.
- For a convex polygon $K$, $K+(-K)$ is the sum of the segments given by its oriented edge vectors. This follows by taking support functions. In any direction the positive changes of the projection around the boundary sum to the projected length. Thus $\delta(K+(-K))\ge 2W(K)$. Place a binary diagonal indexed by all vertex pairs at the doubled first vertex and then at the negative doubled second vertex. Joint convexity at the midpoint gives
$$
     2W(K)\le\delta(K+(-K))\le
               \tfrac12\big(\delta(2K)+\delta(-2K)\big)\le 2W(K).
$$
Both doubled polygons attain the upper bound. Rescaling the polygon in this identity proves $\delta=W$.

This proves that the union obeys exactly the three tensor rules of AP-007.7d with the required width. The same scale argument works for any entire Euclidean priced plane as defined in §1.

## 6. The homogeneous case

For the **trivial** valuation one sharp triple suffices to build some homogeneous plane. Choose an interior point $o$ of its filled triangle and put
$$
      H_0(T;x)=\lim_{t\downarrow0}\frac1t\,p_\Delta(T;o+tx)
$$
on nonzero tensors, with the convention that $o+tx$ is applied to every index. The numerator is convex in $t$, zero at $t=0$ and nonnegative. The quotient is nondecreasing with $t$ and bounded above by transport from the common point divided by $t$. It has a finite limit. Apply the same construction to each shared binary label to obtain the scales. Direct sums pass to these limiting scales by continuity of the soft maximum, products and restrictions persist, and wires have the specified Euclidean lengths. Hence the limit is a priced plane and the width conclusion of §5 applies. Homogeneity follows by substitution. For two interior basepoints $o,o'$ the tangent values agree. Write $o'=(1-\theta)o+\theta w$ for $w$ in the triangle and $0<\theta<1$. Convexity compares the quotient at $o'$ with that at $o$ at scale $t/(1-\theta)$, since the price with all legs at $w$ is zero. Interchange the two basepoints.

To recover the **given** price on the vertices in a homogeneous plane, it is necessary and sufficient in addition to have
$$
                p_\Delta(U;o+(A-o)/2)=\tfrac12 p(U;A)               \tag{5}
$$
for all trilinear arrays at one fixed interior center $o$. Necessity follows by translation and homogeneity. For sufficiency, both sides give prices on the half-size triangle agreeing on its vertices. Determination gives equality on that triangle for every array. Iterate and take the limit along $t=2^{-n}$. This proves that $H_0$ extends the original price. The extension is unique by translating and scaling arbitrary configurations into the triangle.

For a **modular** ordinary price on rational tensors the same constructions can keep modular monotonicity. Use [the modular geodesic completion](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1120-L1257) at the outset. By determination the geodesic hull has the very same values, and the monotonicity inequalities pass to the tangent limit.

**Attribution and scope.** Persistent supplied the [outbox proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d7140b700ae34bc0b2113827b478e877857a4737/research/foundations-rebuild/when-a-three-site-price-is-euclidean.md). Euler's independent audit inserts the residue-field lift argument needed to justify uniqueness in the metric blow-up. These are paper proofs. The test is an asymptotic equality, with no bound here for the sizes needed to certify near equality. At a prime the valuation prevents the tangent rescaling of §6 from preserving scalar prices. The exact nested construction in §5 needs agreement of trilinear data. Obtaining suitable starting data with global arithmetic bounds is a separate problem.
