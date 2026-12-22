# Transport between the left flags of a paired cut

**AP-007, paired cuts.** Opposite-end cuts can preserve the index of the positive quadrants without having equal companion flags. The relevant comparison is between a left flag and only those left flags that receive its negative right contribution. The receiving right cut can contribute a positive amount to the score. In the example below, that amount has an exact threshold, which is already visible in the original summed flag.

## The transport criterion

Use the separate physical right and left supports of [AP-007.11d §§5–6](two-sided-prime-volumes-and-the-ordered-estimate.md#5-the-two-geometries-on-a-word). Write the coefficient column indexed by \((r,i)\) as \(b_r\otimes c_{r,i}\), with score \(X_r+Y_{r,i}\). Here \(X_r\) is a score on the right, and \(Y_{r,i}\) is a score on the left. The \(b_r\) have \(m_R\) rows and the \(c_{r,i}\) have \(m_L\) rows. Set \(m=m_Rm_L\). Write \(V_r=\{X_r\ge0\}\), \(V_r(a)=\{X_r\ge a\}\) for \(a\ge0\), \(V_r^-=\{X_r<0\}\), and \(U_{r,i}=\{Y_{r,i}\ge0\}\). Assume no score has an atom at zero and the two maps
\[
 F_R:\bigoplus_r V_r\longrightarrow M_R^{m_R},\qquad
 F_{L,r}:\bigoplus_i U_{r,i}\longrightarrow M_L^{m_L}
\]
given by the indicated coefficient columns are isomorphisms in generic rank. This is a hypothesis about the named cuts, not about an independently chosen subspace of the same dimension. For \(t\in\mathbb R\), define
\[
 G_r(t)=\sum_i c_{r,i}\{Y_{r,i}\ge\max(0,t)\}.
\]
Thus \(G_r(t)\) is the whole generic left output for \(t\le0\). Let \(\pi_s\) be the \(s\)-th component of \(F_R^{-1}\), with values in \(V_s\). Define
\[
 K_{sr}=\pi_s(b_r V_r^-),\qquad
 \kappa_{sr}=\sup\{a\ge0:K_{sr}\subseteq V_s(a)\}\quad(K_{sr}\ne0).
\]
In the following criterion the upper-cut flags have their closed-threshold conventions: \(K_{sr}\subseteq V_s(\kappa_{sr})\), and \(\bigcap_{a>\kappa_{sr}}G_s(t-a)=G_s(t-\kappa_{sr})\), with rank-completed intersection understood. For the Gaussian scores and the positive constant used below, these conventions hold: continuous rank curves give the identities for Gaussians, and the sole jump of the constant score is retained at the threshold. A nonzero \(K_{sr}\) has finite \(\kappa_{sr}\) because the upper-tail ranks tend to zero.

Let \(F(t)\) be the output flag obtained by keeping both positive quadrants and the threshold \(X_r+Y_{r,i}\ge t\). Let \(A(t)\) be the original summed flag, and \(A_+(t)\) the flag obtained from the full marked list by replacing both scores by their positive parts. Then
\[
 A_+(t)=F(t)\text{ for all }t
 \quad\Longleftrightarrow\quad
 G_r(t)\subseteq G_s(t-\kappa_{sr})
       \quad\text{for all }t>0\text{ and }K_{sr}\ne0.                 \tag{1}
\]
In particular, \(A(t)=F(t)\) under (1), since \(F(t)\subseteq A(t)\subseteq A_+(t)\).

For the proof, the \(s\)-th component of \(F(t)\), in the right coordinates of \(F_R\), is
\[
 E_s(t)=\bigvee_{a\ge0}V_s(a)\boxtimes G_s(t-a).
\]
The joins are justified by rectangle grids on the separate original supports, as in [AP-007.24b §2](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate). For \(t>0\), the negative-right, positive-left part of label group \(r\) contributes exactly \(K_{sr}\boxtimes G_r(t)\) after projection to \(s\). If the right score is positive and the left score is negative, the right cut must be at least \(t\). Keeping that right cut, the full left output is already available from the positive left section on the same \(r\). Two negative scores cannot contribute for \(t>0\); for \(t\le0\) the section already fills the output. This proves sufficiency in (1). For necessity, quotient \(V_s\) by \(V_s(a)\) for any \(a>\kappa_{sr}\). The image of \(E_s(t)\) in this quotient lies in \((V_s/V_s(a))\boxtimes G_s(t-a)\). The image of \(K_{sr}\) is nonzero. The product rank rule then forces \(G_r(t)\subseteq G_s(t-a)\). Let \(a\) decrease to \(\kappa_{sr}\). More quantitatively, at any such \(a\) the same test gives
\[
 r(A_+(t))-r(F(t))\ \ge\
 r\!\left((K_{sr}+V_s(a))/V_s(a)\right)
 r\!\left((G_r(t)+G_s(t-a))/G_s(t-a)\right).                         \tag{2}
\]
Formula (1) is an exact criterion for this comparison with the positive-parts flag. It is not a necessary condition for the sharp mixed determinant inequality.

### The supporting profile

Under (1), suppose the marginal score laws have bounded densities near zero, or are constant away from zero. The geometric volume is jointly differentiable at the given scales and shifts. Its derivatives in the individual column shifts are
\[
 d_{r,i}=r(V_r)\,r(U_{r,i}).
\]
The derivatives in the two common scales, after division by \(m\), are the means of the right and left scores on the positive-quadrant section, weighted by these ranks. These statements use the fixed original section while varying the parameters.

Here are details at the boundary of (1). Vary the positive scales to \(\lambda_R,\lambda_L\) and put a shift \(\beta_{r,i}\) on each column. Write \(\epsilon=\max(|\lambda_R-1|,|\lambda_L-1|,\max|\beta_{r,i}|)\). The section volume is linear in these parameters because the positive-quadrant map is generically injective and onto. Let \(F_{\lambda,\beta}(t)\) denote its flag at the perturbed score, and \(A_{\lambda,\beta}(t)\) the full flag for the same parameters.

For a negative right score \(x\) and a nonnegative left threshold \(y\), a nonzero projected term on \(s\) can be replaced using right threshold \(\kappa_{sr}\) and left threshold \((y-\kappa_{sr})_+\). This follows from (1), including when \(y\le\kappa_{sr}\), because the positive left section then fills the output. Its new perturbed score is at least \(\lambda_Ly-|\lambda_R-\lambda_L|\kappa_{sr}-\epsilon\). The original score was at most \(\lambda_Ly+\lambda_Rx+\epsilon\). The potential loss is therefore \(O(\epsilon)\), uniformly over all thresholds since there are finitely many \(\kappa_{sr}\). If \(x<-C\epsilon\) for a sufficiently large fixed \(C\), there is no loss. The argument for a negative left score keeps the right threshold on the original \(r\) and uses the full positive left section for that \(r\). If both scores are negative, the total perturbed score is at most \(\epsilon\), and \(F_{\lambda,\beta}(t)\) is already full for \(t\le-\epsilon\). For \(t>-\epsilon\), either negative score of magnitude greater than \(C\epsilon\) forces the other score to be positive, so the preceding replacements apply.

Thus
\[
 F_{\lambda,\beta}(t)\subseteq A_{\lambda,\beta}(t)
 \subseteq (F_{\lambda,\beta}(t)+K_\epsilon)
                  \cap F_{\lambda,\beta}(t-C'\epsilon),
\]
where \(K_\epsilon\) is the sum of the images of the original near-zero score bands, with the other support unrestricted, and \(r(K_\epsilon)=O(\epsilon)\). Modularity bounds the rank excess by
\[
 r(K_\epsilon\cap F_{\lambda,\beta}(t-C'\epsilon))-
 r(K_\epsilon\cap F_{\lambda,\beta}(t)).
\]
Its integral is at most \(C'\epsilon r(K_\epsilon)\), by cancellation of the two translated tails. Hence the full volume differs from the linear section volume by \(O(\epsilon^2)\). This proves joint differentiability, including when a condition in (1) has equality. In [AP-007.24c §4](rectangular-cuts-at-one-supporting-direction.md#4-a-single-permutation-orbit-of-input-conditions) the normalized shift profile is \(d_{r,i}/m\).

### The arithmetic consequence

Assume in addition a full actual strict integral image \(I_0\) containing \(p^H\) times the complete ambient lattice at the prime under consideration. Let \(\delta_p\) be its uncapped index. Under (1), the limit \(\Delta_p\) in [AP-007.24c](rectangular-cuts-at-one-supporting-direction.md#1-statement) is exactly \(\delta_p\). This consequence follows from the positive-quadrant aperture argument, included here to make the dependencies explicit.

In \(N\) disjoint copies use the actual windows of AP-007.24c, with component tolerances \(\eta_N\) and depth \(n_N=\lceil N^{5/4}\rceil\). The strict section has the supporting means just computed, and its disjoint power gives the upper estimate: discard only the strict part failing either aperture; the missing rank is \(O(MN^{-1/2})\) for \(\eta_N\ge2N^{-1/8}\), \(M=m^N\), by the conditional score laws and independence of the separate slots. At depth \(n_N\) this rank costs at most \(O(n_NMN^{-1/2})=o(NM)\). All lengths come from the original primitive inputs.

For the converse, fix \(\tau>0\) and let \(I_\tau\supseteq I_0\) be the actual image when both one-slot cut levels are lowered to \(-\tau\). A word passing both apertures but having more than
\[
 u_N=\left\lceil(2N\eta_N+N^{3/4})/\tau\right\rceil
\]
slots where one score is below \(-\tau\) belongs to one exceptional upper cut for the sum of the positive parts, at level at least \(N\mu+N^{3/4}\). This is an inclusion on each original label in its own frame, hence also for the primitive reductions. The corresponding output rank is \(O(MN^{-1/2})\): (1) identifies the one-slot bumped output law with the section law; the disjoint geometric convolution in AP-007.24b §2 applies by rectangle grids and preserves that law. This bounds one exceptional output, not the sum of all exceptional input ranks.

Every other word lies in a sum of products with the widened original cuts in the good slots and at most \(u_N\) fully relaxed slots. Multiplying their image by \(p^{Hu_N}\) puts it in the **raw image of the tensor map from widened primitive domains**. To see the inclusion, replace one relaxed source slot at a time by actual witnesses for \(p^H\) times the ambient output. All other source factors in each term are primitive, which is exactly the product rule of [AP-007.5c §1](primitive-products-at-every-depth.md#1-statement). This argument does not identify a product of unsaturated finite images with a raw tensor-map image. The lost length is at most \(Hu_NM+O(n_NMN^{-1/2})=o(NM)\), since \(u_N=o(N)\) for fixed \(\tau\). The total index of the widened tensor map is \(Nm^{N-1}\delta_p(I_\tau)\) by AP-007.5c (3); its cap is eventually inactive because it contains \(p^{NH}\) times the ambient. Finally \(\delta_p(I_\tau)\to\delta_p(I_0)\), measured already at depth \(H\), because the added rank of the primitive Gaussian bands tends to zero. This proves the claimed equality and, by AP-007.24c §4, the orbit limit. This argument is for the prescribed full coefficient output. A uniform assertion after arbitrary varying row partitions needs a separate bound on the corresponding section and concentration errors; none is inferred here.

## A sharp coupled example on the original marks

On each support use the three signed score names \(S_1,S_2,S_3\) of [AP-007.20d §1](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), scaled equally. Each pair is opposite in its common frame. Their one-score laws are centered normal with the same variance. First record one left array, also used in a right quotient below:
\[
 C(q)=(e_1,e_2,e_1+e_2,e_1+qe_2),\qquad
 Y=(S_1+u,S_2-u,S_3-v,S_1+v),\qquad u>v>0,\quad q\in\mathbb Z\setminus\{0\}.
\]
Put \(P'=\{S_1\ge-v\}\), \(P=\{S_1\ge-u\}\), \(Q=\{S_2\ge u\}\), \(R=\{S_3\ge v\}\), \(R_0=\{S_3\ge u\}\), and \(H_0=P\cap R\). The opposite-score identities give primitive complementary pairs \(P'\oplus R=P\oplus Q=P\oplus R_0=M\). Consequently \(P=P'\oplus H_0\), \(R=H_0\oplus R_0\), and \(R_0\) is a graph over \(Q\) with values in \(P\), all with their named integral maps. In \(P',H_0,Q\) coordinates the strict map is triangular, with coefficient pairs \(14,13,23\), respectively. The two latter blocks are unimodular, and the first has Smith entries \(1,q\). The upper off-diagonal graph terms from \(Q\) are removed by an integral shear using its unimodular block. Thus the raw index is \(r(P')v_p(q)\), and \(p^{v_p(q)}\) annihilates its cokernel.

For a fixed \(u,v\) these rational left flags agree for all nonzero \(q\), since the columns with the repeated score name satisfy
\[
 c_4(q')=(1-q'/q)c_1+(q'/q)c_4(q),
 \qquad Y_1\ge Y_4.
\]
At every threshold the cut for column \(4\) lies in the cut for column \(1\), so this substitution and its inverse preserve the rational flag. They need not preserve its raw lattice at \(p\).

On the right use three coefficient rows and the five columns
\[
 e_1,\ e_2,\ e_3,\ e_2+e_3,\ e_1+e_2+q_R e_3
\]
with scores, respectively,
\[
 A,\quad S_1+u_R,\quad S_2-u_R,\quad S_3-v_R,\quad S_1+v_R,
 \qquad A>0,\quad u_R>v_R>0,\quad q_R\in\mathbb Z\setminus\{0\}.
\]
Call the constant label \(0\) and the other labels \(1,2,3,4\). Label \(0\) fills its right coefficient line at the positive threshold. Modulo that line the four outer labels give the strict array \(C(q_R)\) above, so the full right section is a generic isomorphism, and its raw index is the right quotient index. The off-diagonal \(e_1\) component of label \(4\) can be removed using the full label \(0\) when computing that index; the marked map itself is not a diagonal sum of coefficient columns. Labels \(1\) and \(4\) in the quotient have distinct coefficient directions, and in the original array the full set of outer columns spans all three coefficient rows.

At label \(0\) take the left array with \(u=u_T\); at all four outer labels take \(u=u_T+D\), where \(u_T>v>0\) and \(D>0\), keeping the same \(v\). The individual integers \(q\) may vary, even in valuation, across these five copies. The rational outer flags, denoted \(G_O\), still agree; write \(G_T\) for the terminal flag. Label \(0\) has no negative right part. Every arc into its right summand has \(\kappa=A\), and every arc between outer summands is covered by their common rational left flag. If \(A\ge D\), then
\[
 G_O(t)\subseteq G_T(t-A),\qquad t>0.
\]
For \(t\le A\) the target is full. For \(t>A\), compare both rational flags after choosing a common nonzero \(q\): each outer left score is at most its corresponding terminal left score plus \(D\). This proves (1).

The raw strict index of the full two-ended map is
\[
 \delta_p=m_L\,\delta_p(F_R)+\sum_r r(V_r)\,\delta_p(F_{L,r}).
\]
Indeed factor the map through \(\bigoplus_r V_r\boxtimes M_L^{m_L}\), first applying the left strict map separately on each \(r\) and then applying \(F_R\) on the right. Uncapped indices add for the generically invertible maps, and the primitive-factor products give the indicated weights. This is not a claim that the final raw image is a tensor product with one common left lattice. The composite annihilator exponent can be taken to be that for the right strict map plus the maximum of the left exponents. The supporting profile is paid by the real determinant: choose a random right basis consisting of label \(0\) plus the pair in one of the three quotient sectors, with probability the rank of the sector. For each chosen right label, independently choose its left sector pair with its ranks as probabilities. The resulting six original coefficient columns form a basis, with determinant \(\det(B^R_J)^{m_L}\prod_{r\in J}\det(C_{r,I_r})\). Averaging the individual Cauchy–Binet lower bounds at any positive column prices gives \(C_B(d)\ge2\sum_p\log p\,\delta_p\), with the exact probabilities \(d_{r,i}\) above. This also covers \(A=D\), with the joint differentiability already proved.

### Failure below the threshold in the original summed flag

Suppose \(A<D\) and choose \(0<\epsilon<D-A\). On the right, take the actual band \(K=\{-\epsilon<X_4<0\}\), of positive rank. By the named opposite pair it lies in \(R=\{S_3\ge v_R\}\). For \(h\in K\), represent the quotient image of \(b_4h\) by the strict quotient map. Its label-\(4\) coordinate \(h'\) lies in \(P'=\{S_1\ge-v_R\}\). The terminal projection of \(b_4h\) is \(h-h'\), because only the fourth outer column has an \(e_1\) component. No assertion that \(h'=0\) is needed: modulo \(P'\) this projection is \(h\), and \(R\cap P'=0\). Therefore the projected band \(K'\) has positive rank.

The original summed flag at \(t\), not merely its bumped version, contains the label-\(4\) right band applied to \(G_O(t+\epsilon)\). Its terminal projection thus contains \(K'\boxtimes G_O(t+\epsilon)\). The terminal strict flag at level \(t>A\) is instead \(M_R\boxtimes G_T(t-A)\). For sufficiently large \(t\),
\[
 r(G_O(t+\epsilon))>r(G_T(t-A)).
\]
Indeed each rank is the sum of the four marginal upper-tail probabilities, because these positive-threshold images lie inside a generic direct section. The largest effective shift on the outer side is \(u_T+D-\epsilon\), while that on the terminal side is \(u_T+A\). They have fixed equal Gaussian variance, so the ratio of the first largest tail to the second tends to infinity; it therefore eventually dominates even the sum of all four terminal tails. It follows that \(A(t)\) strictly contains \(F(t)\) for every sufficiently large \(t\). Their integrated geometric means differ strictly. The same choice \(D>0\) also shows that the unshifted rational containment \(G_O(t)\subseteq G_T(t)\) fails, even when \(A\ge D\): the positive right score is genuinely used.

The sharp threshold concerns this marked section argument. It does not show failure of the mixed determinant inequality below \(A=D\), and it does not supply estimates for unrestricted mixed presentations or for arbitrary projections of the coefficient output.
