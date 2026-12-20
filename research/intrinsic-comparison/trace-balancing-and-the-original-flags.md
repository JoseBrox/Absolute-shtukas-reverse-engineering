# Trace balancing and the four-letter obstruction in finite von Neumann algebras

**AP-006.12a.** No projection lattice of a finite von Neumann algebra with a faithful normal tracial state realizes the required four-letter comparison, even in a limit of such lattices. The obstruction holds for arbitrary finite factors, including type $\mathrm{II}_1$, without a matrix approximation hypothesis. It includes the explicit finite test on pairs of signed cuts in [AP-006.11b §4](four-letter-characteristic-zero-obstruction.md#4-a-finite-rank-test-with-an-error-margin).

We prove a variational theorem for a finite list of arbitrary real-weight projection flags. The issue is that bounded directions in the metric of positive operators need not be compact. The proof constructs a single descending direction from a normalized gradient flow. A perturbation by the test flags then recovers the required exact inner products with the common slope direction.

## 1. Flags and a variational theorem

Let $M$ have faithful normal trace $\tau$ with $\tau(1)=1$. Use finite decreasing flags of projections, with normalized rank $\tau$ and real scores. As before write $c(F,H)$ for the mixed moment computed by ranks of intersections and $\|F\|^2=c(F,F)$. For a positive invertible $G$ put $p[G]$ equal to the range projection of $G^{1/2}p$. Let $A_F(G)$ be the sum of the bottom score times identity and all the jumps times the transformed projections $p[G]$. Use $\|a\|_2^2=\tau(a^*a)$.

For any finite list $\mathcal B$ of such flags set
$$
      S(G)=\sum_{B\in\mathcal B} A_B(G),\qquad
      h=\sup_{\|Y\|\le1}\sum_{B\in\mathcal B}c(Y,B),
$$
where $Y$ ranges over finite projection flags in the same algebra.

**Theorem.** One has
$$
                   \boxed{\quad\inf_{G>0}\|S(G)\|_2=h.\quad}           \tag{1}
$$
In the flag metric completion there is a flag $P$ of norm $h$ such that
$$
             \sum_B c(Y,B)\le c(Y,P),\qquad
             \sum_B c(P,B)=\|P\|^2 .                                  \tag{2}
$$
For any additional finite list of tests there are real Hilbert vectors $a_F$ for the flags and $a_P$ for $P$ with
$$
\begin{gathered}
  \|a_F\|=\|F\|,\qquad \langle a_F,a_H\rangle\ge c(F,H),\\
  a_P=\sum_B a_B,\qquad \langle a_P,a_F\rangle=c(P,F),\qquad
  \|a_P\|=h.                                                         \tag{3}
\end{gathered}
$$
In particular this recovers the simultaneous trace bound of [AP-006.11b](four-letter-characteristic-zero-obstruction.md) without a discrete slope decomposition.

**Flag calculus.** Dimension is modular by polar decomposition of $(1-p)q$, whose initial and final projections have traces $\tau(q)-\tau(q\wedge p)$ and $\tau(p\vee q)-\tau(p)$. The modular identity for the lattice follows by inclusion and faithfulness. For two flags with increasing lists of projections $p_i,q_j$, split each rectangle $p_i\wedge q_j$ by taking the complement in it of the join of the two preceding strips. The new projections have traces the mixed differences of the rectangle traces. They span by joins and their traces sum to one. Hence all subset joins have the sums of their traces, and by modularity intersections give the common subsets. No orthogonality of this two-flag splitting is needed.

This proves the usual sum operation $F*H$ and its norm identity. Restricting to a projection shows $c(Y,F*H)\ge c(Y,F)+c(Y,H)$, by the cut formula. Thus the metric, midpoint, contraction and pairing inequalities of [AP-006.11b §2](four-letter-characteristic-zero-obstruction.md#2-a-simultaneous-trace-bound) hold here, including on completion. In particular
$$
                  |c(Y,F)-c(Y,H)|\le \|Y\|d(F,H).
$$

The invertible action preserves intersections and traces by polar decomposition. Since $\tau(pq)\ge\tau(p\wedge q)$, expansion by jumps gives
$$
 \|A_F(G)\|_2=\|F\|,\qquad
                  \tau(A_F(G)A_H(G))\ge c(F,H).                      \tag{4}
$$
This gives the lower bound in (1).

## 2. Positive operators and a slope calculation

Use the positive invertibles with path speed
$\|G^{-1/2}\dot G G^{-1/2}\|_2$. We record the facts needed for the noncompact argument. Invertible congruences preserve speed since the two normalized derivatives are unitarily conjugate. For $G=\exp L$ the normalized derivative is
$$
                \int_{-1/2}^{1/2} e^{uL}\dot L e^{-uL}\,du .
$$
On tracial $L^2$ the operator $[L,-]$ is bounded self-adjoint. The integral operator is its function $2\sinh(x/2)/x\ge1$. Thus speed dominates $\|\dot L\|_2$. The distance $\rho$ is consequently
$$
 \rho(G,H)=\|\log(G^{-1/2}HG^{-1/2})\|_2,\qquad
               \rho(e^A,e^B)\ge\|A-B\|_2                             \tag{5}
$$
by moving the initial point to identity and taking the exponential segment. These segments and their congruences satisfy the squared midpoint inequality. Indeed after moving their midpoint to identity the endpoints are $e^A,e^{-A}$. Apply (5) to both distances from $e^B$ and add squared norms.

For each cut $p$ use the function
$$
               L_p(G)=\tau\log(pGp+1-p).
$$
Let $L(G)=\sum_p b_p L_p(G)$ using the jumps from the list $\mathcal B$ and its bottom scores at $p=1$. Along $G(t)=G_0^{1/2}e^{tK}G_0^{1/2}$ one has
$$
 \frac{d}{dt}L_p(G(t))=\tau(Kp_t),\qquad
 \frac{d^2}{dt^2}L_p(G(t))=\tau(p_t K(1-p_t)Kp_t)\ge0,
$$
where $p_t$ is the range of $e^{tK/2}G_0^{1/2}p$. The first equality follows from the trace derivative $\tau(H^{-1}\dot H)$ of $\tau\log H$ by functional calculus and cyclicity. For the second, differentiating the range projection gives
$2\dot p_t=(1-p_t)Kp_t+p_tK(1-p_t)$. This also follows from the formula $V(V^*V)^{-1}V^*$ for the range, taking the inverse in the domain corner. The full projection term is affine. Thus $L$ is convex along the segments and its normalized derivative at $G_0$ pairs $K$ with $S(G_0)$.

For bounded self-adjoint $H$ we claim
$$
              \lim_{r\to\infty}L(e^{-rH})/r\ge -h\|H\|_2.            \tag{6}
$$
For finite spectrum let $Y$ be its eigenflag. The left side is exactly $-\sum_B c(Y,B)$. To prove it, let $q$ be a proper nonzero upper spectral cut with gap $\delta>0$. Write $p_r$ for the range of $e^{-rH/2}p$. Then
$$
                       \tau(qp_r)\longrightarrow\tau(q\wedge p).
$$
The lower bound follows by transporting the intersection. For the upper bound take the spectral projection $b\le p$ where $p(1-q)p\ge\eta^2$ for $\eta>0$. On $b$ the projection onto $1-q$ is bounded below by $\eta$. Therefore the operator norm of $q$ on the range of $e^{-rH/2}b$ is at most $\eta^{-1}e^{-r\delta/2}$, by comparing the two spectral bands. This range has trace $\tau(b)$ inside $p_r$. The limsup is at most $\tau(p)-\tau(b)$, tending to $\tau(p\wedge q)$ as $\eta$ decreases to zero. Expand $H$ by cuts and integrate the first derivative to get the claimed slope.

For general $H$ approximate it in operator norm by finite spectrum functions of itself. On these commuting rays the distance at $r$ is $r$ times the $2$-norm difference. The function $L$ is globally Lipschitz for $\rho$ since $\|S(G)\|_2$ is bounded by the sum of the largest absolute scores. This proves (6).

## 3. Recovering a ray without compactness

Suppose $m=\inf\|S(G)\|_2>h$. Start from identity and follow
$$
       \dot G=-G^{1/2}\frac{S(G)}{\|S(G)\|_2}G^{1/2}.
$$
This ordinary differential equation in the self-adjoint Banach space has a solution for all positive times. Indeed the right side is bounded and Lipschitz on each order interval $a1\le G\le b1$ with $0<a<b<\infty$ by the explicit corner inverses and the assumption $m>0$. If $B$ bounds the operator norm of $S(G)$, then
$$
                     e^{-Bt/m}1\le G(t)\le e^{Bt/m}1
$$
by the differential order bounds. These give continuation on every bounded time interval.

The speed is one and $\frac{d}{dt}L(G(t))=-\|S(G(t))\|_2\le-m$. Conversely for any $\eta>0$ choose a point with gradient norm at most $m+\eta$. The supporting inequality along segments from this point gives a finite constant $C_\eta$ with
$$
                  L(Z)\ge -C_\eta-(m+\eta)\rho(1,Z).
$$
For $T>0$ put $H_T=-T^{-1}\log G(T)$. Its $2$-norm is at most one by the length bound and its operator norm at most $B/m$. For $0<R\le T$ convexity gives $L(e^{-RH_T})\le-mR$.

Take any $T,U\ge R$ and the midpoint $Z$ between $e^{-RH_T},e^{-RH_U}$. Convexity still gives $L(Z)\le-mR$. Hence $\rho(1,Z)\ge(mR-C_\eta)/(m+\eta)$. By (5) and the squared midpoint inequality, for sufficiently large $R$,
$$
 \|H_T-H_U\|_2^2
       \le 4\left(1-\left(\frac{m-C_\eta/R}{m+\eta}\right)^2\right).
$$
First take large $R$, then small $\eta$. The $H_T$ converge in $2$-norm to a self-adjoint $H\in M$ with $\|H\|_2\le1$. Membership in $M$ follows from the uniform operator bound, for example by taking a weak-star cluster point and testing against $M$ using normality of the trace.

For fixed $R$, $L(e^{-RH_T})\to L(e^{-RH})$. Indeed the exponentials converge in $2$-norm by the uniform operator bound, and the compressed logarithmic traces are continuous there by integrating their derivative along ordinary positive line segments with a common lower bound. Thus $L(e^{-RH})\le-mR$ at every $R$, contradicting (6). This proves (1).

## 4. The common vector and exact tests

Write $b(Y)=\sum_B c(Y,B)$. When $h>0$, any unit maximizing sequence converges in the flag completion to the same $Y_*$. For two members $Y,Z$ the midpoint has $b$ at least the average by superadditivity, and norm squared $1-d(Y,Z)^2/4$. Use $b\le h\|\cdot\|$ to get the Cauchy assertion. Put $P=hY_*$. For any $F$ apply the same bound to $Y_* * (tF)$ for $t>0$. Taking the first-order term at zero gives $b(F)\le c(P,F)$. Equality at $P$ is immediate. If $h=0$ take $P=0$. This gives (2).

To prove (3), include all desired tests and the original list in a finite list $\mathcal F$. Let $T(G)=\sum_{F\in\mathcal F} A_F(G)$ and $f(Y)=\sum_{F\in\mathcal F}c(Y,F)$. For $h>0$ one has
$$
      \sup_{\|Y\|\le1}\{b(Y)+t f(Y)\}=h+t f(Y_*)+o(t)
                          \qquad(t\downarrow0).
$$
Use $Y_*$ for the lower bound. For the upper bound take unit maximizers up to $t^2$. They form a maximizing family for $b$ since $f$ is bounded on that ball.

Apply (1) with the tests scaled by $t$. Choose $G_t$ such that
$$
             \|S(G_t)+tT(G_t)\|_2\le h+t f(Y_*)+o(t).
$$
It follows that $\|S(G_t)\|_2\to h$, and expanding the square with $\|S(G_t)\|_2\ge h$ gives
$$
                \limsup_{t\downarrow0}\tau(S(G_t)T(G_t))
                                         \le h f(Y_*).
$$
For the reverse inequalities term by term, choose finite unit flags $Y_t\to Y_*$. By (4), $\tau(S(G_t)A_{Y_t}(G_t))\ge b(Y_t)\to h$. Thus
$\|S(G_t)-h A_{Y_t}(G_t)\|_2\to0$, and each liminf of $\tau(S(G_t)A_F(G_t))$ is at least $h c(Y_*,F)$. The upper sum forces equality for every test. Take a limit of their finite real Gram matrices and use the sum vector for $P$. When $h=0$ take any sequence with $\|S\|_2\to0$. This proves (3) in all cases.

## 5. Application and boundary

Equations (2)–(3) here are precisely the two comparison steps used in [AP-006.11b §§3–4](four-letter-characteristic-zero-obstruction.md#3-a-four-sign-inequality-and-the-limit). Thus the same four-sign estimate forces $s\le4/5$ for the positive distances there and gives the same signed finite-grid contradiction. This includes limits with changing algebras and traces. Flags defined by metric limits of finite flags are covered by finite approximation of the individual scores. A finite projection corner in a semifinite algebra is covered upon normalizing its trace.

The conclusion also excludes an additive rank realization by closed submodules of a common finite free tracial Hilbert module with intersections and closed sums. Those projections lie in a matrix amplification with its normalized trace. The argument does not exclude using a trace on an auxiliary algebra of symmetries or on scalar matrices to measure their singular values. It requires the **named flag intersections** to have the given projection ranks. It says nothing directly about vector spaces over a positive-characteristic field.

## 6. A positive intrinsic Hilbert obstruction

For completeness the signed example also yields a quantitative statement inside the target geometry. Use the exact thirteen signed flags of [AP-006.11b (7)](four-letter-characteristic-zero-obstruction.md#4-a-finite-rank-test-with-an-error-margin) in any complete rank-flag space with the sum and midpoint laws. For any Hilbert vectors on these flags preserving norms and contracting pairwise distances, write $S_y=\sum_{i,\sigma} a_{y_{i,\sigma}}$. Then
$$
          \|S_y\|^2\ \ge\ \frac{9s^2}{4q}-3\ >\ 0.071,
       \qquad s=2-\tfrac34\log_2 3,\quad q=s-s^2/2.                    \tag{7}
$$
Indeed the four sums $\sum_i a_{y_{i,t_i}}$ have total squared norm
$\|S_y\|^2+\sum_i\|a_{y_{i,+}}-a_{y_{i,-}}\|^2\le\|S_y\|^2+3$ by sign orthogonality. Their summed pairing against $a_{u_t}$ is at least $3s$. Use Cauchy–Schwarz once.

Equivalently the Izeki–Nayatani invariant of the full flag space is at least
$$
                         \frac{9s^2/(4q)-3}{27/2}>0.0052 .
$$
Here the invariant is the supremum over finitely supported nonconstant probability measures of the infimum of squared norm of the Hilbert mean divided by mean squared Hilbert norm. One uses distance-contracting assignments on the support with vector norms equal to distances from its metric barycenter. Give each $y$ weight one and each $u$ weight $t>0$, then normalize. The $y$ alone have barycenter zero, since
$\sum c(Y,y)\le\sum_i c(Y,x_i)\le0$ by the exact sums and opposite pairs in (7) of AP-006.11b. The perturbed barycenters tend to zero. Indeed the unnormalized sum of squared distances to the six $y$ increases by at least $6\|Y\|^2$ away from zero, and the added cost at zero is $4tq$. Take near-optimal assignments as $t\downarrow0$ and pass to a limit of their Gram matrices. They satisfy (7) here on the six $y$ **and** the four $u$. The limiting quotient is at least the lower bound in (7) divided by $6\cdot(6\cdot3/8)$. The small positive test weights ensure that the singleton vectors enter the comparison even though their contribution to the limiting mean disappears.
