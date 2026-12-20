# When sections on original adjacent faces agree

Keep the original d=(0,3,2) splitter, \(m=6,L=2,q=3\), fixed scalar g=7/5, numerical P/C cuts with color-3 phase sets \(\{0\}\) and \(I=\{0,1,5\}\), and both fine endpoint cuts on the same permitted installation. For each additional original direction \(h_r=(0,0,r)\), \(0\le r\le5\), activate \(d,h_r\) and leave every other coordinate at the far endpoint. These are simultaneous submodules of one original CP120-S box, not separate copies glued by matching dimensions. Their original d-faces coincide exactly. Keep all original labels on that shared face, and for new coordinates use distinct available original slots with the same strict level-band prescription for the corresponding phase. This is a fixed allowed placement of the finitely many displayed labels; no claim that an arbitrary previously frozen full fine histogram has such an extension. Rotate the actual labelled tuple, not newly matched scores. Sources/pinned offsets and opposite split proof: [the second-direction square](sixteen-letter-second-direction-square.md) and [the two-cut calculation](sixteen-letter-two-endpoint-fine-cuts.md).

## 1. Actual branches and exact fixed bad subspaces

On branch \(r\), use raw coordinates \(a_j,A_j,b_j,B_j\) at \((x_d,x_{h_r})=(0,0),(0,1),(1,0),(1,1)\). The complete old shared raw face \(E=\langle A_j,B_j\rangle\) has rank12. Write \(\varphi(j)=j\) on I and \(j-3\) otherwise. Use the same original split good axes \(B'_j=B_j+A_{\varphi(j)}\), \(\beta_j=b_j+a_{\varphi(j)}+A_{\varphi(j)}\). The smallest split-coordinate hull \(H_r\) of the two whole raw far faces \(E\) and \(E_r=\langle b_j,B_j\rangle\) has rank21, keeping the 12 goods, all far \(A\), and near \(a_I\). It is simultaneously a raw coordinate module, with the three near \(a_I\) appended to the rank18 raw face sum. The two far faces share their true top \(B\), with comparisons and strict endpoint marks restricted from the one source.

The actual original color-3 columns are
\[
\widehat U_l=B_l,\quad \widehat V_l=A_l+B_{l+2},
\qquad U_l=b_l+B_{l+r},\quad V_l=a_l+b_{l+2}+A_{l+r}.
\]
Full P and C use the original phase sets on all four types, with no deletion of mixed columns. Their bad-coordinate parts in the split basis are
\[
-A_l,\quad A_l-A_{\varphi(l+2)},\quad
-a_l-A_l-A_{\varphi(l+r)},\quad
a_l-a_{\varphi(l+2)}+A_{l+r}-A_{\varphi(l+2)}.
\]
It follows integrally that \(\operatorname{pr}_{\rm bad} C\) is the coordinate sublattice
\[
L_r=\langle a_I,A_I,A_j:j\in J_r\rangle,\qquad J_r=(I+r)\setminus I.
\]
In fact the \(\widehat U_l\) recover \(A_I\), the \(U_l\) then recover \(a_I\), and the \(V_l\) recover the extras by unit coefficients.

The only vertical P direction is zero. For C its exact bad vertical is \(\langle A_5,z_r\rangle\) for \(r\ne3\), with
\[
z_0=a_5+A_5,\quad z_1=a_5+2A_0,\quad z_2=a_5+2A_1,\quad
z_4=a_5+A_3,\quad z_5=a_5+A_4;
\]
for \(r=3\) it is just \(\langle A_5\rangle\). Proof: five good \(\widehat U,\widehat V\) pivot in the top phases \(0,1,2,3,5\), and five \(U,V\) pivot in the same near good phases. Their one remaining near overlap is \(V_5-U_1\) whose good coordinate is \(-B'_{1+r}\); if \(r=3\), this gives a new unit pivot \(B'_4\); otherwise subtract a top column with that good phase. Together with \(\widehat V_5-\widehat U_1=A_5\), this yields the displayed primitive verticals. For P, all four columns have distinct own block good pivots. These arguments and the replay use only units for elimination.

Let \(q\) kill a primitive bad submodule \(K\), and \(s\) be a common section with both literal endpoint fine cuts, all named marks, and both whole original raw faces retained. Let \(R=1-sq\). In the two-endpoint joint cells each good axis is distinct from every bad slot, so \(R\) vanishes on all good axes. On the whole adjacent \(E_r\), the good projection is a bijection onto all good coordinates, so \(s\) must fix each original adjacent-face column. Its \(\widehat U_l,U_l\) submodule in particular forces \(R(a_I)=R(A_I)=0\), by their exact bad coordinates. Preserving the common whole E forces \(R(A)\subset A\). Consequently \(K=\operatorname{im}R\) is contained in the far bad A-space. Neither mixed \(z_r\) nor a nonzero combination with its unit near part can be killed, and \(A_5\) is already fixed. Thus \(K\cap C=0\) and marked commutation forces \(R(L_r)=0\). Conversely, a bad retraction onto a primitive subspace of A annihilating \(L_r\) respects both entire raw faces, the selected C/P on the whole hull and both faces, and both endpoint fine cuts: all bad tags share one cell; the adjacent E_r has bad support only in \(a_I,A_I\); the common E is preserved by construction. The old actual intersections of all retained marks are carried on each quotient (use the same section on their images).

The six precise local requirements are
\[
(J_0,J_1,J_2,J_3,J_4,J_5)=(\varnothing,\{2\},\{2,3\},\{2,3,4\},\{3,4\},\{4\}).
\]
Each branch has sharp \(18+|J_r|\) ambient receiver rank, and its common face has sharp \(9+|J_r|\) image rank. In particular these are assertions with full original face arrows retained, not merely P/C on two separated copies.

## 2. Same actual quotient maps and equal ranks, but incompatible sections

Take the actual two branches \(h_2=(0,0,2)\) and \(h_4=(0,0,4)\). Each locally has a sharp rank20 receiver and shared-face rank11. Choose the very same primitive killed line \(K=\mathbb Z k\), \(k=A_2+A_4\), on their literally common E. This is a complement to each local fixed lattice in the three extra far directions. Define
\[
R_2(A_4)=k,\quad R_2(A_2)=0;\qquad
R_4(A_2)=k,\quad R_4(A_4)=0,
\]
zero on every other coordinate. Each is an integral retraction, carries both whole raw faces and every required fine and native P/C mark, and induces the SAME quotient \(E\to E/K\) on literally shared labelled inputs. The local quotient squares themselves commute without any relabel. But the sections on \(q(A_2)\) give \(A_2\) and \(-A_4\), with primitive difference \(-k\). No alternative common sections at the two minimal ranks can repair this: any common section would annihilate both \(L_2\) and \(L_4\) on their shared labels, fixing all A, and it already fixes the near bad directions in both branches. Thus both original rank21 hulls must be retained fully; equal cardinality/rank and even the same exact quotient map on the overlap do not give naturality of the lifts.

There is an actual weighted-row witness on the common face, not just a naked bad coordinate. Let \(u_0=\widehat U_0\) be the original common P generator in physical leg 1, use \(q(A_2)\) as the leg-2 spectator, and common visible good \(q(B'_5)\) as leg-3 spectator. This element lies in the shared original first summand P(1) of \(P(1)+C(2)+2P(3)\), with the original inactive spectator modules, and so in both carried rows. The difference of the two lifted product sections on it is
\[
-u_0\otimes (A_2+A_4)\otimes B'_5 .
\]
This is an actual primitive nonzero row element before and after every nonzero prime-power reduction. The local full sections work independently, and even agree on the active native P/C inside E, but on a genuine weighted row they see the common face in a spectator position. Changing labels on \(E/K\) cannot repair a square required to commute with the raw quotient, which is surjective onto that overlap. Weighted Smith profiles of the overlapped projected matrix cannot distinguish these two choices of section on that same matrix. No assertion is needed about the full weighted profiles of the two different branches.

## 3. Exact compatibility criterion and positive control

For any \(m\) distinct such \(h_r\) branches, their actual sum of split hulls has dimension \(12+9m\). Indeed each contributes one new near raw block of six good directions and three bad \(a_I\), and all share exactly the old E. There are no additional two-near-direction source addresses in this sum. The full native P/C on this sum equal the respective sums of actual native P/C on the branches: each \(H_r\) is a raw coordinate span invariant under the original \(B_3\) and its inverse, so after pulling back by this same literal \(B_3\) the phase selection distributes over the raw coordinate support union. In particular there is no hidden substitution of an arbitrary face sum for the full marked cut on this carrier. Each original raw face and every overlap remains a marked submodule.

Set \(J=\bigcup J_r\). Any commuting family of sections must fix the literal shared far labels \(A_{I\cup J}\), and the individual near \(a_I\). The exact common receiver rank is therefore \(9+9m+|J|\) on the sum, \(18+|J|\) on each branch, and \(9+|J|\) on the shared E. Attain jointly by coordinate kill of the shared far labels outside \(I\cup J\), and the same literal coordinate section on every branch and on the sum. This preserves all actual marked intersections and literal weighted rows by functorial linear restriction, over every finite modulus; there are no hidden powers of a prime. All individual sharp ranks can hold simultaneously if and only if all their \(J_r\) agree. In particular \(m=2,J=\{2,3,4\}\) in the incompatible equal-rank example: sharp common receiver on the true branch sum has rank30 (both locals 21 and common E 12).

A positive control outside this one-parameter family: the two original directions (0,0,2) and (0,1,2) have the same fixed bad submodule \(a_I,A_I,A_2,A_3\), and the same canonical coordinate kernel \(\langle A_4\rangle\). The only change in adjacent raw good corrections is the extra far phase \(\varphi(j)+1\) at negative good \(j\), which is in \(\{0,1,2\}\) and not \(A_4\). Both therefore admit the same exact overlapping rank20 section, with the entire distinct adjacent raw faces retained. The union needs rank29 and the common old face rank11. Again this is an actual original common-label diagram, not identical recognition of distinct extra directions.

This result concerns the shared sums of the displayed actual branch hulls and their two-endpoint fine marks. It does not assert anything about adding every two-near-direction box address or other comparison architectures. Portable exact replay independently constructs all selected full and restricted columns, confirms the bad support/vertical lattices by integral unit elimination, and checks the identical-kernel lifts and whole faces: [the exact arithmetic replay](../../computations/sixteen-letter-branch-section-naturality.js).

## 4. Exact Smith factors of the section discrepancy on the actual shared weighted row

For the specific same-kernel pair of §2, the entire weighted discrepancy has **166 unit factors and 39 factors two**. This measures the difference of the two product sections on the exact shared projected row; it does not identify a real or intrinsic height. Let \(Q_0\) be the ten-dimensional sublattice of \(E/K\) on the six good axes and the bad \(A_0,A_1,A_3,A_5\), and \(w=q(A_2)\). The original common active \(P,C\) are in root \(\otimes Q_0\). Thus the shared projected row \(I=P(1)+C(2)+2P(3)\) splits directly by the subset \(S\) of spectator slots carrying the special \(w\). The first terms cannot be active on positions in \(S\). The difference of sections on that entire summand is tensoring on those positions by
\[
\bigotimes_{i\in S}(A_2-k)-\bigotimes_{i\in S}A_2.
\]
For \(S\ne\varnothing\) this is a primitive vector: the first designated \(k\)-position with \(A_2\) in the others has coefficient minus one. The target blocks with different \(S\) are disjoint integral coordinate blocks after using the original decomposition \(E=s_2(Q_0)\oplus\mathbb Z A_2\oplus\mathbb Z k\). Thus the discrepancy on each nonempty \(S\) has exactly the Smith factors of the original shared row on the remaining active slots; for \(S\) empty it is zero, and all three special gives no active input.

For each nonempty proper \(S\) write \(U_S\) for the unweighted sum from active legs 1/2 and \(V_S\) for its augmentation by the unweighted active leg 3. The actual row is \(U_S+2V_S\). Direct original signed-column assembly in the ten-coordinate complement gives the following exact unit pivot lattice ranks (both unweighted sums are primitive):
\[
\begin{array}{c|rrrrrr}
S & 1 & 2 & 3 & 12 & 13 & 23\\
\operatorname{rk}U_S &60&20&78&0&6&2\\
\operatorname{rk}V_S &78&39&78&2&6&2 .
\end{array}
\]
Therefore the difference has \(\sum\operatorname{rk} U_S=166\) units and \(\sum(\operatorname{rk} V_S-\operatorname{rk} U_S)=39\) twos. At depth \(h\) its image length is \(166h+39(h-v_\pi(2))_+\). At odd residue primes it already has all 205 active factors in the first layer; at a dyadic first layer only the 166 unit factors show. Reproducible unit elimination with no nonzero residual: [exact unit-pivot replay](../../computations/sixteen-letter-branch-weighted-discrepancy.js). This numerical profile is for the specifically exhibited same-kernel section pair, not a sharp universal minimum over all possible incompatible section choices.

The same numerical profile holds for all product section pairs with a common primitive killed line and both local ranks 20. Indeed for any common generator \(k\) the coefficients of \(A_2\) and \(A_4\) have absolute value one, since the two forced primitive bad subspaces are respectively the kernels of the local retractions. The two lifts agree on \(Q_0\) and differ on \(w=q(A_2)\) by a unit multiple of \(k\). Then \(E=s_2(Q_0)\oplus\mathbb ZA_2\oplus\mathbb Z k\) again, and the same exact tensor calculation applies. No minimum for arbitrary nonproduct global sections or distinct raw quotients is asserted.
