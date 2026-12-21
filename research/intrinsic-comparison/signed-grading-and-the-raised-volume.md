# Signed grading and the limit of a common raise

**AP-006.14b.** A positive system of flags with independent disjoint products determines a signed system by grading along the full discrete reading. This works even if the positive system does not already have a compatible signed extension. We prove that the grading preserves **all** the disjoint rank products and computes the limit of the original rank integral when every column is raised by the same large amount. In particular one can take this limit without losing the comparison on the original labels.

**Attribution and status.** Persistent team, AP-006.14b, [pinned proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/signed-grading-and-the-raised-volume.md). Euler independently audited the induced-image gap, the uniform mesh limit, and the change of variables in (8). This is a conditional rational comparison from an existing positive rank system with disjoint products. It neither supplies that system nor deduces an arithmetic determinant bound.

The direction of construction matters. [AP-006.3 §6](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md#6-positive-tests-determine-the-signed-integral-answer) recovered signed tests inside a system already having both signs. Here only the positive rational inputs are used. A common shift of the reference flag need not preserve an arbitrary mixed rank at finite displacement. We prove the limiting statement, with the exact replacement in §2.

## 1. Input and statement

Use the balanced frames of [AP-006.3 §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md#1-binary-input) on finite sets of bits. For a finite nonempty support $I$, write $D=D_I$ for its discrete reading, the score with all coefficients one. Write $X+cD$ for adding $c$ to every coefficient on $I$, regardless of the frame used for $X$. Padding a reading to $I$ is done before the raise. Work in a rational rank geometry, using the rank rules of [AP-006.13a §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/three-bits-force-exponential-tails.md#1-the-setting-and-result), with unit $M$. A step $X(t)$ is an upper cut at $t$.

Suppose the following hold for nonnegative weights.

1. In a single frame all steps are calculated by their increasing events in independent $N(0,\log 2)$ coordinates. This means the distributive lattice of increasing events with ranks equal to probabilities. A choice of simultaneous complements is unnecessary. The same proof allows other laws with finite first moments, centered sum and no atoms for the nonconstant signed linear combinations, in particular the full discrete reading on each nonempty support. For a literal constant total, use a single constant grade rather than the atomless mesh argument.
2. Identical physical paths have identical steps. Relabelings and adjoining unused bits preserve the ranks of all generated diagrams. On disjoint supports the sum of two positive scores is their convolution. Thus its upper cuts are obtained by taking sums of intersections of upper cuts whose levels add to the required value, with limits at boundaries.
3. On disjoint supports every pair of generated rational subspaces in row powers has the product rank on its rectangle. As in [AP-006.13c](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/one-row-linear-tests-for-independent-products.md), this imposes one constraint in the column direction and the other in the row direction.

Only countable grids and ranks of finite systems of linear equations with membership in cuts are needed. We use completion in rank distance. In any one expression the effect of replacing several inputs is bounded by the sum of the errors counted with multiplicity. For example the first and third rules hold when individual bit flags have the indicated laws, disjoint rank products hold, and disjoint sums are convolution. On finite grids use the independent product of the chains, then approximate the increasing events in measure.

Let $B=(v_1,\ldots,v_l)$ span $m$ rows over $\mathbf Q$. With $\beta_i$ real put
$$
 J(B,X,\beta)=\int_{\mathbf R}
    \left[r\left(\sum_i v_i X_i(z-\beta_i)\right)
                                   -m\,1_{z<0}\right]dz .             \tag{1}
$$
This is initially defined for positive inputs. A formula of the form (1) is the geometric score in [the binary interface](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M17294.lean#L19-L41).

**Theorem.** The grading below gives a signed system with the same physical and disjoint rules, and the full scalar calculation on any single frame including both signs. Write $J_{\rm gr}$ for (1) in this system. For every signed list on a common support, in arbitrary different frames,
$$
             \lim_{c\to+\infty}J(B,X+cD,\beta)=J_{\rm gr}(B,X,\beta).
                                                                    \tag{2}
$$
All columns on the left are positive eventually. Neither the matrix nor the shifts change. The limit is independent of the chosen larger support. The assertion includes the possibility that grading has changed some of the original mixed positive ranks.

## 2. Definition and convergence of the grading

Choose for each $X$ a number $C\ge0$ such that $P=X+CD$ is positive. For a locally finite interval grid on the real line with bounded cells and a cell $I_0=[a,b)$ use the unit $D(a)/D(b)$ and the predicate
$$
              \frac{(P(t+Ca)\cap D(a))+D(b)}{D(b)} .                  \tag{3}
$$
Take the ranks of the desired calculation in the quotient and **sum** over cells, with no further factors. The rank of the unit there is the probability of the cell. Constant scores can simply be read literally. By the scalar calculation with $D$, on mesh $\delta$ this prescription differs from the intended single-frame cut only on $|X-t|\le C\delta$. This uses the frame's probability law to estimate ranks and entails no physical simultaneous choice of the random variables for different frames. For a change of $C$ compare the two predicates in that same frame. The total difference goes to zero for a nonconstant score.

To see the scalar calculation for a signed list in one frame, first refine a finite family of increasing events by a finite distributive grid. The assignment of full or zero to each event on each cell computes the rank of every scalar matrix image on the indicated inputs. One proof is to add cells in order, upper cells first. The allowable column spans are increasing towards the upper cells. The sum of the input rectangles lies between the sum of the rectangles for the span at each cell on its principal upper set, and the constraints imposing that span modulo the complement of the principal lower set. The lower and upper expressions coincide on each successive quotient. This is the finite lattice calculation in [AP-003.2 §5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/independent-integral-products.md#5-calculation-with-varying-coefficients). It applies also within a band of $D$. Linear equations with existential witnesses reduce to two such image ranks by rank-nullity. Approximation on grids and the boundary estimate for (3) give the full scalar calculation, including complements and commuting projections for the two signs.

For a general mixed list it suffices to prove convergence for
$\sum_i v_i U_i$, with $U_i$ the predicates (3), including full rows. In fact for a condition $\exists y\in\bigoplus_i U_i: Ax+By=0$, on $p$ free rows, the rank is
$$
               p-r\big(AM^p+B(\bigoplus_i U_i)\big)
                                      +r\big(B(\bigoplus_i U_i)\big) \tag{4}
$$
in a unit of mass one. An arbitrary linear formula with membership constraints has this form by introducing witnesses. On each cell multiply the term $p$ by the cell mass.

For the image rank, subdivision can only **decrease** the sum. Indeed the threshold $t+Ca$ increases on moving the left endpoint up. Each new predicate lies in the predicate induced from the old cell. For the latter, intersect the old numerator with the new upper subspace and reduce modulo the new denominator. The old denominator is contained in the new denominator. The image of induced inputs lies in the induced image, whose ranks sum to the old rank by the subquotient rule. This proves monotonicity.

The limit as mesh tends to zero equals the infimum over grids. To compare with any fixed grid, split the varying grid at its endpoints. Only cells meeting fixed endpoints in their interiors can incur a change, of total size at most $m$ times their total mass. That mass tends to zero by tightness, local finiteness of the fixed grid and continuity of the law of $D$. Thus convergence is uniform over all grids of sufficiently small mesh, in particular over translations. By (4) it holds for every fixed diagram. The resulting rank table has all linear equation identities by passage to the limit. One may realize it by the usual tuple and witness construction of [AP-006.2 §4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/geometry-from-prime-power-tests.md#4-elements-saturation-and-the-generic-point) at the rational base, using real thresholds by rank-metric completion. This uses the rational tuple-and-witness construction, not the arithmetic conclusions of that reference. Formula (3), the freedom to choose a common $C$, and the physical action prove all the identifications on a fixed support.

## 3. Padding and disjoint sums

We use a consequence of the product input. On a second disjoint support, a single additional flag can be evaluated as an ordinary scalar score in any diagram on the first support. More precisely, for a finite grid of the second flag, replace its cuts by full or zero according to the cell and average the resulting ranks. This works even for subquotients. To verify it, restriction to any one cut $E$ has rank $r(E)r(S)$ on a first-support object $S$. This restriction preserves maps, images and kernels by rank-nullity and equality of the bounds. For increasing families on the grid the lower and upper expressions of AP-003.2 §5 now apply with first-support objects in place of scalar spans. They preserve sums, intersections and the indicated maps. This proves the assertion. For a real score and varying thresholds use step approximations and the same contraction estimates, or first replace the convolutions by finite grid expressions. We only need half-spaces and interval bands of continuous sums, with constants taken literally.

Let $I,J$ be disjoint nonempty supports with totals $D,E$. Pad a list on $I$ to the union and grade along $D+E$. Replacing $E$ by a scalar $e$ changes (3) for the total cell $[a,b)$ into exactly (3) on $I$ with cell $[a-e,b-e)$. Indeed the positive path for the padded input is $P+CE$. Average in $e$ and use uniformity under translation of the grid. This proves padding, for any finite calculation.

On a product frame the two signed lists of coordinates in its separate blocks are calculated inside one common frame for each paired choice of frames. Thus the sum of any two signed paths on disjoint supports is the convolution of their signed scores, by the one-frame rule and padding. Physical permutations act on the signed calculations by the first construction.

## 4. Why all disjoint products survive

The total grading and the two separate gradings use different filtrations. A further grading can change a mixed image rank. We first prove the direction of comparison for intersections that suffices to handle this problem.

Take one-row conditions $S$ on $I$ and $T$ on $J$. We claim
$$
                     r_{\rm gr}(S\cap T)
                        \le r_{\rm gr}(S)\,r_{\rm gr}(T).             \tag{5}
$$
In the graded system each cut has an elementary complement by §2. Hence (5) for every such pair gives the full product equality by [AP-006.13c §3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/one-row-linear-tests-for-independent-products.md#3-from-scalar-intersections-to-rectangles-with-witnesses). To recall the argument, coordinate projections first give the upper bound in all arities. For a fixed disjoint second object, each first-side projection splits that object, since its image and complementary kernel split each second-side generator in a product frame. Thus the bound is sharp on each first-side generator by adding the two bounds. It stays sharp on kernels and images, since the rank-nullity bounds sum to the known input rank. This suffices for arbitrary expressions.

**Two grids.** Grade along $D+E$ on a uniform grid of mesh $h$. For fixed $h$ replace $D,E$ in the total and in the padding terms $CE,CD$ by finite roundings $D',E'$ with mesh $\delta$ on growing compact intervals. Use representatives $d_i,e_j$ at the lower endpoints of the ordinary cells, with arbitrary finite ordered endpoint representatives on the tails. Keep the original $P$ in each first-side predicate and the corresponding original positive flag on the second side. For instance the numerator for the first-side input in a total cell $[a,a+h)$ now uses $P+CE'$ at threshold $t+Ca$. These operations perturb the summed ranks by $o(1)$ as the roundings improve at fixed $h$. Indeed this holds first on any finite set of total cells by the single-frame calculations of the individual predicates with the total. The boundaries have zero mass, with a constant score treated literally. In a padding term with $C>0$ the disjoint coordinate giving the padding has a continuous law. The other total cells cost at most the free row count times their mass, which is uniformly tight for the roundings.

Inside each rounded total cell refine in order by bidegrees $(i,j)$ of $D',E'$, larger coordinates first. Take any order respecting the coordinatewise partial order. The unit on such a piece is the rectangle of the two interval quotients. In the notation $D_i,E_j$ for the successive upper spaces and $D_{i+1},E_{j+1}$ for their smaller neighbors, this means
$$
            (D_i\cap E_j)/
              \big((D_{i+1}\cap E_j)+(D_i\cap E_{j+1})\big).          \tag{6}
$$
Indeed the old cells form an upper set and its intersection with the new rectangle consists of the two boundary strips, by the two-chain calculation. This holds also on passing from one total cell to the next.

**Induced inputs.** On (6) the induced first-side input is (3) on the first bin with $P$ tested at $t+C(a-e_j)$, extended across the second bin. This follows by the scalar calculation of §3 with $E'$ as the additional flag. More explicitly the input contains the corresponding rectangle on the principal upper set of $j$, intersected with $D_i$ and taken inside the current total numerator. It induces at least that subobject on (6). The calculation with $E'$ gives equality of ranks, since only its $j$th layer changes from $D_{i+1}$ to $D_i$ in this insertion. The same holds for second-side inputs.

Replace this threshold by $t+C d_i$. On nontail bins $a\le d_i+e_j<a+h$, so the total discrepancy is bounded by the mass of $|X-t|\le C(h+\delta)$ in its frame, in addition to the tail masses. The same argument applies on the other side. Thus the sums of the input errors go to zero in the iterated limit, first refining the separate grids and then sending $h$ to zero.

With these replaced inputs, one-side diagrams in the new pieces give precisely their separately graded answers multiplied by the other cell mass. This is again the one-flag scalar calculation. Also the intersection of two one-row answers from the different sides has rank equal to the product of their ranks in the two individual cells, using unnormalized cell ranks. Indeed lift the two answers to subspaces between their own endpoint subspaces. Put each lift between its two endpoints in the corresponding chain. The rectangular product rule on these enlarged chains computes their intersection in (6) by differencing the two cell ranks in both directions. The original product rule applies to the lifts since all numerator and denominator calculations are generated.

**Induced outputs.** It remains essential to compare the induced output of a one-side diagram and the answer computed on the induced inputs. For any one-side image $\sum v_i U_i$ the former contains the latter. The sum of the gaps tends to zero. The initial summed rank tends to its one-side graded value by padding. The final summed rank tends to the same value by the preceding calculation and the threshold error estimate. Apply this also after adjoining a full scalar column.

Every one-row condition may be written $e_1 x\in\sum v_i U_i$ with scalar coordinate column $e_1$, using (4) and extra equations. Its induced output is contained in the condition computed with the induced **image** on the right, by projecting a representative to the piece. Replacing that image by the image of the induced inputs costs at most the preceding rank gap. The total ranks of the original and the piecewise answers converge to the same value by (4), so the total rank distance between the induced and computed answers goes to zero. This argument applies separately to $S,T$.

Finally the induced intersection is contained in the intersection of the induced outputs. Sum over the pieces, use the distance bounds, then the product calculation on the replaced inputs. This gives (5) and proves full product preservation.

## 5. The integral under a common raise

We give details of the limit in (2). They also show why simply claiming that a sum commutes with grading could give a wrong proof.

Choose a common $C$ making every $P_i=X_i+CD$ positive. First we will prove
$$
              \lim_{a\to\infty}J(B,P+aD,\beta)=J_{\rm gr}(B,P,\beta).
                                                                    \tag{7}
$$
On the right the grading along $D$ is applied to the positive steps $P_i$ themselves. Absorb the shifts into $Q_i=P_i+\beta_i$ in the corresponding single-frame calculations. Clip these $Q_i$ to $[-R,R]$. The change in either integral is at most
$\sum_i\mathbb E(|Q_i|-R)_+$, uniformly in $a$. Indeed bound the image rank change by the sum of input rank distances and integrate each single-frame threshold change. The clipped flags and their sums with $aD$ are increasing events in their respective frames, so all these operations are available. For (7) work first with them, retaining the notation $Q_i$.

Fix $k\ge1$ and put $\eta=2R/k$. For each $z$ set
$$
 \begin{gathered}
 s_j=R-j\eta,\qquad d_j=(z-s_j)/a,\quad 0\le j\le k,\\
 W_z=\sum_i v_i\{Q_i+aD\ge z\},\qquad U_i(s)=\{Q_i\ge s\}.
 \end{gathered}
$$
Since $B$ spans, $D(d_k)^m\le W_z\le D(d_0)^m$. Write $b_s(l,u)$ for the image rank in the cell $[l,u)$ computed with the inputs $U_i(s)$ induced on that cell, as in (3) with $C=0$. Define the mean over translated grids
$$
          \bar r_s(\delta)=\frac1\delta\int_{\mathbf R}
                                     b_s(l,l+\delta)\,dl .
$$
This indeed averages the summed ranks over origins modulo $\delta$ by partitioning the integral. The ranks are measurable, for instance by rank continuity in the cut of $D$. By §2 this tends to the graded image rank $r_s$ at $s$.

In the band $[d_j,d_{j+1})$ the rank induced by $W_z$ is at least $b_{s_j}(d_j,d_{j+1})$, since each $U_i(s_j)\cap D(d_j)$ belongs to the corresponding input. For an upper bound every input lies in
$$
                   \big(U_i(s_{j+1})\cap D(d_0)\big)+D(d_{j+1}).
$$
Both inclusions are single-frame inequalities. It follows that the band rank is at most that induced from the coarse image for $s_{j+1}$ in $[d_0,d_k)$. In fact we can first take that coarse image plus $D(d_{j+1})^m$ and then intersect with $D(d_j)^m$ by modularity. The difference between the induced coarse rank and $b_{s_{j+1}}(d_j,d_{j+1})$ is nonnegative. It is bounded by the **entire** subdivision loss at $s=s_{j+1}$,
$$
                 b_s(d_0,d_k)-\sum_{l=0}^{k-1}b_s(d_l,d_{l+1}).
$$
Its integral in $z$ is
$$
                  2R\big(\bar r_s(2R/a)-\bar r_s(\eta/a)\big)
                                      \longrightarrow0               \tag{8}
$$
for fixed $k$. This controls cancellation between different bands.

Each fine term at $s$ integrates to $\eta\bar r_s(\eta/a)$. The contribution of the bottom $D(d_k)^m$ after subtracting the reference step integrates to $-mR$, since $\mathbb E D=0$. Thus the lower and upper limiting integrals are bounded by the two Riemann sums
$$
             -mR+\eta\sum_{j=0}^{k-1}r_{s_j},
                 \qquad -mR+\eta\sum_{j=0}^{k-1}r_{s_{j+1}}
$$
from below and above, respectively. Their difference is at most $m\eta$. Let $k$ increase, then remove the clipping. This proves (7).

On each band $[l,u)$ of the grading, the calculation for the positive $P_i$ is that for $X_i$ from (3) with the common shift $Cl$. All the columns have the same shift. Thus their integrals differ by $mCl$ times the band mass. This assertion also holds with the formula (3) for a constant signed score before replacing it by its literal value. In the sum the shift contribution tends to $mC\mathbb E D=0$. The signed integral converges to the one for the limiting ranks by dominated convergence. Indeed for positive levels bound the image rank by the sum of the individual tails, and for negative levels bound its deficiency by the missing masses on a fixed scalar basis of columns. The individual thresholds are in error by at most $C$ times the mesh. Fixed integrable tail bounds follow from the first moments. Now $a=c-C$ in (7) gives (2).

**A check on the change of rank.** For the integral calculation alone take a plane of normalized dimension one, $D$ with heights $1,-1$ and upper line $\mathbf Q e_1$, and $P_1,P_2$ with heights $1,-1$ and upper lines $\mathbf Q e_2,\mathbf Q(e_1+e_2)$. Use $B=(1,1)$, with shifts zero. In the two separate splittings with $D$, the raised heights on the two original upper lines are $1-a$ and the height on $\mathbf Qe_1$ is $a-1$. Thus the raised integral is $(1-a)_+$. Grading makes the two upper lines coincide on the lower quotient of $D$, and gives integral zero. This finite check illustrates (7) and the need to keep track of the change in the sum. It is not a model of the physical input.

**Scope.** We have proved the limit of mixed rank integrals, signed physical identifications and products from a positive system with the stated properties. No local lengths or determinant estimate are built into this grading. Those must be supplied by a compatible arithmetic construction.
