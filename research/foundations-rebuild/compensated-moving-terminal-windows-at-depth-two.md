# Compensated moving-terminal windows at depth two

A change in the original terminal right aperture can be offset by a change in the original central left aperture, so that the mean \(3\)-adic exponent stays \(7/18\). Nevertheless, the strict ordinary cap changes at every nonsaturated depth. For the actual windows with both original score tests, the family intersection still has the same leading cap as each endpoint, with negligible additional loss measured inside the endpoint at depth \(\lceil N^{5/4}\rceil\).

This continues the [two-score depth-two rectangle](actual-depth-two-score-windows-on-the-original-cyclic-rectangle.md) using the [moving-terminal source envelopes](ordinary-source-envelopes-with-a-moving-terminal-aperture.md). It works on the same full original marked rows and the same signed array: \(q=3\) on every right name in every reading. The terminal graph changes, so no common terminal-adapted target basis is used.

## 1. Actual sources, supporting tests and the compensated parameter box

At the fixed Gaussian scale \(\sigma\), write \(a_x=\Phi(x/\sigma)\) and \(g(x)=\mathbb E|S+x|\). Set \(b=1/4800\). Readings \(\beta=(u,s,x)\) range over \([0,b]\times[-b,b]\times[400/480,404/480]\); use the following literal quantile offsets:
\[
 a_{t_1}=2/3,\quad a_{t_2}=3/4+u,\quad a_{t_3}=5/6+s,\quad
 a_A=x,\qquad v=a_V=2/3-2s/3.
\]
Thus \(t_3\) genuinely changes on the original right paths, \(V\) changes on both original left central paths, and \(u,x\) move independently of this compensated direction. The ordering is strict throughout: \(a_{t_1}<a_{t_2}<a_{t_3}\), \(v<a_A\). These inequalities do not require any numerical Gaussian fit. Use the same \(A,V\) on all original right names within each reading. All six \(q\)'s remain 3.

The original right plus vectors are \(b_1=(1,2,0)^t,\ b_2=(1,1,1)^t,\ b_3=(1,0,3)^t\); minus vectors are \(e_1,e_2,e_3\). Their actual scores \(X\) are \(S_1+t_j\) on plus, \(S_3-t_j\) on minus 1 and 2, and \(S_2-t_3\) on minus 3. In particular, do not use \(S_3\) for minus 3 or assign a score to its target-frame replacement. On the left keep original vectors \(e_1,e_2,e_1+e_2,e_1+3e_2\) and paths \(S_1,S_2,S_3,S_1\), respectively. In the fixed original low normalization \(U=A_{\min}\), \(c=A-U\), the actual scores \(Y\) are
\[
  S_1+A+c,\quad S_2-U,\quad S_3-V+c,\quad S_1+V+c.
\]
Their own common left center is \(c\). These are the original two-score rectangle's scores with \(t_3,V\) moved on their own tracks.

The strict right list at zero uses \(P_{t_j}\) on plus, \(R_{t_1},R_{t_2}\) on minus 1/2, \(Q_{t_3}\) on minus 3. Its genuine sectors are \(P_{t_1},\,P_{t_2}\cap R_{t_1},\,P_{t_3}\cap R_{t_2},\,Q_{t_3}\). On the last sector the original minus-1/2 \(R_{t_3}\) leaves retain their earlier graph spill and project primitively to \(Q_{t_3}\). On the left at its center the original list is \((P_A,Q_A,R_V,P_V)\). Its own sectors are \(P_V,\,P_A\cap R_V,\,Q_A\), with physical pairs (1,4), (1,3), (3,2) respectively. On the last pair, label 3 is the literal \(R_A\) graph over \(Q_A\), not the changed label-3 source \(Q_A\). All statements are within one reading; no common terminal shear or common moving-\(V\) target chart is assumed.

Each factor strict list fills generically. On either original factor, the generic threshold flag at or below center is full, and above center the bump is inactive, so \(X\vee0,Y\vee c\) leave their own flags exactly unchanged. Identical companions give the disjoint product convolution of these flags, unchanged also for the summed flag, including the rank of the original bumped summed upper tail. This is the genuine output flag lemma on the disjoint physical factors; not a scalar coupling across alternate left frames.

The supporting calculation holds throughout this box, for nearby positive scales and independent bounded paired-label additive shifts. On the fixed strict source the summed generic flag integral is affine in these readings, because the strict map is a generic isomorphism. Write \(\zeta_{ri}\) for the net additive shift of a paired label in the summed reading. If \(\max_{r,i}|\zeta_{ri}|\le\varepsilon\), a nonstrict projected input piece more than \(2\varepsilon\) below its respective *scaled* center can be replaced in the generic strict span on that same factor, with improvement at least \(2\varepsilon\) before shifts. If both factors are nonstrict and far, replace both; if either is nonstrict and near, place the whole source piece in the sum of the thin-strip image. The other factor is left on the same original full support when forming that strip image. Because companions are identical, this replacement is available on either factor without changing the domain test on the other. Any full term is generically in the strict flag at level lowered by at most \(2\varepsilon\), by replacing the nonstrict factors at their centers and comparing the source and replacement paired-label shifts. Thus for the shifted strict/full flags,
\[
 F(t)\subset G(t)\subset (F(t)+E)\cap F(t-2\varepsilon),
 \qquad r(E)=O(\varepsilon)
\]
uniformly on the compact box and for scales bounded away from zero. The Gaussian strip bound applies to each literal physical path before projection. By modularity the integrated excess is at most \(2\varepsilon\,r(E)\); in particular the true original derivatives are
\[
 \alpha_R=\tfrac13\sum_j g(t_j),\qquad
 \alpha_L=c+\tfrac12(g(A)+g(V)),\qquad
 \rho_{ri}=\tfrac16 d^R_r(a_A,1-a_A,1-v,v)_i,
\]
with \(d^R_{j,+}=a_{t_j},d^R_{j,-}=1-a_{t_j}\). Small scale variation with shifts zero needs no strips; the error bound is uniform for those nearby scales.

The actual ordinary image \(I_\beta\) is generated from the unpadded words whose right and left totals are at least their own true thresholds \(N(\alpha_R-\eta_N),\,N(\alpha_L-\eta_N)\), with common \(\eta_N/\sigma\to0\), \(\eta_N/\sigma\ge c_0N^{-1/8}\). There is no exact-count or added path test. Write \(X_N\) for the full marked target of rank \(M=6^N\), \(S_\beta\) for the full uncut strict \(N\)-slot image, and
\[
 \operatorname{len}_{p,h}(L)=\ell_p\bigl((L+p^hX_N)/p^hX_N\bigr),
 \qquad C_{p,h}(L)=hM-\operatorname{len}_{p,h}(L).
\]
Here \(\ell_p\) is ordinary local length, in the physical rank units of the original disjoint product. The cap \(C_{p,h}\) measures ambient missing length; a cap inside an endpoint is defined using its own quotient instead. All intersections are ordinary, before reduction.

## 2. Two genuinely varying factor clocks

In each individual reading the original strict raw one-slot image is the disjoint product of its actual right and left strict images, by distributivity of original image sums with literally identical left companions. The two strict maps are ordinarily injective and identify their original strict sources with their raw images; the generic triangular section gives the isomorphism after passage to the generic space.

The signed right triples have determinants \((-1,3,3,1)\) on the four sectors, using the own-reading integral terminal shear to clear original \(R_{t_3}\) spill on the first two coefficient rows. Both middle triples have one elementary digit at 3. On the left only the \(P_V\) pair contributes, with Smith \((1,3)\); the middle matrix is a unit and the actual bottom graph pair is a unit, so earlier spill is cleared integrally using the two bottom coordinates. This is an ordinary calculation, not a simultaneous strict chart. Both factors contain 3 times their full respective target; the full one-slot conductor is 9. On an original right middle sector times left top, the Smith factors are \((1,1,3,3,3,9)\), with capped missing lengths \(4,5\) at depths \(1,2\). The [native signed-block replay](../../computations/primitive-tubes-and-ordinary-meets/verify-native-depth-two.py) checks this depth-two block. At every other prime the strict images are local units.

The rank-sampled strict exponent of one slot is the sum of two independent Bernoulli factors, of probabilities
\[
 r(s)=\frac{a_{t_3}-a_{t_1}}3=\frac1{18}+\frac{s}{3},\qquad
 l(s)=\frac v2=\frac13-\frac{s}{3}.
\]
Thus both probabilities genuinely move, but their exactly compensated sum is \(\mu=7/18\). On the full target the own strict cap of reading \(\beta\) is
\[
 C^0_{\beta,h}=M\,\mathbb E\min(h,B_{R,s}+B_{L,s}),\qquad
 B_{R,s}\sim{\rm Bin}(N,r(s)),\quad B_{L,s}\sim{\rm Bin}(N,l(s)),
 \tag{1}
\]
independently. The one-slot mass at 2 is
\[
 a(s)=r(s)l(s)=1/54+(5/54)s-s^2/9 .
\]
This proves more than a distinction of labels: the fixed mean does not give one finite-depth strict cap. The one-slot law at \((0,1,2)\) is \((1-\mu+a,\mu-2a,a)\) and \(a'(s)>0\). Differentiating the \(N\)-fold convolution shows that
\[
 \frac{d}{ds}C^0_{\beta,h}
   =- NM\,a'(s)\Pr(E_{N-1,s}=h-1)<0\quad(1\le h<2N),
 \tag{2}
\]
where \(E_{N-1,s}\) sums \(N-1\) independent full-slot exponents (the empty sum is zero). The finite second difference of \(k\mapsto\min(h,k)\) in the forward direction is \(-1\) exactly at \(k=h-1\); every exponent from \(0\) through \(2N-2\) has positive mass. For \(h\ge2N\) the ordinary colength is exactly \(NM\mu\) in all readings. For example, at \(N=1,h=1\), moving \(s\) from \(-b\) to \(b\) lowers the strict cap per row by exactly \(1/25920\); at \(h=2\) it does not change.

The variation is present also at the critical **strict** depth. Let \(h=N\mu+t\sqrt N+o(\sqrt N)\), and let \(\tau_s^2=\mu-\mu^2+2a(s)\) be the variance of a full-slot exponent. The central limit theorem, with uniform integrability from the bounded second moments of the centered scaled sums, gives
\[
 \frac{C^0_{\beta,h}-NM\mu}{M\sqrt N}
 \longrightarrow
 -\tau_s\varphi(t/\tau_s)+t\bigl(1-\Phi(t/\tau_s)\bigr).
\]
Here \(\varphi=\Phi'\); the right-hand side is strictly decreasing in \(\tau_s\), with derivative \(-\varphi(t/\tau_s)\). This is a secondary profile of the uncut strict images. The actual-window lower bound below does not locate the actual cap to \(o(M\sqrt N)\).

## 3. Both-score ordinary widened colon, uniform in the compensation

Widen to \(X\ge-\delta\) and \(Y\ge c-\delta\) on the literal factors of each reading. Their actual raw images again factor: the left marks, scores, coefficients and widened domains are identical on every original right name. Both widened factors still have conductor dividing 3. The added strips contract in depth-one rank, and each occupies \(O(\delta/\sigma)\) on its own physical label. Thus their elementary digit probabilities satisfy \(r-O(\delta/\sigma)\le r_\delta\le r\), \(l-O(\delta/\sigma)\le l_\delta\le l\), uniformly. A common adapted basis across readings is not required for these two independent widened clocks. At the one-reading level each enlarged elementary image is determined by its actual residue image and its conductor; the tensor formula is the ordinary disjoint product of the two elementary presentations. The widened full-slot conductor still divides 9.

Split within an admitted original word using its own marked score domains, never on a target recoding. A slot is bad if \(X<-\delta\) or \(Y<c-\delta\), and then the original bumps gain at least \(\delta\). With \(k=\lceil N(2\eta_N+\xi)/\delta\rceil\), every piece with more than \(k\) bad slots maps into the single bumped summed upper output image at true threshold \(N(\alpha_R+\alpha_L+\xi)\). Its generic rank is \(O(M\exp(-cN(\xi/\sigma)^2))\) for small positive \(\xi/\sigma\), uniformly, by §1 and disjoint convolution of the genuine original truncated score laws with uniform centered exponential moments. This bounds the entire exceptional image, not a sum over words. Each fixed word is split on the same score tracks on which its two original total tests were defined, so these one-slot good/bad refinements are compatible with its original rectangular admission.

For all other pieces multiply by 9 per bad slot, using the full widened conductor only on those slots; on each good slot both actual widened one-side cuts hold. This sends each such original ordinary source product into the widened tensor image. Thus before reduction the good ordinary image lies in its colon by \(3^{2k}\), whose ambient clock subtracts \(2k\) and truncates below at zero. The aggregate exceptional image contributes at most \(h\) times its rank at every depth. It follows that
\[
 C_{3,h}(I_\beta)\ge
 M\,\mathbb E\min(h,(B_{R,\delta,s}+B_{L,\delta,s}-2k)_+)
       -O(hM e^{-cN(\xi/\sigma)^2}) .                                  \tag{3}
\]
The same lower holds for any ordinary image contained in this endpoint, in particular the meet. Here the two widened binomials are independent in that one reading and no score constraint was dropped. This is not a new modular solve.

Let \(\bar\eta=\eta_N/\sigma\), \(\xi=\sigma N^{-1/4}\), \(\delta=\sigma\sqrt{\bar\eta+N^{-1/4}}\). Couple each widened Bernoulli with its own strict version in that reading and use 1-Lipschitz clipping and the \(2k\) shift. Uniformly in \(\beta,h\), this gives
\[
 C_{3,h}(I_\beta)\ge C^0_{\beta,h}-L_N(h),\qquad
 L_N(h)=O(NM\sqrt{\bar\eta+N^{-1/4}})+O(hM e^{-c\sqrt N}).              \tag{4}
\]
For a strict subcritical interval \(0<\epsilon<\mu\), choose instead small fixed \(\delta/\sigma>0\) and then smaller fixed \(\xi/\delta>0\). The widened mean per slot is \(\ge\mu-\epsilon/3\), and \(2k/N\le\epsilon/3\) eventually. A bounded-variable Chernoff estimate in (3) for the left tail of the sum of both widened clocks gives
\[
       \operatorname{len}_{3,h}(I_\beta)=O_\epsilon(hM e^{-c_\epsilon N})
       \qquad 0\le h\le(\mu-\epsilon)N,
\]
also for the meet. This is visible reduced length, not generic rank.

## 4. Arity-free strict upper via the two native source envelopes

Fix any finite family of actual readings, possibly depending on \(N\), with a designated anchor if desired. Partition the \((u,s,x)\) box into cells of sup-norm diameter at most \(w=1/N\), using one actual representative of each nonempty cell. There are \(O(N^3)\) cells, uniformly in requested arity. On each original factor label keep the common retained strict source cut of all requested readings in that cell. On a given label its physical track is unchanged, so the cuts are nested on that track and the lost piece inside the representative source is a literal primitive band. This includes the actual \(S_2\) threshold for minus 3 and the distinct \(S_3,S_1\) tracks of left labels 3 and 4. Before taking products the differences give representative decompositions \(D_R=D_R^g\oplus D_R^b,\ D_L=D_L^g\oplus D_L^b\). Their normalized bad fractions are
\[
 \beta_R\le \frac{\operatorname{osc}a_{t_2}+\operatorname{osc}a_{t_3}}3
           \le\frac{2w}{3},\qquad
 \beta_L\le \frac{\operatorname{osc}a_A+\operatorname{osc}v}{2}
           \le\frac{5w}{6}.
 \tag{5}
\]
For example, the plus-minus losses in right pair \(j\) sum to at most its one aperture width; the common cut uses the minimal plus aperture and maximal minus aperture. Likewise the two cut losses on the left upper pair and central pair each sum to their single aperture width. These are source-rank bounds; the graph spill need not lie inside the swept target strip.

With the original right and left maps \(F_R,F_L\), define factor envelopes \(F_R(D_R^g\oplus3D_R^b)\) and \(F_L(D_L^g\oplus3D_L^b)\). The good part is literally shared in the cell on each original label. The scaled bad part lies in 3 times the corresponding full target, hence in every own strict factor image. Ordinary injectivity of each other strict source map gives a unique ordinary lift of the scaled bad part in that source. This lift preserves the target value with all earlier graph spill; it is not replacement by an opposite-frame basis vector. The constrained graph certifies the inclusions on primitive disjoint products as in the [original moving-terminal argument](ordinary-source-envelopes-with-a-moving-terminal-aperture.md#4-a-source-envelope-and-two-ordinary-floor-comparisons). Factorized products here arise from literal identical companions, not tensor exactness on arbitrary nonprimitive towers. Take the product of the two envelopes and then its \(N\)-fold disjoint product \(E_{C,N}\), contained in each strict image of its cell. Relative to the representative strict image \(S_{\mathrm{rep}}\), its elementary exponents are
\[
           Y_C\ \stackrel{\rm law}=\ {\rm Bin}(N,\beta_R)+{\rm Bin}(N,\beta_L)
           \quad\text{independently}.
\]
This law holds in the representative's original **source** coordinates (the map into its own strict image is an ordinary isomorphism). It is not assumed to be simultaneously diagonal with the representative ambient law (1). The envelopes contain \(3^{4N}X_N\), while each strict image contains \(3^{2N}X_N\).

For every \(t,j\ge0\), quotient first by \(E_{C,N}+3^jS_{\rm rep}\). The image of \(3^{t+j}X_N\) there is a quotient of the image of \(3^t X_N\) modulo \(S_{\rm rep}\) by multiplication by \(3^j\). The remaining kernel is contained in the image of \(3^j S_{\rm rep}\) modulo \(E_{C,N}\). Consequently the ordinary length bound is
\[
 \ell((3^{t+j}X_N+E_{C,N})/E_{C,N})
     \le M\mathbb E[(B_{R,s}+B_{L,s}-t)_+]+M\mathbb E[(Y_C-j)_+].       \tag{6}
\]
The two terms are separately exact tail lengths for their own elementary presentations, with no joint assumption. For \(t=\lceil N\mu+C\sqrt{N\log(N+1)}\rceil\), \(j=\lceil C'\log(N+1)\rceil\), each tail on the right is \(O(M(N+1)^{-5})\), for large absolute \(C,C'\). For the first use Hoeffding on the \(2N\) independent Bernoulli factors of the one-reading strict clock and the deterministic bound \(2N\) on that clock. For the second, \(\mathbb E[e^{Y_C}]\le \exp((e-1)N(\beta_R+\beta_L))=O(1)\), and a geometric sum bounds the integrated tail.

The image of \(3^{t+j}X_N\) modulo the ordinary intersection of all envelopes injects into the sum of those cell quotients. The remainder of the ambient colength is at most \((t+j)M\). Set \(K=\bigcap_\beta S_\beta\), the ordinary strict meet of **all** requested readings; it contains the intersection of the cell envelopes and is contained in each strict reading. Thus
\[
 0\le \ell(S_a/K)=\ell(X_N/K)-NM\mu
        \le E_N=O(M\sqrt{N\log(N+1)})
\]
for every actual anchor \(a\), not only the reps. This implies the same upper error over each anchor's own clipped cap at every depth. At primes other than 3 the strict images are the entire local target. This envelope comparison does not imply a common terminal target chart, a compensated finite cap law independent of the reading, or the sharper \(O(M\sqrt N)\) bound of the fixed-terminal rectangle.

## 5. True scored meet and endpoint intrinsic lengths

For each representative tighten both its **own original total** thresholds by \(24\sigma\). Inverse-normal slope is at most \(6\sigma\) on the whole displayed quantile ranges (whose largest mass is \(404/480\)); within a cell the same original word's total offsets change by at most \(6\sigma\) on the right and \(12\sigma\) on the left. On the left label 1 moves by \(2\Delta A\), label 2 is fixed, and labels 3/4 move by \(\Delta A\mp\Delta V\), with \(|\Delta V|\le4\sigma/N\). The total supporting means can change by at most \(4\sigma,11\sigma\) respectively, by \(g\) being 1-Lipschitz and the displayed mean formulas. This proves admission of every such tightened source in each untightened original neighbor in its cell with no new score chart. Use a designated anchor as its actual cell representative if wanted.

Impose both tightened tests on that representative's strict original tensor source, obtaining retained strict subimage \(T_\gamma\) with deleted original source rank \(b_\gamma=O(M e^{-cN\bar\eta^2})\); this follows by uniform Chernoff in the genuine unshifted strict source rank distribution, with tightening \(O(1/N)\) in per-slot tolerance. Each retained word cut is primitive on its own original score tracks and their disjoint primitive products. Ordinary strict injectivity gives \(T_\gamma=S_\gamma\cap\Lambda_p V_\gamma\) for its retained generic image \(V_\gamma\); here \(\Lambda_p V_\gamma\) denotes the ordinary generic-subspace restriction in the local target. Put \(T=K\cap\bigcap_\gamma\Lambda_p V_\gamma\). Then \(T\) is a pure constraint in \(K\), with deleted rank \(D_N\le\sum_\gamma b_\gamma=O(N^3 M e^{-cN\bar\eta^2})\). By the literal same-word comparison within cells \(T\subset J=\bigcap_\beta I_\beta\), ordinary before reduction. In particular generic codimension of \(J\) is at most \(D_N\), and for any requested anchor
\[
 C^0_{a,h}-L_N(h)\le C_{3,h}(J)\le C^0_{a,h}+E_N+hD_N,\qquad
 C_{p,h}(J)\le hD_N\quad(p\ne3).
 \tag{7}
\]
Indeed the upper at 3 uses \(K\) and pure deletion charge, and the lower follows from \(J\subset I_a\). The assertions for individual actual endpoints follow by singleton application or their own retained lists. Uniformly \(C_{3,h}(J)/(NM)\to\min(\lambda,7/18)\) when \(h/N\to\lambda<\infty\), and tends to \(7/18\) at \(h_N=\lceil N^{5/4}\rceil\). The generic rank correction at \(h_N\) is negligible by \(D_N\), and the previous exponential subcritical visible-length statement survives. The strict depth profiles vary by (2); the error (4) does not identify their order for actual windows at finite depth.

To compare in an actual endpoint \(I_a\), take it as a rep. Its retained strict section belongs to both \(I_a\) and \(S_a\), with pure cost at most \(2N b_a\) at depth \(2N\). Because \(S_a\) contains \(3^{2N}X_N\), the ordinary outside image \(I_a\to X_N/S_a\) has length at most \(C^0_{a,2N}-C_{3,2N}(I_a)+2N b_a\le L_N(2N)+2N b_a\): adding \(S_a\) to \(I_a\) increases visible length by at most the capped charge of \(S_a/T_a\). Then intersect \(I_a\cap S_a\) with \(K\) at ordinary cost at most \(E_N\), and impose the remaining pure constraints with intrinsic depth-\(h\) cost at most \(hD_N\). Subadditivity of the capped lengths of the ordinary successive quotients gives
\[
 \ell((I_a/J)/3^h(I_a/J))
   \le L_N(2N)+2N b_a+E_N+hD_N .
\]
This is \(o(NM)\) at \(h_N\), uniformly over anchors. At \(p\ne3\) only the pure deletion charge is needed. The comparison measures an ordinary quotient inside the endpoint; it is not an intersection of separately reduced images.

## 6. One inherited original coefficient Gram

Use \(C_N=B_0^{\otimes N}\) from the unchanged original \(q=3\) coefficient array and one arbitrary common positive original whole-word price list \(z_W\). Keep \(G_N=C_N\mathrm{diag}(z_W)C_N^t\) in its inherited coefficient metric. In a reading \(\beta\), use the actual original signed strict sector squares: signed right triple tensored with its literal left pair. The normalized physical rank incidence of any one original paired label is at most
\[
 c_*=(5/6+b)(404/480)=404101/576000.
\]
Indeed the largest right name rank is \(a_{t_3}\le5/6+b\) and the largest of the left four is at most \(404/480\). Thus put capacity equal to \(c_*^{-1}\) times each actual physical sector rank fraction, then take products. Feasibility there follows by factoring incidences over slots; each sector list contains distinct original word labels. The resulting signed square Grams, weighted by these capacities, are dominated by the same \(G_N\). Logdet Jensen gives the exact strict determinant contribution \(2NM\mu\log3\), the full original assignment pairing \(P_\beta=\sum_W d^\beta_W\log z_W\) and slack \(NM\log(1/c_*)\). The graph and ordinary envelope coordinate changes are not substituted into the metric. In particular (7) and the uniform strict index give for any fixed finite prime set \(\mathcal P\)
\[
 \begin{split}
 2\sum_{p\in\mathcal P}(\log p)C_{p,h}(J)+\max_\beta P_\beta
     +NM\log(1/c_*)
 \le {}&\log\det G_N+2\,\mathbf1_{\{3\in\mathcal P\}}(\log3)E_N\\
       &+2hD_N\sum_{p\in\mathcal P}\log p .
 \end{split}
\]
The maximum is over whole original assignments of actual readings; no per-word maximum or common signed word list across cells is used. At \(h_N\) the error is \(o(NM)\) uniformly independently of the prices and arity. This is a fixed inherited **coefficient** Gram statement, not an operator bound in an unspecified physical norm.

## 7. A finite original graph test modulo nine

An exact finite primitive model isolates why the terminal spill matters at depth two. Take right physical rank \(4800\), right aperture indices \((3200,3600,4000)\) and \((3200,3600,4001)\), and left physical rank \(7200\), with \(A\) at index \(6000\) and \(V\) at indices \(4800\) and \(4799\). The resulting masses are those of \(s=0,b\) at a fixed \(u,A\). Use original opposite-frame generators \(r_i=e_i+e_{4799-i}\) on the right, with an extra earlier \(e_{3500}\) on \(r_{4000}\); the left reflected frame is \(r_i^L=e_i+e_{7199-i}\). Only generators above the relevant cuts enter the opposite-frame sources. All these suffix generators have their literal primitive pivot.

Let \(x_j[i]\) denote physical coordinate \(i\) of right coefficient row \(j\). The functional
\[
 \ell_{\mathrm{low}}(x)=x_2[3500]-x_3[3500]-x_2[4000]
\]
vanishes modulo \(3\) on every signed right generator at the lower terminal. The literal low minus-3 output \(z=e_3\otimes e_{4000}\) has value zero; the graph substitution \(z'=e_3\otimes r_{4000}\) has value \(-1\). On the left at physical coordinate \(3000\), the second-row coordinate is divisible by \(3\) on all original outputs in both readings, and \(w=3e_2\otimes e_{3000}\) is the original label-4 minus label-1 lift. The tensor functional therefore vanishes modulo \(9\) on every low product generator. It detects \(z'\otimes w\) modulo \(9\), although this proposed replacement is zero modulo \(3\). The literal \(z\otimes w\) belongs to the lower strict image. At the higher terminal the right functional \(x_3[4000]\) vanishes modulo \(3\) on all signed right generators, and its product with the same left functional rejects that literal low output modulo \(9\).

The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/compensated-moving-terminal-depth-two) checks this sparse finite model and the separate rational clock, colon and mesh calculations. The graph test uses exact native aperture ranks and original signed coefficient columns; it does not identify this finite vector with a Gaussian spill or compute a score-admitted intersection. The analytical lower and upper bounds above are the claims for the original scored windows, at leading scale. No secondary actual-window limit or physical lift norm is asserted.
