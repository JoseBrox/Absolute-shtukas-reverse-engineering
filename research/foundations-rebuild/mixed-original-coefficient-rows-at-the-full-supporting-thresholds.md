# Mixed original coefficient rows at the full supporting thresholds

The [first-row survival](support-survival-in-the-original-first-row-group.md) and [second-row collapse](support-collapse-in-the-original-second-row-group.md) results have different outcomes at the same original full-array score tests. Here the two original row choices are mixed across prescribed slots. An exact mean criterion governs generic rank away from its transition, and explicit bands can be certified without identifying the three-frame join that enters the mean. Ordinary prime loss has separate sufficient conditions; the nonzero depth profile at \(3\) comes from the unchanged original right section.

## 1. Window and row choices

Use the original six right directions, four left labels per direction, and the original \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order of the [compensated crossed-aperture square](supporting-windows-for-compensated-crossed-apertures.md). All its right scores and right thresholds are fixed. In particular this is not the example where the right middle aperture moves. In each of the four readings use its own true original full-array means \(\alpha_R,\alpha_{L,s}\). The bounds apply in particular to the crossed pair with \(A_2\) high and \(V\) at baseline, and \(A_2\) low and \(V\) moved. Here “high” and “low” mean \(a_{A_2}=406/480\) and \(404/480\), respectively, and the central movement in Gaussian mass is \((7,-2,-5)/4800\).

Fix a pattern \(b=(b_1,\ldots,b_N)\) with \(b_j\in\{1,2\}\) **before** choosing the input words. In slot \(j\) keep all original right coefficient rows and the original \(b_j\)-th left coefficient. Put \(N_1=\#\{j:b_j=1\}\), \(N_2=N-N_1\), \(\theta_N=N_1/N\), and \(M=3^N\), the rank of the full target of this one row pattern. In a reading \(s\) write \(L_{N,s}\) for the projected image of the original unpadded words passing both uncentered tests
\[
           Y_R\ge N(\alpha_R-\eta_N),\qquad Y_L\ge N(\alpha_{L,s}-\eta_N),
           \qquad \eta_N\to0,\quad\eta_N\ge2N^{-1/8}.
\]
Only these two score tests are imposed; in particular this is not a result with an added exact label count. The pattern is an original tensor row group, not a row choice depending on the word. No projected threshold is substituted. For an ordinary image \(L\) in that group write \(C_{p,h}(L)=hM-\operatorname{len}_{p,h}(L)\) for its ambient missing length at integer depth \(h\ge0\).

## 2. The projected laws come from the unbumped original flag

In each reading the generic strict summed flag is contained in the original full summed flag, which is contained in the flag with the two permitted bumps. The original band comparison identifies the last flag with the strict flag. Thus the **unbumped original** summed flag already equals the strict graded flag. Project this equality to either original left row.

Let \(U_r\) be the actual nominal positive domain of original right name \(r\). The right section on \(\bigoplus_r U_r\) is a generic isomorphism with the original bottom graph, and its right-name rank weights \(w_r=r(U_r)/3\) sum to one. Within a right name, disintegrate over the original right score in its one frame. Cutting that score into bands bounds the summed threshold on each band between two translates of the projected left flag. Taking primitive products on the disjoint ends and refining the bands gives the following normalized one-slot law: choose \(r\) with weight \(w_r\), take its actual right score on \(U_r\), and, independently conditional on \(r\), take the scalar output law of its projected strict left flag. Denote the latter law by \(Y_{a,r}\), with \(a=1,2\) the row. This is independence on the two disjoint physical supports for a chosen original name. There is no simultaneous scalar law for the three left frames, or assignment of a score to a receiving graph leaf.

In one companion let \(A,V\) be its upper and central physical apertures, \(c=A-U\) its original center, and write \(g(x)=\mathbb E|S+x|\) for \(S\sim N(0,\sigma^2)\). The full normalized left mean is \(f_r=c+\tfrac12(g(A)+g(V))\). In the first row label 2 vanishes, and the label-4 flag is contained in the stronger label-1 flag on the same \(S_1\) path. In the actual opposite \(S_1,S_3\) frame, the winning leaves of labels 1 and 3 are \(P_{(A+V)/2}\) and \(R_{(A+V)/2}\); they lie in their respective nominal strict domains. Hence the exact mean is
\[
             u_{1,r}:=\mathbb E Y_{1,r}=c+(A-V)/2+g((A+V)/2).
\]
In the second row label 1 vanishes. At centered height \(y\ge0\), the two original tails from labels 3 and 4 have total rank \(\Pr(|S+V|\ge y)\) in their opposite frame. The additional output rank of original label 2 is at most \(\Pr(S\ge A+y)\), regardless of the overlap with those two tails. Below its own center the projected strict flag fills. Therefore
\[
 c+g(V)\le u_{2,r}:=\mathbb E Y_{2,r}
             \le c+g(V)+\mathbb E(S-A)_+ .                    \tag{1}
\]
The lower bound just uses labels 3 and 4 on the complementary \(R_V,P_V\) cuts. The exact \(u_{2,r}\) is the mean of the mixed-frame output flag, not the mean of a maximum of hypothetical jointly distributed left scores.

Write \(\bar u_{a,s}=\sum_r w_r u_{a,r}\); the corresponding right mixture has mean \(\alpha_R\), and \(\sum_r w_r f_r=\alpha_{L,s}\). Put \(\mu_s(\theta)=\theta\bar u_{1,s}+(1-\theta)\bar u_{2,s}\). The left survival law has exponential moments near zero by the Gaussian bound on each original positive input tail and the fact that its strict flag fills at the bottom. The conditional right truncated scores have the same property.

## 3. Generic rank at the two original tests

For an upper estimate, the two original tests imply the original summed threshold \(N(\alpha_R+\alpha_{L,s}-2\eta_N)\). On the chosen row pattern, apply the [disjoint output convolution](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate) to the heterogeneous projected arrays with their original unbumped scores. The finite rectangle-grid argument applies to two distinct arrays on disjoint supports: image sums commute with the finite joins after projection and primitive products distribute over the joins. Iterate and refine the grids. The resulting projected law is a sum of independent, not necessarily identically distributed, copies of the one-slot mixtures above. With a uniform positive constant \(C\), if the bracket is positive this gives
\[
 \frac{r(L_{N,s})}{M}
 \le \exp\!\left(-C N[\alpha_{L,s}-\mu_s(\theta_N)-2\eta_N]^2\right).
                                                               \tag{2}
\]
This bound includes every original admitted offer.

For a lower estimate, use the whole nominal strict source list before projection and impose both genuine score tests. For any fixed original right word, its right retained domain is independent of the left label word. Thus the image of this part is the product of that common retained right domain and the projected scalar left output for the original left score cut. This uses disjoint product and distributivity on the actual source lists. The generic right isomorphism makes these images direct over distinct right words. Applying the scalar output convolution to the left list of each fixed right word, and summing the products of right and left ranks, identifies the rank fraction of this subimage with the probability that both tests pass under the independent slot mixtures. The projected image contains this subimage; no equality with the full admitted image or primitive basis for the three-frame join is required. Hence, if the second bracket is positive,
\[
 \frac{r(L_{N,s})}{M}
 \ge 1-\exp(-C N\eta_N^2)
       -\exp\!\left(-C N[\mu_s(\theta_N)-\alpha_{L,s}+\eta_N]^2\right).
                                                               \tag{3}
\]

The exact generic gate, away from equality, is
\[
          \theta_s^*=\frac{\alpha_{L,s}-\bar u_{2,s}}
                              {\bar u_{1,s}-\bar u_{2,s}} .
\]
Below it by a fixed margin the rank fraction is exponentially small, and above it by a fixed margin the rank fraction tends to one. At \(\theta_N=\theta_s^*+O(1/N)\) the original positive tolerance already gives survival by (3). These statements do not locate the transition throughout the \(O(\eta_N)\) band. In the collapsed phase the ambient missing length is \(hM(1-O(e^{-CN}))\); the rank-corrected defect \(h\,r(L_{N,s})-\operatorname{len}_{p,h}(L_{N,s})\) is at most \(h\,O(Me^{-CN})\).

For explicit bounds put
\[
 \delta_s=\sum_r w_r(u_{1,r}-f_r),\qquad
 d_s^-=\tfrac12\sum_r w_r(A-g(V)),\qquad
 d_s^+=\tfrac12\sum_r w_r(g(A)-g(V)).
\]
The first quantity is positive by the first-row surplus. The identity \(g(A)=A+2\mathbb E(S-A)_+\) and (1) give \(\alpha_{L,s}-\bar u_{2,s}\in[d_s^-,d_s^+]\). The two original signs in a right pair have combined weight \(1/3\), so all these mean differences are computed by three-pair averages. The exact rational replay below gives the following explicit bands in **all four** readings:
\[
\begin{array}{c|c|c}
\text{slot fraction}&\text{rank at the true thresholds}&\text{margin before tolerance}\\ \hline
 \theta_N\le1/5&\text{exponential collapse}&>\sigma/4000\\
 \theta_N\ge3/8&\text{rank }M(1-o(1))&>\sigma/250 .
\end{array}                                                     \tag{4}
\]
The survival row uses only the first-row winning pair and the second-row labels 3 and 4, so it has a literal selected source section. The middle scalar join is not evaluated by the replay, and (4) does not identify the exact generic gate numerically.

## 4. Separate sufficient unit gates at \(2\) and \(7\)

Fix \(p=2\) or \(7\). The original strict right section is an ordinary local isomorphism at \(p\); keep it. In first-row slots use the original unit pair 1 and 3. In second-row slots use the original labels 3 and 4 on \(R_V,P_V\) for right names with \(p\nmid q_r\). For a right name with \(p\mid q_r\), use instead original labels 2 and 3 on their opposite \(S_2,S_3\) winning leaves \(S_2\ge(A-V)/2\) and \(S_3\ge-(A-V)/2\). Both projected coefficients are 1 and their primitive leaves are complementary. These last leaves need not lie in the nominal strict left domains. They are original marked sources and are retained only when both full-array score tests pass.

The chosen second-row mean on a charged name is \(c-(A+V)/2+g((A-V)/2)\). The charged right ranks by pair are \((2/3,1/4,5/6)\) at \(2\) and \((1/3,3/4,1/6)\) at \(7\), divided by three for the row mixture. Weight the chosen left means by these ranks and the uncharged ranks. The exact intervals verify a fixed positive left surplus at \(p=2,\ \theta_N\ge7/10\) in all four readings. At \(7\), the sufficient bound is \(\theta_N\ge13/20\) in all four readings. The replay gives a margin \(>\sigma/200\) at both sufficient thresholds in all four corners, with an independent check at the two specified crossed endpoints.

Before the true cuts, these choices give one primitive \(p\)-unit section on the prescribed row group. The chosen right score law has its original mean \(\alpha_R\), while the chosen left law has the fixed surplus. The primitive source deletion from imposing both tests costs \(D_s=O(Me^{-C N\eta_N^2})\) ranks. Therefore the actual ambient cap is at most \(h D_s\) at that fixed prime, and the ordinary meet of two endpoints in the sufficient region has cap at most \(h(D_s+D_t)\). At \(h_N=\lceil N^{5/4}\rceil\) this is \(o(NM)\). These sufficient arithmetic gates are not the exact generic gate, are not asserted necessary, and do not select a single lift for all primes.

One can also keep the base survival section of §3 without changing its second-row choices. In that case the first-row slots are units at \(2,7\), and the chosen second-row slots have strict clocks \({\rm Bin}(N_2,7/18)\) at \(2\) and \({\rm Bin}(N_2,5/18)\) at \(7\), because the weighted central shifts cancel. The resulting binomial caps plus primitive deletion give weaker upper bounds in the literal survival band. They are not exact actual rates.

## 5. The common right clock at \(3\)

In the literal survival band \(\theta_N\ge3/8\) use the base selected pairs of §3. They fill the projected left row locally at \(3\) in both kinds of slot: the second-row pair has coefficients \(1,q_r\), and every \(q_r\) is a unit at \(3\). The original uncut right map has determinants \((-1,3,3,1)\) on its four physical bands, with the original terminal graph cleared by a unit integral target shear. No inverse at \(3\) is used. It has one exponent 1 on each physical unit of the two middle bands, whose total rank is \(1/6\) in a right row unit of dimension three. Consequently the selected uncut image \(S_N\), locally at \(3\), is the same in both readings: the original strict right tensor image with the full left factor. Exactly as in the [original first-row right clock](support-survival-in-the-original-first-row-group.md),
\[
        C^0_{3,h}:=C_{3,h}(S_N)
              =M\,\mathbb E\min(h,B_N),\qquad B_N\sim{\rm Bin}(N,1/18).
                                                               \tag{5}
\]
The actual ambient cap in the survival band is at most (5) plus \(hD_s\). In the common \(S_N\), imposing both primitive retained generic constraints gives the same upper bound for the ordinary meet, with \(D_s+D_t\). The estimate does not identify the actual cap with (5) at finite \(N\).

The actual lower estimate is right-only and works for any prescribed pattern, including outside the survival band. Dropping the left test places the actual image in the original right-only admitted image at \(N(\alpha_R-\eta_N)\), tensored with the full primitive left carrier. The original right score bump \(X\mapsto\max(X,0)\) leaves the generic right output flag unchanged. Widen the original strict right marks to \(X\ge-\delta\). Their raw image contains \(3\) times the full right target, and its exponent-one probability differs from \(1/18\) by \(O(\delta/\sigma)\), by depth-one contraction of the extra original strips. For fixed \(\xi,\delta>0\), more than \(k_N=\lceil N(\eta_N+\xi)/\delta\rceil\) original slots below \(-\delta\) put a piece in one bumped upper output tail of rank \(O(Me^{-C_\xi N})\). For the other pieces, multiplying by \(3\) once per exceptional slot puts their image in the widened strict product, using the original primitive slot products. Its ordinary colon subgroup at \(3^{k_N}\) has right clock \(({\rm Bin}(N,\mu_\delta)-k_N)_+\), where \(\mu_\delta\) is the widened exponent-one probability. Thus at every ordinary depth the cap is bounded below by
\[
 M\,\mathbb E\min\!\left(h,({\rm Bin}(N,\mu_\delta)-k_N)_+\right)
                       -O(hM e^{-C_\xi N}).                     \tag{6}
\]
This lower estimate applies also to the ordinary meet by containment. It is an estimate on the actual original right-only image, not a projected regrading or a test for outputs already reduced at the observed depth.

For example, one can take \(\xi=N^{-1/4}\) and \(\delta=\sqrt{\eta_N+N^{-1/4}}\), with constants depending on the fixed physical scale. The moment bound for the right output tail gives \(\exp(-C\sqrt N)\), the colon changes the clock by at most \(k_N\), and coupling the slot binomials costs at most \(CN\delta\). This yields the uniform lower bound
\[
 C_{3,h}(\mathrm{actual})\ge C^0_{3,h}
       -O\!\left(NM\sqrt{\eta_N+N^{-1/4}}+hM e^{-C\sqrt N}\right).
                                                               \tag{7}
\]
The fixed-width version of (6), choosing \(\delta\) small and then \(\xi/\delta\) small, also gives exponentially small absolute projected ordinary length \(O(hM e^{-C_\epsilon N})\) for \(1\le h\le(1/18-\epsilon)N\), at every fixed \(0<\epsilon<1/18\).

Combining the lower bound with the literal survival section gives, for either endpoint or their ordinary meet in the safe band,
\[
      \frac{C_{3,h}}{NM}\longrightarrow\min(\lambda,1/18)
       \quad\text{if } h/N\to\lambda<\infty,\qquad
      \frac{C_{3,h_N}}{NM}\longrightarrow 1/18 .
\]
The lower estimates hold even where the rank collapses, but a matching upper is not asserted throughout the exact generic survival region. Small subcritical raw length can coexist with either very low or near-full generic rank.

## 6. Scope and replay

All statements concern one prescribed original row pattern and the original score-only, unpadded windows. They do not compare a union as though it had the same \(3^N\) rows, assemble an inequality for a coefficient Gram, assert a physical graph-lift norm, or switch either of the original full-array thresholds. The ordinary meet is taken after separate generation; no intersection is moved through modular reduction.

The [standalone exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/mixed-original-row-gates) certifies the numerical bands by rational Gaussian intervals. Its two checks bracket the quantiles, absolute means and the missing lower and upper scalar offers using alternating series and Machin's formula. They certify all-four-corner bounds and independently check the same sufficient \(7\)-gate at the two crossed endpoints. The exact generic mean of the three-frame second-row join is not part of this numerical replay.
