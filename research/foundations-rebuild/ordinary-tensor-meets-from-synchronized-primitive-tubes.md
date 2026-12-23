# Ordinary tensor meets from synchronized primitive tubes

A finite family of original marked ordinary lattices can have a small strict tensor-meet debit without a common basis. Two inputs suffice for the estimate below: pairwise control from genuine primitive physical tubes, and an ordinary lower image for each entire terminal parameter ball. The second input does not follow from the first, even with polynomial covering numbers. This generalizes the [ordinary dual argument on the signed compensation box](ordinary-dual-chaining-on-the-signed-compensation-box.md#3-multiscale-ordinary-dual-sum). The result is arithmetic; supporting windows and an inherited coefficient-price comparison require additional hypotheses.

## 1. Physical data and synchronized lower images

Work over a DVR \(R\) with uniformizer \(\pi\), for example the ordinary \(p\)-local coefficient ring with \(\pi=p\). Let \(X\) be the original one-slot carrier of rank \(m\). For each finite diagram used in the argument assume a common genuine primitive physical refinement of the original carrier, including its auxiliary centers, envelopes and requested marks. On a piece \(U_\alpha^{r_\alpha}\), an ordinary image is given by its literal coefficient lattice in \(R^{r_\alpha}\), acting on the primitive factor \(U_\alpha\); ordinary lengths are weighted by \(r(U_\alpha)\). The refinement may vary with the finite diagram. Require the [disjoint primitive-product rule](primitive-products-at-every-depth.md#1-statement) for these original sources and compatible refinements. This is a hypothesis on marked images and actual primitive factors, not numerical approximations or added column names. No simultaneous adapted coefficient basis is assumed.

Let \((\Theta,d)\) be totally bounded of diameter at most one. For each \(\theta\in\Theta\), let \(L_\theta\) be its ordinary raw one-slot image and assume
\[
             \pi^aX\subseteq L_\theta\subseteq X,\qquad
             \ell(X/L_\theta)=m\mu                                      \tag{1}
\]
with fixed integer \(a\ge1\) and common normalized colength \(\mu\). Write \(n(w)\) for a covering number by radius-\(w\) balls with centers in \(\Theta\). The strict tensor image is the genuine \(N\)-fold product of the original source image; write its rank as \(M=m^N\).

A sufficient **synchronized tube** hypothesis is as follows. In each radius-\(w\) ball, the finite marked comparison has a common original primitive splitting \(X=G\oplus P\), with \(r(P)/m\le\tau(w)\). On \(G\) all readings have the very same ordinary lattice \(B\), and their images split as \(B\oplus B_\theta\) in this splitting. Here \(\tau(w)\to0\) as \(w\downarrow0\). The entire ball then admits the genuine lower image
\[
                             E=B\oplus \pi^aP .
\]
This construction must be part of the original coefficient-matrix family on the common refinement. It is not a saturated approximation.

The argument also applies with two separately verified hypotheses in place of that split: pairwise relative Smith exponents are supported on normalized mass \(O(\tau(w))\) for parameter distance at most \(w\), and each ball has an ordinary lower envelope \(E\) of the stated physical coefficient kind, with conductor \(\pi^a\), contained in every reading in the finite comparison. Its mean must be at most \(\mu+O(a\tau(w))\) and the relative support against its center's image must be \(O(\tau(w))\). These hypotheses must be proved on the original family, independently of the desired tensor-meet bound.

## 2. What a pair of primitive tubes supplies

On a common finite coefficient piece let \(L,L'\subset X\) be two full lattices with conductor \(\pi^a\). Apply ordinary Smith reduction to the inclusion \(\pi^aL'\subset L\), which contains \(\pi^{2a}L\). Dividing its elementary axes by \(\pi^a\) presents relative exponents in \([-a,a]\). Their sum is \(\ell(X/L')-\ell(X/L)\), by the two chains ending at \(\pi^aL'\). Thus the normalized rank-weighted relative variable \(\xi\) has mean zero for two originals and mean at most \(O(a\tau(w))\) for an edge from a ball center to its lower envelope. A split tube gives zero exponents outside the tube, and hence variance \(O(a^2\tau(w))\).

There is a weaker pairwise certificate. If \(P\) has rank \(r\) and the two **ordinary** images in \(X/P\) agree, then
\[
          L/(L\cap L')\ \hookrightarrow\ P/(P\cap L').
\]
Indeed, subtract a lift in \(L'\) of the same quotient coordinate. The module on the right, and any submodule of it over a DVR, has at most \(r\) generators. Thus at most \(r\) relative exponents are positive, and reversing the roles gives at most \(r\) negative ones. The total support is at most \(2r\). The factor two can occur: in rank two with \(P=Re_1\), the lattices \(\langle\pi e_1,e_2\rangle\) and \(\langle\pi e_1,e_2+e_1\rangle\) have relative exponents \((-1,1)\). This argument proves a **pair** estimate only. It does not construct an envelope for the whole ball.

Use the algebraic coefficient dual \(D=L^\#\) in the usual coordinate pairing on each finite physical coefficient piece. Its ordinary length is weighted by the primitive factor's rank; no duality on completed physical modules and no Hilbert norm on lifts is asserted. Finite-index biduality gives \((\bigcap_jL_j)^\#=\sum_jL_j^\#\). On a tensor edge with child dual \(D'\) and parent dual \(D\), the disjoint product rule in that **edge's** paired basis gives
\[
 \ell\!\left((D'+\pi^{-k}D)/\pi^{-k}D\right)
                    =M\,\mathbb E\left(\sum_{i=1}^{N}\xi_i-k\right)_+ .       \tag{2}
\]
The \(\xi_i\) are independent rank samples of the one-slot relative exponents. Different edges need not use the same coefficient basis.

## 3. Metric entropy and the ordinary dual sum

Take radius \(w_l=2^{-l}\) nets of \(n_l\) genuine centers, up to \(l=L\), and one genuine root at radius one. Give each child a parent in the preceding net within its covering radius. Attach one genuine radius-\(w_L\) lower envelope to each last center, at level \(L+1\), and put \(n_{L+1}=n_L\). The finite diagram contains any requested finite family and the auxiliary data. It need not be a partition tree. Every requested strict product contains the tensor of one of the final lower envelopes; equivalently, its algebraic dual is inside the terminal dual sum. The original source is tensored first, and the ordinary meets are taken afterward.

Write \(H_l=\log(2n_l)+2(l+1)\), and let \(\delta_l\) bound the normalized relative support on level-\(l\) edges. One may use \(O(\tau(w_{l-1}))\) on center-to-center edges and \(O(\tau(w_L))\) on the final edges, bounded by one after normalization. Center the increments in (2), and apply Bernstein: the tail above \(Ca(\sqrt{N\delta_l s}+s)\) is at most \(e^{-s}\) for an absolute \(C\). Choose integer shifts
\[
\begin{gathered}
 k_l=\left\lceil Ca\big(\sqrt{N\delta_l H_l}+H_l
             +\mathbf 1_{\{l=L+1\}}N\tau(w_L)\big)\right\rceil .
\end{gathered}
\]
The final term pays the envelope's mean bias once. Integrating Bernstein above \(H_l\) bounds the extension in (2) by
\[
                         CaM(\sqrt{N\delta_l}+1)e^{-H_l}.
\]
Indeed the derivative of the Bernstein threshold is bounded by \(Ca(\sqrt{N\delta_l/s}+1)\). This integrated excess is essential; multiplying a single exceptional probability by the full exponent range is not the estimate. The sum over all net edges is \(O(aM\sqrt N)\), since \(n_l e^{-H_l}\) is summable. There is no sum over the actual requested readings.

For the length telescope let \(Q_l\) be the sum of duals at level \(l\), \(k=\sum_l k_l\), and \(R_l=\pi^{-(k-\sum_{j\le l}k_j)}Q_l\). The extra length from adjoining \(R_l\) to \(\sum_{j<l}R_j\) is at most its length modulo \(R_{l-1}\), which is bounded by the summed edge quotients by contraction. Start with \(\pi^{-k}D_{\rm root}\), costing \(kM\) above the root dual. This is a telescope in the common coefficient carrier, not in independently reset metrics. Taking the bidual of the actual ordinary strict meet \(K\) gives
\[
 \begin{gathered}
        \ell(X_N/K)\le NM\mu+\mathcal E_N,\\
 \mathcal E_N\le CaM\left(
       N\tau(w_L)+\sqrt N\sum_{l=1}^{L+1}\sqrt{\delta_l H_l}
                   +\sum_{l=1}^{L+1}H_l+\sqrt N\right).                 \tag{3}
 \end{gathered}
\]
The constants are independent of requested finite arity. Every strict marginal has colength \(NM\mu\) and contains \(K\), so the same error bounds the intrinsic extra index inside any strict anchor. Clipping cannot increase the error.

For polynomial covering numbers \(n(w)\le(C/w)^d\) and \(\tau(w)\le Cw^\alpha\) with \(\alpha>0\), take \(L=O(\log N)\) so \(N\tau(w_L)\lesssim\sqrt N\). Then the square-root sum in (3) is bounded and \(\sum H_l=O(\log^2N)\), giving \(\mathcal E_N=O(aM\sqrt N)\). For stretched entropy \(\log n(w)\le Cw^{-\beta}\) and the same tube modulus,
\[
 \frac{\mathcal E_N}{aM}=
 \begin{cases}
  O(\sqrt N),&0<\beta<\alpha,\\
  O(\sqrt N\log N),&\beta=\alpha,\\
  O(N^{\beta/(\alpha+\beta)}),&\beta>\alpha .
 \end{cases}
\]
In the first two cases take \(w_L\) comparable to \(N^{-1/(2\alpha)}\); in the last, balance \(Nw_L^\alpha\) against \(w_L^{-\beta}\). These are upper bounds, not sharpness assertions. Without a prescribed entropy rate, a fixed finite cover followed by refinement after taking \(N\to\infty\) gives uniform \(o(NM)\) for fixed \(a\): for fixed \(L\) only the envelope bias in (3) survives that normalization, and then \(\tau(w_L)\to0\).

## 4. Why a synchronized terminal hypothesis is needed

Even a single common quotient need not give a short envelope. In \(X=R^{n+1}\) let \(P=Re_0\). Take
\[
\begin{gathered}
 L_0=\{z:z_0\equiv0\bmod\pi^a\},\\
 L_i=\{z:z_0\equiv z_i\bmod\pi^a\},\qquad 1\le i\le n .
\end{gathered}
\]
They all have colength \(a\), conductor \(\pi^a\), and the identical full ordinary projection to \(X/P\). But their common meet is \(\pi^aX\), of extra one-slot index \(an\), not \(O(a)\). The weak rank-one quotient tube bounds every pair but does not supply a synchronized ball envelope.

Even polynomial entropy and **split pairwise** tubes do not suffice for a uniform conclusion. For each tensor length \(N\), take \(D_1\ge4N\), \(D_{j+1}=D_j^2\) through \(D_N\). Make a finite carrier with equal coordinate halves \(U,V\), each with \(D_N\) coordinate atoms, partitioned into nested equal cells with \(D_j\) cells at level \(j\). Let \(\delta_j=1/(2D_j)\) be a cell's normalized mass. Start by charging \(U\) with \(\pi\). At each level a reading chooses a new \(U\)-cell to uncharge and a new \(V\)-cell to charge, disjoint on each side from its earlier choices. Take the family of **all** such histories. Each reading charges exactly half the carrier and has conductor \(\pi\).

Give two histories distance \(\delta_j\) when they first differ at level \(j\). Their ordinary diagonal images agree outside a split physical tube of mass at most \(4\sum_{i\ge j}\delta_i\le8\delta_j\). The branching through level \(j\) is at most \(\prod_{i\le j}D_i^2\le D_j^4\). Prefix clusters therefore give \(\mathcal N(w)\le Cw^{-4}\), uniformly in \(N\) and the physical rank.

For any particular \(N\)-slot coordinate word, at each step choose its \(U\)-removal to avoid all sampled \(U\)-coordinates. Previous removals occupy at most half the cells and at most \(N\le D_j/4\) additional cells are forbidden. For its \(V\)-addition take a cell containing one still-unpaid sampled coordinate, until none remains; nesting ensures that this cell is disjoint from all earlier additions. Fill unused steps arbitrarily. The predetermined family thus contains a reading charging every coordinate of that word. On the common original tensor coordinates its ordinary meet is exactly \(\pi^N X_N\). Each marginal has normalized colength \(N/2\), while the extra meet colength is \(NM/2\) before division by \(M\).

The tiny top ball lacks a synchronized small envelope: already in one slot every coordinate is charged by some reading, so the common lower image has normalized colength at least 1 rather than \(1/2+O(\delta_1)\). The example is a sequence of genuine finite carriers with uniform pairwise tube and polynomial entropy constants, not a counterexample for one fixed finite carrier with all constants allowed to depend on its rank. It asserts no original Gaussian support or score theorem. In the converse direction, with the discrete unit metric all half-coordinate charge sets have singleton tubes below scale one, but exponential entropy can again give a linear debit. Neither hypothesis can be silently replaced by the other.

## 5. Separate hypotheses for actual and real comparisons

The arithmetic theorem alone supplies neither actual supporting means nor an actual marginal lower bound. Let \(S_\theta\) denote the full strict tensor and \(I_\theta\) an already verified true actual window on the original unpadded words. Require an actual retained raw image
\[
            S_\theta\cap\Lambda_pV_\theta\subseteq I_\theta
\]
with uniform rank deletion bound \(b_\theta\). One way to obtain this is an injective original strict source map that is ordinarily isomorphic to its raw image, with the true cutoff primitive inside that source. In \(K=\bigcap_\theta S_\theta\), impose the pure constraint \(\Lambda_p(\bigcap_\theta V_\theta)\) before reduction. The resulting image lies in \(J=\bigcap_\theta I_\theta\); the quotient inside \(K\) is torsion-free with rank at most \(\sum b_\theta\). The [scalar Euler identity](../intrinsic-comparison/adelic-subquotients.md#5-torsion-reduction-and-isogeny-indices), with the corresponding uniformizer power, bounds the loss in ambient depth \(h\) by \(h\sum b_\theta\). Therefore
\[
                   C_{p,h}(J)\le NM\mu+\mathcal E_N+h\sum b_\theta .
                                                                    \tag{4}
\]
This is an ambient **upper** bound, with ordinary meets taken before reduction.

A cover can remove dependence on the requested actual arity only under additional original-path hypotheses. Suppose nearby readings use the same original unpadded word paths and coefficient maps. Require verified deterministic score variation at most \(NL_Yd^\gamma\) on the **same word**, and corresponding bounds \(L_\alpha d^\gamma\) for its true supporting means and \(L_\rho d^\gamma\) for optional genuine interval frequency profiles. For a radius-\(w_N\) cover, tighten each representative's own tolerance to \(\eta'_N=\eta_N-Cw_N^\gamma\). With \(C\) dominating those variations, the tightened representative domain on each word lies in every corresponding original marked domain in its ball. Intersect the representative images only **after** ordinary generation. Their meet is contained in the requested actual meet, not identified with it.

If \(\eta'_N\ge\eta_N/2\) and a verified deletion law bounds each tightened omission by \(CM e^{-cN(\eta'_N)^2}\), the final term in the upper bound (4) can be replaced by \(Ch\,n(w_N)M e^{-cN(\eta'_N)^2}\). At a tested depth \(h_N\), the condition
\[
                     h_N n(w_N)e^{-cN(\eta'_N)^2}=o(N)
\]
makes that deletion sublinear in \(NM\). For polynomial entropy and original Hölder variation a polynomial mesh suffices with the usual moderate-deviation tolerance, for example \(\eta_N\ge C_0 N^{-1/8}\) and polynomial depth. No conclusion of this kind is automatic for every entropy regime or for independently prescribed exact-count padded types.

For an actual rate equality, independently verify a true marginal lower bound at a requested anchor: \(\liminf C_{p,h_N}(I_{\rm anc})/(NM)\ge\mu\). Since \(J\subseteq I_{\rm anc}\), this lower bound, an \(o(NM)\) upper error in (4), and the verified retained rank bound give the ambient and rank-correct limits. The cover by itself does not give that lower bound. An intrinsic estimate inside an actual anchor needs, in addition, control of its **own** outside-strict discrepancy, for example \(o(NM)\) difference of its strict and actual ambient lengths and sublinear retained deletion at the tested depth. Use the strict conductor to read its ordinary outside quotient (the depth \(h_N\ge aN\) suffices), then the strict extra index and the pure retained-source deletion as in [the one-anchor comparison](ordinary-dual-chaining-on-the-signed-compensation-box.md#5-the-actual-separately-generated-windows). The outside-strict term is paid once, not once for every requested reading.

Real payment is a separate hypothesis as well. Suppose one unchanged original full coefficient array, one inherited coefficient metric, and verified original signed-square or equivalent inequalities pay the strict baseline \(2NM\sum_{p\in\mathcal P}(\log p)\mu_p\), every reading's own literal price assignment, and a common slack, all under the same Gram \(G_N=C_N\operatorname{diag}(z_W)C_N^t\) for a fixed finite prime set. Then add twice the arithmetic and actual deletion residue to that **same** Gram inequality, using a complete reading's pairing, the maximum of complete pairings, or a convex average. Bare tube lengths do not prove those price inequalities. This does not construct a physical lift norm, identify a common same-word window, or permit a projected-row assembly.

## 6. Non-elementary primitive benchmarks

On the original complementary \(S_1,S_2\) flag, write \(P_a,Q_a\) with the subscript measuring Gaussian mass. Take \(3/5\le a\le b\le c\le4/5\) with adjacent gaps at least \(1/100\). On the four actual primitive bands \(P_a,\ P_b\cap Q_a,\ P_c\cap Q_b,\ Q_c\), use the fixed marked two-row matrices
\[
\begin{gathered}
 A_0=[e_1,4e_2],\qquad A_1=[e_1+2e_2,4e_2],\\
 A_2=[e_2,4e_1],\qquad A_3=[e_1+e_2,4e_2].
\end{gathered}
\]
Only the original band endpoints vary. Each local lattice has conductor 4 with exponent profile \((0,2)\), so its normalized one-slot mean is 1. The original synchronized tube is the union of the three changed flag strips, with rank bounded by the sum of their endpoint variations. Away from the tube the identical integer blocks are kept.

Use the four parameter triples \((72,74,76),(64,72,74),(62,65,74),(62,64,66)\) divided by 100. On the same genuine primitive strip \(P_{.71}\cap Q_{.69}\) they use \(A_0,A_1,A_2,A_3\) respectively. Three distinct residual lines modulo 2 exclude a simultaneous adapted basis on that strip. Yet \(A_0,A_1\) have the same residual line with relative exponents \((-1,1)\); the other two relative spectra against \(A_0\) are \((-2,2)\). Thus reducing modulo the prime alone does not determine the non-elementary relative clock. For \(N=1,2,3,4\), the exact ordinary tensor indices per unit strip tensor rank are
\[
\begin{array}{c|rrrr}
\text{input family}&1&2&3&4\\ \hline
\text{one image}&2&8&24&64\\
(0,2,3)&4&14&38&98\\
(0,1,2,3)&4&14&39&99
\end{array}
\]
The same-mod-2 fourth input \(A_1\) is invisible to these particular meets in one and two slots, but removes a further ordinary digit in three and four slots. This is a strict arithmetic benchmark; no actual score-window or price estimate for this flag family is supplied by it.

There is also a native cyclic conductor-depth-two control with \(q_r=3\) fixed on every name. Move the original middle right mass from \(3/4\) to \(3/4+1/4800\) and the common upper left mass from \(400/480\) to \(404/480\), keeping the central left mass at \(2/3\). On the swept right atom times the original left top the Smith entries are \((1,1,3,3,3,9)\), so a full elementary floor no longer suffices. On the swept right atom times the moving paired upper axes the relative spectrum is \((-2,-1,0,0,1,2)\). The original physical tube is the changed right strip and the two changed upper axes; it admits the ordinary lower image obtained by putting \(9\) on that swept support. This second check does not supply the actual-deletion or coefficient-price hypotheses of §5.

The [exact replay packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/primitive-tubes-and-ordinary-meets) reproduces the conductor-four Smith and ordinary meet checks and the optional native depth-two and hierarchical two-slot controls. The finite computations do not replace the proof on the supplied original primitive family.
