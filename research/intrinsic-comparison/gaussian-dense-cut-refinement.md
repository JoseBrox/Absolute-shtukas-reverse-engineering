# Dense finite cut refinement in a translated Gaussian tail

This extends [compact-window balancing](gaussian-far-tail-finite-balancing.md) without any separation between the observations. Keep the same named crossed singleton, its two complementary readings, literal physical and parity-multiplicity projectors, and the reused source private scalar $B+H_e+H_f$. All scores and constants are those in the [rare-tail proof](gaussian-tail-visible-phase.md); in particular
$$
 p=1-(3/8)\log_2 3,\quad \epsilon=1-2p,\quad
 A=(1-p)/\sqrt2,\quad c=p/\sqrt2,\quad\lambda=1/\sqrt2,\quad
 \sigma'^2=2p(1-p)-2\epsilon^2,\quad d_0=3p/2+1/2 .
$$
The cut law is the true Gaussian limit of the finite integral chart, not an exact finite Gaussian realization.

**Theorem.** Fix any finite nonrepeating list $(s_i,a_i)$ of real pairs, $1\le i\le n$. For all sufficiently large baseline heights $R$ a single integral gauge family attains zero covariance gap and all the zero cut gaps at
$$
     y_i=R+s_i,\qquad x_i=.8p(R+s_i)+a_i+o(1),
$$
in both complementary readings; the deterministic $o(1)$ can be used to round to rational thresholds. Repeated $s_i$ and arbitrarily close pairs are allowed. More precisely, the obtainable joint box has covariance half-width $\lambda/30$ and strictly positive half-width in every cut coordinate when its gap is divided by $\mathbb P(Y>y_i)$. An explicit determinant-based lower bound is given below. If all $s_i$ agree and $a_i=a+\delta u_i$ with fixed distinct $u_i$ and $n\ge2$, then the order of the normalized cut box radius is exactly $\delta^{n-1}$ as $\delta\downarrow0$, allowing the sufficiently large $R$ to depend on $\delta$. The upper bound holds for the wider spectator-preserving class. This is one joint finite refinement theorem. It does not give one geometry matching an infinite dense sequence.

## 1. A near-exact half exchange on the whole translated band

Let $R$ be large, take the rare standardized dominant-sign swap with trigger $R$ (instead of 1000), and use its mirror on the other edge. The centered visible actual coordinate is $Z$ of sd $1/2$, and the standardized one is $z=2Z$. Add the compact signed exchange of the earlier construction, now using plateau $I_R=[3R/20,R/4]$ in $z$ and interior standardized hidden interval $J_R=[-R/100,R/100]$ in $h=H_e/\epsilon$. Partition the plateau into finitely many intervals, toggling each interval by an independent selector as needed. Positive contrast uses the ordinary swap from $J_R\times I$ to $I\times J_R$, negative contrast the reflected swap to $(-I)\times J_R$, with their inverse actions. The compact supports and the rare supports are disjoint, and the two mirrored controllers use distinct private label pairs. On one common symmetric quantile array both exchanges and the hidden $B$ rotations are exact permutations. Carry forward the finite primitive coordinate-subset controls and one target conjugacy. All intrinsic chart tests and literal physical/parity projectors are unchanged; the transported private mark is not its original coordinate projector. Gaussian limits still follow by the fixed-chart balanced-fibre proof. The new compact edits are absent for sufficiently large old $|z|$, so the two matched extreme conditional residual laws of the rare-tail proof still hold, with the same slope and variance, for every branch.

As before $Y=Y_0+Z+\lambda T$ and the ordinary pair $(X_0,Y_0)$ is independent of the active old labels, $Z,T$. This uses the inactive $B$ rank reindexing and the inactive pair's independent product law. When the active contrast quantile is in the appropriate extreme bin, write $B_+$ or $B_-$ for its fixed extreme-bin value in the active $B$ phase. Each alone is ordinary $N(0,\sigma'^2)$, independent of the other variables in that score (no independence between $B_+,B_-$ is required). The four ideal scores are
$$
\begin{array}{lll}
 U_\ell=X_{0,\ell}-AT+H_e+B_+,&
 U_h=X_{0,h}-cT+H_e+B_-,&\text{(no visible swap)},\\
 V_\ell=X_{0,\ell}-AT+2\epsilon Z+B_+,&
 V_h=X_{0,h}-cT-2\epsilon Z+B_-,&\text{(compact swap)}.
\end{array}
$$
The Gaussian pairs $(U_\ell,Y)$ and $(V_h,Y)$ are exactly equal in law, as are $(U_h,Y)$ and $(V_\ell,Y)$. Indeed their $X$ variances stay the original source variance because $\operatorname{Var}(2\epsilon Z)=\epsilon^2$. Their $Y$ variances coincide, and the ordinary covariances $C_\ell=d_0-A\lambda=2p$ and $C_h=d_0-c\lambda=p+.5$ differ by $\epsilon/2$, exactly the increment or decrement contributed by $\pm 2\epsilon Z$.

Here is a uniform error bound when replacing actual scores by these ideal ones. Let $S=\max_i |s_i|$ and take $R\ge\max(1000,200S)$, increasing $R$ if necessary for strict inequalities. Conditional on $Y=y\in(R+s_i,1.01R]$, use
$$
 |Z-y/10|\le R/50,\qquad
 |T-\lambda y/(5/2)|\le R/200,\qquad
 |h|\le R/100,\qquad
 \sup_d|B'_d|\le R/1000.                                  \tag{2}
$$
The failure probabilities are at most $2e^{-R^2/1250}$, $2e^{-R^2/80000}$, $2e^{-R^2/20000}$, and $64e^{-R^2/10^6}$, respectively, by conditional Gaussian tails and a union bound over the 32 uniform rotations. On these events $z\in I_R$, $T>.27R$, and the far swap is off. For an active plateau window let $K=\epsilon z$. Then $2K<R/10$ and $AT> .108R$, so $AT>2K+2R/1000$. The main $B$ phase is constant on each contrast tail beyond $|D|=3$ (a standard normal tail there is $<1/64$). The desired $\Phi(-T)$ quantile cannot occur on the central range $|D|\le3$, since $|t|(T-3)>2R/1000$, or on the wrong contrast half: the only delicate case is low with the signed swap on, and it is handled by $AT>2K+2R/1000$. Thus the quantile is exactly the displayed extreme-bin score on the good events. If a window is off, $H_e$ is constant in $D$ and the same argument applies with no $\pm K$ term. The conditional probability of $Y>1.01R$ given $Y>R+s_i$ is at most $e^{-R^2/10^6}$ by shifting the Gaussian density by at least $.005R$. Hence each reading differs from its ideal window-selected score for events in $X$ given $Y>y_i$ by at most $72e^{-R^2/10^6}$.

At all plateau positions take the selector probability $1/2$ for the compact swap. In the ideal models this averages the two identical pairs in reverse order and gives exact equality at every $x,y_i$. Consequently the actual baseline normalized gaps are at most $144e^{-R^2/10^6}$ in absolute value, **uniformly over every $x$** for a bounded translated $Y$ strip. This bound holds for each $B$ choice separately before balancing. On the other hand, relative to no visible edit, both the compact switches and rare swaps are supported on $\max(|h|,|z|)>10$. Thus the same $L^2$ argument as in the preceding note bounds each $J(t)$ change by $1/5120$ and gives $G=J(c)-J(-A)<-1/30$ for identity $B$ and $G>1/30$ for asymmetric $B$, independent of selector probabilities. The actual low-minus-high covariance difference is $\lambda G$.

## 2. Exact finite steering and a positive radius

Write the normalized tail gap as
$$
 D_i=\mathbb P_\ell(X\le x_i\mid Y>y_i)-\mathbb P_h(X\le x_i\mid Y>y_i).
$$
Equal $X$ marginals make this the negative lower-cut gap divided by its upper-tail mass. Add finitely many disjoint bounded visible windows $Z-R/10\in W_k$, contained in the plateau for all sufficiently large $R$, with individual selector probabilities $\theta_k\in[0,1]$ and probability $1/2$ on the remaining plateau. These probabilities can be implemented by mixtures of finitely many integral selector copies, with rational proportions converging to the specified weights. Exact affinity in each probability, jointly, follows because for each fixed old $(h,z)$ the conditional $D$-score can see at most one toggle: if in a forward box then its $z$ belongs to exactly one selected interval, and in an inverse box the sign and $h$ select at most one interval. The inactive controls still reindex independent spectators, conditional on the branch. The normalized response matrix $M_R$ for $D_i$ has the following limit:
$$
  M_{R,ik}\ \longrightarrow\ -\int_{W_k} K_{s_i,a_i}(v)\,dv ,
$$
where $\tau^2=\operatorname{Var}(Z\mid Y)=9/40$,
$$
 K_{s,a}(v)=
  \phi_\tau(v-s/10)
  \left[
  \Phi\!\left(\frac{a-\alpha_1(v-s/10)}{\beta_1}\right)
  +\Phi\!\left(\frac{a-\alpha_2(v-s/10)}{\beta_2}\right)
  \right],                                                       \tag{3}
$$
$\phi_\tau$ is the centered normal density of sd $\tau$,
$$
 \alpha_1=-C_\ell/(9/4),\qquad
 \alpha_2=-C_h/(9/4)-2\epsilon,\qquad
 \beta_j^2=v_\ell-\alpha_j^2\tau^2 ,
$$
and $v_\ell=\operatorname{Var}(U_\ell\mid Y)=\operatorname{Var}(V_h\mid Y)$. Indeed conditional on $Y,Z$ the two low-mean scores $U_\ell,V_h$ have conditional means $.8pY+\alpha_j(Z-Y/10)$; their positive conditional variances follow also from their independent $\sigma'$ spectator. The high-mean score in each branch is a distance tending to infinity above $x_i$ on bounded $v$ windows. For $Y>y_i$, the excess $Y-y_i$ tends to zero in probability by a Gaussian density shift; the normal conditional density of $Z-R/10$ tends to $\phi_\tau(v-s_i/10)$. Bounded convergence in these Gaussian formulas plus the error in (2) proves (3), for either $B$ phase. The signs in (3) follow because switching on changes the low contribution from $U_\ell$ to $V_\ell$, and the high subtractand from $U_h$ to $V_h$.

The kernels (3) for all distinct $(s_i,a_i)$ are linearly independent. To see it, set $d_i=s_i/10$, $k_j=|\alpha_j|/\beta_j$, $b_{ij}=(a_i-|\alpha_j|d_i)/\beta_j$. Both $k_j>0$ and $k_1<k_2$ since $|\alpha_1|<|\alpha_2|$ and $k=|\alpha|/\sqrt{v_\ell-\alpha^2\tau^2}$ increases. The bracket is the sum of two $\Phi(k_jv+b_{ij})$. Suppose a linear combination vanishes. Divide out $e^{-v^2/(2\tau^2)}$. As $v\to+\infty$, the bulk terms are exponentials $e^{d_i v/\tau^2}$ with coefficients given by the sums within each common $d_i$, each times a fixed positive factor. All deficits decay faster than each such exponential; successively removing the largest exponent shows every bulk coefficient is zero. The remaining combination is of Gaussian deficits. After removing the slowest quadratic exponent (the $j=1$ one), their linear exponents for $j=1$ are
$$
        L_i=d_i/\tau^2-k_1 b_{i1}.
$$
Choose the largest $L_i$ with a nonzero coefficient. Within that group the $b_{i1}$ are distinct, since $L_i$ and $b_{i1}$ together determine both $s_i$ and $a_i$. Dividing by $e^{L_i v}$ for this largest exponent leaves a nonzero linear combination of Mills ratios at $k_1v+b_{i1}$; the other groups are exponentially smaller, and the $j=2$ terms are smaller at quadratic rate. The group itself cannot be exponentially small: using
$$
 \frac{\Phi(-x)}{\phi(x)}=\int_0^\infty e^{-xu-u^2/2}\,du ,
$$
its integrand after factoring $e^{-k_1 v u}$ is $e^{-u^2/2}\sum_i c_i e^{-b_{i1}u}$ with some $c_i\ne0$. A finite Vandermonde argument shows this analytic factor has a first nonzero Taylor term at 0 of some finite order $r$. Changing variables to $k_1 v u$ in the integral, or integrating the first Taylor term and bounding the remainder, gives a nonzero multiple of $v^{-r-1}$ to leading order. This contradicts the smaller terms and proves independence.

Choose $n$ centers with invertible kernel evaluation matrix, then small disjoint bounded windows about them, making the matrix $M=(\int_{W_k}K_{s_i,a_i})$ invertible. For explicit input one can enumerate rational candidate windows and compute the integrals until a nonzero determinant is certified. Its entries are bounded by 2. For all sufficiently large $R$, $M_R$ is invertible with $\|M_R^{-1}\|_\infty\le 2\|M^{-1}\|_\infty$. Moving each $\theta_k$ within $[0,1]$ around $1/2$ therefore gives a cut box of radius $1/(4\|M^{-1}\|_\infty)$ about the exponentially small baseline. Increasing $R$ yields a zero-centered cut box of radius at least
$$
 \frac1{8\|M^{-1}\|_\infty}
       \ \ge\ \frac{|\det M|}{8n!2^{n-1}}.
$$
For each prescribed cut vector do this separately in the identity and asymmetric $B$ classes, then mix between them to attain the prescribed $G\in[-1/30,1/30]$ while holding the cut vector fixed. Reflection makes the same construction work in the complementary reading. These are lower bounds in normalized units, so the radius for each actual lower-cut gap carries the multiplier $\mathbb P(Y>y_i)$.

## 3. Sharp same-$Y$ clustering order

Fix a common $s$ and offsets $a+\delta u_i$ with the $u_i$ distinct. The functions $\partial_a^r K_{s,a}$ for $0\le r<n$ are linearly independent. At $v\to+\infty$ the order-zero function divided by $\phi_\tau(v-s/10)$ tends to 2 and all derivatives vanish after this division. In the remaining derivatives the slower first Gaussian factor carries Hermite polynomials of exact degrees $r-1$ for $r\ge1$, with nonzero leading coefficients, whereas the second factor decays faster. Thus no nontrivial finite combination is zero. Choose fixed disjoint windows making the derivative integral matrix invertible:
$$
 D_{rk}=\frac1{r!}\int_{W_k}\partial_a^r K_{s,a}(v)\,dv,\qquad
 V_{ir}=u_i^r,\quad 0\le r<n.
$$
Taylor expansion gives $\operatorname{diag}(\delta^{-r})V^{-1}M_\delta\to D$, where $M_\delta$ is the window matrix for the clustered offsets and $V$ is the Vandermonde. In particular
$$
 \|M_\delta^{-1}\|_\infty
   \le 2\|D^{-1}\|_\infty\|V^{-1}\|_\infty\delta^{-(n-1)}
$$
for all sufficiently small $0<\delta<1$. The zero-centered cut radius furnished by §2 is at least $\delta^{n-1}/(16\|D^{-1}\|_\infty\|V^{-1}\|_\infty)$ for all sufficiently large $R$ depending on $\delta$.

The scale cannot be improved, even by other gauges with the same independent Gaussian spectator $H_f'$ of sd $\epsilon$ in each comparison. For a fixed $y$, the functions $\mathbb P(X\le x\mid Y>y)$ are convolutions of CDFs with that independent normal; the $(n-1)$st derivative of their difference is bounded in absolute value by $2\epsilon^{-(n-1)}\|\phi^{(n-2)}\|_\infty$. This uses only the conditional law of the rest of $X$ and the independent spectator, not any compact phase or precise main score. At the exact nodes $x=x_0+\delta u_i$, let $\ell_i=1/\prod_{j\ne i}(u_i-u_j)$. The divided difference identity and Rolle's theorem show that any achievable normalized box of half-width $r$ must satisfy
$$
  r\sum_i|\ell_i|
    \le \delta^{n-1}\frac{2\epsilon^{-(n-1)}
                      \|\phi^{(n-2)}\|_\infty}{(n-1)!} .
$$
Indeed the functional $\sum_i\ell_i D_i$ is $\delta^{n-1}$ times a divided difference of the smoothed gap, while its maximum on the box is $r\sum_i|\ell_i|$ (or at least that in absolute value when not centered at zero). This excludes a mesh-uniform radius even though every finite mesh can be exactly balanced high enough in the tail. The determinant and divided-difference statements are for a single joint comparison theorem, not a count of separate proofs for individual cuts.

## 4. Additivity with the earlier finite calibration

The exact old twenty cuts in the compact-window theorem can be kept while steering the new cluster. Choose $R$ so large that $3R/20>1000$. Put the old compact windows and the new plateau in the same target charts, and use the far trigger $R$. For each fixed sign of $D$ the old forward boxes and inverse boxes remain disjoint from the new ones: same-type comparisons have old ranks below 980 and new plateau ranks above 1000, and opposite-type comparisons have either the small hidden coordinate or the small visible coordinate in the wrong slot. Concretely a forward box has visible label in its plateau, while an inverse box has hidden label in that plateau; the other label is in its designated small interval. The old small interval is within $[-8,8]$ and the new one within $[-R/100,R/100]$, with the latter still disjoint from the new plateau. The argument does not require the new small interval to be disjoint from **old** plateau ranks.

In the new translated strip, on the good events (2), the old windows and all their inverse boxes are absent (the visible label is above 1000), so the baseline error, response and radius estimates are unchanged, uniformly in the old switches. Conversely on the good events used for the old signs the standardized visible label is below 980 and $|h|\le8$. The new plateau and inverse boxes cannot act, and the far swap is off. Thus the old signs and bounds still hold for every new control. The same reasoning at $(6831/4,4950)$ keeps the held-out gap strictly above two thirds of the relevant upper-tail probability. The after-edit extreme residual laws are unaffected as before.

For each choice of the old switches and $B$ phase, solve a common prescribed new normalized cut vector in its steering box. The resulting finite family of solved geometries retains all $2^{21}$ old sign directions with the old radii. The sign-vector convex-hull argument can now act on the old cuts and covariance **while holding the new vector fixed**. This proves a product steering box and simultaneous exact zero for the prior twenty cuts and the new dense cluster, without losing the untagged held-out mismatch. The same argument includes rational $o(1)$ rounding of the translated $Y$ thresholds as well as of $X$.

Finally, the uniformly small near-swap discrepancy from §1 survives exact calibration in this strip. To solve the zero new vector we can choose $|\theta_k-1/2|\le288\|M^{-1}\|_\infty e^{-R^2/10^6}$ in each branch by §2. Since at any old label pair at most one controller acts, each normalized conditional cut probability changes by at most the maximum selector perturbation. Thus even after exact balancing, in a bounded translated $Y$ strip the other normalized cut gaps are uniformly at most
$$
                 (144+576\|M^{-1}\|_\infty)e^{-R^2/10^6}
$$
in absolute value, for every $X$ threshold. This uniform approximation is on the translated strip, not the held-out part of the ordinary joint law.

[Exact checker](../../computations/check_dense_cut_refinement.py) for the numerical and finite control margins.
