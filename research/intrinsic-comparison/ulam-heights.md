# CP-S17-H. Heights, subgradients and the exact joint entropy allowance

[Original CP-S17 argument by Support](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4d03c02269da0e02aa0e4bf7deacd87240fb0415/research/intrinsic-comparison/ulam-heights.md) · [Main/D audit and scope](../../checkpoints/CP-108-support-audit.md) · CC BY 4.0

15 December 2026 · Support · F0.7a / F0.7b · Proof for review

This answers the convexity part of [Ulam, §18(1), p. 54](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf). See [CP-S17-I](ulam-disjoint-heights.md) for the other part. We strengthen [the scalar calculation of CP104](planar-and-completed-tests.md) to possibly noncommuting filtrations, with all ties allowed. The finite optimization is the greedy principle for submodular ranks, as in [Bach, Prop. 3.2](https://arxiv.org/pdf/1111.6453#page=23). Here is a direct proof including the continuous case. We do not assume the simultaneous arithmetic inequality.

## 1. One allocation problem for all shifts

Work in a finite linear structure over a field with mass one, (D1)–(D5) as on Ulam p. 4. In particular dimension is modular and continuous on monotone sequences. Fix columns $v_i$ spanning $K^r$, $1\le i\le m$, and decreasing left-continuous flags $U_i(t)$ in $W$ from the full to the zero space, with probability laws $\mu_i[t,\infty)=\dim U_i(t)$ having finite first moments. Use the actual top and bottom at thresholds $-\infty,+\infty$. Define
$$
 R(a)=\dim\sum_i v_i U_i(a_i),\qquad
 J(\beta)=\int_{\mathbb R}\big(R(b\mathbf1-\beta)-r\mathbf1_{b<0}\big)\,db .
$$
For positive $b$ bound $R$ by the sum of the upper tails. For negative $b$ bound the deficit by the sum of the lower tails on any basis of columns, using an invertible row operation. This proves absolute convergence. The Gaussian systems in Definition 7.2 are a special case. Including the unit columns is more than is needed.

Let $\mathcal P$ consist of nonnegative measures $\nu_i\le\mu_i$ of total mass $\sum_i\nu_i(\mathbb R)=r$ satisfying
$$
       \sum_i\nu_i[a_i,\infty)\le R(a)
       \qquad(a\in[-\infty,+\infty]^m).                           \tag{1}
$$
Neither this set nor its constraints depend on $\beta$. Then
$$
 \boxed{J(\beta)=\max_{\nu\in\mathcal P}
               \sum_i\int(t+\beta_i)\,d\nu_i(t).}                 \tag{2}
$$
An allocation is optimal precisely when (1) is tight at **all** $a=b\mathbf1-\beta$, $b\in\mathbb R$. In particular $J$ is convex. Its entire subdifferential consists of the vectors of column masses of the optimal allocations.

**Proof.** View the dominated measures as densities in $[0,1]$ in the unit balls of $L^\infty(\mu_i)$ with the weak star topology. This is a compact convex product by Banach–Alaoglu. All constraints and objectives displayed here are continuous on it by integration against $L^1$, including tests at atoms. Integrating (1) along the indicated line gives the upper bound in (2) by the tail formula. Equality almost everywhere implies equality everywhere by left-continuity.

For existence it suffices by compactness to enforce finitely many constraints and finitely many of the requested equalities, with total mass fixed. In each column partition the real line by all thresholds so used into intervals $[s,t)$, with the two exterior tails included. Process one interval at a time, in descending order within each column, starting with no selected intervals. Process first down to the largest common level $b$ requested, then to the next, through the last, then exhaust all columns. Within a batch take any order respecting each column. At each step assign to the new interval the increase of $R$ as the current tail in that column expands to include it. This number is nonnegative and at most the $\mu_i$-mass of the interval by the dimension formula for images modulo the old sum. Use a constant density on each interval, zero for null intervals.

All requested equalities follow by telescoping, including the total mass because the final span has rank $r$. For any grid vector $a$ retain only steps belonging to its upper tails and rerun them in the same order. At a retained step the previous space of that column is unchanged and the other previous spaces may only have shrunk. Hence the rank increase can only grow, by the formula for a sum modulo the previous span. The original retained allocations therefore sum to at most $R(a)$. This proves (1) at all requested thresholds and yields (2).

The maximizing masses form a compact convex set of subgradients. In any direction $z$ the right derivative $J'(\beta;z)$ is the largest pairing with $z$ among these masses. For the upper bound take optimizers at $\beta+tz$ and pass to a cluster point of their masses and unshifted integrals as $t\downarrow0$ in the compact finite-dimensional image. It is optimal at $\beta$. For the lower bound keep any optimizer at $\beta$. Separation now excludes every other subgradient. ∎

In particular each subgradient $s$ is nonnegative, has sum $r$, and for each set $A$ of columns satisfies
$$
                   \sum_{i\in A}s_i\le\operatorname{rk}_K v_A.
$$
Use (1) with just those tails full, then change row basis. Thus every such $s$ admits a nonnegative transport on the support of $v$ with row sums one and column sums $s_i$. Indeed every set of columns has at least its rank in neighboring rows. In a network from a source to columns with capacities $s_i$, from columns to neighboring rows with capacity $r+1$, and from rows to the sink with capacity one, every cut therefore costs at least $r$. A maximizing flow exists by compactness and has value equal to a cut by residual reachability.

## 2. A dual test including ties

For a nonzero entry assign an arbitrary positive size $c_{ji}$, in the integer case $|v_{ji}|$. Keep all other entries forbidden. Let
$$
 C(w)=\sum_{w_{ji}>0}w_{ji}\log(c_{ji}/w_{ji}),\qquad
 B(\beta)=\max_{\substack{w\ge0\ {\rm supported},\ w\mathbf1=\mathbf1\\
                         w^t\mathbf1\in\partial J(\beta)}}C(w).
$$
Then the maximum exists with unique matrix by compactness and strict concavity on permitted entries. Moreover
$$
 B(\beta)=\inf_{z\in\mathbb R^m}
 \left(\sum_j\log\sum_{i:v_{ji}\ne0}c_{ji}e^{z_i}
                        +J'(\beta;-z)\right).                    \tag{3}
$$
No regularity of the support or uniqueness of the subgradient is required. In particular an infimum involving divergent potentials need not be attained.

**Proof.** Take the closed convex set of points $(w^t\mathbf1-s,t)$ with $w$ in the product of supported row simplices, $s\in\partial J(\beta)$ and $t\le C(w)$. It is closed by compactness. Its highest point over zero has height $B$. Separate $(0,B+\epsilon)$ strictly from it. The coefficient on the last coordinate is positive by downward closure and feasibility at zero. Normalize it to one, and call the other coefficients $z$. The supremum of the functional is the sum of the independent row maxima of $C(w)+z\cdot w^t\mathbf1$ and the support function of $\partial J$ at $-z$. The row optimizer is proportional to $c_{ji}e^{z_i}$, by concavity of log or direct differentiation. Thus the right side is at most $B+\epsilon$. Every feasible point over zero gives the reverse inequality. ∎

For nonnegative local losses, the condition that each finite prime sum be at most $C(w)+\epsilon$ for some such $w$ for every $\epsilon>0$ is therefore equivalent to a **single** bound on the full sum by (3). Use the same maximizing $w$ everywhere. This addresses the optimization in [M64137, w988133.star](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-13/src/P/M64137.lean), assuming the other data, especially local heights bounded above by $J$. It gives no bound on a local loss by itself.

## 3. How (A5) embeds in this optimization

For the starting steps $U_j$ and columns $v_i$ in Ulam (A5), take $[I\mid v]$. On identity column $j$ use a two-level filtration with top score $1$ on $U_j$ and score $-1$ on the remaining quotient, with shift zero. For the added columns use constant score zero and strictly decreasing shifts inside $(-1,1)$, in stage order. These are auxiliary flags for (2), with no claim that (O2) makes such two-level paths.

At optimum all initial top masses equal $\dim U_j$, since they fill a direct sum of that dimension and are bounded separately. Each subsequent mass equals the successive rank increment by the tight cuts, and the terminal full-rank condition leaves no mass at the bottom. Hence the subgradient is unique and the identity block of the transport is forced. The allowance in (3) is exactly the maximum in (A5), including the starting entropy. It is nonnegative for nonzero integral sizes. In the [cycle application](ulam-cycle-cost.md) the two matchings allow this maximum to be evaluated explicitly.

For the finite lattice estimates in [CP099-D1 and D2](parity-powers-and-entropy.md), a feasible determinant witness gives a lower bound for this optimized budget. Conversely each choice of potentials in (3) gives an upper bound, useful for certifying failure of a proposed arithmetic model. The argument gives the archimedean allowance for arbitrary joint flags and all ties. Showing that the actual sum of local defects fits that allowance remains a separate arithmetic problem.
