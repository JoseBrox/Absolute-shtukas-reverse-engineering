# Nested aperture subdivisions and simultaneous supporting cuts

A nested subdivision of one fixed reading on the original cyclic orbit has no additional loss: the signed minors and the real coefficient Gram of the three-aperture comparison are unchanged. This does **not** make two different readings simultaneously admissible at their own supporting thresholds. In the exact example below, imposing both readings on each same marked word leaves only an exponentially small fraction of the full unpadded rank, even without frequency constraints. By contrast, the intersection taken **after** generating the two separate images has nearly full generic rank. These are three different operations on the same marked tower.


The [ordinary raw-chain calculation](nested-left-aperture-chain.md) concerns intersections of already generated strict left images before the cyclic right section, not the simultaneous input tests below.

## 1. Subdividing one reading

Use the [three-companion cyclic comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md) with its fixed aperture assignment \(W,M,U\) on original right pairs 1, 2, 3. On the left carrier keep
\[
 P_A=\{S_1\ge-A\},\qquad Q_A=\{S_2\ge A\},\qquad R_A=\{S_3\ge A\},
\]
on the original three paths. Insert any finite increasing list \(U=A_0<\cdots<A_k=W\) containing \(M\). Put \(D_i=P_{A_i}\cap R_{A_{i-1}}\), \(E_i=P_{A_i}\cap Q_{A_{i-1}}\). The common ordered target is
\[
   P_V,\quad P_U\cap R_V,\quad E_1,\dots,E_k,\quad Q_W.
\]
The two original opposite-frame splittings give \(P_{A_i}=P_{A_{i-1}}\oplus D_i=P_{A_{i-1}}\oplus E_i\) and \(R_{A_{i-1}}=D_i\oplus R_{A_i}\), \(Q_{A_{i-1}}=E_i\oplus Q_{A_i}\), all primitive at every ordinary depth. Projection along \(P_{A_{i-1}}\) maps the literal source \(D_i\) isomorphically to \(E_i\), with earlier spill in \(P_{A_{i-1}}\). On the terminal piece the original \(R_W\) graph likewise spills only into \(P_W\). Comparing endpoints directly or by the intervening quotients subtracts the same earlier components: in \(P_{A_l}=P_{A_j}\oplus\bigoplus_{i=j+1}^{l}D_i\), the steps remove precisely those \(D_i\) components. These are graph identities, not an equality of \(D_i\) and \(E_i\) as marked domains.

For a fixed original aperture \(A\in\{U,M,W\}\), on \(E_i\) use label 1 on \(D_i\) if \(A\ge A_i\), or label 2 on \(E_i\) if \(A\le A_{i-1}\), together with label 3 on \(D_i\). All original score restrictions still occur on their own leaves before projection. A finer sector is a subdivision of one old sector with exactly the same active original labels and the same signed coefficient matrix. Choose the same nonzero block Laplace term there, and the same actual padded tail per retained prefix. In a word's original paths the adjacent finer bands partition the old leaf, including its intersection with the original score and frequency tests. In the physical order, discarding earlier spill is not needed for this identity; the ordinary lower-length argument uses its triangular placement.

Assign every subdivided interior left band its rank as capacity, keep both end capacities, and retain the old increase at the unsplit upper joint corner. Coarse rank weights and capacities are the exact sums of the fine ones. Within a subdivided coarse sector the ratios of capacity to rank are unchanged. The sums of valuations, assigned prices, and omitted source ranks recover the coarse proof. Thus the original real Gram bound, all its finite ordinary prime bounds, and the original slack hold without any constant depending on the subdivision length. The statement even allows a different finite subdivision for each tensor size \(N\). No extra alphabet, independent coordinate, or physical-lift metric is used.

## 2. Two readings with their actual supporting thresholds

Retain the six right columns in pair order, with plus columns
\((1,2,0)^t,(1,1,1)^t,(1,0,3)^t\), and minus columns \(e_1,e_2,e_3\). On each right name \(r\) retain the original four left columns \(e_1,e_2,e_1+e_2,e_1+q_r e_2\), with \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. Use the same normal scale \(\sigma\) at both ends, right quantiles
\[
 (\Phi(t_1/\sigma),\Phi(t_2/\sigma),\Phi(t_3/\sigma))=(2/3,3/4,5/6),
\]
and left quantiles
\[
 (\Phi(V/\sigma),\Phi(U/\sigma),\Phi(W/\sigma))=(2/3,5/6,17/20).
\]
The two possible middle apertures \(A<B\) are
\[
      \Phi(A/\sigma)=202/240,\qquad \Phi(B/\sigma)=203/240.
\]
Define \(A_{1,s}=W\), \(A_{3,s}=U\), \(A_{2,0}=A\), \(A_{2,1}=B\), where \(s=0,1\) denotes the reading. No column or path is changed. Put \(c_{j,s}=A_{j,s}-U\). For the two original names of pair \(j\), the four uncentered left scores in reading \(s\) are
\[
 (S_1+U+2c_{j,s},\ S_2-U,\ S_3-V+c_{j,s},\ S_1+V+c_{j,s}).
\]
The actual right scores \(S_1+t_j\) on plus, \(S_3-t_j\) on minus 1 and 2, and \(S_2-t_3\) on minus 3 are unchanged. Both readings are in the open AP26U interval and both admit the same positive right bump parameter \(\gamma=1/10\). The left bump is to that name's own center \(c_{j,s}\). The bumped summed flag in either reading is the same generic flag as its strict section, with the original uncentered supporting thresholds
\[
 \alpha_R=\tfrac13\sum_{j=1}^3\mathbb E|S_R+t_j|,\qquad
 \alpha_{L,s}=\tfrac12\mathbb E|S_L+V|+\tfrac16\sum_{j=1}^3\mathbb E|S_L+A_{j,s}|+\tfrac13\sum_{j=1}^3c_{j,s}.
\]
Here \(S_R,S_L\) are the centered marginal normal laws.

For each original word of \(N\) slots, impose the right cut and **both** left cuts on that same word before taking its image:
\[
    Y_R\ge N(\alpha_R-\eta_N),\qquad
    Y_{L,s}\ge N(\alpha_{L,s}-\eta_N)\quad(s=0,1),                    \tag{1}
\]
where \(\eta_N\ge0\) tends to zero and the \(Y\)'s are the original uncentered score sums. Write \(J_N\) for the image of this input list and \(M_N=6^N\) for the full output rank. No word frequencies are imposed in (1). Imposing them as well cannot enlarge \(J_N\).

## 3. The common one-slot strict rank

The original strict right section is a generic isomorphism on the sum of its six named right domains, the same in both readings. Thus the one-slot common strict rank is the sum of the right-rank-weighted common left ranks. In pair 2 the intersection of the literal marked left domains is
\[
          (P_A,\ Q_B,\ R_V,\ P_V)
\]
for the four left labels, respectively; the other pairs are unchanged. In the target frame \(P_A\oplus D\oplus Q_B\) with \(D=P_B\cap R_A\), only \(e_1+e_2\) can occur in the \(D\) grade. Indeed label 1 is in \(P_A\), label 2 is in \(Q_B\), label 4 is in \(P_V\subset P_A\), and the terminal spill from label 3 still has coefficient \(e_1+e_2\). The grade \(D\) does contain that line in full. On \(P_V\) the labels 1,4 span both generic directions because \(q_r\ne0\); on \(P_A\cap R_V\) labels 1,3 span both; on \(Q_B\) labels 2,3 do so by the original terminal graph quotient. The exact common left rank of either affected right name is therefore \(2-r(D)=2-1/240\). The combined right rank of pair 2 is \(a_2+(1-a_2)=1\), so the exact one-slot common strict rank is \(6-1/240\).

Widen the strict right and left cut of each reading by \(\tau\) on its own mark (the left threshold becomes \(c_{j,s}-\tau\)). For a fixed left name the two cuts use the same path; their intersection is a single upper cut with the larger threshold in that path, and widening both moves that threshold down by \(\tau\). A right or left marginal strip increases rank by at most \(\tau/\sigma\). Taking the image of the sum of the 24 original named domains yields the bound \(r_\tau\le6-1/240+48\tau/\sigma\) on the common widened one-slot rank. In particular with \(\tau=\sigma/23040\),
\[
             r_\tau/6\le1-1/2880.                                  \tag{2}
\]
The rank estimate is on the original common source image; it does not replace an intersection of sources by an intersection of already generated images.

## 4. Exponential rank loss at simultaneous supporting cuts

Classify a slot of a word as bad for reading \(s\) if its original right score is below \(-\tau\) or its original left score in reading \(s\) is below the widened cutoff \(c_{j,s}-\tau\). All decompositions here are made **before** applying the coefficient map. For each fixed word the two left scores in any one slot differ by a deterministic shift on its single original left path; the right and left supports are disjoint. Thus both classifications and the cuts (1) can be split inside that word's own product frames, as in the one-column cut rules of [AP24c](rectangular-cuts-at-one-supporting-direction.md#2-a-tilted-cut-locates-the-missed-rank). This does not posit a common scalar distribution across different labels. Boundaries of score intervals do not affect rank.

Fix \(0<\kappa<1/4\). If a piece has at least \(\kappa N\) bad slots for one reading \(s\), its bumped total in that reading is at least its original total plus \(\gamma\tau\kappa N\). For \(N\) large this is at least \(N(\mu_s+\gamma\tau\kappa/2)\), where \(\mu_s=\alpha_R+\alpha_{L,s}\). The image of **all** such pieces for that reading lies inside the single bumped upper output tail at that threshold. By the disjoint output convolution in [AP24b](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate), its rank is read from the \(N\)-fold convolution of the bumped one-slot output flag. The permitted AP26U bump leaves that flag equal to the original strict-section flag. Since the latter is computed by a generic isomorphism on the strict source rectangles, its normalized score law is a finite rank-weighted mixture of independent sums of the two original truncated normals, with the original shifts. It has a finite exponential moment near zero and mean \(\mu_s\). Taking a small positive parameter \(z\), the centered log moment is \(O(z^2)\); exponential Markov at the fixed excess \(\gamma\tau\kappa/2>0\) proves a bound \(O(M_Ne^{-cN})\) for the rank of the two exceptional tails together. This bounds a sum over two output flags, not a sum over the exponentially many words.

Every remaining piece has fewer than \(\kappa N\) bad slots in each reading. Outside the union of the two bad sets it factors through the common widened source image. Forget all score restrictions on the at most \(2\kappa N\) exceptional slots and use the full output there. By the disjoint primitive product rule and rank subadditivity over the choices of these positions, its aggregate normalized rank is bounded by
\[
       \sum_{k\le2\kappa N}\binom Nk(r_\tau/6)^{N-k}
       \le (N+1)\exp\left(N\big[\mathfrak h(2\kappa)+(1-2\kappa)\log(1-1/2880)\big]\right),    \tag{3}
\]
where \(\mathfrak h\) is binary entropy in natural logs. For example \(\kappa=10^{-6}\) makes the exponent in brackets less than \(-1/4000\): \(\mathfrak h(2\kappa)\le 2\kappa(\log(1/(2\kappa))+1)<3\cdot10^{-5}\), and \(\log(1-1/2880)\le-1/2880\). Combining (3) and the two upper tails gives
\[
                     r(J_N)/6^N=O(e^{-c'N})
\]
for some \(c'>0\) and all sufficiently large \(N\). There is no frequency hypothesis and no change of real metric. The conclusion obstructs any full-rank original witness for the two simultaneous supporting cuts; it does not say the score-free coefficient Gram is singular.

For the usual common padding of length \(L_N\to\infty\), \(L_N=o(N)\), use the same original prefixes and a common physical tail tower. At each reading the padded inequalities are \(Y_{\mathbf i,h}^{(s)}+Y_{\mathbf j,h}^{(s)}\ge N(\alpha_{h,s}-\eta_N)-KL_N\) for the right and left endpoints. Remove the union of the upper tail-score exceptions \(Y_{\mathbf j,h}^{(s)}>K'L_N\) over the possible tail sequences, both readings and endpoints. For fixed sufficiently large \(K'\), the Gaussian tail bounds and the at most \(24^{L_N}\) sequences make the rank of this union \(O(e^{-cL_N})\) in the tail tower. Its full output has rank \(O(M_Ne^{-cL_N})\). Off that union, every simultaneous input satisfies (1) on its actual prefix with tolerance \(\eta_N+(K+K')L_N/N\to0\). Thus the common padded normalized rank is \(O(e^{-c'N}+e^{-cL_N})=o(1)\). This upper bound also covers any further exact-count rules available on the common tower. It does not assert an exponential-in-\(N\) padded bound when \(L_N=o(N)\).

The obstruction is an ambient deficit, not a rank-correct defect that discards missing generic rank. At an ordinary prime and depth \(h\) the image length is at most \(h\,r(J_N)\) by the primitive image inclusion. Hence at depth \(\lceil N^{5/4}\rceil\) the full-target missing length divided by \(N6^N\) is at least \((\lceil N^{5/4}\rceil/N)(1-o(1))\). Each separate reading instead has its finite AP26U rate. This failure already occurs at two readings, not through an accumulation of overhead per subdivision.

## 5. The separate images are not the simultaneous image

Let \(I_N^{(s)}\) be the image obtained by imposing only the supporting conditions of reading \(s\), in the same unpadded output carrier. Choose the common AP24c tolerance, in particular \(\eta_N\ge2N^{-1/8}\). The original strict section in either reading has full generic rank. On its disjoint products the two score tests delete at most \(O(M_Ne^{-cN\eta_N^2})\) rank by the truncated-normal moment bound, so \(r(I_N^{(s)})\ge(1-O(e^{-cN\eta_N^2}))M_N\). Adding the original frequency tolerances for each reading gives the same estimate, using the bounded frequency indicators. By modularity in the common generic target,
\[
 r(I_N^{(0)}\cap I_N^{(1)})\ge r(I_N^{(0)})+r(I_N^{(1)})-M_N
       \ge(1-O(e^{-cN\eta_N^2}))M_N.
\]
The independent AP24c argument gives the same qualitative contrast directly: take the maximum of the two vanishing AP24c tolerances. The separate right-and-left cuts then each have rank \(M_N(1-O(N^{-1/2}))\) by [AP24c §§1–2](rectangular-cuts-at-one-supporting-direction.md), and the same modular inequality gives \(M_N(1-O(N^{-1/2}))\) for the intersection. For ordinary lattice images the generic rank statement applies to the actual intersection as well: \((I_N^{(0)}\cap I_N^{(1)})\otimes\mathbb Q=(I_N^{(0)}\otimes\mathbb Q)\cap(I_N^{(1)}\otimes\mathbb Q)\) by clearing both denominators. Neither image nor the ordinary intersection is defined by saturation. This calculation gives no capped prime length or index of that intersection, and no assertion that reduction commutes with intersection. The obstruction is precisely the difference between intersecting the marked admissible inputs before the image and intersecting the separately generated outputs.

For this one-parameter chain the simultaneous left inequalities themselves reduce to the extremes when expressed at a common tolerance. For each fixed original word \(Y_L(A)\) is affine in the varying middle aperture, while \(\alpha_L(A)\) is convex because its only nonlinear term is \((1/6)\mathbb E|S_L+A|\). The two outer inequalities imply every intermediate one in that word's same path. This observation does not hold by replacing all thresholds with an unrelated common numerical threshold: the theorem uses each reading's true supporting mean. The two endpoints here already prevent a uniform full-rank common comparison. No general obstruction for non-nested aperture geometries or all other choices of common witnesses is claimed.

**Finite coefficient control.** The one-slot rank calculation can also be inspected in a 240-coordinate primitive model with \(P_a=\langle e_i:i<a\rangle,\ Q_a=\langle e_i:i\ge a\rangle,\ R_a=\langle e_i+e_{239-i}:i\ge a\rangle\) (use zero-based indices, and the thresholds here are all above 120). Use \(V=160\). Exact elimination modulo 11 on the four original coefficient columns with respective domains \(P_a,Q_b,R_V,P_V\) gives ranks \(480,480,479\) for \((a,b)=(202,202),(203,203),(202,203)\), for both \(q=2\) and \(q=7\). The missing direction has an integral grade certificate: only the coefficient line \(e_1+e_2\) appears on the band \([202,203)\). This is a finite check of the coefficient argument; the physical rank, score law, and product estimates in the theorem come from the original marked tower.
