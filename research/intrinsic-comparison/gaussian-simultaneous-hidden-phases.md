# Simultaneous crossed repairs with one family of reused hidden scalars

This is an exact feasibility criterion for **cyclic Gaussian variance-scrambling gauges** extending the [single crossed repair](gaussian-nonlocal-crossed-repair.md). It applies to a finite list of mixed two-reading comparisons between a diagonal Gaussian source and a target with one active noncoordinate Gaussian packet. It retains literal shared masks and each chart's full finite-stage tests by conjugacy. It does not assume there is an unrestricted common physical geometry, and the classification below is not claimed for arbitrary scalar permutations or nonlocal integral operators.

## 1. Finite specification

Fix a finite collection of the coordinate matching charts, their visible Gaussian scalar coordinates and the same four literal unary Gaussian scores $G_i$. The chart flags and private scores are those of the [Gaussian fibre construction](gaussian-fibre-bit-overlap.md); the description also applies to any chart with the stated conditional opposition and coordinate-subset genericity. Choose a single independent standard Gaussian basis $Z_1,\ldots,Z_q$ for the ordinary private scalars (linear combinations within a chart are allowed). Each basis coordinate has a declared list of charts in which it is visible, meaning these chart tests use its scalar coordinate, or a fixed linear combination involving it. A coordinate may be hidden for all the other charts. A gauge on a chart must act trivially on every visible coordinate. On a fixed chart we distinguish its edge $S,D$ fibres; the gauge may read every literal coordinate mask.

Index a mixed comparison by $(X,Y)$ where $X=x\cdot G+\sum_\alpha u_{X\alpha}Z_\alpha$ is a centered literal diagonal score, and $Y$ belongs to a target chart $M$ with just one active **noncoordinate** packet score on edge $e$ (coefficient $\lambda_Y>0$). All other terms of $Y$ are ordinary diagonal visible scores. Let $c_{X,e}$ be the coefficient of the physical $D_e$ in the $X$ bit part and $d_{X,Y}$ the covariance of the two ordinary diagonal parts, before adding the packet contribution. For example diagonal visible components on another edge can depend on both its physical bits. Global scalar auxiliaries can be included among the $Z_\alpha$. Assume the source chart of $X$, if it is gauged, treats the coordinates occurring in $X$ as visible, so $X$ stays the same literal diagonal score. This is automatic for the named sources used below.

For each target chart, each of its eligible edges, and each private basis coordinate, choose a number
$$
                         0\le a_{M,e,\alpha}\le1 ,
                   \qquad a_{M,e,\alpha}=0\text{ if $\alpha$ is visible in $M$}.
$$
It is the fraction of the variance of $Z_\alpha$ scrambled along that target edge. **There is no sum budget across edges or across target charts:** one hidden variance component can be reused in several gauges. For this entire one-family construction, the mixed score law is centered bivariate Gaussian, with its original marginal variances and covariance
$$
       K_{X,Y}(a)=d_{X,Y}-\lambda_Y\sqrt{c_{X,e}^{\,2}
                  +\sum_\alpha u_{X\alpha}^{\,2}a_{M,e,\alpha}}.       \tag{1}
$$
Every array satisfying the displayed box and visibility constraints is attainable on one and the same family of integral lattices, with a single gauge per chart. The paired scalar-array arithmetic on each fixed two-flag test follows from the integral splitting in the first repair. No simultaneous splitting of three unrelated flags is asserted.

## 2. One common Gaussian decomposition and one integral gauge per chart

For each coordinate $\alpha$ let $J_\alpha$ be the finite set of chart-edge labels in which it may be scrambled. Split it **once**, as a sum of independent centered Gaussian components $Z_{\alpha,S}$ for $S\subseteq J_\alpha$, with variances
$$
  t_{\alpha,S}=
       \prod_{j\in S}a_{j,\alpha}\prod_{j\in J_\alpha\setminus S}(1-a_{j,\alpha}).
$$
Each $Z_\alpha$ still has variance one, and the sums for different $\alpha$ are independent. Use this same summed coordinate in every original visible chart formula. The total variance of the components carrying label $j$ is exactly $a_{j,\alpha}$. Zero components can be omitted. This explicit common decomposition explains why the same original source scalar can participate with different fractions on different edges, without cloning its realized value in different charts.

Realize the components by independent Gaussian midpoint registers with a common cyclic size $L$ (rational approximation of an auxiliary variance is harmless if one insists on rational finite scalar labels). On each balanced $S$ fibre of one target edge, give its $D$-quantile ordering a coarse index $0\le i<M_0$ and a block of fine digits $b_j\in\{0,\ldots,L-1\}$, one for every hidden component to be scrambled on that edge. Use enough fine cells for the full Cartesian product, taking even total bin count if necessary by padding with a dummy digit. Rotate the register of that hidden component by its own digit $b_j$. These are actual integral coordinate permutations conditioned on the physical (diagonal) $D$-bin mask. Controllers on different edges commute because they only read literal masks and their actions on any shared register are additions of residues mod $L$. Thus their product is one gauge $Q_M$ for the entire target chart. It fixes every shared bit-product cut and every visible scalar of that chart. Conjugate its packet flags by $Q_M$; do not conjugate a different chart's flags by it. Their named ordinary overlaps stay identical and all native per-chart tests on each finite scaffold are unchanged. The gauges of different charts act on the same underlying lattice but are not required to coincide.

For a mixed pair with active edge $e$, undo $Q_M$ in its comparison, and condition on the other edge's physical scores and the old hidden scalar labels. Any shifts originating on the other edge give known offsets mod $L$. On the active edge, conditional on the fixed old hidden labels, the coarse digit and **each** shifted fine component digit are independent uniform choices, exactly at the finite Cartesian stage. Replacing the fine $D$ score by its coarse midpoint gives an error going to zero in mean square by the same quantile midpoint argument as the one-coordinate repair. The active $X$ part therefore tends, uniformly in the old hidden labels, to a normal of variance $c_{X,e}^{\,2}+\sum_\alpha u_{X\alpha}^{\,2}a_{M,e,\alpha}$. Components not scrambled on $e$ may have been shifted by the other edge. After averaging the old labels these are still independent centered Gaussians, independent of the ordinary visible coordinates: conditional on those coordinates their arrays are merely separate permutations of independent uniform labels. They contribute as external additive terms. Components that are visible in the chart were never shifted, so any original covariance with the ordinary $Y$ terms remains exactly the same.

Include coordinate-subset versus free-flag prefix transversality for the finitely many masks arising after undoing each gauge. As in the original repair, all the augmented sums can be made primitive simultaneously: the arbitrary subset rank-open is nonempty in every characteristic, and coordinate-normalized minor unit controls realize the Gauss maxima. For the finite collection of thresholds, the resulting conditional intersections are exactly the antithetic quantile couplings with the active packet. This supplies its correction in (1) and still allows all original chart controls. A diagonal exhaustion handles the different discretizations of the ordinary scores, all scalar levels in a fixed finite test and all retained fibres. The argument with literal instead of midpoint masks is the same quadratic transportation bound from the original repair. This proves (1) simultaneously. Since each repaired pair has a common integral two-flag splitting, its selected arithmetic scores are determined by the joint law and the finitely many fixed integer templates of the given comparison; no Gaussian-mesh uniform comparison for arbitrary mixed gates is inferred.

## 3. Exact feasibility within this class

For each comparison $i=(X_i,Y_i)$ put an unknown $r_i\ge0$ and impose
$$
 r_i^2=c_i^2+\sum_\alpha u_{i\alpha}^2 a_{M_i,e_i,\alpha}.
$$
Equality of prescribed joint laws (assuming the specified two marginal variances agree, in the designated order) is equivalent to
$$
                         d_i-\lambda_i r_i=d_j-\lambda_j r_j
$$
for each required comparison $i\sim j$. Together with the box and visibility constraints these are a finite semialgebraic system in the coefficients of the problem. This is a feasibility criterion with the given real input constants, not a claim that every relation among arbitrary oracle real constants is computationally decidable. If desired target covariances $k_i$ are fixed, first require $d_i-k_i\ge0$, then eliminate $r_i$ to get the **linear** equations
$$
            \sum_\alpha u_{i\alpha}^2 a_{M_i,e_i,\alpha}
                 =\left(\frac{d_i-k_i}{\lambda_i}\right)^2-c_i^2 .
$$
Necessity is within this Gaussian variance-scrambling construction, whose conditional law forces (1); sufficiency is the common register product just proved. It is not necessary for score-dependent nonlinear phases whose conditional laws are not normal.

## 4. Forty-eight concrete compatible comparisons, and a matching obstruction

Take all variants of the CP113-Q §4 crossed comparison obtained by permuting the physical sites and flipping their bit labels. An indexed variant is specified by:
* a source pair $\{i,j\}$ and its singleton label $a\in\{0,1\}^{\{i,j\}}$ (there are 24 choices);
* one of the two target matchings different from the matching containing this pair;
* one of the two complementary bits $k,l$ to serve as the extra observed bit of $X=(U_{ij,a},B_k)$.

The target matching crosses $\{i,j\}|\{k,l\}$ in two edges $e,f$, with $e$ through $k$ and $f$ through $l$. For each compared $Y$, its free balanced line lies on one edge, and the three-class mark on the other edge reveals the source endpoint and reveals the complementary endpoint on the side designated by $a$. This is the transport of the original displayed triple (its contingency equality transports by the same physical relabeling). Its two marginals agree as in the original calculation. The values $d=3p/2+1/2$ and $\lambda=1/\sqrt2$ are the same for both targets. For $X_k$ the active $|c_e|=(1-p)/\sqrt2$ on $e$ and $|c_f|=p/\sqrt2$ on $f$. For $X_l$ these roles reverse. Both $X$ readings use **the same** private scalar for $U_{ij,a}$, with variance $\sigma^2=2p(1-p)$. This is part of the original CP scalar model; introducing a separately chosen U residual for the two composites would destroy that reuse.

Let $\eta_e,\eta_f$ be the scrambled parts of that one actual variance on these target edges. Equation (1) says exactly
$$
 \eta_f-\eta_e=\delta=(1-2p)/2 \quad\text{for }X_k,
 \qquad
 \eta_e-\eta_f=\delta \quad\text{for }X_l.
$$
They cannot both hold, since $\delta>0$. This obstruction does not require a cube-equivariant choice of gauges. Conversely, choose at most one of the two complementary bits for each fixed source singleton and target matching. Set the scrambled variance to $\delta$ on the edge through the **unselected** bit and to zero on the other. Since $0<\delta<\sigma^2$, the box constraints hold. Different singleton labels are independent private coordinates in this CP chart, and the same coordinate may be reused in both other matchings by the common subset decomposition, so all these individual choices are simultaneously realized. This class has a sharp maximum of one of the two comparisons for each of the $24\cdot2$ source-and-target choices, hence **48 of the 96 indexed orbit comparisons**. This counts explicitly indexed requirements; it does not count distinct unordered contingency-table types. An actual symmetry reversing the two complementary bits for fixed data would demand both, so cannot be realized within this sign-even variance-scrambling class.

The argument separates the tangible simultaneous progress from the broader open problem: hidden gauges not of variance-scrambling type might respond differently to the signs $c=p/\sqrt2$ and $c=(p-1)/\sqrt2$. One cannot use the obstruction above to rule out such phases, nor infer whole-orbit equality from a single targeted repair.

## 5. All 96 covariances can be repaired outside the Gaussian variance-scrambling class

The sharp 48/96 statement is about full pair laws realized by the normal variance-scrambling construction. It is **not** an obstruction to covariances for all reused scalar permutations. Here is a certified contrast.

Let $A=(1-p)/\sqrt2$, $c=p/\sqrt2$, and $\sigma=\sqrt{2p(1-p)}$. On each target edge orient $D$ positively toward the endpoint belonging to the hidden source singleton under consideration. Put $q=\Phi^{-1}$. In place of the independent fine-digit Gaussian variance split, use the following single phase on the entire hidden coordinate (uniform quantile $v$):
$$
        (u,v)\longmapsto (u,v+\lfloor j/2\rfloor/64\bmod1),
             \qquad j=\lfloor64u\rfloor,\quad u=\Phi(D).
$$
It is a blockwise cyclic permutation on every compatible finite hidden register (take multiples of 64 and let its fractional resolution tend to infinity). For each fixed $u$ it preserves the hidden normal law. The same source hidden coordinate may be shifted on both crossing edges, with the orientations as above; these shifts commute. In a comparison with active edge $e$, conditioning on the other edge's coordinates just adds a fixed offset to the old hidden rank variable, which remains uniform and independent of the visible ordinary coordinates after reindexing. For a different source singleton the associated private scalar is a separate register, so the phases can all coexist. The pure chart comparisons are still preserved by a single integral conjugacy per chart.

Let $J(t)$ be the magnitude functional before the packet coefficient, namely the mean normal rearrangement covariance of $tD+\sigma q(v+\lfloor j/2\rfloor/64\bmod1)$ conditional on old $v$. The previous argument gives the same ordinary covariance $3p/2+1/2$ in all CP comparisons, with contributions $-J(-A)/\sqrt2$ and $-J(c)/\sqrt2$. Unlike the independent scrambling, this phase is sign-asymmetric. The exact-rational certificate [check_asymmetric_hidden_phase.py](../../computations/check_asymmetric_hidden_phase.py) proves
$$
                         J(c)-J(-A)>0.057 .
$$
Here is the certificate's mathematics. With $N=64$, let $m_j=N\int_{j/N}^{(j+1)/N}q(u)\,du$, and $e^2=1-N^{-1}\sum_jm_j^2$. Replace each $q$ in the phased active score by its conditional mean on the $N$ quantile intervals. At each fixed old hidden cell $l$, the active scores become the uniform list $t m_j+\sigma m_{l+\lfloor j/2\rfloor\pmod N}$. Pair its increasing sort with the list $m_j$ to compute its exact normal rearrangement covariance (the latter entries are normal means on the equal-rank target intervals). If $J_N(t)$ is the average over $l$, the quantile rearrangement inequality gives
$$
               |J(t)-J_N(t)|\le (|t|+\sigma)e.
$$
Indeed the normal rearrangement functional is Lipschitz in quadratic transportation distance with constant one. The mean square error in replacing $D$ by its interval mean is $e^2$, and the same is true of the hidden normal after rotating entire $N$-bins and preserving fractional parts. Thus the upper bound follows by the triangle inequality in mean square and averaging hidden labels. The code certifies $e<0.063$, $J_N(c)-J_N(-A)>0.19$ and $A+c+2\sigma<2.10$ by rational brackets. Quantile candidate locations supplied by the standard library are **not** treated as certificates: every location bracket is checked by rational Taylor bounds for the normal integral. Density differences give the interval means, and the sort pairs interval lower and upper endpoints monotonically. The constants use rational bounds on $\pi$ via Machin's formula and on $\log r$ via its atanh series. No empirical approximation is needed in the sign conclusion.

For the identity phase the gap is $c-A<0$. Take a direct sum with the same mixing weight across the whole experiment, mixing that unmodified family with the above phased family so the two gaps cancel. Every pair keeps the same mean and marginal variance, so covariance is the weighted average of the two component covariances. Since all 96 indexed comparisons have the same two roles and phase orientations, this **single family does repair their covariances simultaneously**, using real mixing weight approached by rational copies of integral stages. It makes no Gaussian claim about the mixed pair laws. In particular equality of covariance outside the Gaussian variance-scrambling class must not be reported as equality of chart-generated intersection ranks.

## 6. An exact full-law obstruction for bounded scalar oscillation

The finite-shift phases above, as well as finite mixtures of them, still **cannot** make the full pair laws of even one of these CP comparisons coincide if both sides keep different $|D|$ coefficients and only such bounded-oscillation rearrangements of the hidden variable are used. The obstruction does not require evenness or assume joint normality of the mixed pair. More generally, it applies to the following conditional form: after external ordinary Gaussian terms have been separated, each pair is given by antithetic rearrangement of $tD+B(D,H)$ against the free normal packet, with hidden shifts from the inactive edge only measure-preserving offsets of $H$. Require
$$
                     \mathbb E_H\,\sup_d|B(d,H)|<\infty .
$$
The two gauges may differ. A finite set of shifts of one Gaussian rank register meets this requirement because the supremum is bounded by a finite sum of hidden absolute values, each with the same finite Gaussian mean.

Write $m_t(u)=\mathbb E_H F^{-1}_{tD+B(D,H)\mid H}(u)$. The conditional quantile changes by at most $\sup_d|B(d,H)|$ compared with the $tD$ quantile, by monotonicity under bounded perturbations. Thus
$$
       |m_t(u)-|t|\Phi^{-1}(u)|\le\mathbb E_H\sup_d|B(d,H)|.
                                                        \tag{2}
$$
For the crossed score pairs, let the ordinary external Gaussian pieces be $(X_0,Y_0)$; their covariance $d$ and the variance of $Y_0$ are the same in both comparisons. The hidden offset reindexing makes the active rearrangement, as a pair law, independent of these external variables. At packet coefficient $\lambda=1/\sqrt2$, write $Z=-\Phi^{-1}(U)$ for uniform $U$. If the full joint laws were equal then differentiating their characteristic functions in the first variable at zero would give
$$
   \mathbb E[X\,e^{i\xi Y}]
    =e^{-\xi^2\operatorname{Var}(Y_0)/2}
      \left(i\xi d\,\mathbb E[e^{i\xi\lambda Z}]
          +\int_0^1 m_t(u)e^{-i\xi\lambda\Phi^{-1}(u)}du\right)
$$
equal across the comparisons, where $t$ in $m_t$ is the relevant fixed active coefficient ($c$ or $-A$). The Gaussian factor never vanishes, and uniqueness of Fourier transforms of finite signed measures forces the two functions $m_c,m_{-A}$ equal almost everywhere. This contradicts (2) as $u\uparrow1$, since $A\ne c$. The same proof rules out limits of such phases if the two expected supremum bounds are uniform along the sequence: the signed difference remains bounded away from zero on some common upper-quantile interval, while first-moment transforms pass to a law limit by the fixed marginal second moments. The earlier targeted **full-law** construction uses increasing fine winding with no uniform oscillation bound and is not contradicted. Whether one genuinely unbounded shared gauge can repair all the full score laws remains open here.

## 7. Operator-valued variance allocations: a finite semidefinite version

A common covariance decomposition need not be diagonal in the originally declared Gaussian basis. Here is a larger class which still gives **full Gaussian pair-law** repair and an exact finite feasibility criterion. Let $Z$ be the standard $q$-dimensional private Gaussian vector and let $V_M\subseteq\mathbb R^q$ be the linear span of the private coefficient vectors visible in chart $M$. Let $J$ index all eligible chart-edge gauges. Choose positive semidefinite matrices
$$
 W_S\succeq0\quad(S\subseteq J),\qquad \sum_S W_S=I_q,qquad
 C_j=\sum_{S\ni j}W_S,\qquad C_{(M,e)} V_M=0 .
$$
Realize the same original private vector by $Z=\sum_S W_S^{1/2}U_S$, where the $U_S$ are independent standard Gaussian vectors (or just use their effective dimensions). Its covariance is $I_q$. Put each coordinate of each $U_S$ on its independent quantile register, and use it in every gauge whose label lies in $S$. If $u\in V_M$ and $S$ contains a label $(M,e)$, then
$$
        0=u^{\mathsf T} C_{(M,e)}u\ge u^{\mathsf T}W_Su=\|W_S^{1/2}u\|^2 .
$$
Thus the gauge leaves all visible scalar combinations **literally** unchanged, even when visibility is by a subspace rather than coordinate names. The independent fine-digit construction works without change on the new scalar components: the scrambled variance in the source coefficient $u_X$ at label $j$ is $\sum_{S\ni j}\|W_S^{1/2}u_X\|^2=u_X^{\mathsf T}C_j u_X$. Formula (1) therefore replaces its diagonal sum by this quadratic form. Conversely every such representation of $Z$ as a sum of independent Gaussian components, each scrambled along its chosen set of labels, defines these PSD matrices as its component covariance matrices. This proves necessity and sufficiency **within the common covariance-component architecture**.

For a fixed target covariance $k_i$ the linear constraint on these matrices is $u_i^{\mathsf T} C_{j_i}u_i=((d_i-k_i)/\lambda_i)^2-c_i^2$, with $d_i-k_i\ge0$. With the PSD constraints this is a finite semidefinite feasibility problem. For equality classes with unknown common target value, introduce the nonnegative square-root variables as before; the system is semialgebraic with PSD constraints. The 48/96 CP obstruction persists even in this larger class, because the two source presentations use the same private coefficient vector. The scalar box construction is the simultaneously diagonal case.

For comparison this operator-valued criterion really can constrain reuse: two projections $P,Q$ onto different nonorthogonal lines cannot be the two marginals of one such decomposition. The overlap term $W_{\{1,2\}}$ would have range in $\mathrm{im}(P)\cap\mathrm{im}(Q)=0$, so $P+Q\preceq I$ would be required. Its largest eigenvalue is $1+|\langle v,w\rangle|>1$ for unit generators of the two lines, contradiction. Individually each projection is an admissible covariance allocation. No assertion is made that a more general noncommuting family of hidden permutations can always be represented by these PSD components.

## 8. A median-profile obstruction without sign-evenness or bounded oscillation

There is a different no-go for both complementary-bit comparisons at once. It does not assume $J(-t)=J(t)$, fixed Gaussian variance allocations, or bounded scalar oscillation. Work in the same conditional quantile architecture: for edge $e$, the active score before opposite rearrangement is $V_{e,t}=tD+B_e(D,H)$, the external pair is ordinary jointly Gaussian, and the ordinary variables can be separated by reindexing the old hidden labels. The distribution of $B_e(d,H)$ for fixed $d$ is centered with the original variance $\sigma^2$. Suppose the conditional quantile functions at $1/2$ are almost surely continuous there, with
$$
 \operatorname{med}(V_{e,-A}\mid H)=\operatorname{med}(V_{e,c}\mid H)=m_e(H) ,
$$
and similarly on the other target edge $f$. This holds in particular if each conditional law is symmetric about its conditional mean (with a unique center showing quantile continuity), because that mean is $\mathbb E_D B_e(D,H)$ for either coefficient. One may allow arbitrary hidden-dependent shapes, means and variances satisfying these median hypotheses.

For any of the two comparisons write $Q_{e,t}(u,H)$ for the indicated conditional increasing quantile, $Z=-\Phi^{-1}(U)$ for uniform $U$, and $(X_0,Y_0)$ for the independent ordinary pair. Its joint characteristic function at frequencies $(z,w)$ is
$$
 \exp\bigl(-[\tau_t^2 z^2+2dzw+v_0w^2]/2\bigr)
       \int_0^1\mathbb E_H e^{izQ_{e,t}(u,H)}e^{-iw\lambda\Phi^{-1}(u)}\,du.
$$
As before $d,v_0,\lambda$ are equal across each compared pair. The external $X_0$ variance for coefficient $c$ exceeds that for coefficient $-A$ by $\Delta=A^2-c^2>0$, because the total $X$ variance is the same and $\operatorname{Var}(tD+B_e(D,H))=t^2+\sigma^2$. Fix $z$ and deconvolve in $w$ by Fourier uniqueness. Equality of the full score law for $X_k$ forces the conditional profile law of $Q_{e,-A}(u,H)$ to be the conditional profile law of $Q_{f,c}(u,H)$ convolved with $N(0,\Delta)$ for almost every $u$. Take a common full-measure set for rational $z$ and approach $u=1/2$ within it; the median continuity and bounded convergence then give
$$
                     \operatorname{Law}(m_e)=\operatorname{Law}(m_f)*N(0,\Delta).
$$
The comparison for $X_l$ forces the reverse relation. Their combination would equate a characteristic function to its product with $e^{-\Delta z^2}$, impossible near zero. Thus both complementary comparisons cannot be repaired by any such median-centered gauge architecture. The conclusion does not cover hidden gauges whose conditional median changes with the sign/size of the active coefficient; for those, the same deconvolution is a necessary relation between their two different median distributions rather than a contradiction.


**Reproducibility.** The exact-rational checker was run with Python 3.12.16 and yields the certified sign margin stated above. Independent review also checked the conditioning of the shared hidden register on the inactive edge and confirmed the distinction between covariance and full-law comparisons.
