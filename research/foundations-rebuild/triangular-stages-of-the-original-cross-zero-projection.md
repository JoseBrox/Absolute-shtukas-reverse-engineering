# Triangular stages of the original cross-zero projection

**AP27BA.** The original cross-zero map from the negative \(S_1\) source in the second zero direction \(e_2\) to the positive \(S_1\) receiver in \(e_1\) factors through two opposing triangular changes of grade. Its matched radial Schur pivot is an ordinary isomorphism; if the direct block is too small, both actual tail legs are necessary. On separated score rectangles, some intermediate grade must meet many input or output blocks. There is also a logarithmic alternative between the actual product ranks and later intermediate contributions. Neither assertion gives a square-root lower or a sub-square-root upper for the separated sum of ranks.

Work in the [original ordinary signed table](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), with the original three paths \(U_i(t)\) and zero graph used in [AP27AV §3](raw-crossing-ranks-on-separated-original-score-bands.md#3-the-lower-separated-rectangle-area-floor-and-exact-projection-leakage). Scores are in standard normal units. Write \(w_{p,h}\) for the image length at ordinary depth \(h\) in this table, normalized per physical row without dividing by \(h\), and \(r_\star\) for generic rank when \(\star=\mathbb Q\) or original ordinary depth-one rank when \(\star=3\). Complements used below are the original complementary pair cuts, not independently chosen residue bases.

## 1. Simultaneous zero-carrier marks and the two genuine triangular stages

Use the original zero complements \(U_1(0),U_2(0),U_3(0)\) and actual graph isomorphism to write \(X=A^2\), with the three zero directions \(e_1,e_2,e_1+e_2\). For \(r\ge0\), write \(A_i(r)\subset A\) for the actual positive radial tail \(U_i(r)\) in its own zero direction. Let \(B_i(r)\subset A\) denote the image of the negative mark \(U_i(-r)\) in the quotient by \(U_i(0)\) using either of the other zero directions as coordinate; changing between them changes only a unit sign. For each distinct \(i,j\), the actual original opposite pair gives
\[
                        A_i(r)\oplus B_j(r)=A.
\]
These are ordinary primitive decompositions at every depth, not maps inferred from generic dimension. The two sides of the original AV cross-zero rectangle lie in the \(e_2\) and \(e_1\) zero directions respectively. Its source at negative \(S_1\) score with magnitude in \([a,b]\), \(0<a<b\), is \(A_2(a)\cap B_1(b)\) in residual coordinates; its receiving positive \(S_1\) grade is \(A_1(a)\cap B_3(b)\). The original zero graph projection from \(e_2\) to \(e_1\) along the third arm is \(-1\) in these residual coordinates. The sign is harmless for rank and equals the literal map, not a canonical scalar coupling.

On one finite radius mesh including the source and receiver endpoints, and one last unsplit infinite tail, write
\[
   E_{21,i}=A_2(r_i)\cap B_1(r_{i+1}),\quad
   E_{23,i}=A_2(r_i)\cap B_3(r_{i+1}),\quad
   E_{13,i}=A_1(r_i)\cap B_3(r_{i+1})
\]
with the evident last-tail conventions. The three arrays split \(A\) in their own actual pair frames, at every ordinary depth and generically. The transition from \(E_{21}\) to \(E_{13}\) is \(-D U\), where \(U:E_{21}\to E_{23}\) and \(D:E_{23}\to E_{13}\) are the two identity-coordinate transitions. The former preserves every common **decreasing** tail \(A_2(r)\), so \(U_{ci}\) can only connect \(c\ge i\). The latter preserves every common **increasing** prefix \(B_3(r)\), so \(D_{jc}\) can only connect \(j\le c\). Their same-grade diagonal maps are the actual isomorphisms through the respective shared quotient, not just equal dimensions.

Hence an AV cross-zero block from source radius \(a>b\) to receiving radius \(b\) has the exact ordinary factorization
\[
                      M_{ji}=-\sum_{c\ge i} D_{jc}U_{ci}.              \tag{1}
\]
Every possible path goes through an **actual separated downward block** of \(D\) with intermediate radius at least the source radius. Changing the source complement within its own common A₂ flag cannot by itself create that downward transfer. All maps represent finite sums, projections and inclusions on the specified ordinary decompositions. Their reduced actions are the reductions of these same maps; no new kernel or choice of residual basis at \(p=3\). On the AV box the small low receiver lies in \(B_3(1/32)\), while the whole source lies in \(A_2(7/32)\); their intersections vanish in the actual ordinary table, so (1) is entirely projection leakage.

## 2. A raw same-window Schur pivot and its forced return path

For \(0\le a<b\), use the actual decompositions
\[
 A_2(a)=C\oplus A_2(b),\quad C=A_2(a)\cap B_1(b),\qquad
 A_1(a)=F\oplus A_1(b),\quad F=A_1(a)\cap B_3(b).
\]
Let \(K_t,L_t\) be the actual projections onto \(B_3(t)\) along \(A_1(t)\), \(A_2(t)\), respectively. The tail map \(H_t=(1-K_t)|_{A_2(t)}\) to \(A_1(t)\) is an **ordinary isomorphism**, with inverse \((1-L_t)|_{A_1(t)}\), since both tails complement the same primitive \(B_3(t)\). In the above splittings, the matrix of \(H_a\) is
\[
 \begin{pmatrix}
  F_{11}& F_{12}\\ F_{21}&H_b
 \end{pmatrix},
 \qquad
 F_{11}=(K_b-K_a)|_C,\quad F_{12}=(K_b-K_a)|_{A_2(b)},\quad
 F_{21}=(1-K_b)|_C .
\]
This is a genuine \(2\times2\) block over actual module maps. A sign from the cross-zero graph can be put on the entire equation.

For \(x\in C\), \(H_b^{-1}F_{21}x=(1-L_b)x\), because \(K_b x\in B_3(b)\) and \(1-L_b\) kills that common prefix. Thus the literal Schur pivot is
\[
 F_{11}-F_{12}H_b^{-1}F_{21}
   =(1-K_a)L_b|_C:
   C\ \xrightarrow{\ L_b\ }\ A_2(a)\cap B_3(b)
      \ \xrightarrow{\ 1-K_a\ }\ F .                                 \tag{2}
\]
Both arrows are ordinary isomorphisms through the actual shared complements: the first reselects the complement to \(A_2(b)\) in \(A_2(a)\), and the second reselects the complement to \(B_3(a)\) in \(B_3(b)\). Consequently at every ordinary prime and depth \(n\),
\[
 n(\Phi(b)-\Phi(a))
  \ \le\ w_{p,n}(\operatorname{im}F_{11})+
         \min\bigl(w_{p,n}(\operatorname{im}F_{12}),
                   w_{p,n}(\operatorname{im}F_{21})\bigr).
 \tag{3}
\]
Use ordinary rank/length subadditivity for the sum in (2) and the image length bound for each composition. The generic analogue replaces \(w_{p,n}\) by rank and omits the depth factor. Thus any shortage of the literal matched radial cell must be supplied by **both** tail legs. Clearing the late leg in the target without auditing its source would discard this native obstruction. Despite (3) the tail can carry many such pivots; same-window deficits alone do not add to a lower bound on one fixed separated rank-grid sum.

## 3. A square-root support-degree obstruction, and removal of the unsplit tail

Let the AV score rectangles be divided by a common width-\(\theta\) grid. Restrict throughout to full interior cells in both short sides of \(\mathcal B\). There are \(\Omega(\theta^{-2})\) distinct source/receiver cell pairs. By [AP27AV (4)](raw-crossing-ranks-on-separated-original-score-bands.md#3-the-lower-separated-rectangle-area-floor-and-exact-projection-leakage) each actual \(M_{ji}\) has depth-one \(3\)-adic rank at least \(c_{\mathcal B}\theta^2\), with \(c_{\mathcal B}>0\) uniform. Use the same grid in the radius carrier (score reflection on the source only) up to any fixed \(L\) above the box, and include the actual final radial tail as one extra intermediate cell. There are \(n_L=O_L(1/\theta)\) intermediate cells. Since (1) is a sum of actual compositions, at least one of its compositions for each \((i,j)\) has rank at least
\[
                       c_{\mathcal B}\theta^2/n_L .
\]
This uses subadditivity and then the pigeonhole principle; a generic map is not substituted for a vanishing raw map. In particular both constituent blocks have raw rank at least this threshold. For intermediate grade \(c\), let \(u_c\) count original AV source bins whose \(U_{ci}\) passes that threshold, and let \(d_c\) count original AV receiver bins whose \(D_{jc}\) passes it. Every input-output pair must occur in at least one of these bicliques. Hence
\[
 \sum_c u_cd_c\ge \#\{\text{source bins}\}\#\{\text{receiver bins}\}
                  \ \gg \theta^{-2},\qquad
               \max_c \max(u_c,d_c)\gg_L\theta^{-1/2}.                 \tag{4}
\]
The same calculation works separately with generic rank. This is a genuine square-root obstruction to **both stages being uniformly sub-square-root block-sparse**, even counting only the specified positive original raw ranks. It is not a square-root lower for the sum of ranks: that threshold is only of order \(\theta^3\) and simultaneous path multiplicities may overlap after mapping.

If the final unsplit tail is undesirable, take \(L=L(\theta)=O(\sqrt{\log(1/\theta)})\) large enough for \(\overline\Phi(L)< c_{\mathcal B}\theta^2/2\), for example using the Gaussian exponential bound. The actual primitive tail \(A_2(L)\) through which its path factors then limits that entire contribution to less than half the raw rank lower of each AV cell. Thus the finite intermediates alone must provide a composition of rank \(\gg\theta^3/\sqrt{\log(1/\theta)}\) for every cell pair. The same biclique argument yields
\[
       \max_{\text{finite }c}\max(u_c,d_c)
                    \ \gg\
            \theta^{-1/2}\bigl(\log(1/\theta)\bigr)^{-1/4}
\]
with this lowered rank threshold. This step uses a true primitive tail bound, not a heuristic removal of a far score range. The witnessing intermediate grade may still move with the mesh.

## 4. Direct blocks or later contributions on a separated rectangle

Fix any compact radial interval \(I\) with nonempty interior in \((0,\infty)\), for instance \(I=[1/8,3/16]\). Its reflected score rectangle \(-I\times I\) in this example has gaps in \([1/4,3/8]\), below the two original W gaps. Use a uniform radial mesh of width \(\theta\), considering full cells of \(I\). By [AP27AT §7](original-gaussian-projection-profile-and-rank-variation.md#7-actual-logarithmic-divergence-in-every-diagonal-neighborhood), the off-diagonal grid rank sums of both \(U\) and \(D\) on \(I\times I\) grow at least logarithmically, separately in both sorts:
\[
 V_U(I,\theta)\ge c_I\log(1/\theta),\qquad
 V_D(I,\theta)\ge c'_I\log(1/\theta).
\]
For \(U\) this is the original positive-\(S_2\) same-side transition, with the common positive tail \(A_2\) and partners \(1,3\). For \(D\) it is the original negative-\(S_3\) transition, with partners \(2,1\) and common negative extension \(B_3\), reflected into radial coordinates. Its signed zero projection is \(-1\), so its original ranks equal those of \(D\). The named path permutations and these two actual marked frames, rather than a scalar law on three scores, identify the ranks to which AP27AT applies.

For off-diagonal radial indices \(i,j\) within \(I\), put \(c_0=\max(i,j)\) and write
\[
 -M_{ji}=P_{ji}+L_{ji},\qquad
 P_{ji}=D_{j,c_0}U_{c_0,i},\qquad
 L_{ji}=\sum_{c>c_0}D_{jc}U_{ci}.                                   \tag{5}
\]
Since one factor in \(P_{ji}\) is the corresponding ordinary grade isomorphism, \(r_\star(P_{ji})\) is \(r_\star(D_{ji})\) if \(j<i\), and \(r_\star(U_{ji})\) if \(j>i\). Let \(V_M,V_L\) be the off-diagonal sums of the respective block ranks. Rank subadditivity now gives
\[
 V_M+V_L\ge V_U+V_D\ge c\log(1/\theta).                               \tag{6}
\]
More precisely, the total failure of rank additivity in (5) satisfies
\[
 \sum_{i\ne j}\bigl(r_\star(P_{ji})+r_\star(L_{ji})
                      -r_\star(P_{ji}+L_{ji})\bigr)
             \ \ge\ 2(V_U+V_D-V_M).
\]
Thus bounded separated \(V_M\), if true, requires a logarithmically growing nonadditivity with the later terms. This is a restriction on such an upper proof, not a lower for \(V_M\) alone.

The last genuine primitive grade \(A_2(R)\) above the final mesh level contributes at most \(\overline\Phi(R)\) to the rank of any one block in (5). Choose a final mesh level \(R\ge\sqrt{8\log(1/\theta)}\) within one mesh step of that value. Then \(\overline\Phi(R)\le\theta^4\). Removing just this last grade changes each of \(V_M,V_L\) by at most \(O_I(\theta^2)\); the change in the sum of rank nonadditivities is also \(O_I(\theta^2)\). In particular (6) still holds with \(V_M\) the original product and \(V_L\) computed from just the finite later grades, up to \(O_I(\theta^2)\). This does not select a fixed cutoff independent of the mesh.

One can also see the effect pair by pair. In the actual same-side transition take source and receiver bins \([s,s+\theta]\) and \([s+k\theta,s+(k+1)\theta]\), for any fixed integer \(k\ge1\). Put \(T=1/\theta\), and take AP27AT’s unshifted anchors
\[
 A=-(s+\theta/2),\qquad V=-(s+(k+1/2)\theta)+1/(2T).
\]
Then the moving bands have exactly the two bin centers, widths at most \(\theta\), and scaled gap \(T(A-V)=k-1/2>0\). The bins contain the bands in their own actual frames, so their block rank is at least \(2I_{T,\star}((A+V)/2,A-V)/T\). The [positive fixed-scaled-gap profile of AP27AT §§2–3](original-gaussian-projection-profile-and-rank-variation.md#3-a-nonzero-profile-at-every-fixed-scaled-gap-for-generic-rank-and-p3) gives a lower \(c_k\theta\), uniformly with both centers in a fixed compact interval. Apply it in \(+I\) for \(U\) and in \(-I\) for \(D\). In particular every adjacent radial pair away from the endpoints has \(r_\star(P_{ji})\ge c_1\theta\). An area-scale upper \(r_\star(M_{ji})\le C\theta^2\), if it holds on the original separated rectangle, would require a later rank of at least \(c_1\theta-C\theta^2\) on each such pair, with at most an extra \(O(\theta^4)\) loss from removing the far tail.

The opposite triangles, sparse-factor obstruction, and later-rank requirement concern the original marked projection. The sharp growth of the rank sum of its separated blocks, the fixed-gap curvature, and any comparison of actual scored windows remain unresolved here.
