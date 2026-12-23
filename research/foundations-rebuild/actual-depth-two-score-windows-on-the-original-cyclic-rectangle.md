# Actual depth-two score windows on the original cyclic rectangle

This is the actual-window version of the native depth-two rectangle in [the synchronized-tube comparison](ordinary-tensor-meets-from-synchronized-primitive-tubes.md). The coefficient parameter is \(q=3\) on **every original right name in every reading**. This is a fixed new native fixture, not a change of \(q\) within an earlier compensated comparison. Both original score tests matter: their right and left arithmetic clocks add, and the actual lower estimate uses both of them.

## 1. The original source rectangle and supporting scores

At common scale \(\sigma\), write \(a_x=\Phi(x/\sigma)\). Fix \(a_{t_1}=2/3,\ a_{t_3}=5/6\), vary the original middle right mass \(a_{t_2}\) in \([3/4,3/4+1/4800]\), vary the common upper left mass \(a_A\) in \([400/480,404/480]\), and fix \(a_V=2/3\). Keep the original three cyclic right plus columns, the three standard minus columns, and their original paths. The right scores are \(S_1+t_j\) on plus, \(S_3-t_j\) on minus 1 and 2, and \(S_2-t_3\) on minus 3. The two original \(R_3\)-graph sources, minus 1 and 2, still use their \(S_3\) scores before projection; minus 3 uses its literal \(Q_3\) piece.

Every right name in one reading has the same left companion and the four original coefficients \(e_1,e_2,e_1+e_2,e_1+3e_2\). Put \(U=A_{\min}\), \(c=A-U\). Its actual uncentered scores are
\[
             S_1+A+c,\qquad S_2-U,\qquad S_3-V+c,\qquad S_1+V+c.
\]
At its own center \(c\) the original strict list is \((P_A,Q_A,R_V,P_V)\). These are the literal left positive cuts, with top \(1,4\), middle \(1,3\), bottom \(2,3\) and the original bottom \(R_A\) graph over \(Q_A\). The left scores and coefficients are identical on every original right name within a reading; no companion delay is introduced when comparing right names.

The strict right section fills generically at zero and the strict left section at its own center. Consequently the original one-factor bumps \(X\mapsto X\vee0\) and \(Y\mapsto Y\vee c\) leave their generic output flags unchanged. Above the center the offers have not changed, while at or below it the strict original section already fills. Disjoint output convolution on the original supports then leaves the original summed flag unchanged. This uses the genuine factorization of this rectangle, not a simultaneous scalar representation of its original left paths.

The argument also gives the supporting derivatives with respect to the two positive scales and independent column shifts. If the shifts have supremum norm \(\varepsilon\), an off-section part more than \(2\varepsilon\) below its own scaled center gains at least \(2\varepsilon\) under the permitted bumps. The other parts lie in original named strips with total image rank \(O(\varepsilon)\), uniformly near the given scales. If \(F_\beta\) and \(G_\beta\) are the shifted strict and full flags, respectively, and \(E\) is the sum-image of those strips, this gives
\[
 F_\beta(t)\subseteq G_\beta(t)
      \subseteq (F_\beta(t)+E)\cap F_\beta(t-2\varepsilon).
\]
Modularity and integration bound the full-minus-strict integral by \(2\varepsilon r(E)=O(\varepsilon^2)\); the strict integral is affine on its fixed source section. Hence the original two scale means and the normalized label profile are
\[
 \begin{aligned}
 \alpha_R&=\tfrac13\sum_j g(t_j),&
 \alpha_L&=c+\tfrac12\big(g(A)+g(V)\big),\\
 \rho_{ri}&=\tfrac16 d_r^R(a_A,1-a_A,1-a_V,a_V)_i,
 &d^R_{j,+}&=a_{t_j},\qquad d^R_{j,-}=1-a_{t_j},
 \end{aligned}
\]
where \(g(x)=\mathbb E|S+x|\) at the common normal scale.

Let \(I_\beta\) be the actual ordinary image of the original unpadded words in reading \(\beta\) satisfying **both** original tests \(Y_R\ge N(\alpha_R-\eta_N)\) and \(Y_L\ge N(\alpha_L-\eta_N)\), with a common \(\eta_N\to0\), \(\eta_N\ge C_0N^{-1/8}\) at fixed positive \(C_0\). No exact source count is imposed. Work on the full original target \(X_N\) of rank \(M=6^N\) and write \(C_{p,h}(L)=hM-\operatorname{len}_{p,h}(L)\) for the ambient missing length of an ordinary image \(L\) at depth \(h\).

## 2. Two genuine strict clocks and a conductor of nine

The one-slot strict ordinary image is the disjoint product of the original right strict raw image and the common left strict raw image. This is distributivity of original image sums, since all right names have the same left coefficient columns, marks and domains. It remains true when both original positive cuts are widened by a fixed \(\delta>0\).

At \(3\) the right strict map has elementary exponents 0 and 1. Its genuine signed bands have determinants \((-1,3,3,1)\), with the original unit terminal graph shear. The exponent-one mass in the right row unit is \((a_{t_3}-a_{t_1})/3=1/18\). On the left the top pair \(e_1,e_1+3e_2\) contributes one exponent 1 on \(P_V\), and the other original primitive pieces are units. The exponent-one mass in the left row unit is \(a_V/2=1/3\). Thus the original one-slot product contains \(9\) times the full target, and its exponent is the sum of two independent Bernoulli factors. The exact strict tensor cap is
\[
 \begin{aligned}
 C^0_{3,h}
   &=M\,\mathbb E\min(h,B_R+B_L),\\
 B_R&\sim {\rm Bin}(N,1/18),\qquad B_L\sim {\rm Bin}(N,1/3)
                           \quad\text{independently}.
 \end{aligned}                                                   \tag{1}
\]
It is not a single Bernoulli clock of mean \(7/18\). On a genuine swept right atom times the top left block the signed Smith factors are \(1,1,3,3,3,9\), with capped lengths 4 and 5 at depths one and two. The [native depth-two replay](../../computations/primitive-tubes-and-ordinary-meets/verify-native-depth-two.py) checks this literal block. In particular a conductor of \(3\) cannot replace \(9\) in the full one-slot comparison.

Widening the original right cut to \(X\ge-\delta\) and left cut to \(Y\ge c-\delta\) leaves each one-factor image containing \(3\) times the corresponding full target. Each is still an elementary local image. Its change at depth one is bounded by the ranks of the original strips added before the map. The widened one-factor exponent probabilities satisfy
\[
 1/18-O(\delta/\sigma)\le\mu_R(\delta)\le1/18,\qquad
 1/3-O(\delta/\sigma)\le\mu_L(\delta)\le1/3.
\]
Thus the widened two-side tensor image has the sum of independent binomials with the two widened parameters. The \(9\) conductor still holds in each full slot. These are ordinary raw images of widened original sources, not newly solved congruences.

## 3. An actual lower bound using both original tests

An original word meeting both true tests has unbumped sum at least \(N(\alpha_R+\alpha_L-2\eta_N)\). Classify a slot as bad if its actual \(X<-\delta\) or its actual \(Y<c-\delta\). This classification takes place on the word's original two source supports. Each bad slot gains at least \(\delta\) under the original bumps. Hence any piece with more than
\[
                k_N=\left\lceil N(2\eta_N+\xi)/\delta\right\rceil
\]
bad slots lies in the single bumped upper output tail at \(N(\alpha_R+\alpha_L+\xi)\). The bumped summed flag is the original generic output flag by §1. The genuine one-slot score laws have uniform exponential moments, so disjoint output convolution gives rank \(O(M e^{-c_\xi N})\) for this exceptional image with fixed \(\xi>0\), and \(O(M e^{-cN\xi^2})\) for small \(\xi\). This is one aggregate upper-tail image, not a sum over all words.

On the other pieces, outside at most \(k_N\) original slots both widened tests hold. Multiply by **9 per bad slot**, using the conductor of the full widened one-slot image while keeping the other primitive source factors. The ordinary good image lies in the colon subgroup of the widened tensor image by \(3^{2k_N}\). This is an inclusion before reduction; it can also be tested at \(h+2k_N\) and then read at \(h\). Its elementary clock is
\[
                           (B_{R,\delta}+B_{L,\delta}-2k_N)_+ .
\]
Thus for the actual admitted image the ambient lower bound is
\[
 \begin{aligned}
 C_{3,h}(I_\beta)
    \ge{}&M\,\mathbb E\min\bigl(h,(B_{R,\delta}+B_{L,\delta}-2k_N)_+\bigr)\\
         &-O(hM e^{-c_\xi N}) .
 \end{aligned}                                                     \tag{2}
\]
The same bound holds for any actual ordinary meet contained in this endpoint. Neither original score test has been dropped, and the colon is not a fresh modular solve.

In normalized score units take \(\xi=N^{-1/4}\) and \(\delta=\sqrt{\eta_N+N^{-1/4}}\). Coupling each widened Bernoulli with its original counterpart, then using \(2k_N\) for the colon shift and the fact that clipping is 1-Lipschitz, bounds the loss from (1) in (2) by
\[
                   O\bigl(NM\sqrt{\eta_N+N^{-1/4}}\bigr)
                         +O(hM e^{-c\sqrt N}) .
\]
For a strict subcritical interval, instead choose a sufficiently small fixed \(\delta\), then a fixed \(\xi/\delta\) sufficiently small. The widened mean per slot is arbitrarily close to \(7/18\), and \(2k_N/N\) can be made arbitrarily small. For \(h\le(7/18-\epsilon)N\), Chernoff for the two bounded independent clocks then gives
\[
 \operatorname{len}_{3,h}(I_\beta)=O(hM e^{-c_\epsilon N})
                  \qquad(0<\epsilon<7/18).
\]
The same bound applies to the actual ordinary meet. This is small **visible ordinary length**, not small generic rank.

For the matching upper, impose both actual scores on the original strict tensor source. The deleted strict-source rank is \(O(M e^{-cN\eta_N^2})\) uniformly, by the true original truncated source laws and their exponential moments. The cut is primitive inside that source. Image contraction gives at most \(h\) times its omitted rank as extra ambient cost. Consequently the individual actual ambient cap divided by \(NM\) converges to \(\min(\lambda,7/18)\) when \(h/N\to\lambda<\infty\), and to \(7/18\) at \(h_N=\lceil N^{5/4}\rceil\). The actual generic rank is nearly full even in the subcritical depth range.

## 4. A common strict chart and the actual ordinary meet

Use a finite sample of actual right and upper left levels, including the requested anchor. On the right refine the genuine \(S_1,S_3\) middle bands at these \(t_2\) values. The shared terminal right graph shear is integral. On the swept atoms the two actual middle triples have the common integral basis \((e_1,e_2,e_2+e_3)\), with one common unit and a swap of the paid axis between the other two. Indeed both images contain \(3\) times the target, and their ordinary lattices are determined by the two residue conditions \(x_3=0\) and \(x_2=x_3\). No inverse at \(3\) is taken.

On the left use the [primitive upper-aperture chart](nested-left-aperture-chain.md) with \(V\) fixed. The native bands \(D_i=P_{A_i}\cap R_{A_{i-1}}\) and \(E_i=P_{A_i}\cap Q_{A_{i-1}}\) are genuine graph pairs. The graph over \(D_i\) has earlier components; the old paid-band projections of all these \(E_i\)'s are jointly primitive by projecting the literal \(Q_{A_{\min}}\) decomposition along \(R_V\) in the original opposite frame. In the common chart solve the upper unitriangular graph parameters \(\lambda_i\), and write \(z_i\) for their original paid-band partner and \(t_i=z_i-\lambda_i\). The old complement \(F\) is always charged; on each paired block a threshold swaps which of \(z_i,t_i\) is charged. The original terminal shear and earlier graph corrections are kept. These are exact ordinary coordinates, not only coordinates of reductions.

The two charts act on disjoint factors and hence give a genuine common ordinary tensor chart. Each component of a rank-random one-slot exponent has at most one jump and its two signs are fair conditional on the corresponding physical threshold cell. Across the disjoint slots the signs are conditionally independent. In the original quantile widths \(\delta_R=1/4800\), \(\delta_A=1/120\), the jump probabilities are at most \(\pi_R=2\delta_R/3\), \(\pi_L=\delta_A\). Sort each list of jumps separately, with ties broken independently of sign; reading only at tied blocks can only lower the bound. Applying the \(L^2\) maximal inequality and Jensen to each list gives
\[
                  E_N=2M\sqrt N\,(\sqrt{\pi_R}+\sqrt{\pi_L})
\]
as an upper bound on the ordinary uncapped strict extra above an anchor. The maximum over requested parameter pairs is bounded by the sum of the two one-coordinate maxima. Equal marginal means permit replacing the first-level reference with any strict anchor in expectation. Clipping is monotone and 1-Lipschitz, so this also bounds the extra ambient clipped cap. The argument tensors the factor maps first and only then takes the ordinary coordinatewise maximum. It is not a common basis assertion for general depth-two families.

For any requested finite family, mesh the two quantile variables into cells of sup-norm diameter at most \(1/N\), including a designated anchor as its cell's representative if desired. Choose one actual requested reading per nonempty cell. There are \(O(N^2)\) representatives regardless of the size of the family. Tighten each representative's own total score thresholds by \(24\sigma\). Inverse-normal slopes are bounded by \(6\) in normalized score units on these intervals, so the two word scores can vary by at most \(6\sigma\) and \(12\sigma\), respectively, inside a cell. The true two means vary by at most \(2\sigma/N\) and \(9\sigma/N\) by their actual formulas. Thus every tightened retained source is admitted in each untightened original window in its cell. No frequency rule or new projected threshold is used.

Let \(S_\gamma\) be the uncut strict image of a representative and \(T_\gamma\) its true tightened retained image. The tightening costs only \(O(1/N)\) in per-slot tolerance, so its original primitive source codimension is \(b_\gamma=O(Me^{-cN\eta_N^2})\). The retained image is a pure generic constraint inside its own strict image, since the strict source maps ordinarily isomorphically to its raw lattice. Set \(K=\bigcap_\gamma S_\gamma\) and \(T=\bigcap_\gamma T_\gamma\), before reduction. Imposing all the retained constraints inside \(K\) gives \(T\subseteq J\), where \(J\) is the actual ordinary meet of all requested readings. The quotient \(K/T\) is pure of rank at most
\[
                        D_N=\sum_\gamma b_\gamma
                               =O(N^2M e^{-cN\eta_N^2}).
\]
It costs at most \(hD_N\) in ordinary length. Combining with the strict comparison gives
\[
                           C_{3,h}(J)\le C^0_{3,h}+E_N+hD_N .
\]
Use any requested anchor in (2) for the lower bound. Thus the same ambient depth law holds for the actual meet: the limit is \(\min(\lambda,7/18)\) when \(h/N\to\lambda<\infty\), and \(7/18\) at \(h_N\). The exponential subcritical visible-length bound also holds for \(J\). Its generic codimension is at most \(D_N\), so the normalized rank-correct defect agrees at the usual depth. At a fixed prime other than \(3\), all the strict factors are local units; only the pure deletion charge remains.

The intrinsic extra inside an actual endpoint, at \(h_N\), is also \(o(NM)\). Make that endpoint a representative with strict image \(S_a\). Its actual image and \(S_a\) share the tightened retained section and have ambient caps agreeing to \(o(NM)\), by the matching leading estimates. The actual outside quotient by \(S_a\) is read ordinarily at \(h_N>2N\), since the strict conductor is \(3^{2N}\). Its length is \(o(NM)\). After intersecting with \(S_a\), intersect with strict \(K\) at the intrinsic cost at most \(E_N\), and then impose the remaining pure retained constraints at cost at most \(h_ND_N\). These are ordinary quotient estimates, not differences of two clipped ambient caps. There is no interchange of an ordinary intersection with reduction.

## 5. One inherited signed coefficient Gram

Use \(C_N=B_0^{\otimes N}\), the original full unpadded coefficient array of this fixed-\(q=3\) rectangle, and one arbitrary common positive word price list \(z_W\). Form \(G_N=C_N\operatorname{diag}(z_W)C_N^t\) in the inherited metric. Each representative uses its actual original signed sector squares, with their \(E\)- and \(D\)-leaves and terminal graphs. The original one-slot incidence of a paired label is at most
\[
                  (5/6)(404/480)=101/144
\]
by the actual right-name and left-label ranks. Thus sector capacity equal to its actual rank times \(144/101\) is feasible. Product capacities preserve feasibility because the original labels in a sector square are distinct. Refinement only splits those original primitive source occurrences.

The same \(G_N\) dominates the capacity-weighted signed sector Grams in each representative. Logdet Jensen pays the exact ordinary strict valuation \(NM(7/18)\log3\), that representative's assignment \(d_W^\gamma\) of the original words, and the slack \(NM\log(144/101)\). The strict arithmetic coordinate chart is not used to transform this Gram. Combining the actual ordinary estimates gives, for a fixed finite prime set \(\mathcal P\),
\[
\begin{aligned}
 &2\sum_{p\in\mathcal P}(\log p)\,C_{p,h}(J)
     +\max_\gamma\sum_W d_W^\gamma\log z_W
     +NM\log(144/101)\\
 &\quad\le \log\det G_N
    +2\mathbf1_{\{3\in\mathcal P\}}(\log3)E_N
    +2hD_N\sum_{p\in\mathcal P}\log p .
\end{aligned}
\]
The price term is a maximum of total original assignments, not a choice word by word. A single representative's total assignment can be used instead. The extra terms are \(o(NM)\) at \(h_N\), independently of the prices. No physical lift norm, metric reset, projected threshold, or same-word simultaneous admission of the entire rectangle is asserted.

## 6. Exact checks

The [exact two-clock replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/actual-depth-two-q3-rectangle) checks the rational clock weights, finite clipped and colon clock calculations, and the mesh and capacity constants. The [native depth-two matrix replay](../../computations/primitive-tubes-and-ordinary-meets/verify-native-depth-two.py) checks the literal right-times-top Smith factors, the moved upper graph and the signed relative spectrum. The actual two-score lower estimate and the primitive retained restrictions are the original source arguments above; neither replay substitutes a finite Gaussian fixture for them.
