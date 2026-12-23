# Square-root ordinary comparison on the original compensated cube

On the full original three-parameter cube, the ordinary strict meet costs at most \(O_p(6^N\sqrt N)\) beyond an individual strict reading, at each of \(2,3,7\), independently of the size of the finite family. The proof uses the actual primitive graph between two original source spaces, a centered length law within each ordinary component, and an ordinary intersection at each level of a parameter tree. It needs no basis adapted to all target images.

The input is the full-row family in [ordinary clocks on a nonfactorized prime aperture](ordinary-clocks-on-a-nonfactorized-prime-aperture.md). The improvement applies as an upper bound to the actual two-score ambient defect and to the error under its unchanged coefficient Gram. It does not give a matching square-root lower bound for actual windows or a square-root bound measured inside an actual endpoint.

## 1. Statement

Set \(m=6\), \(M=m^N\), and use the original compensated cube \(x,u,z\in[-1/48000,1/48000]\), with its compensated \(v_1,v_2,v_3\), original \(q=(2,3,7,2,3,7)\), and its own companion scores on each right pair. For each reading \(\theta\), let \(S_\theta=L_\theta^{[N]}\) be its actual uncut strict ordinary tensor image on the full marked target \(X_N\). For any finite family of requested readings, of unrestricted size and allowed to depend on \(N\), let \(K=\bigcap_\theta S_\theta\) be the ordinary meet. For \(p=2,3,7\) write
\[
 a=a_p=1,2,1,\qquad
 \mu_p=11/108,\ 5/27,\ 11/108
\]
respectively. Then
\[
  NM\mu_p\ \le\ \ell_p(X_N/K)\ \le\ NM\mu_p+O_p(M\sqrt N).       \tag{1}
\]
The same upper holds for the meet of the original terminal source envelopes at mesh \(1/N\), which lies in all requested strict readings and contains \(p^{2aN}X_N\). Inside any requested strict anchor the ordinary extra loss is \(O_p(M\sqrt N)\), and clipping can only reduce it. Bound (1) is uniform in requested arity and the actual parameter choices. At other primes the strict images are full. The [original middle-only pair](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#3-strict-finite-and-late-depth-benchmarks) has order \(M\sqrt N\) **strict** lower excess at 3; that prior result shows sharp order in this same full family, not a new lower result for actual windows.

For the actual original two-score windows \(I_\theta\), meet \(J=\bigcap_\theta I_\theta\), use the cube's own true means, original unpadded paths, and its tolerance \(\eta_N\) (normalized by the fixed scale). With the same valid optional original interval frequency constraints, there is \(D_N=O(N^3 M e^{-cN\eta_N^2})\) such that at every ordinary depth
\[
 C_{p,h}(J)
 \le \min(hM,NM\mu_p+O_p(M\sqrt N)+hD_N),\qquad r(J)\ge M-D_N .  \tag{2}
\]
Here \(C_{p,h}\) is the missing ambient length at depth \(h\) and \(r(J)\) is the generic rank. The true marginal lower rate still comes from the cube's [independent two-score widening and ordinary colon](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#5-the-actual-lower-bound-uses-both-original-score-tests). No square-root estimate for that lower error or for the intrinsic cost inside an actual anchor is claimed. Section 6 gives the coefficient-price consequence.

## 2. Component length facts and a deterministic center check

Use the [primitive product and component-length construction, §§2–5](primitive-products-at-every-depth.md#2-at-a-single-local-functional) for a joint countable diagram, retaining the chosen ordinary prime, the original finite families and auxiliary graph/image/floor tests, their disjoint copies, and all powers needed to test an individual marginal. Its common component is denoted by \(\omega\). The lengths \(w^\omega_n\) have exactly the stated averaged values and behave as finite-window lengths for the diagram. In particular modularity, ambient scalar shifts, reduction-floor rules, and rank-nullity for the indicated ordinary integer matrix tests hold componentwise. To see the precise extra bookkeeping, carry the graph for each such finite test, its horizontal meet and join, and the length coordinates into the joint law of AP-007.5c §3. The full rational matrix rules at its stages are samplewise (there and in the [physical complementary-row proof](complementary-rows-on-the-physical-labels.md)); the [ordinary graph-with-floor argument](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md) gives rank-nullity by the graph shear. This is not a samplewise prime-height inequality. These linear identities of length coordinates and the nonnegative universal inequalities survive the joint weak limit. Identities/inclusions that become exact only in the native ordinary geometry can be transported through their nonnegative finite-level distance or inclusion defect, whose averaged value is zero. This argument also applies to the compatible pure constraints by the metric continuity and summable-difference prescription of AP-007.5c §3. It does not impose a new samplewise determinant or Hilbert inequality.

The primitive reduction lengths are deterministic at the actual rank by AP-007.5c §4. For an image \(H\subset D\) in a rank-\(m\) primitive source, containing \(p^bD\), that theorem gives a finite part of mass \(m\) of the component depth measure. It is supported in \([0,b]\): past depth \(b\) the image in \(D\) is the pullback of its own depth-\(b\) image, so \(w_n^\omega(H)-w_b^\omega(H)=(n-b)m\). By the determining floor functions this forces saturation of the component cap at \(b\), not merely a bound on its averaged first moment. Thus for the normalized component law \(Z_\omega\) of its finite depths,
\[
 w_n^\omega(H)=m\,\mathbb E_\omega(n-Z_\omega)_+,\qquad
 \ell_\omega((p^kD+H)/H)=m\,\mathbb E_\omega(Z_\omega-k)_+.         \tag{3}
\]
Here \(\mathbb E_\omega\) means expectation inside a specified component, not across components. The second formula follows at \(n\ge b,k\) by quotienting \(H+p^kD\) by its floor \(p^kD\), whose component length is \((n-k)m\); its image at depth \(k\) is \(H_k\). All comparisons in (3) are inside the actual \(D\); \(p^kD=p^kO_p^{24}\cap D\) when the source is embedded primitively into the corresponding original ambient rows. The formal support argument is identical when \(D=X\) is the full target.

For a tensor product of images of maps on primitive original graphs, use AP-007.5c §3 (6)–(7) and §5 (11): the conditional image law of a disjoint primitive product is convolution of the two conditional image laws, clipped at the tested depth. The comparison error is (6) minus (7) for the primitive inputs and hence zero in each component by their endpoint measures. Retaining the added output floors gives the determining functions \((s-z)_+\) at rational \(s\) in the same component. This identifies the conditional output law, not just its integrated length. For iteration at fixed power, replace each previous internal volume product by its primitive-product cylinder: the comparison error from (6) minus (7) is zero in the limit, and the next step preserves this equality by the [separate distance isometry](convolution-for-arbitrary-linear-systems.md) followed by floor contraction. The next cylinder comparison again has primitive inputs; terms containing a floor factor remain in the output floor. Thus the capped convolution can be iterated in the one component diagram. Renamed disjoint slots have the same component measures, so this is conditionally iid for repeated copies of one map; the average is **outside** the expectation of the convolution. We neither assert unconditional iid for arbitrary arithmetic diagrams nor apply this to products of arbitrary nonprimitive intersections.

The original cube's own one-slot image has a deterministic mean \(\mu_p\) even in this larger auxiliary component diagram. One proof is its known primitive one-reading coefficient blocks, whose deterministic component lengths can be transported through the ordinary graph isomorphisms. A second proof uses the [already verified all-power strict cap](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#2-own-strict-arithmetic-at-all-three-primes): let \(b_\omega\in[0,a]\) be the conditional mean of its actual one-slot image. The exact one-slot index gives \(\mathbb E[b_\omega]=\mu_p\), where the outer expectation averages components. The conditional primitive-image product law and the law of large numbers give
\[
 \lim_{n\to\infty}\frac{C_{p,\lfloor n\mu_p\rfloor}(L_\theta^{[n]})}{nm^n}
       =\mathbb E[\min(\mu_p,b_\omega)].
\]
But that own deterministic iid cap gives \(\mu_p\) for the same limit. Hence \(\min(\mu_p,b_\omega)=\mu_p\) almost surely and \(\mathbb E b_\omega=\mu_p\) imply \(b_\omega=\mu_p\) almost surely. This uses all powers of that **one** reading and may be checked for each of the finitely many readings in the diagram. Equal averaged single-slot means by themselves would not imply component centering.

## 3. The relative edge tail in its original source

Write \(D_P,D_C\) for parent and child strict named primitive source lists in one slot, and \(F_P,F_C\) for their original integer maps (the same fixed original columns restricted to their respective actual domains). Each original map is ordinarily injective with image \(L_P,L_C\), and \(p^aX\) is contained in both. On these original source spaces use the primitive graph
\[
 \Gamma=\{(x,y)\in D_C\oplus D_P:F_Py=p^aF_Cx\}.
\]
It is the primitive lift of its corresponding rational graph (intersection of pure source lifts with the rational kernel). Its \(x\)-projection is an ordinary isomorphism: for each \(x\) the conductor gives a unique **whole** preimage \(y\in D_P\), by ordinary injectivity of \(F_P\). This is not a \(p\)-unit target inverse; in particular the preimage includes the original terminal \(Q\)-graph's earlier spill. Put \(H=\pi_y\Gamma\subset D_P\). It contains \(p^{2a}D_P\), since \(p^{2a}L_P\subset p^aL_C\). Thus its normalized finite depth law \(Z_\omega\) has support in \([0,2a]\).

At fixed depth \(n=2a\) the preimage of \((p^a L_C)_n\) under \(F_P:(D_P)_n\to(L_P)_n\) is exactly \(H_n\). Indeed any lift of a residue in that preimage differs in output from \(p^aL_C\) by an element of \(p^nX\subset p^aL_C\), so the condition is the ordinary condition upstairs, not a re-solved kernel commuting with reduction. In particular the finite kernel of this map is inside \(H_n\). Subtracting rank-nullity for the two named restrictions gives, componentwise,
\[
 w_n^\omega(D_P)-w_n^\omega(H)
 =w_n^\omega(L_P)-w_n^\omega(p^aL_C)=am.                         \tag{4}
\]
The last equality uses the scalar shift by \(a\), the common deterministic own component mean \(\mu_p\) in §2, and the upper depth bound \(a\) on both own laws. Hence \(\mathbb E_\omega Z_\omega=a\) almost surely.

If this edge lies in a parameter cell of diameter \(w\), split the **parent's literal source** \(D_P=G\oplus B\) using the common original domains of both ends. Write \(\beta=r(B)/m\le66w\), as verified by the [original whole-cell width bound](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#4-arity-independent-strict-source-envelopes-and-true-retained-cuts). The good \(G\) lifts unchanged into the child's original named list, so
\[
                  p^a G\oplus p^{2a}B\subset H.
\]
No projection onto the receiving \(R\)-band is substituted for the actual terminal \(Q\)-band. Compare the quotient of \(H+p^aD_P\) by \(H\) with the quotient of \(p^aD_P\) by that literal lower source. Contraction (component finite-window modularity) and primitive scalar lengths give \(m\,\mathbb E_\omega (Z_\omega-a)_+\le a\,r(B)\). Together with (4),
\[
 \xi=Z_\omega-a\in[-a,a],\qquad
 \mathbb E_\omega\xi=0,\qquad
 \mathbb E_\omega\xi^2\le a\mathbb E_\omega|\xi|
                    \le 2a^2\beta.                              \tag{5}
\]
This is a variance bound without a simultaneous basis or even a claim of integer conditional relative atoms.

The tensor graph \(\Gamma^{[N]}\) is primitive by the disjoint product rule. Its projection to \(D_C^{[N]}\) is ordinarily an isomorphism: the generic projection is an isomorphism and its ordinary defect is zero by iterating the \(I_p\) product identity of AP-007.5c (3) on the projection of the primitive graph. On the tensor graph the identity is
\[
   F_P^{[N]}y=p^{aN}F_C^{[N]}x
\]
with exponent **\(aN\)**, not \(a\). Hence its other projection has exactly the ordinary domain \(H_N=(F_P^{[N]})^{-1}(p^{aN}S_C)\) inside \(D_P^{[N]}\), by the full first projection and ordinary injectivity of \(F_P^{[N]}\). For integer \(k\ge0\), multiplication by \(p^{aN}\) and this map identify the desired quotient with the floor quotient against \(H_N\):
\[
\begin{aligned}
 \ell_p\!\left(p^kS_P/(p^kS_P\cap S_C)\right)
 &= \ell_p\!\left(p^{aN+k}D_P^{[N]}/(p^{aN+k}D_P^{[N]}\cap H_N)\right)\\
 &= M\,\mathbb E\mathbb E_\omega\big(\textstyle\sum_{i=1}^N \xi_i-k\big)_+ .
\end{aligned}\tag{6}
\]
Equation (3) and the component convolution of the **primitive graph projection** prove the last equality. The tensor is taken before the intersection, not computed by intersecting the input reduction cylinders.

At a terminal edge, keep the genuine cell lower image \(E_C=F_c(G_c\oplus126B_c)^{[N]}\) (notation: take the image in one slot, then its genuine product). Its relative law against the own representative is exactly \(a\,{\rm Bin}(N,\beta_c)\) in the representative's original source charts, since 126 is a local unit times \(p^a\). This edge has mean \(aN\beta_c\); it needs no centering and is charged just once per path. The envelope contains the whole earlier spill and lies in all cell readings through the original conductor-graph transport. Its ordinary conductor may be \(p^{2aN}\); treating it as a new original reading with conductor \(p^{aN}\) is unnecessary.

## 4. Primal chaining, with no ordinary dual or shared adapted basis

Use dyadic cells of the fixed three-dimensional cube to \(L=O(\log(N+1))\) levels so the final width is at most \(1/N\) and is comparable to it. Choose one genuine requested representative per occupied cell, and a requested anchor for the root. Give each child its parent cell's representative; attach the above terminal envelope as one additional child for each terminal cell. The parent-child number at level \(j\) is \(O(8^j)\), irrespective of requested arity. Their source bad fractions are \(\beta_j\le C2^{-j}\) (bounded by one if needed); at the final level \(\beta_L=O(1/N)\). These statements use the single common good original source for the whole cell, not a bound from merely pairwise small target quotients.

For each level choose \(s_j=A(j+1)\), with \(A>\log 8+1\), and integer shift
\[
 k_j=\left\lceil C a\big(\sqrt{N\beta_j s_j}+s_j\big)
           +\mathbf1_{\rm terminal}aN\beta_L\right\rceil .
\]
Bernstein conditionally on \(\omega\) in (5) gives a tail \(e^{-s}\) above \(Ca(\sqrt{N\beta_j s}+s)\); the terminal centered binomial obeys the same bound after paying its mean. Constants are uniform in \(\omega\). Integrated tail above \(s_j\) bounds each quotient in (6) by \(CaM(\sqrt{N\beta_j}+1)e^{-s_j}\). This follows by integrating the derivative of the Bernstein threshold for \(s\ge s_j\ge1\), not by multiplying a union probability by the full depth. Summing over levels gives \(\sum_j k_j=O(a\sqrt N)\) by \(\sum_j\sqrt{(j+1)2^{-j}}<\infty\), \(N\beta_L=O(1)\), and \(O(\log^2(N+1))=O(\sqrt N)\). The sum of all quotient residuals is \(O(aM\sqrt N)\).

The ordinary telescope is primal. Start with \(Q_0=S_{\rm root}\) and recursively set
\[
 Q_j=p^{k_j}Q_{j-1}\cap\bigcap_{\text{level } j} S_{\rm child},
\]
where the last child images are the terminal envelopes. Multiplication costs \(k_j M\), since \(Q_{j-1}\) has full rank and finite colength; it can also be seen by subtracting the finite-colength identities for \(p^{k_j}Q_{j-1}\subset p^{k_j}X_N\). In the rest of the step, the loss injects into a sum of the actual edge quotients (6): \(p^{k_j}Q_{j-1}\subset p^{k_j}S_{\rm parent}\) for each child, and the diagonal membership map has exactly the displayed intersection kernel. All these are ordinary subgroups before reduction. At the final level \(Q_j\) lies in the meet \(K_*\) of the genuine terminal envelopes, so \(K_*\) has colength at most that of the root plus \(\sum k_jM+O_p(M\sqrt N)\). The strict meet \(K\) contains \(K_*\). Each strict individual colength is \(NM\mu_p\), while \(K_*\) contains \(p^{2aN}X_N\). This proves (1) even with \(K_*\) as the upper comparison. If \(S_a\) is any requested strict anchor, \(K_*\subset S_a\) and the equal ordinary colength subtraction gives \(\ell_p(S_a/K_*)=O_p(M\sqrt N)\). The difference of their ambient clipped costs cannot exceed this ordinary length.

The sufficient inputs are: (i) bounded ordinary conductor and full injective original strict source maps in the AP-007.5c component setting; (ii) equal own component means, for instance certified by own all-power uncapped and centered cap laws as in §2; (iii) literal synchronized good source split with small rank loss for every whole cell, plus polynomial covers. The source split also provides the genuine terminal graph enclosure. On the full cube, not only middle-only pairs, these inputs are its verified \(\beta\le66w\), \(126\) conductor, and own ordinary laws. At 2,7 the strict law is elementary and at 3 it is the nonfactorized 0,1,2 law. This test neither assumes the separate [synchronized target-splitting hypothesis](ordinary-tensor-meets-from-synchronized-primitive-tubes.md#1-physical-data-and-synchronized-lower-images) nor attempts to diagonalize the earlier swapped-single original blocks. Equal averaged means with fluctuating **component** means, or just a small pairwise quotient without a whole-cell source enclosure, would not justify the argument.

## 5. True scored windows and scope of the upper bound

Keep the original two thresholds, original labels and unchanged unpadded word paths of the compensated cube. Its genuine \(1/N\) representative cover already bounds the same-word shifts and true means; tightening each representative's own total score thresholds by \(600\sigma\) and optional original interval frequency tolerance by \(32/N\) suffices for literal same-word containment throughout its cell. At each rep impose those tightened original tests on its own strict tensor source. The pure finite rank omission totals \(D_N=O(N^3M e^{-cN\eta_N^2})\) by the existing actual-window argument; the retained actual subimage is \(S_c\cap\Lambda_p V_c\), not its saturation in the ambient module. Since \(K_*\subset S_c\) for every genuine rep, imposing the pure constraint \(K_*\cap\Lambda_p(\bigcap_c V_c)\) yields a subgroup of the actual ordinary meet with additional length at most \(hD_N\) in depth \(h\) and codimension at most \(D_N\). This proves (2). In fact for each actual requested anchor its own strict cap \(C^0_{a,p,h}\) can replace \(NM\mu_p\) in the upper, since \(K_*\subset S_a\) and the ordinary quotient from \(S_a\) costs \(O_p(M\sqrt N)\).

The independent actual lower, using both of the same original score tests, gives the unchanged leading ambient finite-depth and late-depth rates. It is not recertified by the graph proof. In an actual anchor one must first pay its own outside-strict quotient by the **same reading's** strict image, for which the original argument proves \(o(NM)\) and not \(O(M\sqrt N)\), and only then our improved strict comparison and pure deletion. In particular the improved ambient upper above the common strict center implies neither an \(O(M\sqrt N)\) actual-anchor intrinsic bound nor a second-order actual lower. Different cells do not share one original word list; the overlap is taken between their already generated ordinary images. There is no projected-row or independently exact-padded assertion.

## 6. One inherited real coefficient Gram

Use the original signed \(C_N=B_0^{\otimes N}\), arbitrary common positive original whole-word weights \(z_W\), and the unchanged inherited \(G_N=C_N\mathrm{diag}(z_W) C_N^t\) of the [original priced comparison](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#6-the-same-inherited-coefficient-gram). That proof prices each original reading's own literal full strict signed squares; capacity \(7/5\) times each original physical weight is feasible and all \(\mu_p\) are the same. Therefore for a fixed finite prime set \(\mathcal P\),
\[
 \mathcal E_{p,h}=O_p(M\sqrt N)+hD_N,\qquad
 A_\theta=\sum_W d_W^\theta\log z_W .
\]
The resulting bound is
\[
 2\sum_p(\log p)C_{p,h}(J)+\max_\theta A_\theta+NM\log(7/5)
 \le \log\det G_N+2\sum_p(\log p)\mathcal E_{p,h},
\]
Both sums here are over \(\mathcal P\). The maximum is over complete original assignments, not each word separately. This is obtained by spending the ordinary comparison error in one inherited coefficient inequality. None of the auxiliary transition-graph coordinates is a choice of new metric, nor is an operator theorem on physical lifts asserted.

## 7. Corollary: the elementary five-parameter family

The same argument applies to the full-row [five-parameter family with a moving terminal aperture](ordinary-source-envelopes-with-a-moving-terminal-aperture.md). This is a different fixed original array, with \(q=(2,7,7,2,2,7)\). Its own ordinary maps are isomorphic to their raw images; the one-slot conductor is \(p\) at each of \(2,3,7\) (use \(42\) for the joint source envelope), and its verified all-power strict laws are \(\operatorname{Bin}(N,\mu_p)\) with
\[
       (\mu_2,\mu_3,\mu_7)=(7/36,1/18,5/36).
\]
In each whole parameter cell its original complementary right cuts and both original left pairs have the common source split. On a cell of sup-diameter \(w\), the rank of the bad part is bounded by the original width sum
\[
  2(2\operatorname{osc}s+\operatorname{osc}u)
       +\sum_j(\operatorname{osc}a_{A_j}+\operatorname{osc}v_j).
\]
The two moving upper masses are coordinates and the \(v_j\) are Lipschitz on the compact box, so the normalized bad fraction is \(O(w)\). This verifies the source hypothesis without dropping any terminal spill.

In the five-dimensional dyadic tree there are \(O(32^j)\) edges at level \(j\). Choose \(s_j=A(j+1)\) with \(A>\log 32+1\) and use the same summation. The strict ordinary meet and the genuine terminal-envelope comparison both have colength at most \(NM\mu_p+O_p(M\sqrt N)\); the envelopes contain \(p^{2N}X_N\). The [existing literal tightened deletions](ordinary-source-envelopes-with-a-moving-terminal-aperture.md#5-the-actual-unpadded-cover-and-one-original-price-gram) cost \(hD_N\), where here \(D_N=O(N^5M e^{-cN\eta_N^2})\). Thus the actual ambient upper has the same square-root strict remainder plus that deletion cost. There is no square-root lower or intrinsic actual-anchor assertion.

## 8. Exact checks and two distinct guards

The [exact replay packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/compensated-cube-source-chaining) includes a finite primitive model with the six original right vectors, the compensated \(q\)-fixture and nonzero earlier terminal spill in 18 physical coordinates. It checks 12 moving-terminal \(3\)-adic graph edges, two elementary companion edges, 72 ordinary relative cap and tensor-floor checks, and nine primal telescopes with true original source envelopes. In the disjoint small middle-block tensor checks the projection scaling is \(p^{aN}\).

The separate native guard uses an actual \(H_{23}\) sector at the center on a left strip between \(A_3\) and \(A_1\) where \(1-\) is \(3\)-paid and \(3+\) is free. The normalized physical width of the block is \((1/12)(1/60)>0\). Its original right columns are \(3e_1,e_2,b_3=e_1+3e_3\), with \(3e_1-3b_3=-9e_3\) in the integral basis \(b_3,e_2,e_3\). The exponents are \(0,0,2\). Two disjoint **ordinary** copies have exponent \(4\) on the doubly paid axis; at depth \(3\) it vanishes. Imposing the two freshly reduced factor cylinders would instead charge the maximum, \(2\), and retain one spurious digit. At depth \(3\) the total lengths of the normalized two-slot block are \(16\) and \(17\), respectively. This is a native guard against substituting fresh cylinder powers for ordinary products.

A separate logical check, not a datum of this cube, takes shared components with conditional relative increments always \(+1\) or always \(-1\), each with probability one half. The averaged increment is zero, but the positive part of the \(N\)-slot sum has mean \(N/2\). This guards against using the integrated mean in place of (4). The finite checks do not prove the component passage, simulate the Gaussian scores or supply a physical metric.
