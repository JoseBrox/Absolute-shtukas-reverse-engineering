# Visible-private gauges on a true Gaussian mesh: exact local control of finitely many cuts

This is a bridge from the [finite joint private repair](crossed-joint-private-repair.md) to actual native Gaussian fibre refinement. It proves (i) realization and stability of an explicit mixed-limit formula, (ii) a precise obstruction to sign-coherent edits with no exterior conditioning, and (iii) **signed local controllability** of any finite list of rational crossed thresholds in both complementary comparisons. It does not assert that the prescribed large CP gaps lie in the locally reachable set.

## 1. Ordinary controls and the exact mixed-limit formula

Use the physical midpoint Gaussian axes and the balanced $S,D$ fibres of [the preceding construction](gaussian-fibre-bit-overlap.md). In the target matching denote its edges by $e,f$. On $e$ the target reading $Y_e$ uses the free noncoordinate parity flag, and on $f=(i,j)$ it uses the three-class score with ordinary physical bit part $G_i+G_j/2$, with $i$ the source endpoint. Choose one independent visible Gaussian coordinate $Z$ along this three-class private scalar (orthogonal re-expression of its private scalar space leaves the chart's formula intact). Split the source singleton private residual into independent centered ordinary Gaussians $H_e,H_f,V$, all with positive variance, adding any leftover to the independent spectator $V$. This is one actual reused private scalar: each occurrence in the source chart uses the same sum. The correction for $Y_e$ will act on $(H_e,Z)$, controlled by $S_e,S_f,V$ only, not by either contrast $D_e,D_f$. The other edge can use its distinct private $H_f$ and the independent three-class residual on edge $e$. All these phases preserve the literal physical and parity-multiplicity projectors.

At first let a gauge permute finitely many equal-mass product quantile rectangles of $(H_e,Z)$, conditional on finitely many spectator windows. Inside each pair of swapped rectangles preserve the within-cell quantile fractions. At each finite stage its realization is an actual coordinate permutation: take equal quantile refinements of the auxiliary registers to make all exchanged sizes equal, condition on the named ordinary cell masks, and move the coordinates. Irrational quantile endpoints may instead be approximated by rational bin boundaries tending to the desired ones. Conjugate the complete target chart once. Every target chart test is thereby unchanged; the source chart is not conjugated. Since the controller does not read either contrast, $Y_f$ itself remains literally fixed: the free flag on $f$ preserves $S_f$, and $H_e,Z$ are not among the scalar coordinates of $Y_f$. Similarly the corresponding gauge designed for $Y_f$ is supported on different private registers and leaves $Y_e$ fixed. The two gauges commute.

For a mixed pair undo the target gauge, so $X'$ becomes an ordinary score depending on the transformed private value, while $Y_e$ is its original ordinary scalar plus one parity packet. Condition on the ordinary outside data $\eta$ (in particular both $S$ scores, outside contrast $D_f$ and old hidden/visible scalar labels). As a cut in the active edge $D_e$, $X'$ is just a literal coordinate subset. At fixed meshes include arbitrary subset against flag-prefix transversality as in the [original nonlocal repair](gaussian-nonlocal-crossed-repair.md); those extra rank-open controls can all be satisfied with primitive sums on one finite chart witness. Consequently the mixed intersection rank tends to
$$
              R_Q(x,y)
       =\mathbb E_\eta\bigl(a_Q(x,\eta)+b(y,\eta)-1\bigr)_+,
 \quad a_Q=\mathbb P_{D_e}(X'\le x\mid\eta),\quad
 b=\Phi((y-Y_{\text{ordinary}}(\eta))/\lambda),\quad\lambda=1/\sqrt2 .
$$
Here $D_e$ has the independent standard Gaussian law in each limiting balanced fibre. To justify approximation, first hold any finite coarse $S,D$ and auxiliary score meshes fixed and take the literal physical midpoint grid large enough for the balanced-cell lemma. Then refine the coarse grids, choosing subsequent physical sizes after the finite list of required controls. Quantile translations inside rectangles have finitely many boundary hyperplanes in quantile coordinates, with no mass; the physical conditioning boundaries likewise have no Gaussian mass. The distribution of $X'$ at a fixed threshold is continuous because changing the $(H_e,Z)$ labels by a conditional measure-preserving permutation leaves the unconditional literal source score law unchanged. Dominated convergence, or the Lipschitz constant one of $(a+b-1)_+$ in $a$, proves the formula. If two such gauges differ only on a subset of the coupled literal coordinate space of mass $\epsilon$, all their mixed ranks of this pair differ by at most $\epsilon$. The same reasoning on a finite list of thresholds gives the corresponding fixed two-flag scalar tests: primitive pair sums on the approximants give the integral split into finitely many integer templates, so local readings and the summed Smith price of a *fixed two-flag scalar test* pass with its intersection table. No claim is made for sums on arbitrary mixed three-flag expressions.

## 2. A genuine Gaussian mesh has no unconditional Monge dead zones

Consider two hidden values $h_1<h_2$ and visible residuals $z_1<z_2$, paired by the same within-bin fractions in disjoint equal-mass rectangles, with all other visible and conditioning data fixed. In the aligned configuration write $a_1>a_2$ and $b_1>b_2$ for the two cut masses. Swapping the two diagonal rectangles $(h_1,z_1)$ and $(h_2,z_2)$ makes them crossed in the score pairing. Its aligned-minus-crossed rank is exactly
$$
    \psi(a_1+b_1-1)+\psi(a_2+b_2-1)-\psi(a_1+b_2-1)-\psi(a_2+b_1-1)
       =\operatorname{length}([a_2,a_1]\cap[1-b_1,1-b_2]),\qquad
       \psi(s)=s_+ .
$$
Swapping the *off-diagonal* rectangles instead produces the exact opposite change at the same thresholds. The strictness condition is that $a_1+b_1>1$ and $a_2+b_2<1$.

For a fixed pair orientation let $t$ be the source's coefficient of $D_e$, with $c_t=|t|>0$, and let $r_t$ be its coefficient of the inactive contrast $D_f$. Write
$$
 A_{0,t} + v+h+r_t d+tD_e\text{ for }X,
 \qquad B_0+z+g d+\lambda T_e\text{ for }Y_e,
 \qquad d=D_f,\quad g=1/(2\sqrt2),\quad\kappa=g/\lambda=1/2.
$$
The constants $A_{0,t},B_0$ here depend on the two sums and any other frozen ordinary data. The strictness condition becomes
$$
 \frac{h_1}{c_t}+\frac{z_1}{\lambda}
 <\frac{x-A_{0,t}-v-r_t d}{c_t}
     +\frac{y-B_0-g d}{\lambda}
 <\frac{h_2}{c_t}+\frac{z_2}{\lambda}.
$$
Its $d$ coefficient is $-\gamma_t$ with $\gamma_t=r_t/c_t+\kappa$; for the two complementary comparisons it is nonzero (see below). So integrating any uninterrupted inactive Gaussian gives a **strict** difference at every finite pair of thresholds for any nonzero aligned-to-crossed swap, even after conditioning on $S_e,S_f,V$ in arbitrary positive-measure windows. This explains why a one-sign edit cannot reproduce the coarse test's exact absolute old-rank dead zones at Gaussian tails. Signed balancing, or conditioning on the inactive contrast and losing automatic commutation with the other parity score, is needed.

## 3. Linearized response functions and exact small signed balancing

Fix one pair of sufficiently narrow sum windows around a common finite $(s_e,s_f)$, and center the two adjacent H intervals near a finite $h$, and the two adjacent Z intervals near a finite $z$. Use equal quantile widths in each pair; numerical distances between matched endpoints are asymptotically constant, because the normal density is positive and continuous at the centers. Condition the swap on the spectator $V$ in a small interval about $v$. After integrating the inactive Gaussian $d$ and dividing by the exchanged probability, the two value increments, and the probability of the control windows, the positive aligned-minus-crossed change tends to
$$
   K_t(v;x,y)=\frac{\phi(d_*)\phi(b_*)}{c_t\lambda|\gamma_t|},
 \quad d_*=
  \frac{(x-A_{0,t}-v-h)/c_t+(y-B_0-z)/\lambda}{\gamma_t},
 \quad b_*=(y-B_0-z)/\lambda-\kappa d_*.
                                                        \tag{1}
$$
Here $A_{0,t},B_0$ are fixed at the centers. For an elementary verification, differentiate the integrated function
$$
\int \bigl(\Phi(a(d))+\Phi(b(d))-1\bigr)_+\phi(d)\,dd,
$$
first in $h$ and then in $z$, where $a(d)=(x-A_{0,t}-v-h-r_td)/c_t$ and $b(d)$ is as in (1). The positive region is the half-line on one side of $d_*$, since the sign is that of $a+b$. The first boundary term vanishes at the endpoint; the second derivative is the endpoint contribution $\phi(a(d_*))\phi(d_*)/(c_t\lambda|\gamma_t|)$, and $a(d_*)=-b(d_*)$. The sign and constants are valid for either sign of $\gamma_t$. Continuity of this endpoint expression justifies ordinary differentiation and retaining the limit as the ordinal intervals and sum/spectator windows shrink. One may multiply the row by any of these positive window factors without affecting the response-span argument.

Put $L_t=c_t\gamma_t=r_t+\kappa c_t$. As a function of $v$, (1) is a positive constant times a Gaussian with width $|L_t|/\sqrt{1+\kappa^2}$ and center
$$
 \mu_t(x,y)=x-A_{0,t}-h+
       \left(\frac{c_t}{\lambda}
              -\frac{L_t\kappa}{\lambda(1+\kappa^2)}\right)(y-B_0-z).
$$
For the low and high complementary readings,
$$
 (c_\ell,r_\ell)=((1-p)/\sqrt2,p/\sqrt2),\qquad
 (c_h,r_h)=(p/\sqrt2,(p-1)/\sqrt2).
$$
Thus the two widths are genuinely distinct ($L_\ell=(1+p)/(2\sqrt2)$, $L_h=(3p/2-1)/\sqrt2$), and the two $y$ coefficients in the centers are $(4-6p)/5$ and $(2+2p)/5$. Since $p=1-(3/8)\log_2 3$ is irrational by unique factorization, distinct *rational* threshold pairs have distinct centers within each of these groups. Across groups widths alone distinguish the profiles.

It follows that the functions (1) for any finite combined list of distinct rational threshold pairs in each orientation are linearly independent. Indeed their quadratic/linear exponents are distinct; order by slowest quadratic decay and then dominant linear exponent as $v\to+\infty$, removing terms successively. There are therefore finitely many spectator centers whose evaluation matrix is nonsingular. Pick small disjoint spectator windows about these centers, and choose sufficiently narrow but positive equal-mass swap boxes and common sum windows. The resulting actual response vectors are still linearly independent by convergence to (1) after a common positive scale per column. This construction has used only a finite number of fixed windows and coordinate permutations, so the true Gaussian mesh comparison from §1 applies.

Finally, each response vector admits both signs **exactly**, by swapping the diagonal pair or the off-diagonal pair of quantile rectangles at identical controls. Include the identity and either sign of each of the finitely many elementary gauges as conditions on an independent scalar selector invisible to all chart marks; realize its chosen weights by rational copies continued in the limit. The convex hull contains a neighborhood of zero in the response coordinates, since those actual vectors span and their negatives also occur. Thus any sufficiently small prescribed changes to this finite vector of genuine Gaussian mixed intersection ranks are attainable while all chart tests, physical/parity projectors, and $Y_f$ remain fixed. In particular one may impose zero change on any set of old low **and** high entries in this list while changing selected new entries. A second gauge on $H_f$ and the other visible residual gives the corresponding independent control of $Y_f$: both gauges read shared $S_e,S_f,V$ but shift disjoint registers, so they commute and leave each other's target literal. Source private scores still use the same $H_e+H_f+V$, not independent source realizations.

This is a local theorem. Its controllability radius depends on the selected finite thresholds and on the admitted boxes; it is not proved uniform as the threshold family grows, and it does not assert one can correct the full prescribed crossed gap from the identity geometry. It shows exactly which feature of the coarse edits survives on actual Gaussian mesh refinement: not literal flat zones for a one-sign exchange, but exact signed finite balancing using a shared spectator and a finite invertible response system.

## 4. Covariance obstruction for the same contrast-blind repairs

There is a robust global limitation even though finitely many threshold entries are locally controllable. Suppose the actual gauge for a fixed target $Y_e$ transforms an invisible source scalar and its visible ordinary scalar(s) by a measure-preserving coupling conditional on any exterior coordinates, **but independently of the active contrast $D_e$**. It may in particular depend on the inactive contrast and other ordinary coordinates. The resulting hidden value $h'$ can depend on the old hidden/visible labels and these conditioned data, but is an additive constant along active $D_e$. Interpret this assumption for the actual comparison, not merely for one factor of a composition which might also move $Y_e$ nontrivially along its active contrast.

Conditional on the exterior and both old scalar labels, the $X$ cut is then monotone in $D_e$ with coefficient $t$, and opposite anchors give the same two-score law as $T_e=-\operatorname{sgn}(t)D_e$. The ordinary covariance is the original one plus $\delta_e=\mathbb E[h' z]$ (or the covariance with the declared visible ordinary score if several scalar labels are mixed): the conditional marginal means of each transformed private coordinate are still zero given the ordinary exterior data. Therefore its total mixed covariance is exactly
$$
                       d_{X,Y_e}+\delta_e-\lambda|t|.
$$
In the two complementary sources the hidden coefficient and the gauge are the same. Hence the extra term $\delta_e$ is the **same for both**, not an adjustable sign-asymmetric packet variance. The two CP113-Q comparisons would now require
$$
             \delta_e-\delta_f=1/2-p,
             \qquad
             \delta_f-\delta_e=1/2-p ,
$$
respectively, which is impossible. This also applies to mixtures of these repairs, and to the commuting contrast-blind families of §3. In particular finite local rank controllability does not resolve full joint-law repair: unseen thresholds must compensate. To evade this obstruction one needs an interaction that actually depends on the active contrast, or some different chart interpretation. This no-go concerns literal Gaussian scores, not the coarse two-cut construction, and is distinct from the earlier even-scrambling and bounded-oscillation obstructions.
