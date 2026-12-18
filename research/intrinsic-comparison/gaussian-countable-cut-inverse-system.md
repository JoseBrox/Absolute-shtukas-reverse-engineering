# Countably many cut calibrations with one fixed far phase

This is a compatible countable refinement of [dense finite steering](gaussian-dense-cut-refinement.md). It preserves the old twenty cuts, the shared physically distinct axis and parity-multiplicity projectors, the common covariance, and the matched two extreme conditional residual laws. It uses one fixed far trigger and does not let that trigger escape with the mesh.

**Theorem.** Let each $j\ge1$ specify a finite list of distinct local offsets $(s_{ji},a_{ji})$. There is an increasing sequence of heights $R_j\to\infty$ and one common Gaussian-limit gauge such that every gap at
$$
 (x_{ji},y_{ji})=(.8p(R_j+s_{ji})+a_{ji},\,R_j+s_{ji})
$$
vanishes in both complementary readings, in addition to the covariance and prior twenty ordinary cuts. Arbitrarily fine finite clusters, with no within-cluster separation, are allowed. Rational rounding by $o(1)$ when choosing sufficiently large $R_j$ is harmless. An explicit class of nonzero prescribed normalized gaps is also attainable, with local radii given below. This is countably many finite clusters in successive translated strips, **not** a dense list in a fixed compact part of the ordinary $(X,Y)$ plane. In fact the same fixed held-out ordinary cut $(6831/4,4950)$ fails by a positive absolute amount. Shared physical and parity projectors are fixed literally at every finite stage, not relabeled or identified. Private target-visible marks are transported; this does not keep a moved private coordinate projector literal.

## 1. A small-probability patch to a fixed rare exchange

Keep the far exchange with trigger 1000 and the two possible common $B$ phase choices, as in the earlier construction. In edge $e$ let $h=H_e/\epsilon,\ z=2Z_f$, and use the distinct pair on the mirrored edge. At a new scale $R$ choose $J=[-R/100,R/100]$ and $I_R=[3R/20,R/4]$, in standardized labels, with $3R/20>1000$. Partition $I_R$ into finitely many intervals according to the chosen visible steering windows. Each such interval $I$ gives four rectangles
$$
 A_+=J\times I,\quad A_-=J\times(-I),\quad
 C_+=I\times J,\quad C_-=(-I)\times J .                     \tag{1}
$$
They form a common invariant set for the far phase, which swaps $A_+\leftrightarrow C_+$ on $D>0$ and $A_-\leftrightarrow C_-$ on $D<0$, by ordinary exchange of the standardized coordinates. Leave the outside phase unchanged. Within (1) allow three choices:
* **Far:** keep those two old exchanges on their respective signs.
* **Neither**, for positive old visible labels: delete the exchange on $D>0$; leave the far phase on $D<0$.
* **Both**, for positive old visible labels: keep the far phase on $D>0$; on $D<0$ delete $A_-\leftrightarrow C_-$ and instead use the reflected exchange $A_+\leftrightarrow C_-$ by $(h,z)\mapsto(-z,-h)$.

These are permutations for both signs; replacing rather than adding the negative-contrast far exchange is essential for bijectivity. On negative old visible labels these are merely small perturbations of the far phase. Every fixed standardized pair belongs to at most one such four-box set, even across scales, if the positive $I_{R_j}$ are disjoint. Same-type boxes are disjoint by their large coordinate. For one forward and one inverse box to intersect at scales $R,R'$, both $R/100\ge3R'/20$ and $R'/100\ge3R/20$ would be necessary, which is impossible. The same reasoning, or the old bound 980 and the new lower bound $>1000$, separates them from the old compact supports. Use an exact symmetric finite quantile array so these exchanges and reflections are integral permutations. Mirrored edges act on distinct registers and the two shifts on one reused $B$ register add. A private auxiliary selector, invisible to all chart marks, controls the three modes and can be shared across the two edges; conditional on its value the inactive pair remains a permutation with unchanged conditional product law.

Choose any positive sequence $\eta_j\to0$ with $\eta_j\le1/4$. In each interval of shell $j$ set probabilities
$$
   \mathbb P(\text{neither})=\eta_j(1-u),\qquad
   \mathbb P(\text{both})=\eta_j(1+u),\qquad
   \mathbb P(\text{far})=1-2\eta_j,\qquad |u|\le1 .        \tag{2}
$$
Use $u=0$ outside the finitely many steering windows inside the shell. Here and below these are selector weights, not resamplings of the physical scores. A single uniform scalar selector yields (2) by intervals, and the actual finite realizations approximate its weights by rational copies.

## 2. All-countable steering by a block contraction

Fix one old twenty-window choice and one of the two $B$ phases. As in the finite proof, undoing the target gauge reindexes the inactive $B$ rank and the inactive private pair; the coordinates $Z,T$ and the old active hidden labels have the same conditional laws. In the good set (2) of the translated-strip proof, at the heights of shell $j$ the old visible standardized label lies in $I_{R_j}>1000$ and the hidden label lies in $J_j$. Thus every other shell and every old compact window is inactive for that fixed labeled pair **for all active contrasts**. On this event the active extreme-bin quantile formulas of that proof are exact, with the following three ideal pairs of scores:
$$
 \text{far } (V_\ell,U_h),\qquad
 \text{neither }(U_\ell,U_h),\qquad
 \text{both } (V_\ell,V_h).                              \tag{3}
$$
Specifically, for the far mode the $D>0$ branch transfers $+2\epsilon Z$ and $D<0$ keeps $H_e$, so the low tail quantile uses the former and the high tail quantile uses the latter. For the neither and both modes this is the earlier pure-tail check; for the far mode the strict bounds $AT>2K+2R/1000$ with $K=\epsilon z$ and $T>.27R$ also suffice (the possibly competing other half is bounded below by $-K-R/1000$ or by $-|H_e|-R/1000$, and $|H_e|\le\epsilon R/100<K$). The $B$ term is exactly its extreme-bin constant on the selected tail.

The Gaussian laws $(V_\ell,Y)$ and $(U_h,Y)$ coincide, as do $(U_\ell,Y)$ and $(V_h,Y)$. Thus the far ideal already matches, and equal weights on neither/both also match. Write $E_j=\exp(-R_j^2/10^6)$ and normalize each gap by the common tail mass $\mathbb P(Y>y_{ji})$. The same elementary Gaussian estimates as in dense finite steering bound the failure probability for the ideal formula by $72E_j$ per reading conditional on $Y>y_{ji}$. Consequently the gap vector $b_j$ at all $u=0$ has $\|b_j\|_\infty\le144E_j$, uniformly in the old window/B phase choice. This estimate treats the ideal mixture of (3) with constant probabilities as defined everywhere, and couples it to the actual choice on the good event.

For the finite offset list of shell $j$, choose disjoint steering windows with nonsingular limiting kernel-integral matrix as in dense finite steering. Denote this matrix by $M_j$ (its sign is immaterial). The actual response of gap block $j$ to variables of its own windows is $A_j=\eta_j M_{R_j}$ with $\|A_j^{-1}\|_\infty\le L_j:=2\eta_j^{-1}\|M_j^{-1}\|_\infty$ for all sufficiently large $R_j$, since changing $u$ transfers probability between neither and both in (3). This is the same kernel matrix as in the separated finite proof, not a derivative relying on a small-gap approximation. The gap vector is affine in all coordinates: at fixed old $(h,z)$ at most one mode selector can affect the active $D$-score, including the inverse boxes. Let $C_j u$ denote the contribution from shells other than $j$. If $u,v$ differ only in those coordinates, on the good set this makes no difference. Off that set at most one selector is relevant, and the difference between the two event probabilities in the modes receiving exchanged weight is at most one. Hence
$$
    \|C_j(u-v)\|_\infty\le144E_j\|u-v\|_\infty,             \tag{4}
$$
with no multiplier equal to the number of shells or windows. The bound also follows by comparing finite truncations and then passing to the limit; the inactive reindexing does not change the exterior law. The unnormalized comparisons are defined directly as the increasing conditional quantile of the infinite disjoint mode permutation, and all involved indicator probabilities are well defined.

Choose $R_j$ successively so the positive intervals are disjoint (e.g. $R_{j+1}>2R_j$), all local estimates hold, and $144E_j L_j\le1/8$. Given desired normalized gaps $\|d_j\|_\infty\le1/(4L_j)=\eta_j/(8\|M_j^{-1}\|_\infty)$, define on the product of the selector cubes
$$
    (\mathcal T u)_j=A_j^{-1}(d_j-b_j-C_j u).
$$
It maps into the cube of sup norm at most $1/2$, and is an $\ell^\infty$ contraction of constant at most $1/8$, by (4). Its fixed point solves every gap simultaneously, in the single reused score geometry. Equivalently, restricting to any finite prefix gives the same uniform contraction estimate. Here there is a uniform bound for the **scaled selector coordinates**, but no lower bound uniform in $j$ for the cut radii. In unnormalized cut coordinates the $j,i$ radius also includes $\mathbb P(Y>y_{ji})$. The same-$Y$ $\delta^{n-1}$ upper estimate from finite steering still requires the retained independent Gaussian spectator of sd $\epsilon$; neither (4) nor the contraction asserts analogous smoothing for more general gauges.

The finite truncations give a compact limiting interpretation. For each fixed row, omitting shells after $N$ changes that row's conditional gap by at most a constant times
$$
    \frac{\mathbb P(\max(|h|,|z|)\ge 3R_{N+1}/20)}{\mathbb P(Y>y_{ji})},
$$
which goes to zero uniformly in all selector weights for that fixed row. A row is therefore continuous in the product topology, although the tiny $Y$ probabilities prevent concluding a normalized estimate uniform over all rows. Extend finite-prefix solutions by any omitted selector values; diagonal subsequences converge in the countable cube, every limit solves the full system, and the contraction gives uniqueness for the specified old-window and $B$ choice. Thus the prefix solutions converge coordinatewise. At finite integral meshes use larger symmetric arrays, rational selector proportions and the same finite primitive coordinate-subset controls as before, exhausting the required countably many rank tests by finite sublists. This gives the same limiting ranks (or equivalently follows by first taking a finite truncation and then refining the physical and scalar meshes). Pure chart tests and all literal physical/parity projectors hold exactly in every such integer permutation/conjugacy; no finite exact representation of Gaussian cut probabilities or unrestricted mixed multi-flag limit is claimed.

## 3. Prior tests, held-out gap, and both extremes

On the original good sets for the old twenty sign estimates and the held-out gap, $z$ is at most 1000 and $|h|\le8$. None of the new four-box orbits can act there, regardless of the countable selectors. Their old positive/negative signs with the same margins persist. Relative to the no-visible-edit geometry all permutations still act only on $\max(|h|,|z|)>10$ and preserve Gaussian private marginals, so the same covariance $L^2$ bounds give both strict signs for the two $B$ choices. First solve the *same* prescribed countable $d$ in each old-window and $B$ sign branch by §2. Then the finite sign convex-hull argument mixes those solved geometries, holding $d$ fixed, to match the old twenty cuts and covariance (or any vector within their old joint box). The ordinary held-out gap still exceeds $(2/3)\mathbb P(N(0,5/2)>4950)$ in upper-tail units, or $e^{-4951^2/5}/6$ in absolute normalized-rank units by integration over the unit interval.

Finally in the ordinary regression conditional on $Y=y$, old $Z=y/10+\widetilde Z$ goes a.s. to the corresponding infinity. Couple to the geometry with only the fixed far phase and the chosen $B$ phase via the same old labels and selector. The compact old edits and any fixed finite number of new orbits disappear eventually for a fixed coupled sample. If the sample is in a newer orbit $j$ the probability of departing from the far phase is at most $2\eta_j$ conditional on its label pair, uniformly in active contrast. Dominated convergence therefore bounds the total variation displacement of the conditional ordinary $X$ law by a quantity tending to 0 at both infinities. The matched centered Gaussian extreme residual limits from the rare-tail proof survive in each solved branch and its final mixtures. In particular it was not necessary to replace the far exchange by a trigger growing with the requested precision.

## 4. Separate smoothing and physical-tag boundaries

The same-$Y$ clustering upper bound has another sufficient hypothesis besides an independent hidden Gaussian register. Suppose the active rearrangements and inactive reindexings never read either of the ordinary physical sum coordinates $S_{13},S_{24}$. In their two-dimensional plane the target directions for active $13$ and active $24$ are respectively proportional to $(2,3)$ and $(3,2)$, while the source has vector $((p+1),p)/\sqrt2$. Thus the normalized orthogonal directions $(3,-2)/\sqrt{13}$ and $(2,-3)/\sqrt{13}$ contribute independent source Gaussian spectators of standard deviations $(p+3)/\sqrt{26}$ and $(2-p)/\sqrt{26}$ respectively, each $>3/10$. They are independent of $Y$ and of the rest of the source after conditioning in the contrast-only gauge. In this *sum-blind* class the divided-difference upper bound applies with lower spectator scale $(2-p)/\sqrt{26}$, even if no independent hidden $H_f$ was retained. Fixing the physical projectors but allowing the phase to **read** these sum directions does not imply such independence. In particular nothing here claims a universal $\delta^{n-1}$ bound for all physical-projector-preserving gauges.

There is also an absolute obstruction if one strengthens the comparison by demanding equality of the two laws with their **distinct active contrast** tags matched in role. With literal $X$ and physical projectors, the proposed matching would in particular equate the marginal rank of $X\le0,\ D_{\rm active}>0$, with $D_{\rm active}=D_{13}$ in the low reading and $D_{24}$ in the high reading. The covariances of these respective Gaussians with $X$ are $-A,c$, and $\operatorname{Var}(X)=1+2p<2$. For a bivariate centered normal with correlation $\rho$, this mixed sign probability is $1/4-\arcsin(\rho)/(2\pi)$ by rotating the independent standard-normal plane. Consequently the two normalized ranks differ by
$$
 \frac{\arcsin(A/\sqrt{1+2p})+\arcsin(c/\sqrt{1+2p})}{2\pi}
 > \frac1{4\pi}.
$$
Here $\arcsin u\ge u$ for $u\ge0$ and $A+c=1/\sqrt2$. This uses only the literal source and physical tags and is independent of any private gauge, so it precludes that stronger marked-law identification. It is not an obstruction to retaining the two distinct marks on the common lattice, nor to the untagged cut equalities proved here.

[Exact checker](../../computations/check_countable_cut_inverse_system.py) for finite orbit and numerical margins.
