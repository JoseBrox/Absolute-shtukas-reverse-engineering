# CP111-P. Recovering the full successive cost from two-site priority tests

Main/D · F0.7a / F0.7b · [Column criterion](column-degree.md) · [Raw harmonic system](replicated-degree.md)

We identify the precise limit required of the two-site comparison. It has only one nonconstant flag for each output row, the remaining inputs have constant scores, and the varying flags keep their original distributions. A finite list of primes suffices at each test. The answer includes the sum over all primes **after** taking the rank limit. The calculation does not assume any global comparison inequality.

The finite priority face is [CP109-F §5](filtered-bodies.md). The released programme of Alpöge, Anonymous and Claude already passes from comparison data to the successive inequality, see [M52081](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M52081.lean), and [Support H §3](ulam-heights.md) computes the allowance for auxiliary two-level flags. Here we give a quantitative two-sided Smith calculation in rank limits with an extra identity block, including the converse for the limiting test. There is no invocation of their existence machinery.

## 1. The experiment

Work on the integral models of CP111-D. Write $U_j=F_j^{\ge a_j}$ for an elementary step in each of $n$ rows, using actual finite-stage flags with primitive adapted bases. Require the average score laws in the limit to have no atom at the chosen threshold, with uniformly bounded first absolute moments. More precisely the limiting upper mass of a shrinking band there must tend to zero. Constant flags are allowed with thresholds chosen off their atom to give full or zero. These conditions hold for the raw harmonic profiles. Add $m$ columns $v_i$ as in CP111-D (2), ending at full rank in the limit. Use the integral array
$$
                          [I_n\mid v_1,\ldots,v_m\mid I_n]
$$
on the common label, with the following scores, $k\ge1$ integral and $\lambda>0$.

1. In identity group $j$ give each adapted vector of score $x$ the score $\lambda(x-a_j)$.
2. On the full label of $v_i$ use $(m+1-i)k$.
3. On the final identity groups use zero on the full label.

The final groups ensure a bounded local substitute at every prime, even if a stage has a small rational deficit. Let $J$ be the maximum total score of a full basis divided by $b$ and $\Delta_p$ the same with $\operatorname{ord}_p$ of the absolute basis determinant subtracted **before** division. Take expectations and the common stage limit for each fixed $k,\lambda$. These are the maximal-rank readings of [CP109-F §§1–4](filtered-bodies.md), in units $v_p(p)=1$. They can also be taken on the normalized separate linear quotients at any positive Witt weight by [CP108-W](witt-placed-loss.md). The array uses the actual primitive input steps, the same row maps in both readings and the same emergency columns at all primes. There is no comparison of a changed Archimedean frame with the original divergent volume.

**Theorem.** For every prime,
$$
 \lim_{k\to\infty}\lim_{\lambda\to\infty}(J-\Delta_p)
    =\sum_{i=1}^m\sup_{h\ge1}\lim_{\mathcal U}\mathbb E\,
         b^{-1}l_h(Q_{v_i}(S_{i-1})),\qquad
       l_h(Q)=\log_p|Q/p^hQ| .                                   \tag{1}
$$
This includes infinite values. One can instead take $\lambda=k^3$ for the harmonic Gaussian flags, using fixed nonzero variances or the specified constant convention. For finite $P$ of primes put $L_P(k,\lambda)=\sum_{p\in P}\log p\,(J-\Delta_p)$. Then
$$
   \sup_P\lim_{k\to\infty}\lim_{\lambda\to\infty} L_P(k,\lambda)
                      =\sum_i q_{v_i}(S_{i-1}).                  \tag{2}
$$
In particular, bounding the left side by exactly CP111-D (2)'s allowance, for each list of inputs, is **equivalent** to that column criterion. Both sides are statements on the given integral model.

## 2. Passing through actual scores

Force the high identity vectors to have score at least $(m+1)k$ by clipping upwards where necessary, and the lower ones to have score at most $-k$ by clipping downwards. Set $R=m+1$. The change to either optimized normalized value is at most
$$
 Rk\sum_j \mu_j\{|x-a_j|\le Rk/\lambda\},
$$
using finite-stage averaged score laws $\mu_j$. This follows by estimating every basis before taking its maximum. The error for the gap is at most twice this quantity. It vanishes in the prescribed order, and is $O(k^2/\lambda)$ for the nondegenerate Gaussian laws at fixed profiles. With constant profiles there is eventually no clipping.

After clipping, every maximizing basis takes all high vectors. They form part of a unimodular basis in the target. For a missed high vector, express it in the chosen basis. Some coefficient of a lower-priority vector must have valuation at most zero. Otherwise reduction modulo $p$ would put the missed vector in the span of the other high vectors. Indeed the coefficients on these high vectors are then integral by primitivity of their span. Exchange with that lower vector, strictly increasing the penalized objective. The argument for the geometric value uses just independence. No low vector is needed or optimal because each is an integral combination of the emergency columns. In a determinant expansion replacing it by one of those columns can be done without increasing the order. Consequently the gap after clipping is exactly that with **all** high scores set equal to $Rk$ and the low vectors omitted. The contribution from changing those high scores cancels.

## 3. A finite-depth sandwich

At a finite stage choose a unimodular row frame adapted to the primitive saturations of the successive rational spans, first the initial high block, next each $v_i$ and then the whole emergency block. Give each row the priority of the group creating it, namely $Rk,mk,\ldots,k,0$. Within a tie use the whole row quotient. Write $B$ for the matrix of the retained columns in this frame, $s_a$ for their scores and $t_j$ for the row priorities, here indexed by individual vectors. Form
$$
                 C_{ja}=p^{t_j-s_a} B_{ja}.
$$
Entries with negative exponent have $B_{ja}=0$ and are set to zero. Greedy rank gives $bJ=\sum_j t_j$ for the plateau scores before averaging. Thus the plateau gap is the log-$p$ index of $C$ divided by $b$, by taking full minors. The matrix contains the scaled emergency basis so its image contains $p^{Rk}$ times the whole target lattice. Modulo $p^k$ only diagonal priority blocks survive. Their cokernels are exactly the successive groups $Q_{v_i}(S_{i-1})$ at that precision, since earlier primitive rows have been divided out. The first and last blocks are surjective on their respective quotients. The last statement uses that emergency vectors span the whole lattice.

Let $B_h=b^{-1}\sum_i l_h(Q_{v_i}(S_{i-1}))$, $B_0=0$. For $h\le k$ this is the normalized truncated length of the cokernel of $C$. Its number of Smith orders at least $k$, divided by $b$, is $B_k-B_{k-1}$. Therefore the plateau gap $G_k$ satisfies
$$
         B_k\ \le\ G_k\ \le\
         B_k+(R-1)k(B_k-B_{k-1}).                                \tag{3}
$$
The argument includes zero increments, repeated columns and the empty list. Now take expectations and the rank limit for each fixed $k$. The limiting increments $B_k-B_{k-1}$ are nonnegative and decreasing. When their sum is finite, $k(B_k-B_{k-1})\to0$ by bounding half a block of terms by the corresponding tail. Otherwise the lower bound diverges. Equations (1) and (2) follow. There is no interchange of an unbounded determinant with a rank limit.

## 4. Recovering the allowance from genuine weighted tests

On these rays suppose the weighted comparison with the actual $\Delta_p$ holds for every finite prime set, allowing an arbitrarily small error and one transport whose column sums are a shift subgradient of $J$, as in [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean). Then the limiting bound of (2) with $\gamma=1$ follows. Indeed for any bounded shift in a single group of magnitude at most $1/4$, the clipping estimate remains valid with a band enlarged by $1/(4\lambda)$ and unchanged strict ordering after clipping. The change in geometric plateau value is exactly the shift times the forced mass. For the last groups the total emergency mass tends to zero at each fixed $k$, since the original columns fill in the limit. The unshifted and shifted clipping errors tend to zero. The two difference quotients therefore force every shift subgradient to tend to $(u_j,d_i,0_j)$ in block notation. Pass to a convergent subsequence of supported transports and use continuity of entropy on the closed simplex. The identity groups of forced mass $u_j$ contribute exactly the initial part of the allowance after residual row normalization. Equations (1)–(2) finish the proof. Only this special family of weighted tests is needed for the degree theorem.

### Signed rows need only positive weighted tests on the raw model

There is a useful further simplification in [CP105-R §§1, 2 and 6](four-letter-filtrations.md). Work on the union of the finitely many whole-block supports. Pad all missing factors with the zero profile. Absorb the positive factor $\lambda$ into each tested profile and leave $-\lambda a_j$ in the external column shifts. Choose **one** $\rho\ge0$ larger than the magnitude of the most negative inverse-profile breakpoint on any block in any of these profiles. Lift every group by $\rho$ on this common support, including the zero profiles of the added and emergency columns. In each block this translates the inverse-profile levels by $\rho$, giving admissible positive profiles with the bottom relation at nonpositive times. See [M64137](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64137.lean) for the distinction between supported and positive paths.

In the actual coefficient formula, translation adds $\rho$ times the **sum of successive chain increments**. This telescopes to the vector of the discrete partition, whose line amplitude is zero. Thus in every finite sample a single scalar $Z_\rho$ is added to **every** score in the entire matrix. It can be correlated with the flags. All bases have $nb$ entries, so the two normalized maxima both change by $nZ_\rho$, for every prime and every vector of external shifts. The difference and the entire shift subdifferential are unchanged. This works separately at every $k,\lambda$, even when the lift grows without bound. Consequently the positive weighted tests on these lifted rays alone imply the signed successive comparison and the whole replicated degree of CP111-R. No new signed estimate is necessary on this chart.

This is a property of the specified whole-block scalar lift. Abstract preservation of a distance under lifting does not prove that the local determinant values transform in this way. In particular we have not transported a released positive comparison from some other realization. The general planar comparison of [CP110-P](planar-selection.md) gives a norm budget. Passing from that norm budget on the growing integral bases to the residual row entropy in CP111-D (2) is the missing estimate. Identifying the two-site optimized value or taking its Witt reading does not supply that change of budget.

## 5. A working case of unbounded width

On the integral sign packets of [CP110-D](packet-arithmetic.md) allow any number of active packets **in one elementary step**. In each active packet select any one of the three high lines, order the packets arbitrarily and take an initial lexicographic segment of the high-first words. The orders, segments, number of packets and directions may differ in every starting row. Such a segment is a single threshold with successively dominant positive weights. This example includes genuinely nonsplit triples. It also permits a whole list using arbitrarily many directions through different packets, with no numerical cutoff on any width.

For a segment of mass $u$ let $f$ be its normalized primitive log volume. With $\lambda_0=\log(4/3)/4$, the exact quotient lengths in CP110-D give $f=\lambda_0 L(u)$ where $L(u)$ is the uniform integral of the sum of signs on this segment. Each coordinate has nonnegative integral by monotonicity. For $u\le1/2$ the recursion is $L(u)=u+L(2u)/2$, and $L(u)=L(1-u)$ by reversing all signs. The length-zero values are zero. Since
$$
           H(u)-H(2u)/2\ge u\log 2\qquad(0\le u\le1/2)
$$
by differentiation on the interior and continuity, induction gives
$$
             0\le f\le\eta H(u),\qquad
             \eta=\log(4/3)/(4\log 2)<0.104 .
$$
This constant for the volume bound is approached by picking just the all-high word as width grows. For that singleton $u=2^{-b}$ and $L(u)=bu$. By stability of the unused tensor powers and [CP099-D1 (1)](parity-powers-and-entropy.md), (2) of CP111-D holds even with $\gamma=2$ and the initial entropy multiplied by $\eta$. Indeed the kernel terms have the favorable sign and the overlap factors are at most one. Every proof in CP111-D works with the smaller initial allowance and elementary cap, since it is nonnegative and zero at both endpoints. In particular we get the optimized quadratic map bounds and exact cuts for all derived diagrams. Restriction, unused padding and moves on the fixed packet data are simultaneous. On these two-level steps one may choose thresholds in open score gaps in §§1–3. This proves an actual class of the priority-ray estimate without the planar existence results. It does not change a sign coarsening into the raw Gaussian convolution.
