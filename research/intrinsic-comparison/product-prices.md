# CP121-T. Ordered arithmetic on two independently unrestricted packets

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-121-interacting-packets-and-completion.md) · [Product limits](product-universality.md) · [Integral witnesses](permutation-flags.md) · [Single packet](shift-prices.md)

## 1. Statement

Use the actual product in CP121-U. Both packets $E,F$ may have arbitrary finite lists of colors and thresholds in each test. The scalar matrix $B=(v_1,\ldots,v_q)$ is integral of full row rank $r$. Each column uses one flag on each active factor, and can be constant. An ordered test is a separate decreasing reward table per column in the product mass order. Columns need not respect each other's orders, even for repeated tuples. For example any interleaving of arbitrary translates of arbitrary nonnegative linear combinations of the two scores is included. Work first on dyadic grids. The maxima $J,\Delta_p$ are those of CP121-U.

Process the cells in any linear extension of the separate orders. Let $d$ be the limiting geometric rank increments and $s_j$ their column totals. More generally allow a nonnegative allocation of total $r$, bounded by cell capacities, whose total on any list of column down-sets is at most their combined image rank. Set
$$
 L_B(d)=\sum_p\log p\ \sup_z(d(z)-\Delta_p(z)),\qquad
 C_\gamma(B,w)=\sum_{lj} w_{lj}\log|B_{lj}|+\gamma^{-1}\sum_{lj} h(w_{lj}),
$$
where $h(t)=-t\log t$, $h(0)=0$, $H(t)=h(t)+h(1-t)$. A transport $w$ has unit row sums, column sums $s_j$ and support on the nonzero entries. Zero terms are omitted. Each prime may choose its own ordered rewards.

**Theorem.** There is **one transport** for all the prime tests with
$$
 \begin{array}{ll}
  L_B(d)\le C_2(B,w), &\text{one active packet per column, either one},\\
  L_B(d)\le C_{4/3}(B,w), &\text{two active packets allowed per column}.
 \end{array}                                                            \tag{1}
$$
The ordinary successive comparison on arbitrary two-packet down-sets holds with quadratic residual entropy and starting allowance
$$
                       \tfrac12 h(u)+h(1-u)\le H(u)                         \tag{2}
$$
per row. Consequently [CP111-D](column-degree.md) gives one arithmetic degree with exact projection cuts on the generated system. No small simultaneous decomposition, equality of determinants at growing precision or external tensor existence theorem is assumed. The estimates concern the price with the fixed-precision limit first.

## 2. A refinement of the scalar volume argument

We first justify using orthogonalized **real** vectors with the integral estimate of [CP120-V §§3–4](shift-prices.md). In that lemma, within each scalar atom order the vectors by time of entry. In the upper bound (6) on a selected wedge, one may replace a vector by itself plus any real linear combination of **earlier vectors in that atom**, even discarded ones. Neither the matrix for the arithmetic test nor the selections change.

Indeed let $0=W_0<\cdots<W_l=V$ be the jumps of the largest minimizing subspace. Equip the successive orthogonal differences with length factors $t^j$ for $W_j/W_{j-1}$, $t\to\infty$. The leading wedge component for a selected span $U$ is its component with $\dim(U\cap W_j)-\dim(U\cap W_{j-1})$ vectors in difference $j$. This follows by using a basis adapted to the intersections. The product of its leading scale factors in the weighted volumes cancels that of the target determinant by equality on every $W_j$ in CP120-V (5). Thus (6) still holds with each volume replaced by the norm of its leading component in the original metric.

To see invariance of that component, process a wedge of selected vectors in time order. At a selection with current minimizer $W_j$, every earlier vector is in the span of earlier selections plus $W_j$, and this and all later selections are independent modulo that earlier selected span plus $W_j$. This follows from the increasing minimizers and the scalar slope test, ignoring endpoints of zero measure. Use the following multilinear argument to account for all simultaneous substitutions.

In the expanded wedge, take the **first** position where the selected vector is replaced by a component in the current $W_j$, after reducing earlier inputs modulo the span of earlier selected vectors. Subsequent replacements by earlier selected vectors may use this very position. Ordering the expansion by the indices of the original selected vectors that survive, a nonzero term either uses all original selected vectors (with unit triangular coefficient), or has one or more missing original positions. In the latter case each missing position can be paired to a $W$-term from a position **at or before** the missing position: follow the strictly decreasing indices from that missing position's slot through any substitutions by earlier selected vectors until reaching a $W$-term. Distinct paths are disjoint by nonvanishing. Thus as an unordered list we have replaced each missing vector by a vector in its own current minimizer. At every jump the dimension of the projection to the quotient cannot increase: replacements at or before that jump project to zero, and original selections after it were successively independent modulo that jump and all earlier selections. At the minimizer of the first missing position the quotient dimension strictly decreases. This proves the claimed invariance. Finally orthogonal projection to the leading exterior component can only decrease volume. Hadamard can now be applied **after** ordinary Gram–Schmidt subtraction of earlier vectors.

## 3. Simulating one packet

Hold one packet, say $F$, at finite size $D$. Expand the scalar target by this factor. Column $j$ gives $D$ columns $v_j\otimes f_{jk}$ of the scalar problem on $E$, with the appropriate section of its reward for each $k$. For inactivity use standard coordinates. Refine the chosen cell order within bins by individual $F$ vectors. Apply CP120-V to the remaining packet. In each $E$ atom the earlier $F$ bins of this column have entered before a later one, by the down-set condition. Within a bin the residual vectors in CP121-P are orthogonal. Thus §2 allows the log lengths (1) of CP121-P as the entire extra cost when using its simulation of $F$. If $M$ is any positive definite metric matrix on the scalar rows and $\|\cdot\|_M$ its norm, we obtain after dividing by $D$
$$
 \sum_j s_j\log\|v_j\|_M-\tfrac12\log\det M+
      \sum_{j\ {\rm active\ on}\ F}\sum_a L_a\,d^F_{ja}.                    \tag{3}
$$
Here $d^F_{ja}$ is the total selected mass of that column in bin $a$ of $F$, computed from the geometric rank increments. Zero columns have zero selected mass. The calculation uses (6) on the constant color too if the expanded column is constant on $E$.

We may use (3) with the **actual limiting** $s,d^F$ to bound $L_B(d)$ on a greedy path. Indeed choose a finite $E$ witnessing all its prefix ranks to a given tolerance after optimizing $F$, by CP121-U. For this fixed $E$ use CP121-P on the finitely many prefix tests, expanding the $E$ coordinates first. Take $F$ sufficiently large. Now optimize $E$ again with this finite $F$ held fixed. No prefix rank decreases in this last optimization, and none exceeds the true limiting rank. These are precisely the ranks used for the selections in (3). For every tested prime the final actual $\Delta_p$ is at least the simulated one by CP121-U. Pass first with finitely many fixed rewards and primes, then take their suprema. All grid sizes, hence the $L_a$, were fixed. This is a one-sided use of the simulation, with no transfer of its residue fields.

## 4. Why the signed log lengths can be summed

For each active color of $F$ put $m(t)=\sum_{j\text{ of this color}}m_j(t)$, where $m_j$ is the bin density of $d^F_{ja}$, dividing by bin width. Each $m_j$ is between zero and one. The total $m$ is decreasing, even if the individual ones are not.

To prove this reverse the order of the argument: hold $E$ finite, and take the subspace formula in $F$. Expand the $E$ coordinates into scalar columns. Use the continuous path interpolation of CP120-V §3, entering one expanded scalar vector in a bin at a time from the beginning of that bin. At each moment the spans $V(t)$ entered in this color are nested as $t$ increases. This follows by the grid order for each column, using the same $E$ basis within that column. The minimizer $W$ grows from zero to the whole scalar target. For a fixed $t$ count $\dim((V(t)+W)/W)$. It starts and ends at zero. It increases by one exactly on selected entries there. At a jump $W_-\to W_+$ it drops by
$$
                  \dim((V(t)+W_-)\cap W_+)-\dim W_- ,
$$
a decreasing function of $t$. Sum the drops. Integrating over the bins, dividing by $\dim E$ and passing to the actual prefix limits proves the assertion. This argument also applies with further finite factors held fixed. It uses no assumption of independence between selected entries.

Let $\widehat\Phi$ be the least concave majorant of the prefix integral of (1) of CP121-P. It has zero endpoints and is at most $H/2$ by that note. Since $m$ is decreasing, summation by parts gives
$$
  \int Lm\le\int\widehat\Phi' m
       \le\sum_j \widehat\Phi(s_j)\le\tfrac12\sum_j H(s_j) .               \tag{4}
$$
The middle bound follows separately for each $m_j$ by filling the first interval of length $s_j$ against a decreasing integrand. Sum over active colors only. This avoids paying for the depth of a dyadic grid.

## 5. Averaging the two simulations

Write $A=\sum_j h(s_j)$ and $A'=\sum_j h(1-s_j)$. Use (3) in each order and average the two bounds. When each column uses just one packet, (4) makes the extra term at most $(A+A')/4$. For mixed columns the sharper joint estimate is
$$
       \text{average extra term}\ \le\ 3(A+A')/8.                           \tag{5}
$$
In fact, by the first inequality in (4) and the prefix bound we may use the derivative of $H/2$ itself in each color. Let $X(x)=\log((1-x)/x)$ on $(0,1)$ with Lebesgue measure. Extend the cell increments in each column to a density $0\le f_j(x,y)\le1$ constant on cells, using the product measure. Its integral is $s_j$. An inactive coordinate can be filled uniformly, with zero contribution from $X$. The average extra is at most $\tfrac14\sum_j\int f_j(x,y)(X(x)+X(y))\,dx\,dy$.

For independent copies $X,Y$ of that logistic variable, at $z\ge0$,
$$
  \mathbf E(X+Y-z)_+=\frac{z}{e^z-1}
      \le \frac32\log(1+e^{-2z/3})=\mathbf E(\tfrac32X-z)_+ .
$$
The value at zero is by continuity. The first equality integrates $\log(1+e^{-z}(1-x)/x)$ over $x$. For the inequality put $z=3t$, use $\log(1+a)\ge 2a/(2+a)$ and $e^{3t}-1\ge t(2e^{2t}+1)$ by coefficient comparison, since $(3/2)^n\ge n$ for $n\ge2$. Symmetry gives the negative half. Bounding the selected integral by $s_j z$ plus the positive part and optimizing in $z$ gives $\tfrac32 H(s_j)$. This proves (5). [CP123-P](sharp-two-packet-price.md) replaces $3/2$ with the sharp scalar dilation $1/\log 2$ and improves the second bound in (1). [CP123-D](dyadic-two-packet-price.md) goes further, using the actual dyadic prefix bound.

## 6. The complementary determinant and the transport

For $x_j>0$ put
$$
    K_B(x)=\tfrac12\left(\log\det(B\operatorname{diag}(x)B^t)
                              -\sum_j s_j\log x_j\right).
$$
Choose $M=(B\operatorname{diag}(x)B^t)^{-1}$ in (3). The leverages $a_j=x_j\|v_j\|_M^2$ sum to $r$, so $\sum s_j\log a_j\le\sum s_j\log s_j$ by the scalar log-sum inequality. Thus the bound is $K_B(x)-A/2$ plus the average extra.

We can replace $A$ here by $\max(A,A')$. Choose an integral row basis $C$ over $\mathbf Q$ of the kernel of $B$ with complementary maximal minors equal up to sign to $c$ times those of $B$, for $c>0$ rational. This follows by row reduction at a nonsingular minor. At a finite packet, in the coordinates of the chosen input frames the dual row array uses $C$ with inverse transpose frames. Indeed its rows span the nullspace. Complementary maximal minors have absolute ratio $c^b$, by tensoring the coordinate identity and the unimodular frame changes. Hence the reversed path with complements has totals $1-s_j$ and rewards $-z$ in reversed coordinates, and its polar cost at each prime differs by $\operatorname{ord}_p c$. The sum differs by $\log c$. This works at the limiting ranks by taking each fixed test first. If desired multiply $C$ by a common denominator before defining $c$. The square case simply has $s_j=1$ throughout and no extra term.

Reversed dual packet flags have the same supremal descriptions: take the annihilator of the opposite step and reverse the grid, a bijection on finite flags. Alternatively use the dual version of CP120-S. Thus the preceding bound applies to the dual data. By Cauchy–Binet,
$$
           K_C(x^{-1};1-s)=K_B(x;s)+\log c .
$$
After cancellation we obtain the claimed replacement. The estimates, including the comparison of the suprema, apply also if the subtracted constant has either sign, since it is supported at finitely many primes.

Finally $\inf_x K_B(x)\le\max_w C_2(B,w)$ by Hadamard on rows and log-sum duality as in CP111-D (5). Feasibility follows from prefix ranks on column subsets or from a basis permutation at finite stages. In the first line of (1) the extra is at most $\max(A,A')/2$. In the second the net extra is at most $(A+A')/8$. For every transport,
$$
                 A\le\sum h(w_{lj}),\qquad A'\le\sum h(w_{lj}).
$$
The first follows by grouping. For the second, group $h(1-w_{lj})$ in each column using concavity and value zero at $w=0$. In a probability row $\sum h(1-w)\le\sum h(w)$: the difference function $h(t)-h(1-t)$ is nonnegative and concave on $[0,1/2]$ with zero endpoints there, and antisymmetric about $1/2$. If an entry exceeds $1/2$, group all the others. This proves (1).

A feasible allocation is dominated on ordered rewards by a convex mixture of paths with the same mean column totals. Indeed sorting any such reward gives its support maximum by the superlevel constraints and the greedy path. Separation from the convex hull minus the polar cone of ordered tests gives the assertion, including totals since arbitrary column constants have either sign. Apply concavity of $C_\gamma$ to the mixture. The same compactness and $L^1$ argument as in CP120-V §5 extends the conclusion from nested dyadic grids to general ordered tests. For a measure on the product grid one uses its cell masses and bounded density for these approximations. If a column is inactive on a factor use its smaller grid, or refine ties uniformly in that factor. Grouped scores can be lifted by the same separation argument, or by taking cluster points of the maximizing bases at exposed scores. This yields a single transport, including when different primes choose different interleavings.

## 7. A degree on mixed inputs

Start with $U_j$ on separate rows, arbitrary down-sets in the two packets of masses $u_j$, then add ordinary constant scalar columns $v_i$ successively to fill, appending emergency columns if necessary. Refine the starting and successive groups to a grid path. Use only one simulation in (3), with diagonal row lengths $y_j$. The starting cells are all selected, so by (4) their excess is at most $\tfrac12\sum H(u_j)$. No constant column costs a residual length. The remaining terms are
$$
      \sum_i d_i\log\|v_i\|_y-\sum_j(1-u_j)\log y_j .
$$
Minimization is the column version of log-sum duality and gives a transport with row sums $1-u_j$, column sums $d_i$, and objective
$$
 \sum_{ji} w_{ji}\left(\log|v_{ji}|+\tfrac12\log\frac{1-u_j}{w_{ji}}\right)
        +\tfrac12\sum_j h(1-u_j)-\tfrac12\sum_i h(d_i).
$$
Drop the final nonpositive term to obtain (2). For clarity, in this calculation a starting column has an unused part of its full frame. Put all unused cells after the emergency columns. For a given depth $k$ use rewards separated by $k$ on successive groups with emergency zero, starting cells highest and unused negative. In an integral target basis adapted to the primitive successive spans, scaling by the difference of row creation and input priorities makes the image matrix block diagonal modulo $p^k$. Its index bounds the sum of the truncated successive charges, as in [CP111-P §3](priority-rays.md). Hence the bound applies to the actual ordinary charges after taking fixed precision limits and then suprema. Starting rows have no initial defect. Columns used just to terminate in a rank limit have vanishing limiting increments. Pass to general down-sets by CP111-D §1 and compactness of transports.

This proves (2) and the hypotheses of [CP111-D §§2–4](column-degree.md) with the reduced cap. In particular every finite generated expression has finite summed cost for its scalar maps. The degree is on rank classes with the actual primitive arithmetic. It is not asserted continuous on the completed lattice. For mixed ordered tests the quadratic coefficient on the first line of (1) remains open in general. Neither line asserts finite support in prime and depth, in contrast with CP120-U on one packet.

## 8. Any number of packets, with local bounds

There is also a single degree when the number of packets in a diagram is arbitrary. Here are the precise changes of constant. Fix one distinguished packet $E$, possibly a dummy. For a column $j$ let $a_j$ count its active packets **other than** $E$. Define $D_a(s)$ as the integral of the top fraction $s$ of a sum of $a$ independent copies of the logistic variable of §5, with $D_0=0$. These functions are concave and symmetric. We have
$$
 D_1=H,\qquad D_2\le\tfrac32 H,\qquad
 D_a\le\min(a,5\sqrt a)H,\qquad
 \lim_{s\downarrow0}D_a(s)/H(s)=1\quad (a\ge1).                           \tag{6}
$$
In the greedy path calculation the extra term in (3) can be replaced by
$$
                      \tfrac12\sum_j D_{a_j}(s_j).                        \tag{7}
$$
Consequently the ordinary successive test holds with quadratic residual entropy and starting allowance
$$
                  \tfrac12 D_{a_j}(u_j)+\tfrac12 h(1-u_j).                \tag{8}
$$
In particular **arbitrarily many** packets carrying unlimited colors and levels, even with sums against a common distinguished packet before cutting, have the allowance (2). The same holds for any family whose every finite list permits such a choice of $E$. For unrestricted mixtures one may take $a_j$ to be the full number of active packets and obtain finite price for every generated expression. The increase of the allowance on such marks is a real limitation of the estimate.

To prove (7), start with one tuple of finite flags approximating all the geometric prefixes. Replace each factor other than $E$ by a CP121-P witness in turn, the other factors held finite. Each replacement loses at most a prescribed error on the finite list, by the scalar upper bound. Optimize $E$ last. This uses finitely many replacements and no estimate on the required sizes. For a fixed column the Gram–Schmidt decomposition of its tensor frame, in any linear extension of the product order of the bins, has residuals equal to the tensors of the individual residuals. Indeed the tensor of the triangular transformations uses only earlier bins in the partial order and residuals within a bin are orthogonal. In each atom on $E$ all those earlier bins have entered. Apply §2. The signed log lengths now add. The aggregate monotonicity of §4 holds on **each** simulated factor by optimizing that factor last in the actual rank limit, irrespective of how the witnesses were chosen. Integrating the cell density of each column against the sum of its logistic variables proves (7). The rest of §7 proves (8).

For (6), the linear estimate follows by maximizing separately in each coordinate and the lower bound $D_a\ge H$ by ignoring all but one. For $s\le1/2$ and $0<t<1$ Jensen on the chosen event gives
$$
 D_a(s)\le (s/t)(\log(1/s)+a\log\mathbf E e^{tX}).
$$
The tail bound $\Pr(|X|>u)\le2e^{-u}$ gives $\mathbf E e^{tX}\le(1+t^2)/(1-t^2)$ by even moments. Keep $t$ fixed then send it to one for the endpoint claim. For the square-root bound take $t=1/(2\sqrt a)$ and use $\log\mathbf E e^{tX}\le3t^2$, $\log(1/s)\ge\log2$. These bounds extend to mixtures over external scalar variables by concavity.

For **one active packet per column** among $k\ge2$ unrestricted packets, averaging (7) over the $k$ choices gives extra at most $(k-1)(A+A')/(2k)$. The proof of §6 gives the ordered comparison with $C_{k/(k-1)}$, hence $C_1$ uniformly in $k$. For arbitrary mixtures with at most $a\ge1$ active packets outside one fixed $E$, put $c=\min(a,5\sqrt a)$, or $c=3/2$ for $a=2$. Then (7) and §6 give $C_{1/c}$, using the same convex mixture argument. In particular every fixed ordered diagram has finite cost.

For clarity on consistency, the proof of CP111-D uses the elementary cap only to bound the continuation tests on starting products, then as an additive constraint in separation. Replace it throughout by (8), allowing multiple presentations of a mark with their separate caps. Any finite list of constraints uses the actual starting presentations in that test. If the rows all have at most one active packet outside a common $E$, (2) applies independently of the choice of $E$. For general rows use the full active counts for a simultaneous unpointed system. One can also fix a common $E$ throughout and use the smaller counts for that system. We do **not** minimize the counts separately over incompatible choices in the same test. Finiteness and the exact cut proof are unchanged. The rank and fixed-modulus spaces for finite sublists are consistent under forgetting colors and independent factors by CP121-U. Thus the same separation or finite consistency argument works on finite expressions in an unlimited supply of packets. Permutations with finite support preserve the unpointed bounds and can preserve the degree by CP111-D. This is a statement on packet names, subject to the separate [physical alphabet issue](alphabet-descent.md).
