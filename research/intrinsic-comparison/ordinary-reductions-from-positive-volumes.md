# Ordinary reductions from positive volumes

**AP-006.14d.** From scalar prime scores and a geometric rank integral on **nonnegative** weighted bit frames we construct a common system of signed integral reductions. Two passages have ordinary limits. First one raises the weights to enter the positive cone. Then one dilates the signed scores to read a fixed prime-power window. The second limit exists for **every** finite system of linear equations with membership in cuts, including on unrelated frames. The proof gives the ordered determinant bound and exact lengths on pairs directly. There is no new choice of local ranks.

**Attribution and status.** Persistent team, AP-006.14d, [pinned proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/ordinary-reductions-from-positive-volumes.md). Euler independently audited the finite projection identities, price difference quotients and ordinary limits for fixed input tables. This is a conditional reconstruction. It does not construct the positive existence inputs and it does not eliminate the final subsequence for normalized-copy invariance.

The input has external existence proofs. The stronger no-slack comparison at every subgradient comes from the OpenAI arithmetic input as developed in AP-002.2, not from the existential Lean price clause alone. We use [AP-002.2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/direct-prime-determinant.md) for the arithmetic input, which uses OpenAI's simultaneous adelic comparison and the **geometric** link of Alpöge, Anonymous and Claude. We do not use their existence of local measured subgroups, passage to signed local scores or mixed-alphabet arithmetic comparison. An optional final normalization for invariance under normalized copies still uses compactness. All assertions of ordinary convergence below are for fixed starting scores.

## 1. Input and conclusions

Use the positive rank data of [AP-006.14b `1](signed-grading-and-the-raised-volume.md#1-input-and-statement). In a frame the coordinates have law $N(0,\log 2)$ independently. A score $X$ is specified by the weights of the output bits in that frame. Use real weights, and restrict to the countable tests when applying [AP-006.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md). For an integer matrix $B$ of $m$ rows containing the coordinate basis, label and shift each column by $X_i,\beta_i$. Write
$$
             J=\int_{\mathbf R}\left[
              r\left(\sum_i B_i X_i(z-\beta_i)\right)
                                      -m\,1_{z<0}\right]\,dz ,
$$
where $X_i(t)$ denotes an upper cut. Assume $J$ convex in $\beta$.

At each prime suppose there is a score $f_p$ as in [AP-006.14c `1](volumes-of-linear-systems.md#1-scalar-hypotheses), invariant under equal physical labels, simultaneous physical permutations, padding and addition to every label of a common score on a disjoint support. Suppose also, for all positive real prices $z_i$, finite prime sets $P$ and $a\in\partial_\beta J$,
$$
 \begin{split}
       &0\le J-f_p,\\
       &2\sum_{p\in P}\log p\,(J-f_p)
          \le\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z.
 \end{split}                                                         \tag{1}
$$
In particular the two vanishing conditions of AP-006.14c follow. All scalar requirements concern positive inputs, where positive includes zero.

These hypotheses are available by [AP-002.2 ``1–5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/direct-prime-determinant.md#1-the-result) with the linked geometric input [M53265](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M53265.lean#L52-L68) from [M71855](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M71855.lean#L17-L33). For clarity about the restriction, a single output bit is a physical translate of a coordinate, any one frame is a simultaneous translate, and nonnegative weighted bits on separate coordinates add by disjoint convolution. The chain law on one bit and the disjoint product rule compute all increasing events by grids, as in AP-006.14b `1. Ranks of systems with witnesses are determined by the image ranks by its formula (4). The motion clause therefore suffices for them too.

**Theorem.** These data give the signed graded generic ranks of AP-006.14b, scalar scores satisfying (1) on signed frames, and numerical weights at every prime and depth. The weights satisfy [AP-006.2 ``1–2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/geometry-from-prime-power-tests.md#1-finite-tests) and all the requirements on balanced frames except possibly the normalized copy identities. They are the ordinary limits in ``2–4 below. They satisfy also the starting-step determinant test (6) below. A common limit over weighted copies then gives **all** the requirements of AP-006.3.

## 2. Two-point rigidity and the common raise

For each prime build the lattices of AP-006.14c. In one row put $A_X=L_X(0)$ and $O=A_0$. These have volume zero. For any two geometric flags use their pair law $(x,y)$, obtained by taking simultaneous upper probabilities to be the ranks of intersections. The two-chain grid gives these laws. Each marginal is the centered scalar Gaussian of that score, possibly zero. Pair laws on disjoint sums are independent convolutions by the [two-grid calculation](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/information-and-the-quarter-pairing.md#2-metric-hypotheses-and-extension-from-balanced-marks). This assertion uses the disjoint product rule for ranks, without any local product hypothesis.

The geometric integral for $[1\ 1]$ at shifts $(0,-s)$ is $\mathbb E(y-x-s)_+$. The local score is $v_1(A_X\vee A_Y[-s])$. Thus (1) with unit prices gives the two-sided comparison of [AP-006.14a](cube-rigidity-for-the-local-volumes.md#1-statement) with constant $(\log 2)/(2\log p)$. Its requirement (2) follows by using $[1\ 1\ 1]$ with a zero label and common dilation. Indeed the integral on this matrix is the expectation of the maximum of the two shifted scores and zero by the pair law. The local common summand rule follows from the scalar hypothesis. The cube argument therefore gives equality on pairs and also on pairs joined to any shift of the unit.

In particular any linear interpolation in one frame, including an affine shift, is an actual geodesic in the local volume metric. The distance is the scalar $L^2$ distance there. By [AP-006.14c (6)](volumes-of-linear-systems.md#4-convexity-for-moving-inputs), for a fixed matrix the local score is convex along **simultaneous** such interpolations, with a different frame allowed for each column.

Now take signed weights on a common bit support. Let $D$ have weight one on every bit of this support, the discrete reading. Use the same support for all columns. Set
$$
                \widehat f_p(B,X,\beta)=
                  \lim_{c\to+\infty} f_p(B,X+cD,\beta).              \tag{2}
$$
For each column the raise stays in its own frame. For $c$ sufficiently large the function is convex by the preceding paragraph. Its upper bound $J(B,X+cD,\beta)$ has an ordinary finite limit $\widehat J$ by [AP-006.14b (2)](signed-grading-and-the-raised-volume.md#1-input-and-statement). It is bounded below by the score of a selected identity. Hence the limit (2) exists, decreasing to its value. It is independent of padding, since the extra raised bits add a common disjoint score. The signed common summand rule follows by raising the two disjoint supports separately by the same $c$. Equal signed physical labels remain equal under a common raise. The matrix rules pass to the limit by choosing one support throughout any instance.

The graded generic flags compute $\widehat J$. Convexity in $\beta$ persists and the limit satisfies (1) at every subgradient. Indeed use (1) at $\beta+\epsilon\log z$ and replace $a\cdot\log z$ there by the backward difference quotient from $\beta$. Take the common limit and then $\epsilon\downarrow0$, as in [AP-003.1 `2](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/ordered-determinant-and-filtered-columns.md#2-which-choices-in-the-proof-preserve-a-stronger-bound). Apply AP-006.14c and the cube argument again to the signed scores, using the graded products from AP-006.14b. We have the same convexity for all affine motions in the individual signed frames. In the rest of the proof all scores, ranks and lattices are signed and we omit hats.

## 3. Reading a window

Fix $p$, depth $n\ge1$ and dilation $T>0$. In the test spaces of AP-006.14c consider the module
$$
       E_n=O/O[-n]=O/p^nO.
$$
For a name $(X_i,u_i)$ put
$$
      \Lambda_i=L_{TX_i}(-Tu_i),\qquad
      U_i=\big((\Lambda_i\cap O)+O[-n]\big)/O[-n].                    \tag{3}
$$
Use constant names literally. Equivalently a full or zero name uses the zero score at level $-1$ or $1$ respectively for $T\ge n$. For the zero score at threshold zero use full. A positive primitive (pp) formula means a system of linear equations with subgroup memberships and existential witnesses.

A formula in $m$ free rows pulls back to a presented subgroup $S$ between $O[-n]^m$ and $O^m$. For a direct verification, products and intersections are available, an image adds the floor in its output rows, and an inverse image of a presented subgroup under an integer matrix uses fresh witnesses for membership in that subgroup. In the latter construction the equations equating the output to the matrix image have independent rows modulo the witness constraints, by surjectivity of the unrestricted presentation with its constraints. The free inputs from $O$ supply the final output rows. These operations cover formulas, including equations modulo the floor. Assign the length
$$
                        w^T_{p,n}=v_m(S)+mn .
$$
It is monotone for every universal inclusion since the test modules give literal instances. Products add and the valuation is modular. For an integer matrix $g$ with $k$ rows the graph with error in $O[-n]^k$ has the length of the source by a shear. Its meet with the horizontal coordinate factor has the kernel length, and its join with that factor adds the image length to the length of the factor. This proves rank-nullity.

Reduction to a smaller window preserves (3) by direct image. The quotient rule for formulas pulled back from depth $j$ is immediate since the presented subgroup upstairs is identical and the added constant changes by $(n-j)m$. The unit has the prescribed $p$-torsion kernels, since $O$ is a subgroup of a rational space. Its $p^j$-multiple has length $n-j$. Also $p^j$ on the window of depth $n-j$ identifies it with the last $n-j$ layers at depth $n$, preserving lengths by the shift rule. These statements concern the ambient unit. Purity of the named inputs will follow in the limit.

## 4. Every formula has an ordinary limit

For any valid $B$ with affine shifts and dilated signed labels the difference
$$
         f_p(B,TX,T\beta+b)-T J(B,X,\beta)                            \tag{4}
$$
has a finite ordinary limit as $T\to\infty$. It is convex by `2. It lies between
$-m\|b\|_\infty-\log\det(BB^t)/(2\log p)$ and $m\|b\|_\infty$ by (1), homogeneity of $J$ and monotonicity and the common shift rule for $J$. Thus it is decreasing to a finite limit.

To see why (4) suffices for arbitrary systems, first let $B$ be an arbitrary integer matrix with $m$ rows on $l$ inputs as in (3). Write $D_\Lambda=\bigoplus_i\Lambda_i$. Using column lattices in place of labels and shifts, the exact length of $B(\bigoplus U_i)$ is
$$
 mn+ f_p\left(
 \begin{pmatrix}
          I_l&I_l&0\\0&B&I_m
 \end{pmatrix};\ D_\Lambda,O^l,O[-n]^m\right)
       -f_p\left([I_l\ I_l];\ D_\Lambda,O^l\right).                 \tag{5}
$$
Project the first presentation onto its upper rows. Its vertical kernel is exactly the image of the clipped inputs with the floor added, so this is AP-006.14c (4). Both matrices are valid. Each score is linear in $T$ up to a term having an ordinary limit by (4). Since the length lies in $[0,mn]$, the linear coefficients cancel. This proves convergence of all such image lengths.

Every formula is equivalent to $\exists y\in\bigoplus U_i: Ax+By=0$, including full names among the witnesses. Introduce a witness for each membership. Its length on $a$ free rows is $na$ minus the image length on the combined inputs $(E_n^a,\bigoplus U_i)$ plus the image length on the witnesses alone, by rank-nullity. This proves convergence for every formula. Write $w_{p,n}$ for the limit. The inclusions, quotient rules and rank-nullity persist. This construction uses the same $T\to\infty$ for all formulas without a choice of subsequence.

By [AP-006.14a (5)](cube-rigidity-for-the-local-volumes.md#1-statement) a pair sum has limiting length $n$ times its geometric rank. This includes a single step and gives the same formula on pair intersections by modularity. The image of $U_i$ modulo $p^j$ has length $j r(U_i)$ by the quotient convention, so $U_i\cap p^j E_n$ has length $(n-j)r(U_i)$. This equals the length of $p^jU_i$ by the ambient identification in `3. Hence the inputs are pure in length.

## 5. The ordered test in a finite window

Use the same notation $U_i$ for names in the geometric and local calculations. Start in $m$ rows with $D_U=\bigoplus_i U_i$. Add full integer columns $V=(v_1,\ldots,v_l)$ ending in the coordinate basis. Let $R_j$ be the geometric rank after $j$ additions, including $R_0=r(D_U)$. Give the additions nonnegative integer durations $t_j$ summing to $n>0$, and put $b_j=\sum_{h<j}t_h$. Set
$$
 \begin{split}
 \delta_p&=\sum_j t_j R_j-
       w_{p,n}\left(D_U+\sum_j p^{b_j}v_j E_n\right),\\
 a&=\big((r(U_i))_i,(R_j-R_{j-1})_j\big),\qquad B=[I_m\ V].
 \end{split}
$$
We claim, for all $z>0$ and all finite prime sets $P$,
$$
  \delta_p\ge0,\qquad
 2\sum_{p\in P}\log p\,\delta_p
               \le\log\det(B\operatorname{diag}(z)B^t)-a\cdot\log z. \tag{6}
$$

In the volume lattice form
$$
            K_T=D_\Lambda+\sum_j v_j O[-b_j],
      \qquad H_T=D_\Lambda+O^m.
$$
Write $J(K_T),J(H_T)$ for the geometric scores of the same column lists. The additions in $K_T$ lie in $O^m$ and contain the floor by the ending basis. So the pullback of the weighted local image is $K_T\cap O^m$ and has length
$$
                  mn+v_m(K_T)-v_m(H_T).
$$
Here $v_m(H_T)=J(H_T)$ by the exact pair calculation on each coordinate. On the geometric side
$$
               mn+J(K_T)-J(H_T)\ \longrightarrow\ \sum_j t_j R_j .
$$
Indeed the rank integrands cancel outside $[-n,0]$. On this band the full unit in $H_T$ cancels $mn$. For $-b_j-t_j<y<-b_j$ the remaining integrand is the rank after $j$ additions with initial cuts at $u_i+y/T$. These tend to the indicated cuts in rank, with constants taken as in `3. Thus
$$
                      \delta_p=\lim_{T\to\infty}
                                   (J(K_T)-v_m(K_T))\ge0 .
$$

To justify the price vector even for tied additions, first use shifts $-b_j-\epsilon j$ for the added columns, $\epsilon>0$. This changes either score by at most $m l\epsilon$. The shifts are now strictly ordered. At fixed $\epsilon$ every subgradient tends to $a$ as $T\to\infty$. For an added column take forward and backward differences over intervals shorter than half the neighboring gaps. The difference quotients are averages of the corresponding rank increases, converging to $R_j-R_{j-1}$ by the same cut convergence. For an initial column the part above level zero is its scalar integrated tail with derivative tending to $r(U_i)$. On the bounded band below zero down to the last addition the change under any fixed small shift tends to zero by the single-input rank bound and absence of boundary atoms. Below the band the basis is full. Constant labels at levels $\pm1$ have the same limits directly. This proves the subgradient assertion by the two difference quotients. Apply (1), let $T\to\infty$ at fixed prices and prime set and then send $\epsilon\downarrow0$, using the uniform bound on the shift error. This gives (6).

## 6. Recovery of the balanced comparison

For filtered columns use the [graph calculation of AP-006.13b `7](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/one-filtration-and-three-bit-changes.md#7-recovering-the-determinant-tests) on (6). In that calculation one starts with the input steps on auxiliary rows and zero on the target, and adds full graph columns. The length of the upper projection is the sum of the lengths of $U_i+p^{b_i}E_n$. Purity identifies the remaining image in the lower rows with the desired weighted filtered image. The extra lengths cancel exactly against the extra ranks times their durations. Minimizing the identity prices relative to the graph prices gives [AP-006.2 (4)](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/geometry-from-prime-power-tests.md#2-coupling-different-primes), with the conditional binary entropy term. All hypotheses needed for that calculation were proved in ``3–5. In particular at fixed $B$ the ordinary image lengths divided by $n$ recover the prescribed generic ranks as $n\to\infty$ by AP-006.2 (5). This identifies the rational pp ranks as well, so they have the disjoint products of the graded system.

Here are details on the one-frame local calculation. Work in the faithful finite levels obtained by [AP-006.2 ``3–4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/geometry-from-prime-power-tests.md#3-from-finite-lengths-to-compatible-levels), or take every inclusion up to length zero. The opposite cut of $-X$ at threshold $-u$ complements the cut of $X$ at $u$ for nonconstant scores, by the pair calculation. Complement constants literally. For any two cuts in the same frame the second and its complement split the first. Indeed the lengths of the two intersections add to the length of the first by the scalar pair law, and their mutual intersection has length zero. This applies to both halves of every splitting. The associated projections therefore commute, giving a direct sum over the cells of each finite family, in the faithful finite level (or after identifying length zero). For each cell summand \(C\subset E_n\) the split inclusion gives \(C\cap p^jE_n=p^j C\); this is the purity used below, not a claim that arbitrary pp kernels commute with reduction.

A cell is an intersection of chosen halves. Its length is **at least** $n$ times its geometric rank. Present the intersection as the kernel of successive differences on the direct sum of its inputs. Their lengths are known and the image length is at most $n$ times its rank by AP-006.2 (5). Summing over cells forces equality throughout. The cells reduce onto the corresponding cells at lower depths, since the images are included in those cells and sum to the ambient module. Hence on a cell of rank $q$, multiplication by $p^j$ has image of length $(n-j)q$ by the unit kernel formula. Smith reduction now computes every scalar matrix image in that cell as its ordinary length over $\mathbf Z/p^n$ times $q$. By the witness formula following (5) the same holds for all pp calculations. This proves the entire one-frame condition.

Physical equality, relabeling and padding hold by construction, including on all formulas by (5). For normalized copies apply the [harmonic repetition of AP-006.13b `5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/one-filtration-and-three-bit-changes.md#5-replication-and-the-gaussian-law) to the signed systems, using directly the weights $c_{N,h}$ of its (12) in place of each bit. The one-frame Gaussian laws are now exact at each $N$. After a common rearrangement on each repeated block the coefficient lists for any fixed normalized replication differ by $o(1)$ in Euclidean norm. Thus each input cut differs by $o(1)$ in generic rank distance and at each fixed depth in length distance, calculated in its own frame. This suffices for arbitrary systems by the input bounds for images and the witness formula. All equalities, products and (6) survive a common convergent subsequence of the countable tables. This is the only further compactness step here.

Consequently [AP-006.3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/balanced-tests-and-all-physical-flags.md), the [common maps](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/conditional-maps-on-the-original-marks.md), [their compositions](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/permutation-arrows-and-arithmetic-volume.md) and the [degree construction](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/48485e3abaedc8486ebb5d6b2154abf35f74b621/research/intrinsic-comparison/metric-degree-and-the-ordered-comparison.md) apply. The unresolved existence problem for an independent foundation has moved upstream. One still needs the positive scalar comparison and the independent geometric rank input, or a method of producing both from less structure.
