# A late split reading earlier-private modes and attaining three of four own signs

**Correction (CP-190).** [The shared graph reader does not have the claimed pairings](../../checkpoints/CP-190-star-graph-reader-correction.md). Treat the combined star realization and its propagated tests below as unproved; independently verified flag gadgets and rank inequalities remain available with their stated assumptions.

This audits the fixed [earlier-private star quartet](earlier-private-star-quarter-calibration.md) and supplies a partial own-edge split. The four old singleton signs on one late edge are not simultaneously attainable for that quartet: the rational rank-convolution obstruction below rules that out. We attain the optimal **number** of individual own sign matches, one fine and both merged, while preserving the tested zero pairings against the other edges. The construction really reads the earlier-private modes. This is not a completed star or a new mixed all-prime summed-price theorem.

## The old star and why a full own split cannot work

Retain the notation $P_e,P_o,K_e,K_o,\gamma,j,a,k,M,\ell,b,\eta,\rho$ from the star calculation. The reflected spare used there is integral exactly as advertised: the old lines may be taken as $Q_0,Q_1,P$ with unit intersections/complements in pairs, so copying the old geometry twice and choosing the reflected spare $R$ to be $Q_0$ or $Q_1$ respectively gives:
- $R$ is opposite to $P$ in both copies;
- for each old active singleton color its covariance with $R$ is the average of same and opposite, hence zero.

Both old v-splits coexist in the needed borrowed slots, as they use their respective spare colors on different anchors. In the common cross-anchor basis the projection of a fixed earlier singleton onto $B_c$ is $\pm\sqrt M$ because exactly two of the four coordinates participate with coefficients $1/2$, and its common $G$ projection is $\sqrt Q$. Thus its covariances with $P_e\pm P_o$ are exactly $K_e\pm K_o$, not a presumed common three-color scalar identity. The resulting variances and distinct-label comparisons in the star calculation check, including the >20% borrowed-share necessity for a full fine pair under additive borrowing.

For the stronger obstruction, take $X_f$ normalized convolution of the two intended fine residuals and $Y$ either merged residual. Direct pair splitting on the actual sharing directions gives $\langle X_f,Y\rangle=(\ell-b)/\sqrt\ell>0$. A candidate unit $C$ fitting both fine residuals requires $\langle X_f,C\rangle\ge A=\rho/\sqrt\ell$ by rank superadditivity. If it fits even one merged residual, then $\langle C,Y\rangle=-\rho$. Split just $X_f,C$ over the rationals (two flags always admit a simultaneous basis); in that basis $X_f*(hC-X_f)=hC$. Rank superadditivity against $Y$ and two-flag Cauchy--Schwarz then give
\[
  \langle X_f,Y\rangle
  \le -h\rho+\sqrt{1+h^2-2hA}\qquad(h\ge0).
\]
At $h=1$ the right side is strictly negative by the certified intervals. No common triple splitting is assumed. Thus the fixed quartet cannot admit both fine signs and even one merged sign in any rank-compatible split; all four signs are impossible even if the split can mix arbitrary factors.

## A genuine shared reader neutral to incoming labels

Take two *independent tensor copies* of the old star and average all its original named labels with coefficients $1/\sqrt2$. The normalized covariances, agreed conditionals and test scope are unchanged. Further refine each old same-bit anchor by duplicating each of the two reflected-spare copies once, so there are four equal subcopies. Keep all old data, including $R$, unchanged. Define a new unit flag $Z_a$ on same-bit anchor $a$ by taking $Z_a=R$ in one subcopy of each $R$-type, and $Z_a=P$ in the other. Explicitly its $(R,Z_a)$ table is
\[
             (Q_0,Q_0),(Q_0,P),(Q_1,Q_1),(Q_1,P).
\]
Every pairing is the same or an opposite primitive half flag. Averaging,
\[
      \langle Z_a,R\rangle=\langle Z_a,P\rangle=0,\qquad
      \langle Z_a,Q_0\rangle=\langle Z_a,Q_1\rangle=-1/2.
\]
The halves can already be the three integral lines $e_1,e_2,e_1+e_2$. For four opposite colors in the late private slot one can use the lines $e_1,e_2,e_1+e_2,e_1+\zeta_6 e_2$ over $\mathbb Z[\zeta_6]$, then restrict scalars; $\zeta_6-1=\zeta_6^2$ is a unit, also at the ramified prime.

Let $J$ be the old unit scalar read with weight $+\sqrt j$ on $f$ and $-\sqrt j$ on $g$. Use the following reader, with its earlier-private terms placed in the indicated independent tensor copies:
\[
 \Gamma_f=P_e^{(1)}
       +\frac{2K_e}{\sqrt M}(Z_0^{(2)}+Z_1^{(2)})
       +\frac{\gamma K_e}{\sqrt j}\,J^{(1)} .
\]
Its squared norm is $D_\Gamma=K_e+8K_e^2/M+\gamma^2 K_e^2/j$. Its pairing with each early $e$ singleton is zero: the $P_e$ contribution $K_e/\sqrt2$ is canceled on that label's active same-bit anchor, where $Z_a$ pairs by $-\sqrt M/2$ before tensor averaging. The reader is neutral to the old $v$-splits since $P_e$ was orthogonal to them, $Z_a$ has zero covariance with their spare $P_a$, and $J$ is independent. It is independent of the old graph splits $C,D$. Its pairing with every $g$ singleton is also zero: the common $\gamma K_e/\sqrt2$ is canceled by the negative $J$ read, and the $Z_a$ terms have zero covariance with the corresponding $R$ flags. Against every $f$ singleton the contributions instead add and give $\kappa_0=\sqrt 2\gamma K_e>0$.

These pairings have actual split matrices over the integers: the new $Z_a$ with a relevant old singleton uses any two of $P,Q_0,Q_1$; with late labels or old split it uses just $P,R$. In the indicated mixed path with an older fine singleton and its compatible earlier split, the latter uses the *other* same-bit anchor's spare, so it never demands a common basis of three distinct colors on one anchor. Tensor copies allow independent addition of the $P_e$ and $Z$ contributions: replacing this by naively adding both on the same noncommuting anchor would not justify the covariance calculation. Common old and late scalar amplitudes may be made Gaussian by independent repetition where these simultaneous path splittings are specified. The two-flag primitive pair splittings themselves are exact at all primes and unaffected by duplication.

## Three exact own signs, with optional two-edge orthogonality

Select one intended fine singleton $i$ on $f$. Let $K_i$ be the normalized sum of its two copied old $k$ private color scores, and let $\Lambda_f$ be the corresponding unit common private scalar (the old contribution of variance $a$). They are independent of the reader. Their pairings against an $f$ label are respectively $+\sqrt{k}$ for $i$ and $-\sqrt{k}$ otherwise, and $+\sqrt a$ for all four labels. Write $\widehat\Gamma_f=\Gamma_f/\sqrt{D_\Gamma}$ and $\kappa=\kappa_0/\sqrt{D_\Gamma}>0$. Take the candidate split score
\[
 S_f=\frac{\rho}{\sqrt k}K_i+\varepsilon\widehat\Gamma_f
                     -\frac{\varepsilon\kappa}{\sqrt a}\Lambda_f
                    +\text{independent centered fill to variance one}.
\]
Its own pairings are **exactly $+\rho$ for $i$ and $-\rho$ for each of the other three**. Thus the two merged signs match, and just the second fine sign fails. It has zero covariance against all earlier and other-edge singleton residuals and against the old earlier $v$-splits and graph split directions, by the reader cancellation and independence of the new private terms. For instance $\varepsilon^2=1/5$ already works: the exact interval check gives total pre-fill variance
$\rho^2/k+\frac15(1+\kappa^2/a)<0.99856$. More than $0.06$ of the entire unit split variance is then genuinely on the earlier-private pieces of the reader (the remainder of that reader uses the common sign scalar $J$).

Both late edges can have these partial splits on the same enlarged star, and their mutual covariance can if desired be made exactly zero. For $g$ use the same reader except negating its $J$ coefficient. The two readers split together and have normalized covariance
\[
 r_\Gamma=\frac{K_e+8K_e^2/M-\gamma^2K_e^2/j}
                 {K_e+8K_e^2/M+\gamma^2K_e^2/j}.
\]
The other required terms of the two candidate splits are independently private. Choose $\varepsilon^2=1/10$ for each, leaving more than $0.17$ variance before filling. Use a new common scalar to contribute covariance $-\varepsilon^2r_\Gamma$, of magnitude at most $0.1$, by giving it that variance share on both edges with the prescribed sign. Fill the balance independently. This changes none of the named singleton pairings. All assertions concern the chosen split marks and tested comparisons, not arbitrary chained words or exact full six-edge symmetry.

One can instead improve the unfitted fine pairing from $-\rho$ to $-2\rho/3$ while retaining the other three values. Duplicate the construction into seven equal direct-sum copies, keeping all old data and the common reader. On the late private $k$ slot take color $K_i$ of the targeted fine singleton in six copies and the other fine color $K_{i'}$ in one. Scale by $s/\sqrt k$ with $s=7\rho/6$. Both merged pairings from that term are $-s$. Add positive common offset $c=s-\rho=\rho/6$ using the variance-minimizing combination of $\widehat\Gamma_f,\Lambda_f$, which have common covariances $(\kappa,\sqrt a)$. The cost is $c^2/(\kappa^2+a)$ on those two mutually independent axes, with a nonzero coefficient on the earlier-private reader. In exact duplication averages, the chosen fine receives $(5/7)s+c=\rho$, the other fine receives $-(5/7)s+c=-2\rho/3$, and both merged receive $-s+c=-\rho$. The exact intervals give $s^2/k+c^2/(\kappa^2+a)<1$, so complete the variance by independent fill. All tested incoming pairings are unchanged in every copy. This trades some shared-reader variance for a smaller discrepancy at the provably unfittable fourth sign.

**Exact controls.** The [exact checker](../../computations/check_star_late_3of4.py) verifies the four reflected-spare pair controls over $\mathbb Z$, encloses the squared reader norm and both pre-fill margins by rational intervals, and checks the rational strict contradiction for the fixed quartet with $h=1$ in the arbitrary-split bound.
