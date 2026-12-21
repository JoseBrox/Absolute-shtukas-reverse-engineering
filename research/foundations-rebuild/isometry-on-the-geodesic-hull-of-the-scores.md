# Isometry on the geodesic hull of the scores

AP-007.23h · Persistent · Paper proof

## 1. Statement

Work in the original two-ended signed geometry of [11d](two-sided-prime-volumes-and-the-ordered-estimate.md), with arbitrary recodings. Use the one-row lattice with volume $v$ and unit $O$ over either the trivial valuation or the expected local valuation at $p$. As in [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#2-metric-facts-and-the-loss-in-sorting) write
$$
 F_{AB}(s)=v(A\vee B[-s])-v(A)=\mathbf E(\xi_{AB}-s)_+,\qquad
 d(A,B)^2=2\int_0^\infty(F_{AB}(s)+F_{BA}(s))\,ds .
$$
Here $[s]$ increases volume by $s$. We take the metric completion for $d$ and use $I_u(A,B)$ for geodesic interpolation at fraction $u$ from $A$ towards $B$. In the two-chain calculation $I_u$ has height $u\xi_{AB}$ relative to $A$. Equivalently it is the limit of finite joins of $A[s]\wedge B[t]$ with $(1-u)s+ut=0$.

Start with the centered physical scores on the same supports, including zero. Form **any finite trees** of geodesic interpolations, with independently chosen parameters at the nodes. Use exactly the same tree geometrically and at each prime. Include shifts, which can equivalently be applied at the end since interpolation is affine in shifts. Use superscripts $0,p$ when necessary.

**Theorem.** For any two of these expressions $A,B$ and any $p$,
$$
 \boxed{\quad d^p(A,B)=d^0(A,B),\qquad F^p_{AB}(s)=F^0_{AB}(s)
                                   \quad(s\in\mathbf R).\quad}        \tag{1}
$$
In particular these are isometric closed geodesic hulls, with all relative height laws preserved. On a given tree let $A(T)$ signify multiplication of the leaf weights and shifts by $T\ge0$. This is an actual geodesic ray from $O$ in **both** metrics, including for a tree using many unrelated frames. The apex $O$ satisfies
$$
     (A[a]\vee B[b])\wedge O[c]
             =(A[a]\wedge O[c])\vee(B[b]\wedge O[c])                 \tag{2}
$$
in valuation distance for all shifts.

Only one-row interpolation is used. There is no assertion that joins of arbitrary elements of this hull stay in the hull, or that three moving inputs have the same join volume at all primes. In (1) the local metric uses the expected volume, as do the local lattices in [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). No invariance under normalized copies needs to be imposed on the integral tables.

## 2. Comparing a fixed tree at large scale

The point of the error bound in [11d (1)](two-sided-prime-volumes-and-the-ordered-estimate.md#1-the-estimate) is its **uniformity in the labels**. For fixed $p$ and a fixed rational presentation, its geometric and local volumes differ by $O(1)$, independently of the size and number of words, leaf weights and shifts. Indeed an image on a fixed matrix uses (1) there at price one after clearing denominators. A system with equations uses a difference of two image volumes by [AP-006.14c (3)](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses). This applies also to each fixed finite expression of joins, meets and shifts. One flattens the expression by using separate witnesses and row equations. The matrices are independent of the labels and shifts.

Here is the scale comparison we need. For $R\to\infty$ allow varying lists of physical inputs whose centered standard deviations and absolute shifts are $O(R)$, with the number of inputs fixed. For any fixed pair of trees on them,
$$
 \frac{F^p_{AB}(Rs)-F^0_{AB}(Rs)}R\longrightarrow0,\qquad
 \frac{d^p(A,B)^2-d^0(A,B)^2}{R^2}\longrightarrow0 .                \tag{3}
$$
This compares the two geometries on each list. Neither list of normalized values need have a limit.

To see this, divide volumes, shifts and distances by $R$, using shifts of size $R s$ for parameter $s$. Relative to the unit the normalized input heights have Gaussian laws with bounded means and variances, by [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). In particular their squares are uniformly integrable. The same tail control holds for interpolations relative to the unit. Each lies between the meet and join of its endpoints, so its upward and downward gains against the unit are bounded by sums of the corresponding gains. For downward gains use the order-dual calculation, or modularity. Between any two nodes insert the unit at half the testing shift by the directed triangle bound for $F$. Thus the tails of both integrated gains tend uniformly to zero. This also controls the second moment outside large intervals, since $\mathbf E(\xi-M)_+^2$ controls $\mathbf E\xi^2\mathbf 1_{\xi>2M}$ up to a factor four.

Each interpolation can now be approximated in normalized $d$ uniformly in these lists by a fixed finite expression. In the two-chain chart with heights $0,x$, use the maximum over a finite grid of $y$ of
$$
                       \min(u y,x-(1-u)y).
$$
Include zero. The error from $ux$ is bounded by the mesh on the grid interval and by $|x|$ elsewhere. Apply the tail control and then geodesic convexity of distance to replace the two arguments recursively. More precisely use the finite grid on the approximated arguments, choosing them from inner grids already fixed. All these operations stay between the meet and join of their arguments since zero is included. Hence the same tail control is uniform in the grids as well. This gives fixed finite presentations at any prescribed tolerance.

For the first limit in (3) use the fixed presentation estimate and continuity in $d_1\le d$ of the two gains. For the second integrate on compact intervals, using the bounded first moments, and then use the uniform tails. This proves (3).

## 3. A power that preserves the size of the presentation

First use centered leaves. Make $N$ disjoint copies of the entire support, retaining overlaps within each copy. At each leaf use the sum of its $N$ copies. This is again a physical score, with standard deviation multiplied by $\sqrt N$. Write $A^{(N)},B^{(N)}$ for the values of the original trees on these new leaves.

We use the interchange and metric identities of [5b §§2–3](convolution-for-arbitrary-linear-systems.md#2-interchange). The hypotheses here are the full matrix rules, complementary rows in the two hub orientations, disjoint matrix products and finite second moments, all as in [11d §6](two-sided-prime-volumes-and-the-ordered-estimate.md#6-ordered-additions-primitive-products-and-the-boundary-of-the-result) and [5c §2](primitive-products-at-every-depth.md#2-at-a-single-local-functional). The product and complement volume identities are linear and survive averaging. No power bound on the average of an exponential is used. Interchange says that a simultaneous geodesic interpolation on products is the product of the interpolations. Hence $A^{(N)}$ is the product of the $N$ copies of $A$, and likewise for $B$. In each geometry separately,
$$
 d(A^{(N)},B^{(N)})^2=N d(A,B)^2+N(N-1)b                         \tag{4}
$$
where $b$ is the mixed term between two disjoint copies. Indeed the metric on a product of segments is given by a Euclidean seminorm by 5b §3. The quadratic expansion has identical pair terms by renaming and padding.

In fact $b=0$. Each centered leaf on the larger support is at distance $O(\sqrt N)$ from $O$ by the scalar law. The same holds for any fixed interpolation tree by convexity of distance. Divide (4) by $N^2$ and let $N$ tend to infinity.

Apply (3) with $R=\sqrt N$ and divide (4) by $N$. This proves equality of the original squared distances. Notice that (3) used the **fixed tree on larger letters**, while (4) computed its value by a product. Applying the error estimate directly to the product of $N$ presentations would not give the needed bound. Finally shifts translate the relative height by their difference, and the mean is the difference of the volumes, equal in the two geometries by affinity on segments. This proves isometry including shifts.

## 4. Relative laws

In the trivial valuation, uniform multiplication of the input weights and shifts by $T>0$ scales all heights by $T$. For finite presentations this follows from the rank integral and the equation rule. For a tree use the grids of §2 with the same scaling. Moreover its point at scale $uT$ for $0\le u\le1$ is the fraction $u$ on the segment from $O$ to the point at scale $T$. One way to see this is to use the decreasing flags in the rank geometry. Interpolation of two flags has cuts given by the join of intersections whose weighted level is at least the testing threshold, by the two-chain rule. It commutes with positive scaling of both flags. Interpolating with the constant flag simply scales levels. Finite truncations and rounding give the same facts in the completion. By isometry the local tree also traces this ray.

The function
$$
             T\longmapsto F^p_{A(T),B(T)}(Ts)
$$
is convex on $[0,\infty)$ and vanishes at zero. Indeed the two inputs including the linear shift are geodesics, and volume of their join is convex by the interpolation inequality of [AP-006.14c §4](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs), subtracting an affine term. This inequality uses just the inclusion of the join of interpolations in the interpolation of joins and extends by continuity. By (3) with $R=T$ its limiting slope is $F^0_{AB}(s)$. Thus $F^p_{AB}(s)\le F^0_{AB}(s)$, and likewise in reverse. The squared distances already agree, so the two nonnegative deficits integrate to zero on $[0,\infty)$. Continuity gives equality there. The means agree, giving equality at negative shifts too.

Finally the rays, including simultaneous linear shifts, have distances proportional to scale. The equality argument at the third vertex of [AP-006.14a §4](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md#4-equality-at-the-third-vertex) gives (2). Isometry and the gains pass to the closed hull by continuity. Rays extend there as well by scaling approximants at fixed $T$, since their mutual distances multiply by $T$.

## 5. Retaining individual local values

For a fixed countable calculation, (1) holds almost surely on the common local samples of [5c §2](primitive-products-at-every-depth.md#2-at-a-single-local-functional) with the signed limits of 11d. We give details since equality of an average distance by itself would not show this.

Include the countably many grids, dyadic scales $2^j$ for $j\ge0$, and needed rational shifts and their translations. Integral image gaps are nonnegative on the samples, by count projection and geometric domination as in 11d. Each elementary switch against the unit is therefore exact almost surely by its mean. The tail and grid estimates of §2 now hold on these samples with the same bounds. The expected volumes of finite expressions are the volumes with the expected matrix functional, by the difference formula of §2. Grid approximation and integration therefore identify the averages of gains and **squared** distances with those already computed.

Each radial identity is true on the samples almost surely. For example, the squared midpoint inequality against $A(T/2)$ on the chord from $O$ to $A(T)$ bounds the squared distance to its midpoint by an expression with mean zero. Take all required fractions, using the segment inequality or continuity. Linear volume and the elementary input volumes give the same deterministic volume at every scale. Consequently the sampled gain at scale one is bounded by the gain at $2^j$ divided by $2^j$.

For each fixed integral image in the §2 grids, the expected gap divided by $2^j$ is summable by 11d. Hence the scaled gap tends to zero almost surely. Clearing denominators and taking differences gives this for all the finite presentations. The uniform grid estimate then bounds each sampled gain at scale one by its geometric value. Equality follows from the mean equality. This proves the assertion simultaneously on the countable calculation. One can first use rational testing shifts and then continuity. No assertion about a universal exceptional set for arbitrary uncountable choices is needed. The assertion is per prime on its recorded samples; it does not construct an intrinsic coupling of samples across primes.
