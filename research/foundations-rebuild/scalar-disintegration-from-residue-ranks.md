# Scalar disintegration from residue ranks

**AP-007.11e.** In the signed system of [AP-007.11d](two-sided-prime-volumes-and-the-ordered-estimate.md), one can integrate out a family of flags in **every matrix volume**, including at a prime, exactly when the generic and residue lattices of its cuts have a common scalar calculation. At the primes in question, only depth one needs checking, but the check is on the full joint lattice of cut expressions and uses the same law as the generic ranks. In particular **two arbitrary flags** on one side and any number on the other have the sharp joint determinant bound. The two single-score flags can have unrelated recodings; this does not assert the same conclusion for all scores from two different frames. The matrix-volume formula also allows integrable coordinatewise nondecreasing functions of the integrated scores, interpreted in the $d_1$ completion, not necessarily as elementary scores.

We use independent supports, including opposite readings of the **same** word by [AP-007.11a (3)](separating-opposite-readings-of-the-same-word.md). The proof works also within one orientation on disjoint supports. A key point is that we never need a simultaneous choice of complementary subobjects on the side being integrated out.

*Attribution:* Persistent's [AP-007.11e proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ddb76dbece9ac69fc1333b8253cf041d650fc8fc/research/foundations-rebuild/scalar-disintegration-from-residue-ranks.md), independently audited by Euler. The exact conclusion concerns the specified flags and disjoint supports (or the proved separation of opposite ends); it is not an entropy-free estimate for arbitrary mixed families.

## 1. Criterion

Let $Y_1,\ldots,Y_k$ be signed elementary scores on one support. A flag here consists of the cuts of **one score**, including all its positive rescalings and shifts. Fix a probability law $\mu$ of $y=(y_1,\ldots,y_k)$ with the given individual laws. Include the constant zero literally. For any expression $P$ formed by sums and intersections of cuts, let $\mu(P)$ be the probability of the corresponding unions and intersections of upper events. Write $r(P)$ for its generic rank and $w_{p,n}(P)$ for its length when formed from the corresponding cuts at depth $n$.

Fix any set of primes $\mathcal P$, possibly empty. These comparisons use a single scalar law $\mu$, with constant cuts interpreted literally, not different laws at different primes. The following are equivalent.

* For every $P$,
$$
                  r(P)=\mu(P),\qquad
                  w_{p,1}(P)=\mu(P)\quad(p\in\mathcal P).             \tag{1}
$$
* For the geometric volume and each of the prime volumes with $p\in\mathcal P$ one has
$$
 \boxed{\quad V(B;X_i\oplus \lambda_iY_{j_i},\beta_i)
         =\int V(B;X_i,\beta_i+\lambda_i y_{j_i})\,d\mu(y).\quad}      \tag{2}
$$
Here $B$ is any full-row-rank rational matrix, $X_i$ are arbitrary signed elementary scores on another support, and repetitions, $\lambda_i\ge0$ and all real shifts are allowed. The notation lists data column by column. The zero scores are available on either support. In this direction of the equivalence it even suffices to assume (2) with all $X_i=0$.

When (1) holds, (2) extends to volumes of presentations with equations and hidden variables. In each column one may replace $\lambda_i y_{j_i}$ by **any integrable Borel increasing function** of $y$, with the corresponding lattice on the left constructed in §5. Increasing means nondecreasing in each variable.

### Examples

For any two scores, take their geometric pair law. Two chains in a modular lattice generate a distributive lattice and their intersection ranks determine the ranks of all expressions, by the grid calculation of [AP-006.14a §2](../intrinsic-comparison/cube-rigidity-for-the-local-volumes.md). The two-cut equalities of AP-007.11d §5 therefore give (1) at all primes. This does not claim that all scores from two different frames work together. Within a **single** frame all scores do work together by [AP-006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md). One may also integrate successive disjoint families, each satisfying (1), with the product of their laws. Indeed apply (2) repeatedly, keeping the other supports on the $X$ side.

### The sharp estimate

Use all primes in (1), with $Y$ on the left and $X$ on the right, or conversely. Let $J,f_p$ be the two-sided volumes, including any of the increasing functions above. For integral $B$, positive $z_i$, **every** $a\in\partial_\beta J$ and every finite set $S$ of primes,
$$
 0\le 2\sum_{p\in S}\log p\,(J-f_p)
       \le \log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z.          \tag{3}
$$
In fact (1) at the primes of $S$ and generically suffices. Apply the one-sided estimate of [AP-007.4b](prime-volumes-on-the-full-word-space.md) at the shifted arguments in (2), using the right directional derivative in direction $\log z$ for the subgradient pairing. That derivative is the maximum of the pairings. Integrate and pass the derivative through the integral by the uniform Lipschitz bound in the shifts. This gives (3) without any selection of subgradients. The rational upper bound follows by clearing denominators when $S$ contains the denominator primes. For the original elementary scores the ordered estimate AP-007.11d (5) now holds **with zero error term** on these lists. Its proof only uses dilations of the scores, shifts and extra zero scores, all allowed in (2).

## 2. Why depth one suffices, and necessity

Under (1), at each of the indicated primes every $P$ at depth $n$ is the reduction of the primitive lift of its generic value. This follows by induction using [AP-006.2 §§3–4](../intrinsic-comparison/geometry-from-prime-power-tests.md). For primitive towers $A,B$ obtained in the induction, the tower $A+B$ is formed levelwise. The lengths of its reductions divided by depth increase to its generic rank. At depth one this rank is already attained, by modularity and (1) for the corresponding sum. Thus equality holds at every depth and the sum equals its pure enlargement. The finite intersections then also have the full expected lengths by modularity. They contain the reductions of the primitive intersection and so equal them. The initial cuts are primitive by AP-007.11d §5. This proves the assertion and
$$
                         w_{p,n}(P)=n\mu(P).                         \tag{4}
$$
All lattice laws of the event model hold on the indicated expressions, by testing distances using sums and intersections.

Conversely, from (2) with $X_i=0$ use [AP-006.14d (3), (5)](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) and its witness calculation. They express the length of any such $P$ at finite dilation $T$ by differences of matrix volumes and constants. Consequently this length is the integral of the lengths for the scalar shifts $T(y_j-u)$ at thresholds $u$. In the scalar model the clipped shifts lie between $-n$ and zero and use one chain. All sums and intersections are maxima and minima. As $T\to\infty$ the result converges to length $n$ on the event and zero elsewhere, with bounded convergence. Generically, the same computation is integration of ranks over the band $[-n,0]$, using the rank integral of [AP-006.14b](../intrinsic-comparison/signed-grading-and-the-raised-volume.md). At level $s$ of that band the input cuts are at $u+s/T$, converging in rank to the specified cuts. Here and below nonconstant elementary scores have no atoms and constants can be treated literally. This proves necessity.

## 3. Cutting an arbitrary presentation by one event

In the volume lattice write $v$ for volume per output row and $[s]$ for increasing shift. Use $O$ on the first support and $C$ on the second as the zero-score lattices. Write $O$ also for its direct sum in the required number of rows. Use the tensor product of presentations in [AP-007.5b §2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ddb76dbece9ac69fc1333b8253cf041d650fc8fc/research/foundations-rebuild/convolution-for-arbitrary-linear-systems.md). It preserves lattice operations in either variable and is separately isometric for the normalized distance $d_1$. Put
$$
             A^0=A\otimes C,\qquad M^0=O\otimes M.
$$
Fix an integer $L>0$. Represent an event $P$ by a lattice $M_P$ between $C[-L]$ and $C[L]$. For a cut $Y_j\ge u$ take in $d_1$ the limit
$$
         M_{j,u}=\lim_{T\to\infty}
            \big((A_{TY_j}[-Tu]\wedge C[L])\vee C[-L]\big),          \tag{5}
$$
where $A_Z$ denotes the one-row lattice of a score. Use the endpoints for constant events. Form the same joins and meets for $P$.

To check the limit and the order comparisons used below, all nonnegative multiples of a single score and shifts of the unit have the scalar calculation, also in the volume lattice. Indeed on a bounded range of multiples they are on the geodesic from $C$ to the largest multiple by the pair metric. This geodesic lies in the completion of the two-chain lattice by AP-006.14a (6). Shifts and finite joins and meets there use the scalar heights. Thus (5) is Cauchy by bounded convergence for the scalar clipping. For expressions use continuity. Shifting down by $L$ gives the depth $2L$ cut of AP-006.14d (3) in the limit. The bounded shift of the moving threshold has no effect, by the same single-score calculation. Consequently
$$
      v(M_P)=-L+2L\mu(P),\qquad
      M_{P\cup Q}=M_P\vee M_Q,\qquad M_{P\cap Q}=M_P\wedge M_Q .
$$
Use (4) and its generic version. Thus these formulas are independent of the expression for an event, up to null sets.

For **any** presented $A$ in $m>0$ rows between $O[-L]$ and $O[L]$ we claim, with $q=\mu(P)$,
$$
 \begin{split}
 v(A^0\wedge M_P^0)&=q v(A)-(1-q)L,\\
 v(A^0\vee M_P^0)&=(1-q)v(A)+qL.                                    \tag{6}
 \end{split}
$$

Here is the detail concerning an averaged prime volume. It is important to avoid convolving two averaged height laws. At finite dilation and before removing the common raise use the component tables of [AP-007.5c §§2–3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ddb76dbece9ac69fc1333b8253cf041d650fc8fc/research/foundations-rebuild/primitive-products-at-every-depth.md), applicable by AP-007.11d §6. The origins on the two supports are the raised zero labels, and their product is the raised zero on the union. Clip the presentation of $A$ literally between the two shifts of its origin, which has no effect in the final lattice. This $A$ is **fixed**, independent of the dilation in (5).

Record in addition to the data of AP-007.5c the conditional relative height law of $A$ against its origin. It lives on $[-L,L]$ and is read by adjoining shifts of the origin. Its conditional mean is the component volume per row of $A$. At each such stage the conditional volume of the meet in (6) is the mean of the minimum of independent heights with the two recorded laws, by AP-007.5b (11) and modularity. Take a joint limit of the component laws, first approximating the raise limit for each finite collection and then increasing the dilation as in AP-007.5c §3. The extra coordinates are compact and the mean and minimum formulas are continuous. Their averages converge to the indicated volumes by (5), the isometry of products and continuity of meet.

For the event coordinate use the formula for $P$ at depth $2L$ shifted up by $L$. It has the same limit as (5), including in the meet, by the vanishing $d_1$ error above. Include all depths and a disjoint renamed copy in the collection. By (4) the formula is a primitive reduction at every depth. Its conditional height law after the shift is therefore
$$
                      q\delta_L+(1-q)\delta_{-L}
$$
almost surely by AP-007.5c (9)–(10). In brief, equality of normalized lengths at depths one and $2L$ forces endpoint support, and the product rank with the renamed copy forces variance zero for the mass at $L$. Thus the conditional minimum has mean $q$ times the first conditional mean minus $(1-q)L$. Averaging proves the first formula. The second follows by modularity. Generically the same minimum formula uses the geometric table without averaging. The endpoint law follows immediately by cutting the rank integral at each intermediate level. This proves (6).

In particular for a fixed $P$, meeting with $M_P^0$ distributes over finite joins of the $A^0$ in this interval. For two inputs the natural inclusion is an equality by (6) and modularity applied to the two inputs and their meet and join. Iterate. We only use this distributivity with the first support held separate.

## 4. Integrating a grid without complements

Let $A_i$ be presentations in the same $m$ rows on the first support, bounded between shifts $\pm R$ of $O$. On the second support take $D_i$ to be the one-row lattice for $\lambda_i Y_{j_i}$ clipped between shifts $\pm R$ of $C$. Write $d_i$ for the scalar clipped function. We show
$$
          v\left(\bigvee_i A_i\otimes D_i\right)
                    =\int v\left(\bigvee_i A_i[d_i(y)]\right)d\mu(y). \tag{7}
$$
Choose $L>2R$ integral and put $S=\bigvee_i A_i\otimes D_i$. Divide each scalar coordinate $d_i$ into intervals of width at most $\epsilon$, with the endpoints assigned consistently to the higher cell, including $R$ in the last interval. Constant coordinates can be kept as singletons. Order the product grid coordinatewise. Every upper set is represented by unions and intersections of cuts, so has an $M_P$.

Add the cells one at a time, larger cells before smaller comparable ones. At a step write $P$ for the old upper set, $P'=P\cup\{b\}$, $U=\uparrow b$ and $W$ for the complement of $\downarrow b$ in the grid. Then
$$
             U\subset P',\qquad P\subset W,\qquad W\cap P'=P .
$$
Let $l_i,u_i$ be the lower and upper values of coordinate $i$ on the cell. The single-score order calculation in §3 gives
$$
         C[l_i]\wedge M_U[R]\ \le\ D_i\
                     \le\ C[u_i]\vee M_W[-R].                       \tag{8}
$$
Indeed $U$ is contained in the event of coordinate $i$ at least as high as its current interval, and $W$ contains the event of coordinate $i$ strictly higher than that interval. Use the respective single-coordinate events in (8) first. On their two halves the shifted endpoint bounds follow from $L>2R$.

Put $F^-=\bigvee_i A_i[l_i]$ and $F^+=\bigvee_i A_i[u_i]$. Tensor (8) with $A_i$. In the lower bound $A_i\otimes M_U[R]\ge M_U^0$, and in the upper bound $A_i\otimes M_W[-R]\le M_W^0$. This is the reason for the shifts in (8). Taking joins and using the distributivity after (6) gives
$$
             (F^-)^0\wedge M_U^0\ \le\ S\
                           \le\ (F^+)^0\vee M_W^0 .
$$
For any $H$ the increment
$$
             v(H\wedge M_{P'}^0)-v(H\wedge M_P^0)
$$
is increasing in $H$. Indeed it is the excess over $M_P^0$ of the join of $H\wedge M_{P'}^0$ with $M_P^0$. For the lower bound on $S$, apply (6) to $U$ and $U\cap P$. This yields $\mu(b)(v(F^-)+L)$. For the upper bound use modularity and the join formula in (6) on $W$ and $W\cup P'$, obtaining $\mu(b)(v(F^+)+L)$. Here $\mu(b)$ denotes the cell probability. The increment for $S$ lies between these numbers.

Summing gives $v(S)+L$ on the left of the increment calculation since $S$ is between shifts $\pm 2R$. On each cell the two bounding volumes differ by at most $\epsilon$ by the common shift rule and bracket the integrand in (7). This proves (7) as the mesh tends to zero.

## 5. Matrices, equations and nonlinear scores

First clip each $A_{X_i}[\beta_i]$ and $A_{\lambda_i Y_{j_i}}$ at $\pm K$ on its own support. Call the clipped inputs $H_i,D_i$. For column $B_i$ put
$$
                       A_i=B_i H_i\vee O[-N]
$$
in $m$ rows, using an identity on the floor. These are bounded presentations by the scalar valuation of the entries. Apply (7), with $R$ large enough. For fixed $K$, the left side has just the extra terms $O[-N]\otimes D_i$ beyond the image from the clipped inputs. Each lies below the product origin shifted by $-N+K$. The right side similarly has extra floors at most $-N+K$. Both original images contain a fixed shift of the respective origin, uniformly in $y$, by a nonsingular pivot of $B$ and the input bounds. Thus for large $N$ the floors are redundant. Multiply (7) by $m$.

As $K$ increases, clipping tends to the identity in $d_1$ by integrability. Tensoring is separately isometric and changing one input changes the total image volume by at most its one-row distance, by [AP-006.14c §3](../intrinsic-comparison/volumes-of-linear-systems.md). On the right one uses also $L^1$ convergence of the scalar clippings. This proves (2). The volume of a presentation with equations is the difference of the volumes for the stacked matrix and the equation rows. Apply (2) to both. In particular every finite lattice expression with joins, meets and shifts of the second inputs can be used. Push shifts into the leaves, express joins by sums with separately quantified witnesses, and express meets by requiring equality of the two witnessed presentations. Tensoring preserves these operations in the separate-support construction. Apply the result to the corresponding matrix and stacked equation lists; this does not assert that a matrix image commutes with arbitrary meets. In the integrand it means using maxima, minima and additions of constants on a single chain.

For clarity, the one-row lattice expressions on the second side alone have $d_1$ equal to the $L^1(\mu)$ distance of their scalar functions, by the result for joins and meets. Their completion contains every integrable increasing Borel function. For an upper Borel set take compact subsets of it and of its complement leaving total mass less than $\epsilon$ uncovered. For each point of the first compact set some open upper orthant around it misses the second compact set. Otherwise a limit point of the latter would be above the given point. Take a finite subcover. Indicators of open coordinate rays are limits of clipped positive affine functions with increasing slopes, including at the boundary by taking value zero there. Use minima and maxima for intersections and unions. This approximates the indicator in $L^1$. Approximate a bounded increasing function by its upper steps and use the same finite grid of orthants for all of them. To implement the step function by lattice operations take a maximum of steps, each equal to the lower bound off its event and the desired level on it. Truncate for unbounded functions. The distance identity and the input estimate just used extend (2) to the resulting lattices.

Thus the criterion detects exactly when a whole family can be replaced by scalar shifts in disjoint matrix tests. Failure of the criterion would rule out that replacement. It would leave open the sharp determinant bound by other methods. Paper proof.
