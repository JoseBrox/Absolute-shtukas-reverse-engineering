# Pairwise profile agreement does not bound a three-description arithmetic charge

**A test on the original shared-bit system.** The same within-description readings, common bit flags, comparable chains, and every pair of individual profiles can coexist with different prime-depth costs on a mixed sum using all three sixteen-letter descriptions. The example changes the integral identification of shared scalar registers. It is not a counterexample to a common comparison satisfying all the required mixed identities and real estimates.

## The shared variable

Start from the [shared-bit system](common-bit-atlas.md) and its [two-description arithmetic example](mixed-price-gauge.md). On each of the actual edges $12,13,14$, use the two singleton marks whose first bit is 0. Rotate their two independent scalar variables to $(V+W)/\sqrt2$ and $(V-W)/\sqrt2$. Give the edges independent private $V$ variables but use the same free register $W$ at site 1. In each matching only one edge uses it, so the two factors within that description remain independent. As in the preceding construction, the variable cancels from the marks refining the bit-1 partition and is absent from marks that ignore bit 1. The proof for a single comparable chain is unchanged: insert the intervening bit masks, and $W$ can be active only in the segment where site 1 enters.

To realize $W$ use a rank-three block for each sample of $u\in(0,1/3)$ and assign its three columns the descending values
$$
w_1=\Phi^{-1}(u+2/3),\quad w_2=\Phi^{-1}(u+1/3),\quad w_3=\Phi^{-1}(u).
$$
Uniform choice of a column and uniform $u$ recover a standard normal marginal, exactly in the limiting distribution. Use equally weighted quantile samples at finite stages, and independent samples of the private variables. For edge $12$ the positive $W$ flag has basis $(e_1,e_3,e_2)$ in this order; for $13$ use $(e_2,e_3,e_1)$. For $14$ use
$$
(e_1+e_2+m e_3,\ e_3,\ e_1),\qquad m\in\mathbb Z_{>0}.
$$
Each basis is unimodular. Use it for that edge's **entire** frame, so all of its internal arithmetic agrees with the frame before the change. The common bit cuts include the full $W$ register on the same core basis and are unaffected. This does not impose arbitrary physical relabeling on the combined nonbit marks.

## What every pair sees, and what the triple sees

Any one profile has one sign of the coefficient of $W$, or no $W$ dependence. A positive coefficient gives a prefix flag; a negative one gives the reverse flag. The reverse flag of the first edge is the positive flag of the second, and conversely. The reverse flag of the third edge is the positive flag of the first and does not depend on $m$. The three positive flags are pairwise integrally opposite: for any two choose the top lines from the two flags and the middle line $e_3$ as the common adapted basis. Hence on every pair of individual profiles, and on rows with one of these fixed signs in each of two descriptions, a $W$-only unimodular comparison removes $m$. It fixes the literal core variables and works for all scalar maps on those selected flags, at all primes and depths. This conclusion is **not** simultaneous over every mark of two complete descriptions: both signs may occur within one description in a larger expression.

Now take the upper zero cut of the first singleton on each edge. Its score is $T_i+cW$, with $c>0$ the original coefficient and $T_i$ the bit and private-variable offset. On a positive-measure set of blocks all three cuts select exactly their top lines: each $T_i$ lies strictly between $-cw_1$ and $-cw_2$, a positive probability by the independent Gaussian private offsets. In these blocks the three selected columns have Smith factors $(1,1,m)$. If any cut selects at least its plane, that plane is primitive and the top line from any other nonempty color complements it integrally; if there are at most two nonempty top lines they also span a primitive group. Thus precisely the three-line blocks contribute the nonunit factor.

Write $\eta$ for one third of the limiting probability of the three-line event, to normalize by the block rank. Choose tags of limiting weights $t_j$ independent of the offsets and use $m_j$ on tag $j$. For any fixed prime $p$ and depth $h\ge1$ the normalized number of factors divisible by $p^h$ is
$$
\eta\sum_{j:p^h\mid m_j}t_j.
$$
This follows blockwise; to pass to the limit at a fixed depth discard a tag tail of arbitrarily small mass. The full log-prime weighted sum of these layers is $\eta\sum_jt_j\log m_j$, allowing infinity. Taking all $m_j=1$ gives zero on the same test. In this case every prefix sum of the three upper-cut families is primitive on each block: the only potentially defective triple of lines now has unit determinant. Bases may therefore be extended through the prefixes with unit determinant, giving zero ordered defect for that scalar row. Rational ranks do not distinguish any nonzero $m$: the map $\operatorname{diag}(1,1,m'/m)$ sends the three flags to those with $m'$ over $\mathbb Q$.

The same loss is detected in a scalar row with the three cut inputs and a full identity column available at reward zero, using equal positive rewards on the three cuts. At each fixed depth its local loss is the truncated length of the torsion of their sum, by the scaled-lattice calculation of [CP121-U](product-universality.md). All four scalar coefficients are one, so the constant one-row entropy allowance is bounded, irrespective of the selected $m_j$. Thus the preserved profile tests do not imply that allowance for the mixed sum. This is not a proof that a compatible real estimate cannot exist: on the displayed lattice the three-line block has determinant $m$, so a real estimate comparing the actual volumes could detect the growth.

A smaller joint test using two descriptions also sees the change. When the first edge's positive singleton selects $e_1$ and its sibling with negative coefficient of $W$ selects $e_2$, and the third edge selects $e_1+e_2+m e_3$, the same Smith factor appears. The thresholds are compatible on a nonempty interval of the quantile bins. This explains the distinction between **pairwise profile comparisons** and comparison of two complete systems of marked flags. It uses a shared scalar variable across edges, so it does not retain the independent scalar sheets used in the separate disjoint-support theorem.

The [exact replay](../../computations/check_sixteen_letter_three_profile_gauge.js) checks the finite flag and Smith identities. Placement on the original labels and the limit in each fixed depth are justified by the shared-bit construction and quantile argument. The example is a direct test of the foundational acceptance criteria, not a proof of mixed relabeling or a failure of all possible models.
