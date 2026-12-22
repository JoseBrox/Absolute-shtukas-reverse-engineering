# Lifting a common raw image through two original flags

**AP-007.25z.1.** The equality graph of two actual presentations admits compatible integral lifts at every level of two original flags under a precise raw crossing condition. There is also a constructive triangular lifting procedure. An original affine rectangle gives a sharp cyclic obstruction if the condition fails, without resetting the real metric or choosing different source matches at different primes.

## 1. The equality graph and its crossing defect

Let \(A:E_A\to V\), \(B:E_B\to V\) be the actual integral maps on the original named sources. On \(E=E_A\oplus E_B\) use the difference map \(C=[A,-B]\), the primitive equality graph \(R=\ker C\), and its actual common output \(\eta(x,y)=Ax=By\). If a source step is imposed in both presentations, take the indicated original primitive sublattice of E; do not take a fresh solution after reducing. In particular for two source sublattices U,W,
\[
 R\cap U\cap W
\]
is the original graph on their common restriction; when U and W are the direct sums of their prescribed steps in the two original presentations, its image under \(\eta\) is the intersection of the two literal images of the corresponding doubly restricted sources.

The following exact identity detects compatibility of two filtered patches:
\[
 \frac{R\cap(U+W)}{(R\cap U)+(R\cap W)}
      \;\xrightarrow{\ \sim\ }\;
 \frac{CU\cap CW}{C(U\cap W)}.                                    \tag{1}
\]
Send \(r=u+w\) to \(Cu=-Cw\). A different decomposition changes the value by \(C(U\cap W)\); conversely a lift of a shared output gives such an r. If \(Cu=Cz\) for \(z\in U\cap W\), the two summands \(u-z,w+z\) both belong to the respective kernels, proving exactness. This is an identity of actual integral groups, not a match of numbers after separately chosen primes or frames.

Assume the original source carries two finite increasing primitive flags \((U_i),(W_j)\) and each \(U_i+W_j\) is primitive in E. Then \(R\cap(U_i+W_j)\) is primitive in R. The sum \((R\cap U_i)+(R\cap W_j)\) is primitive in R exactly when the quotient (1) is torsion-free. Thus there is one integral decomposition of the graph splitting both flags if and only if all the displayed crossing defects are torsion-free. In the rationally strict full-rank case below they are finite, so this is precisely **vanishing**.

Here is the integral two-filtration argument used in that implication. For primitive flags \(F_i,G_j\) on a free lattice, simultaneous splitting certainly implies purity of all \(F_i+G_j\). Conversely put \(D_{ij}=F_i\cap G_j\) and use
\[
  D_{i-1,j}+D_{i,j-1}=D_{ij}\cap(F_{i-1}+G_{j-1}),
\]
which follows by decomposing an element as \(f+g\) and using nesting. The predecessor sum is primitive. Choose a complement \(H_{ij}\) to it in \(D_{ij}\). Induct using predecessor intersection \(D_{i-1,j-1}\): this gives \(D_{ij}=\bigoplus_{a\le i,\ b\le j}H_{ab}\), with both original flags split by that one lattice, simultaneously at all prime powers. Choices of complements need not be canonical and need not be orthogonal.

**Exact square criterion.** Suppose A and B have full rank and preserve both primitive flags relative to the same named target flags, with rational inverses preserving those flags too. This holds for square maps triangular in their actual common primitive rectangle cells with nonsingular diagonal blocks. Use two copies of that source chart and the original source maps. Then \(\eta:R\to K=L_A\cap L_B\) is an integral isomorphism: a common output has unique preimages, and those preimages lie in a named source flag precisely when the output lies in its corresponding target flag, by rational inverse uniqueness and source primitivity. In particular the image of the graph restricted to a common rectangle, or to the original source sum \(U_i+W_j\), is K intersected with the corresponding target lattice. It is not asserted that the sum of the two graph patches gives the latter intersection. The quotient on the right of (1) is finite by rational strictness, so its vanishing at every pair is the necessary and sufficient criterion for a single primitive graph construction realizing both original flags. For example, with the two names \(F_i,G_j\) reused on V, the obstruction can be read from the actual raw rows as
\[
 \frac{[(L_A\cap F_i)+(L_B\cap F_i)]
       \cap[(L_A\cap G_j)+(L_B\cap G_j)]}
      {(L_A\cap F_i\cap G_j)+(L_B\cap F_i\cap G_j)}.                 \tag{2}
\]
This test does more than certify each ordinary quotient in isolation: the primitive rectangle complements lift simultaneously to every pair of original steps. Coordinates do not imply that raw images after independent *fresh* reductions have the same property.

## 2. A constructive lifting rule, including nonsquare maps

In an actual jointly primitive rectangle chart let \(E_\gamma,V_\gamma\) be the source and output cells indexed by the product order; distinguished sources remain named within each cell. A map respecting both flags sends the cell \(\gamma\) into cells \(\delta\le\gamma\). Use \(E_{<\gamma}=\bigoplus_{\delta<\gamma}E_\delta\). Put \(D_\gamma=\pi_\gamma C(E_\gamma)\) and \(N_\gamma=\ker(\pi_\gamma C|_{E_\gamma})\). The exact local condition for lifting *every* diagonal kernel vector by correcting only earlier original sources is
\[
                  C(N_\gamma)\subseteq C(E_{<\gamma}).             \tag{3}
\]
This uses raw images, not primitive hulls and not primewise solubility. It is necessary and sufficient for those corrections by the definition of image. Since \(D_\gamma\) is free, split the map \(E_\gamma\to D_\gamma\) integrally. On each basis vector \(k\) of \(N_\gamma\), choose an actual earlier input \(u_\gamma(k)\) with \(Cu_\gamma(k)=Ck\); extend linearly. Then \(k-u_\gamma(k)\) is a lifted graph vector in the same original upper cell and its lower permitted cells. Together with the chosen lifts of \(D_\gamma\), this is an integral triangular change of the source basis with identity on diagonal blocks. It preserves every down-set of rectangle cells and is invertible by elimination. The \(C\)-images of the chosen lifts of all \(D_\gamma\) are independent across cells, because projection on a maximal cell of any nonempty support detects its own diagonal value. Thus the whole graph in every down-set is the sum of exactly the indicated lifted kernels, and their named witnesses and all reductions are fixed simultaneously.

In the nonsquare case this constructs a split **source graph**; it need not yet split the common output into raw cells. If such a split is required, apply the same test to \(\eta\) on the already lifted graph cells. A diagonal output kernel must have its actual residual in the image of earlier graph cells. This gives another integral correction algorithm. In the square criterion of §1 it is unnecessary because \(\eta\) is a filtered isomorphism onto the raw K. These steps allow integral combinations within the actual admissible earlier sources; they do not assert preservation of any separate assigned counts of individual input labels.

Here is a broadly usable native positive class. On each target cell take square maps \(A=T_A\operatorname{diag}(a_\gamma)\), \(B=T_B\operatorname{diag}(b_\gamma)\), where the \(T\)'s are arbitrary integral unipotent shears in the downward rectangle order, and \(a_\gamma,b_\gamma>0\) are independent cell scales. If \(\gcd(a_\gamma,b_\gamma)=1\) for each cell, a Bézout combination of the two actual source columns lifts every unit of its output cell under C; cancel the strictly earlier residual by the already lifted unit rows. Induction therefore gives \(C(E_J)=V_J\) on **every** ideal J. Despite this combined primitivity, the two original raw images may both have extensive nonunit indices (e.g. scale 2 and 7 respectively in every cell). The actual local equality graph has primitive generator \((b_\gamma,a_\gamma)\) on each cell direction, and its common output has diagonal multiplier \(\operatorname{lcm}(a_\gamma,b_\gamma)\). The proof gives the same corrected graph and raw common output on every lower ideal without fitting a basis to p, the depth, or one change of cut. Condition (3), and in particular this unit-pivot test, is sufficient; it is not asserted necessary for the more flexible simultaneous splitting of §1.

## 3. Native affine realizations and sharp arithmetic failure

The coefficient directions are the physical middle cuts of [AP-007.20d](rational-projective-heights-inside-one-row.md), with actual integral maps at each depth. In the finite original [CP105-R §§1–2](../intrinsic-comparison/four-letter-filtrations.md#2-rank-actions-and-addition) realization, two original local affine flags always have a common primitive adapted pair of physical directions: if their high marks differ, use that pair of marks; if they agree use any original primitive complement. Use independent products of these same pairs. The two genuine summed affine scores are simultaneously diagonal in that product chart, each with its own weight and threshold, not forced to have one common magnitude. Therefore taking actual sums of their word spaces produces joint primitive original flags at every threshold. All coefficient operators below act through the original native matrix units and graph identifications, not just through an abstract equality of dimensions.

For an active example take two aligned original slots and a third original slot with opposing orientations, each on a disjoint four-letter support. Typical true signed weights on the product are
\[
         X=2s_1+s_2+\epsilon s_3,\qquad
         Y=s_1+2s_2-\epsilon s_3,\qquad 0<\epsilon<1/4 .
\]
In the original finite sample model the displayed amplitudes multiply the actual positive Gaussian magnitudes on the respective slots. Fixed shears that flip one or more aligned low coordinates to high and keep the opposed slot fixed respect **both entire flags** at every sample, because both scores increase at all such moves. The preceding positive construction therefore gives one fixed native diagram for all levels of these two actual marked affine flags, not one preselected scalar gate. Further slots can be included as actual products. Nothing here identifies arbitrary mixes of more than two rebuilt frame magnitudes.

On an open set of original amplitudes near the displayed values and common centers near zero, \(X\ge0\) selects first-slot high and \(Y\ge0\) selects second-slot high. In either fixed third-site sector this has the genuine primitive rectangle
\[
        F=\langle e_0,e_1\rangle,\qquad G=\langle e_0,e_2\rangle
\]
with \(e_0=(+,+),\,e_1=(+,-),\,e_2=(-,+),\,e_3=(-,-)\) on the first two original slots. Put
\[
        A=\operatorname{diag}(d,1,1,1),\qquad
        B=(I+aE_{01}+bE_{02})A,\qquad d\ge2,\ a,b\in\mathbb{Z} .
\]
These two maps are native actual triangular maps: both nontrivial off-diagonal moves flip an aligned low to high, so they respect the entire score flags throughout the positive-amplitude model. Work in a fixed third-site sector or apply these same maps on both sectors.

For easier notation use the source copies of F and G when applying (1). The common source corner has \(C\)-image \(d\mathbb Ze_0\). The two arms have \(C\)-images \(\gcd(d,a)\mathbb Ze_0\oplus\mathbb Ze_1\) and \(\gcd(d,b)\mathbb Ze_0\oplus\mathbb Ze_2\). Hence their exact crossing defect is cyclic of order
\[
                         D=\frac{d}{\operatorname{lcm}(\gcd(d,a),\gcd(d,b))}. \tag{4}
\]
There is the identical obstruction directly on the common output:
\[
       K=\{z:z_0\in d\mathbb{Z},\ a z_1+b z_2=0\bmod d\}.
\]
Inside \(K\cap(F+G)\), the sum of the two literal single-flag output restrictions has index D. This is forced for an equal-output graph that keeps the original steps: replacing it by a split graph of that rank must lose this index on the union of the two earlier patches. Thus \(d=2,a=b=1\) is already a native failure of a lossless two-flag patching assertion, with a single actual extra dyadic digit. Other than requiring (2) to vanish, the exact smallest condition in this fixture is: for each \(p\mid d\), at least one of a and b is divisible by \(p^{v_p(d)}\). One fixed arm need not work at every prime. In fact \(d=14,a=2,b=7\) has zero obstruction even though each arm individually has a nonzero earlier leakage; it produces the actual split restrictions \(z_1\in7\mathbb{Z},\ z_2\in2\mathbb{Z}\).

In the original source the numerator on the left of (1) is primitive, so its relative capped deficit is \(\min(h,v_p(D))\) at ordinary depth h. In this example the **output** deficit is also exactly that clip in the original coordinates, not only in a relative abstract group. Locally let \(m=v_p(d)\) and \(u=v_p(a),v=v_p(b)\), exchanging arms to take \(u\le v\). If \(v\ge m\) there is no obstruction. Otherwise the two arm coordinates of the common lattice are generated by \((p^{m-u},0)\) and \((-\xi p^{v-u},1)\) for a unit \(\xi\), whereas their split sum has generators \((p^{m-u},0),(0,p^{m-v})\). The non-split generator has primitive second coordinate, and its order modulo the actual split reduction is exactly \(p^{\min(h,m-v)}\). This verifies cap compatibility without assuming fresh solving and raw reduction generally commute.

## 4. One transported real metric, but no absolute inference

Put the original determinant-one plane form \(Q=3^{-1/2}\bigl(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\bigr)\) on the marked plane and its tensor form on the word target; keep the chosen primitive source reference forms and their product on the equality graph. None of the basis corrections is declared to be isometric. For the square criterion the actual real graph has induced form on its common-output coordinates \(A^{-t}H_A A^{-1}+B^{-t}H_B B^{-1}\), not a newly chosen identity. Wherever two lattices have identical rational span, their covolume difference in that same real form is their exact log index. In the hostile rectangle the sum of the two graph patches costs \(\log D\) relative to their primitive combined graph; the actual raw output has the analogous exact same-metric difference. The finite-depth version uses its literal embedded floor. This is a relative determinant correction and a criterion for the simultaneous raw construction. It neither gives an absolute degree on arbitrary native charts nor reduces the unrestricted comparison to rank alone.

## 5. Companion for true affine cuts in different quotient sections

This companion does **not** assume the primitive rectangular chart of §2. Use the actual \(U_1(t),U_3(t)\) in the shared primitive quotient \(V=M/U_2(0)\). Their images \(P_1,P_3\) are primitive because their zero-chart complements to \(U_2(0)\) are literal. The equality relation retains both original preimages and imposes \(x-z\in U_2(0)\). In the normalized-copy setting of [AP25P](why-original-magnitude-cuts-do-not-align.md), there are levels t at which the two quotient pieces have positive one-sided rank discrepancy; in particular this holds at the sufficiently large levels covered there. This is the mismatch of actual magnitudes, not a simultaneous scalar law for three labels.

Here is the exact relation between original and freshly imposed finite constraints for this comparison. On the same target use literal p-floors \(I_i=\Lambda P_i+p^N V\), and their pre-reduction common output \(K_N=I_1\cap I_3\). Put \(J=\operatorname{im}(\Lambda P_1\to V/\Lambda P_3)\). Write \(w_h(J)\) for its raw capped length and \(e_h(J)=h\,r(J)-w_h(J)\). At an observation depth \(h\le N\), the actual debit of the first image over \(K_N\) is
\[
  w_N(J)-w_{N-h}(J).
\]
Indeed the quotient by the reduced \(K_N\) identifies with \(J_N/p^hJ_N\); a cap at N is applied to its actual quotient \(\Lambda P_1/( \Lambda P_1\cap\pi^{-1} p^NV)\), where \(\pi:V\to V/\Lambda P_3\). The fresh h-level debit would instead be \(w_h(J)\). Their difference is \(e_h(J)+e_{N-h}(J)-e_N(J)\), nonnegative and at most the total local index of J, by clipping each exponent. At h at least N the debit is exactly \(w_N(J)=N r(J)-e_N(J)\). The original three-cut sum \(U_1(t)+U_3(t)+U_2(0)\) bounds the total prime loss of J by the ordinary one-row sum estimate: the earlier primitive lattice \(U_3(t)+U_2(0)\) has already been quotiented, so the remaining raw index is the one of that same sum. In particular at the fixed positive-mismatch levels this gives a linear cofinal debit, with bounded total uncapped correction, for a comparison preserving the true output names and supplied quotient metric.

A positive family in the same comparison is obtained with N true independent summed slots, changing the original graph and score presentations on only k of them, but retaining their actual primitive equal-output relation. Compare each side to the *actual* cut of the shared \(N-k\) slots, with all changed slots unrestricted. Within each side's own valid scalar law, the shared sum is independent of the changed sum. Conditional on the latter, the discrepancy is contained in an interval of its absolute length. The centered Gaussian density bound and first absolute moment give symmetric rank discrepancy from the shared cut at most \(\pi^{-1}\sqrt{k/(N-k)}\) on each side, uniformly in the level. With equal marginal ranks the resulting one-sided rank discrepancy of the two cuts is at most that same bound. The literal \(14^N\) levels therefore give weighted equal-output debit \(O(\sqrt{Nk})\) when \(k=o(N)\). This is an approximate rank-and-index comparison of actual affine cuts, not an assertion that the two primitive flags now admit a common splitting or that all their magnitudes match.

**Checks and scope.** Independently checked 540 ideal identities by constructing primitive Bézout lifts in 90 distinct integral triangular squares, and 7,920 actual reduced congruence counts for the native obstruction. The comparison is on the original flagged source graph and its actual common output. It does not assert arbitrary replacement of source labels, integral splitting for more than two arbitrary original filters, or ambient saturation of the common raw image.
