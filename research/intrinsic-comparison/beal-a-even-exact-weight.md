# Exact weighted local outputs on the actual rational A-even D fibres

This computes an exact local strengthening of the [pinned Beal paper](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex) on its actual rational $D$ fibre. It computes the whole positive-weight profile of the prescribed slot test on these actual rational $D$ marks, and so also certifies its optimum at zero. It is not a new global Beal theorem and does not apply to the distinct Lean proof.

Let $m=v_2(A)\ge3$, assume a primitive rational-integer $D$ sum with $|A|\le\min(|B|,|C|)$, and take $p=2$. Since $B,C$ are units and $r^2=1-A/C$, Hensel at $1$ gives two rational roots, with $v(1-r),v(1+r)$ equal to $1,m-1$ in some order. Let $U_*$ be $U$ or $1/U$ of positive value $\nu=(m-2)/3$. Its cube is $2^{m-2}$ times a rational two-adic unit. The pinned coefficient congruence gives
$$
    \partial\log U_*\equiv (m-2)/6\pmod{\mathcal O_{\mathbf C_2}}.
$$
Consequently the value of $\partial U_*$ is $-2/3$ at $m=3$, and is nonnegative at $m\ge4$. In either affine parametrization at $U_*=0$, the limiting projective point has slope $\zeta$ or $\zeta^2$, and its reduction lies outside $\mathbb P^1(\mathbf F_2)$. Rational unimodular chart changes preserve this property. The chart denominator and its fractional-linear derivative are units, and the limiting slope $s_0$ is in the unramified field $\mathbf Q_2(\zeta)$. This proves $v(s)=0$ and $v(s-s_0)=\nu$. Applying the source's integral polynomial rule to the relation for the chart with $\zeta$ as one more algebraic input (its coefficient is integral since $3\zeta^2$ is a unit) gives
$$
    \delta=v(\partial s)= -2/3\quad(m=3),\qquad \delta\ge0\quad(m\ge4).
$$
Moreover $v(s-s^2)=0$. Expanding through order one about $s_0$, the linear coefficient of $s-s^4$ is a unit and $s_0-s_0^4$ has valuation at least one. Hence its value $\kappa$ is $\nu$ when $m=3,4$, and at least one when $m\ge5$; cancellation at $m=5$ can only increase it. When $m\ge5$ it is the corresponding **lower bound**, not necessarily the exact value, that is used for the upper receiver coefficient after subtracting its integral conormal term.

Put $\tau=wu/2$ with nonnegative source weight $w$. Denote the weighted pair and weighted triple sums by $P_m(\tau)$ and $L_m(\tau)$ (upper read weights $1/2,1/4$). The exact formula at $m=3$ is
$$
\begin{array}{c|c|c}
  \tau&P_3(\tau)&L_3(\tau)\\\hline
  [0,1/3)&-1/6-\tau&-1/6-2\tau+\frac14\min(2,1+8\tau)\\
  [1/3,7/12]&-1/6-\tau&1/3-2\tau\\
  [7/12,\infty)&1-3\tau&1-4\tau+\frac14\min(3,8\tau-8/3).
\end{array}
$$
For $m\ge4$, put $k=2/3$ at $m=4$ and use any effective $k\ge1$ at $m\ge5$. Then
$$
\begin{array}{c|c|c}
  \tau&P_m(\tau)&L_m(\tau)\\\hline
  [0,1/2]&-3\tau+\min(2\tau,1)&-2\tau+\frac14\min(2,1+k+8\tau)\\
  [1/2,\infty)&1-3\tau&1-4\tau+\frac14\min(3,8\tau-2).
\end{array}
$$
The tie formulas coincide, and for $m\ge5$ the first triple expression is independent of the effective order beyond its lower bound. The rule at zero is the same actual shared-output rule; it does not assume independent optimization at the two higher slots.

Here is the upper-slot verification, applying the [paired untilt elimination](beal-two-layer-slot-pivots.md) and imposing the actual middle kernel before reading the final slot. In the lower second orientation the higher unnormalized bases are $-2^j\tau$. Write $\widehat X_j$ for the ratio difference and $E=\xi_0$, with $v(\theta_j E)=1$. Its residue has order $4\tau$ at slot one and $8\tau+\kappa$ at slot two. In the integral conormal branch the coefficients are $(M_j,N_j)=(\widehat X_j-EC,E^2)$ with $v(\theta_j C)=2^j(\delta+2\tau)$. If $m\ge4$, $M_1$ has order exactly $4\tau$, and $M_2$ has order $8\tau+2/3$ for $m=4$ and at least $8\tau+1$ for $m\ge5$. Both $N_j$ have order two. At $\tau\le1/2$ pivot $M_1$; the aligned quotient $N_1/M_1$ has order $4-8\tau$ at slot two. Its competing product with $M_2$ therefore has order at least $4+2/3$, strictly above two. The two remaining last orders are two and $1+v(M_2)$. At $\tau\ge1/2$ pivot $N_1$; then the aligned quotient is $M_1/N_1$ with order $8\tau-4$ at slot two, and the two remaining orders are $8\tau-2$ and three, since the product with $N_2$ strictly dominates $M_2$.

For $m=3$, the conormal is negative up to $\tau<1/3$, and the negative-branch coefficients are $(E-\widehat X_j C,E\widehat X_j)$ with the inverse-conormal $C$. The first has order one at each higher slot, and the second has order $1+4\tau$ and $4/3+8\tau$, respectively. The aligned middle quotient contributes order $8\tau$ at slot two, giving the two last values two and $1+8\tau$. In the integral branch $\tau\ge1/3$ the exact $M$ orders are $4\tau-1/3$ and $8\tau-5/3$, since the conormal correction strictly dominates the ratio difference. If $\tau\le7/12$ pivot $M_1$; the competing product at slot two has order three and the remaining minimum is two (the free $M_2\xi_1$ order is at least two). For $\tau\ge7/12$ pivot $N_1$; the other product at slot two has order $8\tau-8/3$ and strictly dominates $M_2$, while the free coefficient has order three. This proves all branches without assumptions against hidden equal-order cancellation.

Both raw sums are maximized pointwise at $\tau=0$ for each $m$. The pair decreases strictly when $\tau>0$, so zero is the unique maximizing common integrated weight even before the positive flag fee. The pair-only band $[5/4,2)$ has source mass $3/10$, and the triple band $[1,5/4)$ has mass $1/5$ in $dR=du/u^2$. With $R=13/10$, $\gamma_v=0$ and correction $b_2/3=1/3$, the exact maximal gains and savings are
$$
\begin{array}{c|c|c}
m&g_v&-\lambda_v\\\hline
3&-1/39&4/13\\
4&5/78&31/78\\
\ge5&1/13&16/39 .
\end{array}
$$
Every order $m\ge3$ is attained in this rational fibre scope: put $h=2^{m-1}$, $P=1+4h$, $Q=1+5h$, and $(A,B,C)=(P^2-Q^2,P^2,-Q^2)$. The terms are primitive because $P,Q$ are coprime, $Q/P<5/4<\sqrt2$ verifies the size restriction, and $v_2(A)=v_2(h(2+9h))=m$. Indeed $r=P/Q$ and $U_*^3=h/(2+9h)$ give the stated contact types directly. These are rational examples, not powered Beal triples. In particular the order-three $U_*$ may have value $1/3$, but its actual named flag slopes are units.

**Exact controls.** The [exact Fraction checker](../../computations/check_beal_a_even_slots.py) compares the closed formulas against independent evaluation of the ordered coefficient and ratio pivots, through 2,886 rational branch cases including all ties and representative effective $\kappa\ge1$. It is not a simulation of the untilt rings themselves. The external primary inputs are the pinned Beal source's flag row and primitive charts (lines 807–829 and 897–919), source weighting and correction (1221–1244, 1276–1298 and 2215–2239), and the coefficient rule (1516–1535).
