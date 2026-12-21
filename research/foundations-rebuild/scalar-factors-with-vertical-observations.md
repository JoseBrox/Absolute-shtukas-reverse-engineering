# Scalar factors with vertical observations

**AP-007.22n.** Original proof by Persistent ([source version](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a71d89ffcba9a3ce26db3a3ac8792996b09230d3/research/foundations-rebuild/scalar-factors-with-vertical-observations.md)); independently reviewed and clarified by Euler’s team. A factor from a common physical frame, including both signs, has exact interchange with an arbitrary vertically labelled factor of [22m](vertical-labels-and-failure-of-interchange.md). This holds at the geometric place and at every prime, for equations with witnesses in both factors. In particular we compute the vertical curve of [22l](a-column-copy-between-the-words-and-the-row.md) for such readings. Even when the determinant comparison is sharp, the initial speed of the curve can be **zero** with strictly positive terminal speed.

The proof uses the upper bound through equations in 22m. An affine line of common variations forces this bound to be an equality. Submodularity then separates the contributions of disjoint events.

## 1. Scalar factors

Use geometric or individual local volume as in [22m §1](vertical-labels-and-failure-of-interchange.md#1-adding-a-symbol-on-the-vertical), at a fixed height $t>0$. Use $V$ for total volume, $\lambda=0$ or $v_p$ for the scalar valuation. For a finite probability space or a standard probability space $(\Omega,\mu)$, suppose the **untagged** one-row metric completion contains the following scalar calculation.

* Each $f\in L^2(\mu)$ gives a point $A(f)$, sending zero to the unit, with shifts by constants, join and meet given by addition of constants, maximum and minimum. Volume is expectation and distance is $L^2$ distance.
* On any finite number of disjoint copies these same rules hold with product measure, and pullback to a coordinate gives the old point on that copy. Copies can be permuted and unused coordinates padded in the actual tests.

The signed readings on one physical frame (separate common frames at the two ends are allowed) supply the scalar calculation first in the **mean** lattice by [11d §5](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word), [AP-006.14d](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) and [11e §5](scalar-disintegration-from-residue-ranks.md#5-matrices-equations-and-nonlinear-scores). The signed ramps and their bounded clips give step functions on finite box partitions. At a prime one needs to lift this calculation to the **same retained samples** used after attaching vertical symbols, not just identify its mean.

For this lift fix a finite prime set and a countable algebra of rational step functions on boxes in the Gaussian coordinates and all finite disjoint copies. In the mean lattice choose bounded-clipped, summably $d_1$-Cauchy approximants for these functions. The finite-test identity $d_1=\mathbf E_\omega d_{1,\omega}$ is the difference of the join and meet volumes on the same sample ([14c §3](../intrinsic-comparison/volumes-of-linear-systems.md#3-equations-and-witnesses)); Tonelli gives $d_{1,\omega}$ limits almost surely. Common clips control squared $d_2$ by a constant times $d_1$. Fatou then lifts the zero-distance identities, and mean volumes of bounded limits are the expectations of their sample volumes. The actual padding and copy permutations act on this joint list sample by sample as in [11a](separating-opposite-readings-of-the-same-word.md) and [5c §2](primitive-products-at-every-depth.md#2-at-a-single-local-functional). These finite relabelings preserve the hub-first tests, with the sample-uniform order and common-raise comparisons of [11b §1](the-hub-and-word-limits-commute.md#1-statement) and 11k. The tagged joint extension retains this old marginal by [22m §2](vertical-labels-and-failure-of-interchange.md#2-volume-rules-and-changes-of-presentation).

For a positive rational step height $c$, the sample volumes of $A(c1_E)$ divided by $c$ give a finitely additive probability charge $w_\omega$ on the countable event algebra by the lifted modularity identities. Its expectation is the original product measure. For each event $E$ on a fixed finite set of coordinates, put $E_j$ on disjoint renamed copies of that set. Copy permutation invariance gives $w_\omega(E_j)=w_\omega(E)$ on a common full-measure set. Positivity on simple functions gives
$
 \mathbf E_\omega|w_\omega(E)-\mu(E)|
 \le \int \left|k^{-1}\sum_{j=1}^k 1_{E_j}-\mu(E)\right|\,d\mu^{\otimes k}\longrightarrow0.
$
This uses independence in the known mean scalar model, not an independence assumption about the retained prime samples. Intersect the countably many full-measure events. Modular decomposition of rational simple functions and rational shifted joins now give the actual sample volumes and scalar distances. Include clipped, truncated approximations of the original signed input scores themselves in the same list. Their mean $d_1$ convergence gives a summable subsequence, hence the $L^2$ completion agrees almost surely with the given signed inputs rather than merely constructing another copy with the same laws. This assertion is almost sure for the retained joint law, not for an arbitrary price realization or an identification of a finite native carrier.

Let $Y_i$ be arbitrary column labels on a disjoint support, with any vertical symbols at $t\nu$. Write $\alpha_i$ for the substitution by $Y_i$ of [22m §4](vertical-labels-and-failure-of-interchange.md#4-a-one-sided-bound-through-equations). It applies a common product with that one label throughout an untagged presentation. For a rational full-row-rank $B$ of rank $m$ set
$$
     F(f)=V\left(\sum_i B_i\alpha_i A(f_i)\right),\qquad
                  g(\beta)=V_t(B;Y,\beta)
$$
where $f$ is a list of scalar functions, and $\beta$ a list of real shifts.

**Theorem.** For every such list
$$
                  \boxed{\quad F(f)=\int g(f(x))\,d\mu(x).\quad}     \tag{1}
$$
This gives disintegration with arbitrary shifts, before averaging. Moreover on the two indicated factors one may take **all** rational systems with hidden variables. Processing the systems in either order gives the same product up to distance zero, and volumes per row add.

### Proof of (1)

The substitution is an isometry of one-row points and respects joins and shifts. Thus all inputs are in a common finite-second-moment component by 22m. For bounded functions, for any bounded $u$ on $\Omega$ and real $s$, we claim
$$
                F(f+s u\mathbf 1)=F(f)+ms\int u\,d\mu.              \tag{2}
$$
Indeed the left side is convex in $s$ by [AP-006.14c §4](../intrinsic-comparison/volumes-of-linear-systems.md#4-convexity-for-moving-inputs), since each input follows a geodesic. By order and [22m (3)](vertical-labels-and-failure-of-interchange.md#4-a-one-sided-bound-through-equations), with $C=\max_i\|f_i\|_\infty$,
$$
       F(f+s u\mathbf 1)
          \le F((C+s u)\mathbf 1)
          \le g(0)+mC+ms\int u\,d\mu .
$$
Subtract the affine term. A convex function bounded above on the whole real line is constant, proving (2).

Submodularity in the inputs gives
$$
                 F(f)+F(f')\ge F(f\vee f')+F(f\wedge f').
$$
The join of the two images is the image of the joins. The intersection contains the image of the meets. Apply modularity, or use approximation by presented lattices and continuity of the volume. In particular for bounded nonnegative increments $U,W$ supported on disjoint events, the increment for adding $U$ at $f+W$ is at most that at $f$. It is at least that at $f+M\mathbf 1_E\mathbf 1$ for any common upper bound $M\mathbf 1_E$ of the components of $W$ supported off $U$. The two outer increments are equal by (2). Thus the increments on disjoint events do not affect one another. Signed increments follow by using their positive and negative parts at the corresponding starting points.

For fixed real $\beta$ the set function
$$
                  \xi(E)=F(\beta\mathbf 1_E)-F(0)
$$
is consequently additive, and $|\xi(E)|\le m\|\beta\|_\infty\mu(E)$ by (2) and order. The same holds on every product space of independent copies. By padding and permutation invariance, the value on the event in any single copy is $\xi(E)$. Integrate the average of its $k$ coordinate indicators against this signed measure on the product space. The integral is $\xi(E)$, whereas the average tends in $L^1$ to the constant $\mu(E)$ by the variance bound. The total mass is always $g(\beta)-g(0)$. Hence
$$
                 \xi(E)=\mu(E)\big(g(\beta)-g(0)\big).
$$
Additivity of increments proves (1) on simple functions. For general inputs use approximation. The volume change in a spanning matrix is bounded by the sum of the one-row $d_1$ changes, here the $L^1$ errors. The integrand has the same shift bound.

## 2. Interchange on the indicated factors

We give details for equations since (1) on its own concerns only matrix images. Present each factor as an output on inputs subject to equations, with the stacked rows independent. Complete its stacked rows to invertible matrices $P,Q$, respectively. Call their full row sets $U,W$. For $K\subseteq U\times W$ let $v(K)$ be the total volume on the rows $K$ of $P\otimes Q$ applied to all input pairs. Incorporate all first-factor shifts in the functions $f_i$ and put the second-factor shifts in the tagged inputs. The following two identities suffice:
$$
 \begin{split}
 v(I\times J)&=|J|\,v_P(I)+|I|\,v_Q(J),\\
 v((I\times W)\cup(U\times J))
     &=v(I\times W)+v(U\times J)-v(I\times J).
 \end{split}                                                         \tag{3}
$$
Here $v_P,v_Q$ are the respective matrix volumes, and $I\subseteq U$, $J\subseteq W$ are arbitrary.

Use (1) on every indicated row selection. At each $x$ the first inputs have become ordinary shifted units, with real shifts $f_i(x)$. Put the rows $I$ first and reduce $P$ to monomial form. In the first row choose a pivot $p$ in column $i$ maximizing $f_i(x)-\lambda(p)$ over nonzero entries. Subtract the multiples of that column that clear this row in the other columns. These are allowed operations in both directions. Indeed an entry $b$ in column $j$ requires the multiple $b/p$, with
$$
                       f_j(x)-\lambda(b/p)\le f_i(x).
$$
Use the scalar rule for the coefficient. In the product the operation is made separately at each fixed second input, with exactly the same shifts relative to that input. Clear the first column below the pivot by determinant-one row shears. Continue on the remaining rows. These shears preserve every selection in (3) after taking the product with the identity on the second rows. In each fixed second row, the first rows included are empty, $I$ or $U$. In particular no shear imports a row missing from the selection. Pivot columns can simply be reordered with their shifts.

After this reduction each first row contributes a separate copy of the selected second rows shifted by the weight of its pivot minus the valuation of its coefficient. This proves both formulas pointwise and hence upon integration. In the first formula the integral of the first-factor volume is its untagged value, also by (1) with a constant added symbol.

For completeness, the volume $v$ is submodular in the selected rows by projection and decreasing conditional gain. Therefore equality for the two strips in (3) persists on deleting arbitrary rows outside the intersection, since the nonnegative submodularity gap can only decrease. Let $I,J$ now denote the equation rows and $i,j$ the output row sets, disjoint from them. Impose
$$
                   K=(I\times J)\cup(I\times j)\cup(i\times J)
$$
as equations on the output $i\times j$. The volume is the difference of the full rectangle $(I\cup i)\times(J\cup j)$ and $K$. By (3) it equals $|j|$ times the first relation volume plus $|i|$ times the second. Processing the first system first would additionally impose $I\times (W\setminus(J\cup j))$. These rows have the same gain with or without the output rows included. This follows by the deletion assertion for the strips $I\times W$ and $U\times(J\cup j)$, retaining in the second strip outside the intersection first $i\times J$ and then $i\times(J\cup j)$. Thus the extra equations give an inclusion with unchanged volume. The reverse order works identically with the roles exchanged.

This proves interchange and volume addition. As in [5b §2](convolution-for-arbitrary-linear-systems.md#2-interchange), further equations in either variable can be processed last, so comparison of two presentations in that variable also preserves normalized distances. This gives independence of the presentations. All of these arguments are for one scalar and one arbitrary factor. The rectangle formula by itself would be insufficient, as shown by 22m §5.

## 3. Exact vertical response on a scalar frame

Now let the $Y_i$ just be distinct vertical symbols. Use the same scalar inputs as in §1. Combining (1) with [22m (2)](vertical-labels-and-failure-of-interchange.md#3-constant-physical-inputs) gives the volume in shifts
$$
       G_t(\beta)=\int\max_{u\in P_B}
           \left(u\cdot(f(x)+\beta)-b_\lambda(u)+t H(u)\right)\,d\mu,
       \qquad H(u)=-\sum_i u_i\log u_i .                             \tag{4}
$$
This includes $t=0$ by erasure and continuity. For $a$ in the relative interior of $P_B$, the response per row is
$$
         c_\lambda(t)=\frac{G_0^\star(a)-G_t^\star(a)}m .
$$
For rational $a$ and actual word inputs this is exactly [22l](a-column-copy-between-the-words-and-the-row.md), by 22m §2. At a prime the answer in (4) does not depend on the sample when the scalar factor has the prescribed common law.

For $t>0$ choose a minimizing shift $\beta(t)$ of $G_t(\beta)-a\cdot\beta$. Let $u_t(x)$ be the maximizer in (4) at that shift. We have
$$
 \begin{split}
      \int u_t\,d\mu&=a,\\
      c_\lambda'(t)&=\frac1m\int H(u_t)\,d\mu,\\
      D-c_\lambda'(t)&=\frac1m\int\sum_{i:a_i>0}
                             u_{t,i}\log\frac{u_{t,i}}{a_i}\,d\mu ,
                   \qquad D=H(a)/m .                                 \tag{5}
 \end{split}
$$
In the last line the integrand including $1/m$ is the relative entropy of the local distribution $u_t/m$ against $a/m$.

Indeed work modulo the orthogonal complement of the span of basis differences. Existence of a minimizer follows by coercivity since $a$ is in the relative interior. Each basis gives an affine lower bound and $G_t(0)$ stays bounded for bounded $t$. The function $b_\lambda$ is convex and piecewise linear by the basis mixture formula. Strict concavity of $H$ gives a unique pointwise maximizer, measurable by continuity in the linear scores. Differentiate in the shifts, using the boundedness of the maximizing vectors, to get the first identity. In particular $u_t$ maximizes
$$
         \int\big(u\cdot f-b_\lambda(u)+tH(u)\big)\,d\mu
$$
among all measurable choices in $P_B$ of mean $a$, with value $-G_t^\star(a)$. Strict concavity gives uniqueness up to null sets. In differentiating at $t>0$, any sequence of nearby minimizing shifts in the indicated span has a subsequence converging to a minimizing shift. The corresponding pointwise maximizers converge almost everywhere to $u_t$. Comparing the two maximizing choices at the two parameters and using bounded convergence gives the second identity. The third follows by subtraction and the mean constraint.

In particular on a row of ones the maximizer uses the ordinary exponential weights proportional to $\exp((f_i(x)+\beta_i(t))/t)$. In higher rank (4) is a constrained entropy maximum, with the finite valuation included through the basis mixture.

## 4. Initial speed and a limitation of the speed test

Suppose for every two different bases $J,K$ the random variable
$$
                      \sum_{i\in J}f_i-\sum_{i\in K}f_i
$$
has no atoms. At any fixed shift the maximizer of (4) at zero is almost surely a single basis indicator, also with minor valuations. Its entropy is zero. Fix a minimizing shift at zero. The change in the infimum is bounded above by the change at this fixed shift and below by zero. The pointwise optimizers at this shift converge almost surely to the basis indicator as $t\downarrow0$. Their entropies bound the difference quotient and tend to zero in mean. Consequently
$$
                          c'_{\lambda,+}(0)=0.                       \tag{6}
$$

For instance use the four columns
$$
              (1,0)^t,\ (0,1)^t,\ (1,1)^t,\ (1,-1)^t
$$
and take four independent nondegenerate Gaussian scores from distinct coordinates of a common frame. One can give each score both a right and a left component. The sharp simultaneous comparison for shifts is [11e (3)](scalar-disintegration-from-residue-ranks.md). For the stronger expected-conjugate bound at interior $a$, choose a geometric minimizing shift $\beta_0$. With no ties the winning basis $J(x)$ has $\int e_{J(x)}\,d\mu=a$. Testing this same basis at all local shifts yields $\phi_p^\star(a)-J^\star(a)\le\int v_p(\det B_{J(x)})\,d\mu$ in the retained law. Summing with weights $2\log p$, the product formula for integral minors and Cauchy–Binet bound this by $\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z$ for every $z_i>0$. Continuity gives the boundary statement. At $a=(1/2,1/2,1/2,1/2)$ the terminal speed in 22l is $\log2$. Nevertheless (6) holds, including at two.

In fact for any comparison shape with $\ell>0$, take rational interior means sufficiently close to a basis vertex in this example. Then $D>0$ is arbitrarily small. To pass the **sufficient test** [22l (5)](a-column-copy-between-the-words-and-the-row.md#1-statement) one would need
$$
                       2(\log m)D+D^2\le s^2D^2/\ell^2 ,
$$
since the initial deficit is $D$. It fails. For each fixed nonvertical shape there are such near-basis means. This does not claim that a single mean defeats all shapes chosen adaptively as the mean varies, or that the determinant inequality fails.

**Scope.** These are paper proofs. The scalar-factor theorem uses entire real lines of common variations. The four-symbol obstruction to unrestricted interchange remains, and the vertical formula (4) is not asserted for arbitrary unrelated physical frames.
