# CP120-V. From the subspace rank formula to the full ordered arithmetic comparison

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-120-all-primes-and-new-flags.md) · [Integral model](shift-flags.md) · [Products](shift-products.md)

This theorem needs only the rank formula [CP120-S (4)](shift-flags.md) over the rationals and prime fields, primitive flags with full adapted integral bases, and convergence of the marginal masses. In particular it applies on the new letters. We first compute the local determinant for **all** ordered integral prices by minimization over one scalar lattice. We then pass from a greedy rank path to scalar subspaces that pay for this minimum at all primes simultaneously. The latter step extends the scalar descent idea in [CP117-D](scalar-descent.md) to different level orders. No weighted comparison is assumed.

## 1. Statement

Let $B$ be an integral $r$ by $q$ matrix of row rank $r$, with columns $v_j$. Give each column any one of the packet colors. Columns of the same color can have **different** thresholds, shifts and nondecreasing score regradings. Constant columns are allowed. Use a finite common grid in the mass parameter $t\in(0,1)$ for each color, with rational interval lengths. Earlier intervals are the higher scores. Write $g$ for a color and interval together, $\mu_g$ for its length and $J_g$ for the column indices in that color. Treat constant columns as a separate color with one interval, all read in one fixed integral frame. The final image uses all columns in all their intervals.

For rewards $z_{jg}$ weakly decreasing along the intervals of each individual column, take the normalized maximum $J(z)$ of total reward of a basis of the packet matrix $(v_j\otimes c_{ja})_{j,a}$ and the corresponding $\Delta_p(z)$ with the order at $p$ of the basis determinant subtracted inside the maximum. Here $c_{ja}$ is the adapted packet basis, with a common frame within a color. Divisors for both readings are the packet rank $b$. We use limiting values. They exist by the rank formula and §2. Within a color a change of integral frame preserving the flag does not affect the maxima, by expansion of minors under the filtration-preserving change and its inverse.

Process the individual column intervals in any order respecting each column. Let $d_{jg}$ be the corresponding limiting rank increments, and $s_j=\sum_g d_{jg}$. Put $h(t)=-t\log t$, $h(0)=0$. Then for some nonnegative $w$ supported on $B$, of row sums one and column sums $s_j$,
$$
 \boxed{\quad \sum_p\log p\ \sup_z\{d(z)-\Delta_p(z)\}
   \le C_2(B,w)-\tfrac12\sum_j h(s_j),\qquad
 C_2(B,w)=\sum_{lj}w_{lj}\log|B_{lj}|+\tfrac12\sum_{lj}h(w_{lj}).\quad}     \tag{1}
$$
Here $d(z)=\sum d_{jg}z_{jg}$ and zero entries are omitted. Each prime may use its own regrading, including a different interleaving. The same holds for all feasible ordered allocations of [CP116-L §1](ordered-limits.md) with one group per column and for the integrable limiting rewards there. This includes every individual shift subgradient at a fixed geometric reward, in the sense that it has a maximizing allocation satisfying (1). See §5. We give the scalar volume version as well for use with products.

## 2. A local variational formula

Fix a prime and integral rewards. Work in $\mathbf Q_p^r$ with lattice volume gain $v(\Lambda)=-\operatorname{ord}_p\det\Lambda$ relative to $\mathbf Z_p^r$. Write $\ell$ for length over $\mathbf Z_p$. Define
$$
 M_g=\sum_{j\in J_g}\mathbf Z_p p^{-z_{jg}}v_j,\qquad
 H(\Lambda)=v(\Lambda)+\sum_g\mu_g\,\ell((M_g+\Lambda)/\Lambda).
$$
The $M_g$ need not have full rank. We claim the **exact limiting identity**
$$
                         \Delta_p(z)=\min_\Lambda H(\Lambda).               \tag{2}
$$

The minimum exists. Each $M_g$ contains $p^c$ times the original column module of its color for one fixed $c$. The interval lengths sum to one per color, so $H$ is bounded below by the volume gain of the sum of those scaled modules, by subadditivity of lengths modulo $\Lambda$. This sum has full rank. Values lie in a discrete group by rationality of the masses.

Let $\Lambda$ minimize. In $X=\Lambda/p\Lambda$ use
$$
     D_g=\overline{pM_g\cap\Lambda},\qquad A_g=\overline{M_g\cap\Lambda},
$$
where bars denote images. Both lists are nested within each color. For $W\subset X$ enlarge $\Lambda$ by $p^{-1}$ times the inverse image of $W$. The volume gain increases by $\dim W$ and each length decreases by $\dim(D_g\cap W)$. Shrink instead to the inverse image of $W$. The volume gain decreases by $\operatorname{codim}W$ and each length increases by $\dim((A_g+W)/W)$. Thus
$$
 \sum_g\mu_g\dim(D_g\cap W)\le\dim W,\qquad
 \sum_g\mu_g\dim((A_g+W)/W)\ge\operatorname{codim}W.                          \tag{3}
$$

Write $L=\Lambda\otimes E$ over $\mathbf Z_p$ and $N$ for the sum of the scaled columns on the actual packet. Its normalized volume gain equals the finite $\Delta_p$ by maximal minors. Modulo $L$, it is generated from a direct sum of copies of $(M_g+\Lambda)/\Lambda$, one per adapted basis vector in interval $g$ in that color. This gives the upper bound in (2). For the reverse, all these modules are killed by a fixed $p^c$ after increasing $c$. On the subgroup killed by $p$, multiplication of representatives by $p$ identifies the map with the sum of the $D_g$ on the corresponding packet layers in $L/pL$. By (3) and CP120-S (4) this map has kernel of dimension $o(b)$. A group of exponent dividing $p^c$ with that many generators has length $o(b)$. Thus the upper bound for the image length modulo $L$ is sharp up to $o(b)$.

Also $N\cap L$ contains the images built from $M_g\cap\Lambda$. The second half of (3) gives rank $rb-o(b)$ after reduction by the same rank formula. The quotient $L/(N\cap L)$ has bounded exponent, since every input column occurs with its full integral frame with a bounded range of scalings, and $B$ has full row rank. Its length is $o(b)$. Subtracting this length gives (2). The proof works also if some colors are constant. They contribute full scalar subspaces at every word.

For real rewards add the same uniform $t\in[0,1)$ to all entries and take floors. The expectation of the rounded $\Delta_p$ is the unrounded value already at finite stages. Indeed an optimal basis stays optimal. Express each scaled candidate in the original chosen basis before reward scaling. A nonzero exchange coefficient $c$ replacing basis element $i$ by $j$ satisfies $z_j-z_i\le\operatorname{ord}_p c$ by optimality. This remains true under common rounding since the right side is integral. Expansion of any alternative basis determinant in this coordinate matrix and the nonarchimedean triangle inequality give global optimality. Only finitely many integer tests occur in the average for fixed grid rewards. This proves existence and permits independent rounding at each prime in the proof of (1).

## 3. Selecting scalar columns along a path

At every prefix write $V_g$ for the span of columns entered at $g$. By (4) of CP120-S the rank there is
$$
 R=\min_{W\subseteq\mathbf Q^r}
       \left(\dim W+\sum_g\mu_g\dim((V_g+W)/W)\right).                     \tag{4}
$$
The intervals of a color form a nested list at every prefix. We allow subdivision of an atom into copies of proportional mass for the following **scalar** calculation.

**Selection lemma.** There is a finite rational subdivision and an independent subset $I_g\subseteq J_g$ in each resulting atom such that, writing $U_g=\langle v_j:j\in I_g\rangle$,
$$
       \sum_g\mu_g\dim(U_g\cap W)\le\dim W,\qquad
       \sum_g\mu_g\dim U_g=r,                                             \tag{5}
$$
and column $j$ is selected over total mass $d_{jg}$ within its original interval $g$.

**Proof.** Move a whole interval entry continuously by splitting its mass into the part entered and the part still waiting. Formula (4) is used as a scalar interpolation at intermediate times. Each objective is piecewise affine in time and there are only finitely many dimension patterns. Take the largest minimizer $W$. It exists by submodularity in $W$ and is increasing along the path. Indeed the change of an objective during entry of $v$ is the added mass times the indicator $v\notin V_g^{\rm old}+W$, decreasing in $W$. If $W_1,W_2$ minimize in time order, apply submodularity at the first time and this decreasing-difference inequality from $W_2$ to $W_1+W_2$. It follows that $W_1+W_2$ minimizes at the second time. This proves the nesting assertion. Submodularity itself follows from supermodularity of dimensions of intersections.

The largest minimizer starts at zero and ends at the entire space, since at the end every color supplies its full column span and together they span. Its changes occur only at finitely many rational breakpoints, with both consecutive minimizers optimal at each change by continuity. In fact on any open segment of constant minimizing patterns the entire set of minimizers is constant. Select the moving column on exactly those portions where $v\notin V_g^{\rm old}+W$. This is the slope of (4) per unit mass. Refine each atom at all such boundaries for all its column entries. On each resulting atom every selected column was independent of all earlier ones there, and every discarded one was in their span modulo the then current $W$.

To check (5), take consecutive minimizers $W_-\subset W_+$ at their change time. Denote the then active spans by $V_g^*$. Modulo $W_-$ their images equal the spans of selected columns so far, since earlier discards were redundant modulo $W_-$. Later selections at that atom are successively independent even modulo $W_+$. Consequently the induced piece of $U_g$ on $W_+/W_-$ is exactly
$$
          ((V_g^*+W_-)\cap W_+)/W_- .
$$
Equality of the two objectives gives total weighted dimension $\dim(W_+/W_-)$. Comparison with all intermediate subspaces gives the inequalities (5) there. Adding along the chain proves equality on totals and the inequalities on arbitrary subspaces, since graded intersections inject into intersections of graded pieces. The total selected masses follow by integration of the slopes. This proves the lemma, including jumps where several minimizers tie.

## 4. Paying at all primes together

Supply the scalar target with any Euclidean metric. Write $\operatorname{vol}(v_I)$ for the volume of the parallelepiped spanned by the indicated columns, with value one on the empty list. For the selection just constructed we have
$$
       \sum_p\log p\ \sup_z\{d(z)-\Delta_p(z)\}
            \le \sum_g\mu_g\log\operatorname{vol}(v_{I_g})
                         -\log\operatorname{vol}(\mathbf Z^r).              \tag{6}
$$
Use a finite list of primes and integral rewards. At each choose a minimizing lattice $\Lambda_p$ of (2). Off the list use the standard lattice and zero rewards. We need only $H(\mathbf Z_p^r)=0$ off the list, which holds by integrality. The lattices are the completions of one rational lattice $\Lambda$ by the Chinese remainder theorem after clearing bounded denominators.

For independent $I_g$ write $c_{pg}$ for the order of its wedge relative to the primitive lattice of $U_g$ in $\Lambda_p$. The length in (2) is at least $\sum_{j\in I_g} z_{jg}-c_{pg}$ by restricting to those columns and taking the sum of positive Smith exponents for the enlargement, which dominates their signed sum. Hence at each tested prime $d(z)-\Delta_p(z)\le\sum\mu_g c_{pg}-v(\Lambda_p)$. Off the list the right side is nonnegative. Summing with weights $\log p$ gives the right side of (6) minus
$$
              \sum_g\mu_g\log\operatorname{vol}(\Lambda\cap U_g)
                            -\log\operatorname{vol}(\Lambda).
$$
This is nonnegative by (5) and the elementary slope argument of [CP117-D §2](scalar-descent.md). To recall it, take a primitive subspace of smallest log covolume per dimension and repeat on the orthogonal quotient lattice. The successive slopes are nondecreasing by lifting a smaller slope back to the previous lattice. Each subspace volume is bounded below in logs by the sum of slopes times its graded dimensions, by projection and saturation. Summation by parts using (5) proves the assertion. This proves (6) for integer rewards. Apply common rounding separately at each tested prime and take suprema and finite prime lists last. The zero reward test gives nonnegative loss.

Take orthogonal row lengths $x_l>0$ and use Hadamard on each selected set. The bound becomes
$$
                \sum_j s_j\log\|v_j\|_x-\sum_l\log x_l .
$$
Minimizing gives (1) by column log-sum duality, as in [CP117-D (3)](scalar-descent.md). Indeed split each column mass $s_j$ among its nonzero rows and subtract the row log prices. Optimization over prices imposes unit row sums by convex separation. Feasibility follows from (5) on coordinate subspaces, or from the original basis counts. The entropy in this version is $\frac12\sum w_{lj}\log(s_j/w_{lj})$.

## 5. All orders and limiting tests

On a finite grid a feasible allocation has total $r$, is nonnegative and bounded by the layer masses, and its sums over arbitrary column prefixes do not exceed (4). Greedy paths attain the maximum against every tuple of ordered rewards by summing prefix ranks against successive reward differences. By separation a feasible allocation is dominated in all prefix sums by a convex mixture of paths with the same **mean column totals** as the allocation. Indeed separation would use nonnegative coefficients on the proper prefix sums and unrestricted coefficients on totals, precisely an ordered reward. Greedy paths are feasible by the ordinary dimension inequality for a basis. Apply (1) to the paths, take the mixture and use joint concavity of $\sum_l w_{lj}\log(s_j/w_{lj})$ for each column. This proves (1) for the allocation with one transport for all tests. The argument works with simultaneous multiplicities, even when two occurrences of the same color are interleaved differently.

Take nested rational mass grids and pass to a cluster point of the transports. The Lipschitz bound by the sum of column $L^1$ errors holds for both maxima by testing individual bases. Equivalently first take limits on grids and then extend by density. This gives the ordered integrable statement and the individual subgradient conclusion by the same compactness and supporting-functional proof as [CP116-L §1](ordered-limits.md). For actual Gaussian affine rewards uniform second moments justify this extension. No supremum over primes has been interchanged with the packet limit.

In particular the ordinary successive test follows by [CP111-P](priority-rays.md) with the actual starting and constant columns. Equivalently [CP117-D §4](scalar-descent.md) applies directly to (4) of CP120-S and any finite number of colors, since its scalar proof sums over the colors. This gives a common degree with exact cuts and at most half the initial binary entropy in the quadratic comparison. The projected four-cut test requires no extra torsion at all.
