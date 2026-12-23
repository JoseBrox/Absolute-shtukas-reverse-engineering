# Common first-row section and mixed folded transition

On the original first scalar row of W, one fixed choice of original words gives a common primitive section of exponentially near-full rank across the actual cube. Both supporting score thresholds remain those of the full W array. For fixed mixed right row patterns, the normalized ordinary image instead follows a folded-normal transition. The transition describes separately projected images; a same-word section across readings is proved on the safe positive side, not at the crossover.

All statements concern one prescribed scalar row at a time. They do not aggregate a union of rows, change the original score means, or supply a physical metric. Score-only windows fill on the first row, whereas adding the original full-profile lower frequencies kills the projected image.

## 1. Literal compatible projection and one original selector

Use [AP27W §1](ordinary-clocks-on-a-nonfactorized-prime-aperture.md) with its actual original marks \(t_j^\theta\), left \(A_j,V_j^\theta,c_j=A_j-A_3\), actual supporting means \(\alpha_R^\theta,\alpha_L^\theta\), \(b=1/48000\), common normal scale \(\sigma\), and original right-tag order \(1+,1-,2+,2-,3+,3-\). A superscript \(0\) denotes the true center and not a recomputed row support. The original source word tests remain
\[
  Y_e^\theta\ge N(\alpha_e^\theta-\sigma\eta_N),\quad e=R,L.
\]
We prove the lower even with \(\eta_N=0\). No optional full-label frequency test is assumed.

The actual \(e_1^*\) right coefficients are \((1,1,1,0,1,0)\), and on each actual right tag the left \(e_1^*\) coefficients are \((1,0,1,1)\) regardless of its original \(q_r\). In particular the \(S_2\) terminal minus and left label2 are **literally killed**. All surviving scores at either end are in the genuine original \(S_1,S_3\) opposite frame. Work there only; this does not change the full W means, which were computed before projection and include the actual other sources. Let \(X\) be the original right \(S_1\) score, \(Y\) the original left \(S_1\) score in those frames. Across factors use their true disjoint normal products, with no asserted joint scalar law among all three W paths.

Prescribe a deterministic schedule of pair labels \(j_l\in\{1,2,3\}\), \(1\le l\le N\), with each count equal to \(\lfloor N/3\rfloor\) or \(\lceil N/3\rceil\). For scheduled \(j\) use the center right comparison
\[
 R_j(X)=\max(X+t_j^0,-X-t_1^0)
       =\tfrac12(t_j^0-t_1^0)+\left|X+\tfrac12(t_j^0+t_1^0)\right|.
\]
Its first branch chooses actual right \(j+\); its second chooses actual \(1-\). Both coefficients are exactly unit on the row, and minus1 is the original S3 path. Choose actual left label1 or 3 according to the branch of
\[
 L_j(Y)=c_j+\max(Y+A_j,-Y-V_j^0)
       =c_j+\tfrac12(A_j-V_j^0)
                    +\left|Y+\tfrac12(A_j+V_j^0)\right|.
\]
The chosen left index is attached to the **already selected actual right tag** in that same slot. If the right tag is \(j+\), its actual center left score equals \(L_j\). If the right tag is \(1-\), it uses its original pair 1 companion: for either chosen left index it is at least \(L_j\). In fact W's exact companion monotonicity \(c_1-c_j=A_1-A_j\ge |V_1^\theta-V_j^\theta|\) gives this dominance in every reading, with equality allowed \(j=1\). This is an actual word with the original \(q_r\), not a pairing of two independently admissible lists. The scalar projection of each chosen coefficient is 1. A fixed tie convention selects the plus/label1 branches at the scalar equality cuts; those equalities have zero rank and ordinary length.

## 2. Strict margins relative to the unchanged full W supporting means

Write \(g(s)=\mathbb E|S+s|\) for the actual centered normal marginal. It is increasing and 1-Lipschitz for nonnegative \(s\), and \(1-g'(s)=2(1-\Phi(s/\sigma))\). The right scheduled gap is exactly
\[
 \mathbb E R_j-g(t_j^0)
   =\int_{(t_j^0+t_1^0)/2}^{t_j^0}2(1-\Phi(s/\sigma))\,ds
   \ge (t_j^0-t_1^0)/6 .
\]
This uses \(q(t_3^0)=1/6\) in the actual center. The true inverse-normal slope is at least \(5\sigma/2\), from \(\sup\varphi<2/5\). Thus the mean over the three scheduled pairs exceeds \(\alpha_R^0=\tfrac13\sum_j g(t_j^0)\) by at least \(5\sigma/144\). Explicitly the two positive gaps \(t_j^0-t_1^0\) for \(j=2,3\) sum to at least \(5\sigma/8\).

On the left, compare with the true full-pair contribution \(c_j+(g(A_j)+g(V_j^0))/2\) to \(\alpha_L^0\). By monotonicity and the 1-Lipschitz bound, the Jensen deficit
\[
 \tfrac12(g(A_j)+g(V_j^0))-g\big((A_j+V_j^0)/2\big)
\]
is at most \((A_j-V_j^0)/4\). Consequently the projected left selector has mean margin at least \((A_j-V_j^0)/4>9\sigma/80\) on each scheduled pair: \(A_3/\sigma>.95\) at actual mass \(5/6\), and \(V_j^0/\sigma<1/2\) by W's own bound. No left comparison uses the projected-row mean as a substitute for \(\alpha_L^0\).

For rounding, writing \(N=3\ell+r\) gives \(\sum_j|n_j-N/3|\le4/3\) for these balanced counts. Both collections of scheduled expected scores are nonnegative. They are bounded by \(2\sigma\) on the right and \(9\sigma/4\) on the left: \(g(0)<.8\sigma\), \(t_j,A_j<1.2\sigma\), \(0<V_j^0<.5\sigma\), and \(c_j<.25\sigma\). So each total expected-score discrepancy from exact proportions is bounded in absolute value by \(3\sigma\). In particular
\[
 \mathbb E\sum_l R_{j_l}(X_l)\ge N\alpha_R^0+(5N/144-3)\sigma,\qquad
 \mathbb E\sum_l L_{j_l}(Y_l)\ge N\alpha_L^0+(9N/80-3)\sigma.
\]

Use the two events, defined on separate actual physical ends,
\[
 E_R=\{\textstyle\sum_l R_{j_l}(X_l)\ge N(\alpha_R^0+\sigma/60)\},\qquad
 E_L=\{\textstyle\sum_l L_{j_l}(Y_l)\ge N(\alpha_L^0+\sigma/20)\}.
\]
Each summand is 1-Lipschitz in its scalar and the total is \(\sqrt N\)-Lipschitz for the product Euclidean scalar inputs. The standard Gaussian exponential concentration bound for such a function is \(\mathbb P(F-\mathbb E F\le-a)\le e^{-a^2/(2N\sigma^2)}\) (the Gaussian log-Sobolev inequality and Herbst applied to the product normal, or the usual Gaussian Lipschitz bound). For \(N\ge360\), the margins to these events' thresholds are at least \(N\sigma/120\) and \(N\sigma/20\), respectively. Thus their product has normalized primitive rank at least
\[
                  1-e^{-N/28800}-e^{-N/800}.                          \tag{1}
\]
The two primitive event objects are on disjoint factors; a union bound on their missing ranks gives the displayed lower. This concentration argument does not assume the actual companion attached to the chosen word is statistically independent of the right choice. The true left score of that **same** word is bounded below by the separate random function \(L_j(Y)\), which suffices.

Uniform original-word transport across the entire cube is strict. The chosen right score on any slot differs from its center value by at most \(6b\sigma\), and the actual right mean changes by at most \(6b\sigma\). On left, a chosen label1 on its actual tag is unchanged; label3 may lose at most \(387b\sigma\) on its actual companion, and the actual left mean changes by at most \((387/2)b\sigma\). These are W's original physical inverse-normal slope bounds and central-mass Lipschitz \(129\), not free shifts. Since \(12b<1/60\) and \((1161/2)b<1/20\), every center-selected actual word on \(E_R\boxtimes E_L\) passes **both** original tests for **every** reading, already at its own unlowered full-W means. A tolerance \(\eta_N\ge0\) only enlarges the actual window.

## 3. One common primitive section, at every ordinary prime and depth

The right branch choice at each slot is a cut at \(X=-(t_j^0+t_1^0)/2\) in its original \(S_1/S_3\) frame. Similarly the left choice is \(Y=-(A_j+V_j^0)/2\) in its own original frame and does not depend on the chosen right branch. Use these two finite product partitions of the physical ends. On each right cell \(R_j\) is the corresponding true original affine right score, so \(E_R\) restricted there is one same-frame summed upper cut. On each left cell \(L_j\) is an actual uncentered j-companion affine score of one fixed left label, even if the final chosen right tag is \(1-\); it is used only as a pointwise lower bound. Thus \(E_L\) there is also a genuine same-frame summed upper cut, in the separate physical left end. No test takes the expected score of a projected tag or recombines right and left admissions from unrelated words.

By [AP006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison), the original ordinary projectors for all those finite same-frame cuts split the partitions and commute with the retained right/left summed cuts. Using [AP5c](primitive-products-at-every-depth.md), take the disjoint product of a retained right cell and a retained left cell in the **one** original named word determined by their two branch lists. Each such source domain is primitive at every ordinary depth. Its inclusion into both actual sum cuts of that same word was proved by inequalities in the true frames (and is preserved by monotone primitive lifts); the two cuts are on separate physical supports, so the common product inclusion is simultaneous. This is not equality for newly intersected arbitrary modular kernels. At fixed finite \(N,p,h\) all equality boundaries are null, and no approximation has to be exchanged with a large \(N\) or depth limit.

Let \(J_N\) be the primitive split sum of the retained cells inside the fixed original projected scalar row. On each cell the selected original coefficient tensor projects to \(1\) under \((e_1^*\boxtimes e_1^*)^{\otimes N}\). Insert that actual original coefficient tensor on its cell, and sum these primitive graph maps on the divided carrier. This defines one ordinary section \(J_N\to\) original full coefficient carrier whose row projection is the identity on \(J_N\); its image is contained in the actual \(I_\theta\) for every reading. The same source cell, original word, and tensor map are used throughout; it is not just a different preimage of a common rank in each reading. In particular every requested actual projected image contains \(J_N\), as does the projection of the common unprojected image via these named lifts. This does not make the rest of the full output a section or determine the whole raw image. At each prime and ordinary depth \(h\) the normalized row deficiency is at most \(h(e^{-N/28800}+e^{-N/800})\). No uncapped index assertion follows if there is nonzero generic missing rank.

## 4. Limits: exponential omission and optional full-profile frequencies

The row result is not exact full coverage. In the true opposite right frame take the fixed band
\[
 X\in[-(t_1^0+t_3^0)/2-\sigma/20,\;-(t_1^0+t_3^0)/2+\sigma/20].
\]
Its normal mass \(p_*>0\) is independent of \(N\) and of the reading. On that band every original right name surviving this row projection has score at most \((t_3^0-t_1^0)/2+\sigma/20+6b\sigma<.34\sigma\), using \(.42<t_1^0/\sigma\) and \(t_3^0/\sigma<.98\). The actual right cutoff per slot is \(\ge g(0)-\sigma\eta_N>.78\sigma\) when \(\eta_N\le1/100\). On its \(N\)-fold primitive product no surviving right word passes, regardless of the left score or choices; everything is in the same actual right opposite frame, so the genuine interval projection kills their ordinary images. The projected row deficiency is thus at least \(p_*^N\), and its ordinary depth-\(h\) missing length at least \(h p_*^N\). This verifies exponential scale of the omission, not its sharp exponent and not a non-negligible density loss in the entire W carrier.

Optional **full original label-frequency** lower tests cannot be appended to this projected result. Original label \((2-,1)\) has supporting profile
\[
 \rho_{(2-,1)}^\theta=(1-a_2^\theta)(404/480)/6
                  \ge (1/4-b)(404/480)/6>1/30
\]
throughout W. It is literally killed by the original right \(e_1^*\) coefficient. If the full original frequency interval of radius \(\eta_N<1/30\) around this profile is imposed, every admissible word must contain a killed slot. The whole projected image is then zero, even if the two score tests are omitted. This is an obstruction for those actual centered lower-frequency requirements, not for unrelated frequency conventions. No price, norm, least-lift or full coefficient-row union comparison follows from (1).

## 5. Mixed right rows: exact pooled envelopes and a disjoint left event

Fix a single original length-\(N\) row pattern choosing either \(e_1^*\) or \(e_2^*\) on the right at each slot, and only \(e_1^*\) on the left. Write \(\rho\) for the deterministic fraction of right \(e_1^*\) slots. The target is one scalar row with its original physical right and left carriers. Lower bounds use the two original score tests without optional frequency trimming; the right containment remains true with extra trimming.

The original right columns are \(b_1=(1,2,0),e_1,b_2=(1,1,1),e_2,b_3=(1,0,3),e_3\) in order \(1+,1-,2+,2-,3+,3-\). Coefficient \(e_1^*\) keeps \(1+,1-,2+,3+\) with unit scalar, and \(e_2^*\) keeps \(1+,2+,2-\) with scalars \(2,1,1\). Both kill the original terminal \(S_2\) minus-name \(3-\). Left \(e_1^*\) keeps labels \(1,3,4\) with scalar 1 and kills \(2\), the left \(S_2\) name, for all original \(q_r\) tags. The algebraic factorization of the fixed tensor row projection through each original word's literal coefficient multiplication is exactly the same as in the [original pooled count calculation](pooled-two-score-counts-and-original-unit-fillers.md): killed coefficient words are removed before any compatible score analysis, and surviving physical factors remain unchanged. No \(S_2\) mark is replaced by \(S_3\).

All survivors are therefore in the same genuine opposite pair \(S_1,S_3\) on each physical support. Let \(X\) denote the true right \(S_1\) residual Gaussian in this paired frame, so \(S_3=-X\) there. On one right \(e_1^*\) slot the actual upper envelope of all surviving original right scores is
\[
 R_1(X)=\max(X+t_3,-X-t_1)=c+|X+d|,\qquad
 c=(t_3-t_1)/2,\quad d=(t_1+t_3)/2.
\]
It is always attained by the original \(3+\) or \(1-\) name, both unit. On an \(e_2^*\) slot the genuine envelope is
\[
 R_2(X)=\max(X+t_1,X+t_2,-X-t_2)=|X+t_2|,
\]
attained by the original \(2+\) or \(2-\) name, both unit. The nonunit right \(1+\) contribution is dominated; it is not removed by inverting 2.

For each reading \(\theta\) let \(G_\theta\) be the same-frame physical right event \(\sum_{s=1}^N R_{\varepsilon_s}^{\,\theta}(X_s)\ge N(\alpha_R^\theta-\sigma\eta_N)\), where the \(X_s\) are the original disjoint right slots. This is a union of genuine finite sign-selector cells with an actual original summed upper cut on each cell: partition each support by the pivot of its two original maximizing names. If several readings are requested, take the common refinement of their pivot splits, all in this same frame. The actual surviving right summed word scores are signed affine forms in that frame. By [AP006.14d §6](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison), the cuts and their complements split those cells by literal commuting primitive projectors at every depth; disjoint products are genuine. Every projected actual word is contained in \(G_\theta\) on the right. Conversely its unit maximizing selections show the right-only projected image is the literal ordinary \(G_\theta\) times the complete left carrier. This is a pooled-image containment/equality in one original row, not a sum of per-word rank upper bounds.

### A fixed simultaneous left selector

Let \(Y\) denote the true left \(S_1\) residual (independent of the right support). Choose label 1 if \(Y+A_3\ge -Y-\sigma/2\), otherwise label 3, using this same physical split on every tag and reading. Both actual coefficients are units under \(e_1^*\). Original left scores give the pointwise lower envelope
\[
 L_*(Y)=\max(Y+A_3,-Y-\sigma/2)
\]
for the selected label's actual score throughout the cube: on label 1 use \(A_j\ge A_3,c_j\ge0\), on label 3 use \(V_j^\theta<\sigma/2,c_j\ge0\). Thus the left selector itself *does not* depend on which original sign the right selector used. More generally the tag-adaptive maximum of labels 1,3 is no worse, but no conditional-independence assertion is needed.

Write \(g(a)=\mathbb E|X+a|\) for \(X\sim N(0,\sigma^2)\). The expectation of \(L_*\) is
\[
 m_*=(A_3-\sigma/2)/2+g((A_3+\sigma/2)/2).
\]
Since \(0\le g''(a)=2\phi(a/\sigma)/\sigma<.8/\sigma\) and \(A_3/\sigma\in(.95,1.2)\), compare with \([g(A_3)+g(\sigma/2)]/2\). The excess is larger than \((.225-.8\cdot .7^2/8)\sigma=.176\sigma\). In fact the two-endpoint Jensen gap is bounded by the maximum second derivative times the squared separation divided by 8. W's true \(\alpha_L^\theta\) is at most \([g(A_3)+g(\sigma/2)]/2+\sigma/15+.05\sigma\): the \(V_j\) do not exceed \(\sigma/2\), \(g\) is 1-Lipschitz, \(A_1-A_3<.1\sigma\) by the W upper quantile inverse slope, and the mean of the three \(c_j\) is at most \(2(A_1-A_3)/3\). Consequently
\[
 m_*-\sup_\theta\alpha_L^\theta> (89/1500)\sigma.
\]
Define the **one common primitive left event** \(L_N\) by \(\sum_s L_*(Y_s)\ge N\sup_\theta\alpha_L^\theta\); it is evaluated via the actual original selected left1/3 cells, not by changing the original cut. It passes both fixed choices' actual left score tests for every \(\theta\) with nonnegative \(\eta_N\). Independence of the genuine left slots and the uniform positive margin give \(r(L_N)\ge1-Ce^{-\kappa N}\). For example \(L_*(Y)\) has finite exponential moments on both signs, and for its centered negative use \(e^x\le1+x+\tfrac12x^2e^{|x|}\) to bound the moment generating function by \(1+O(t^2)\) for small \(t\), and then use Chernoff at a fixed small \(t>0\). Constants can be taken normalized by \(\sigma\). No independence of the *right choice and its tag-dependent left envelope* is required.

For each fixed \(\theta\), on \(G_\theta\boxtimes L_N\) take the literal right maximizing name and the stipulated left label per slot. They jointly pass both true score cuts with actual same-cell labels and have coefficient 1 on the prescribed projected row. The branch cells partition the product without creating new names; each selected output is itself the original primitive physical cell portion restricted by the actual affine score tests. Their sum recovers \(G_\theta\boxtimes L_N\) with ordinary reductions at each prime/depth. Thus, writing \(J_\theta\) for the actual projected two-score image,
\[
   G_\theta\boxtimes L_N\ \subseteq J_\theta\ \subseteq\
   G_\theta\boxtimes(\text{full left carrier}).
\]
For any finite family of separately projected \(J_\theta\), the ordinary intersection is bounded by the same two carriers with \(G_\theta\) replaced by \(G=\bigcap_\theta G_\theta\). The right intersection is a literal common-frame event before ordinary reduction. The right comparison laws for varying \(\theta\) use the SAME \(X_s\), not independent copies across readings. The ordinary length divided by \(h\) (for \(h\ge1\)) of this intersection, and its generic rank, lie between \(r(G)(1-Ce^{-\kappa N})\) and \(r(G)\), uniformly over requested arity and all \(p,h\). This is the meet of separately projected actual images; it does not interchange projection with the meet of the original full lattice images or claim same right words across readings.

## 6. Exact folded transition for one fixed mixed row

Put \(\beta_1=c+g(d),\ \beta_2=g(t_2)\). The right envelope sum has deterministic class counts \(N\rho\) and \(N(1-\rho)\) of the independent classes in §5. The primitive sandwich in §5 gives the exact normalized tail up to \(Ce^{-\kappa N}\), uniformly for every \(p,h\), every fixed pattern, and every W reading:
\[
 \left|\ell_{p,h}(J_\theta)/h-
 \Pr\{\textstyle\sum R_{\varepsilon_s}^\theta(X_s)\ge N(\alpha_R^\theta-\sigma\eta_N)\}\right|
 \le Ce^{-\kappa N}.
\]
The same holds replacing length divided by \(h\) with generic rank. Let
\[
 \rho_*(\theta)=\frac{\alpha_R^\theta-\beta_2}{\beta_1-\beta_2},\qquad
 \nu_{\rho,\theta}^2
     =\rho\,\operatorname{Var}|X+d|+(1-\rho)\operatorname{Var}|X+t_2|.
\]
This is **fixed-counts variance**; there is no between-class Bernoulli mixing term. Each variance is positive, as a nondegenerate Gaussian folded by a finite center is not almost surely constant. By compactness of the two center intervals and continuity, their normalized variances have a common positive lower bound; their centered third absolute moments are uniformly bounded. The independent non-identically distributed [Berry–Esseen inequality](https://doi.org/10.1090/S0002-9947-1941-0003498-3) therefore gives
\[
 \ell_{p,h}(J_\theta)/h=
 \Phi\!\left(\frac{\sqrt N\{(\rho-\rho_*(\theta))(\beta_1-\beta_2)+\sigma\eta_N\}}
                   {\nu_{\rho,\theta}}\right)+O(N^{-1/2}),
\]
uniformly over the cube, pattern, prime and depth, with the same formula generically. Equality at the threshold is immaterial for these continuous laws. Away from the actual shifted gate by a fixed normalized margin, the exact exponential-moment tail argument yields exponential filling or collapse instead of this weaker Berry–Esseen error.

### Certified nontrivial gate

Normal quantiles on the full W cube satisfy
\[
 .43<t_1/\sigma<.44,\qquad .66<t_2/\sigma<.68,\qquad .96<t_3/\sigma<.98.
\]
These strict brackets follow from integrated alternating Taylor polynomials with \(199/500<\phi(0)<399/1000\) (the two inequalities follow already from Archimedes' bounds \(223/71<\pi<22/7\)); rational replay below. Hence \(t_1+t_3-2t_2>.03\sigma\) and \(d-t_2>.015\sigma\). Convexity of \(g\) and \(g'(t_2)=2a_2-1>.49\) give
\[
  \alpha_R^\theta-\beta_2
   = \{g(t_1)+g(t_3)-2g(t_2)\}/3
   \ge (2/3)\{g(d)-g(t_2)\}>.0049\sigma .
\]
This proves the all-\(e_2^*\) projected collapse with unchanged actual right and left thresholds and all ordinary depths, for any asymptotically vanishing \(\eta_N\). At the other endpoint strict \(\beta_1>g(t_3)>\alpha_R^\theta\) follows pointwise by replacing \(-X-t_3\) in the usual absolute-value envelope by the larger \(-X-t_1\), strict on a positive-rank interval. More quantitatively \(.26\sigma<\beta_1-\beta_2<.32\sigma\), by \(d>t_2\), monotonicity and the 1-Lipschitz bound \(g(d)-g(t_2)\le d-t_2\). The quadratic upper bound \(g''<.8/\sigma\) at \(t_2\), with \(g'(t_2)<.501\), gives
\[
 \alpha_R^\theta-\beta_2
 \le \frac{.501\cdot .10+.4(.25^2+.32^2)}{3}\sigma.
\]
Thus \(3/200<\rho_*(\theta)<3/20\) uniformly. Patterns converging to fixed e1 fraction \(1/100\) collapse and those converging to \(1/6\) fill exponentially on their own projected rows when \(\eta_N\to0\). More generally the normal transition is around the *retained* gate \(\rho-\rho_*=-\sigma\eta_N/(\beta_1-\beta_2)\), not around the unshifted profile at tolerance \(\eta_N>0\). No number of these per-row results has been aggregated into a row-union theorem.

### Same original words on the safe positive side

For any prescribed pattern with \(\rho\ge1/6\), one can also use a **fixed center word per cell** throughout the cube. Use the center right maximizing choice from §5 and the universal left selector there. The center right envelope mean exceeds \(\alpha_R^0\) by more than
\((1/6-3/20)\cdot .26\sigma=13\sigma/3000\). The common center right event above \(N(\alpha_R^0+\sigma/500)\) therefore has missing rank at most \(\exp(-49N/18000000)\), by Gaussian Lipschitz concentration. After the same original tags are evaluated in another reading, the actual right shift and mean drift together are at most \(12b\sigma<\sigma/500\) per slot. The original left words already pass for every reading on the common \(L_N\). Both comparisons use fixed class counts, not a random mixture of row choices.

The resulting primitive product event, partitioned by its fixed center right and fixed left pivot cuts, has one original unit word per cell for every reading, as in §3. It gives a common near-full section of that one safe mixed row into the common original images. This result is stronger than a meet of separately projected images on that safe side, but it does not identify a same-word section at the sharp shifted crossover in §6 or aggregate any row-pattern union.

## Exact controls

The [two exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-w-projected-folded-transition/README.md) check the original unit and killed coefficients, analytic margins, deterministic count rounding, center-word transport and the mixed folded gate. Their finite scalar controls do not replace the true same-frame ordinary arguments.
