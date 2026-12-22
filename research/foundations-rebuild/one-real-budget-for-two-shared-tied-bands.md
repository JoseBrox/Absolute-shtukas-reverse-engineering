# Two tied bands with one shared source: an obstruction to neutral stabilization

**AP-007.25v.2.** An interacting-tie chart can have exact primewise raw minima and no common band-neutral primitive section attaining them. The obstruction below survives a score-zero original spectator plane and arbitrary primitive choices inside that plane. It comes from sharing one original source between two different physical score bands. The same original real determinant budget still pays the best common section, including its strictly positive compatibility cost.

## 1. The marked chart and results

Use the original AP-007.20d marks \(S_1,S_2,S_3\) at each end, on independent supports. Retain the AP25U four-pair columns: the right minus columns are \(e_1,e_2,e_3,e_4\), and
\[
 b_3=e_3+e_1,\qquad b_4=e_4+e_2,\qquad
 b_1=e_1+7b_3+2b_4,\qquad b_2=e_2+2b_3+7b_4 .
 \tag{1}
\]
Split the two early right times: \(0<t_1<t_2<t_3=t_4=t\). The right plus scores are \(S_1+t_r\); the first three minus scores are \(S_3-t_r\) and the last is \(S_2-t\). Write \(a_r=\Phi(t_r/\sigma_R)\), \(a_t=\Phi(t/\sigma_R)\). Require \(a_2-a_1=a_t-a_2\); such \(t_2\) exists by strict continuity of the normal distribution. Let \(d_1=t-t_1>d_2=t-t_2>0\). The two early pairs have different left additions \((d_i/2,d_i/2,0,d_i)\) on both signs of their respective left companions; the last two pairs have no addition. The low left score list is \((S_1+U,S_2-U,S_3-V,S_1+V)\), where \(V>0\) and \(U>V+d_1/2\). The corresponding left strict centers are \(d_i/2\) and zero. The left coefficient arrays are \(C(q_r)=(e_1,e_2,e_1+e_2,e_1+q_re_2)\), with \(q_{3+}=q_{4+}=q\) for any positive integer \(q\), and \(q_r=1\) elsewhere. There are \(m=8\) original coefficient rows.

Let \(P_v=\{S_1\ge-v\}\), \(R_v=\{S_3\ge v\}\), \(Q_t=\{S_2\ge t\}\) on the right, and \(P'_L=\{S_1\ge -V\}\) on the left. Put \(H_{12}=P_{t_2}\cap R_{t_1}\), \(H_{2t}=P_t\cap R_{t_2}\), and \(a_V=\Phi(V/\sigma_L)\). The tied cells are
\[
 \mathcal B_1=H_{12}\boxtimes P'_L,\qquad
 \mathcal B_2=H_{2t}\boxtimes P'_L,\qquad
 r(\mathcal B_1)=r(\mathcal B_2)=C=(a_t-a_2)a_V.
\]
Write \(h_i=(i+,4)\) for \(i=1,2\), and \(\ell_i=(i+,4)\) for \(i=3,4\). The original source \(h_1\) appears in **both** tied cells, whereas the new offer \(h_2\) appears only in the second. The respective raw two-lane offers, after the fixed preceding lanes, are
\[
 M_1=[q e_1,q e_2,(7,2)^t],\qquad
 M_2=[q e_1,q e_2,(7,2)^t,(2,7)^t].
 \tag{2}
\]
These are two different matrices on two physical bands of the same original graph, not separate repetitions of one matrix.

Fix the aggregate original profile that increases each \(h_1,h_2\) by \(C\) and decreases each \(\ell_3,\ell_4\) by \(C\), in unnormalized rank. All other labels are unchanged. The two normalized endpoint means move from nominal by
\[
                         (- (d_1+d_2)C/m,\ (d_1+d_2)C/m).              \tag{3}
\]
Take the actual windows at these centers in \(N\) disjoint copies, with tolerance \(N\eta_N\), \(\eta_N\to0\), \(\eta_N\ge2N^{-1/8}\), and common depth \(n_N=\lceil N^{5/4}\rceil\). The optional individual frequencies are the stated profile divided by \(m\).

**Primewise raw result.** The full original rank-correct raw charge, divided by \(N m^{N-1}\), tends to
\[
                            (2a_t a_V-2C)v_p(q)                       \tag{4}
\]
at every fixed prime, with or without the individual frequency tests. This uses full raw windows and neither coincident minima of literal sections nor a saturation.

**Common-section result.** Consider band-neutral, label-wise primitive sections: the non-tied strict pieces are retained; on each of the two tie cells each original offer may use any primitive subobject of its score-inert spectator (or primitive selection of the physical band with that spectator), and the selected direct sum is generically a section in that band. The two original tied bands and aggregate label ranks are retained. The lower bound also holds when maps across the two bands are allowed to be upper triangular in their original band filtration and the primitive associated graded sections have these properties. In this class a single section attaining the rates (4) at all primes does not exist. Its least possible weighted excess over those rates is
\[
                                      2C\log 2.                       \tag{5}
\]
The optimum is attained without adding a spectator, and an independent score-zero plane cannot lower it.

**Real budget.** Using one common set of prices on the shared original labels, the exact local log-squared determinant budget of the two cells is \(C(4\log q+2\log98)\). It pays the best common band-neutral section, including (5), with reserve \(2C\log(49/2)>0\). The resulting lower bound also holds for the capacity of the full original array. No equality for that larger capacity or uniform sum of moving finite-depth prime errors is asserted.

## 2. Actual right bands and the preceding primitive grades

The successive right pieces are \(P_{t_1},H_{12},H_{2t},Q_t\). The other complement \(R_t\) is the original graph \(w+\varphi(w)\) over \(Q_t\) into \(P_t\). Subtract \(\varphi\) of each \(Q_t\) coordinate on axes \(1,2,3\) from its \(P_t\) coordinate, leaving axis 4 untouched. This is an integral shear with integral inverse on the original primitive towers. The strict right bases are respectively
\[
 (b_1,b_2,b_3,b_4),\quad(e_1,b_2,b_3,b_4),\quad(e_1,e_2,b_3,b_4),\quad(e_1,e_2,e_3,e_4).
\]
They all have determinant one, by subtracting the displayed combinations in (1). In \(H_{12}\) the \(b_1\) expansion uses \(e_1,b_3,b_4\) only, and in \(H_{2t}\) the two negative high plus sources have expansions as in (1). The high plus sources on \(R_t\) leave actual residues \(2e_4\varphi(w)\) and \(7e_4\varphi(w)\) in \(P_t\): these are not discarded. But their source depths are at least \(d_1+(S_3-t)\) and \(d_2+(S_3-t)\), and every receiving coordinate in the strict section has nonnegative right score.

For a high minus \(i\) on its negative domain, use \(e_1=b_1-7b_3-2b_4\) or \(e_2=b_2-2b_3-7b_4\) in the applicable right basis. Its advantage into either low plus receiver is \(d_i+2(S_1+t_i)\), with the last term nonnegative. High plus 1 on both middle bands has advantage \(d_1\) into the two lows; high plus 2 on \(H_{2t}\) has advantage \(d_2\). Their high-minus components on those bands are strictly earlier away from the zero-score boundaries. All low negative sources have no positive left lag into a high or low receiver. The left lag from high class \(i\) to low is at most \(d_i\), and at most \(d_i/2\) for left labels other than 4. The possible lag from high 1 to high 2 does not create an extra tied channel: the expansions of the negative high sources into the middle and early sectors just displayed have no projection into the other high class, and on \(R_t\) their depths exceed that possible lag. These comparisons use the same-frame nested first and fourth left cuts, which allow the rational change of a fourth coefficient \(C(q_r)_4\) into a combination of the receiving fourth and first coefficients. The first score is strictly larger because \(U>V+d_1/2\).

Thus the strict nominal section gives the full generic flag of \(Z=X+Y\). The only positive-rank extra ties are those of (2) on the stated cells: right deficits \(d_i\) are canceled by the corresponding fourth left shift. The two low first lanes precede that tie by \(U-V>0\) on the same left input. The high-minus lanes precede by the indicated right margin and use the same high left flag. If the prospective low fourth score falls below its center zero, the complete low strict section fills at zero and the transfer is strictly earlier away from the boundary. All other equalities have zero-rank support on Gaussian band boundaries. Consequently one can choose any generic pair of offers on each tied cell while retaining the strictly earlier lanes, with unchanged total score distribution. In particular the profile (3) is realized by full h1 in \(\mathcal B_1\) and full h2 in \(\mathcal B_2\), with opposite low removals, or by both highs in \(\mathcal B_2\) and neither in \(\mathcal B_1\).

When using “earlier” in an integral comparison, fix a small \(\varepsilon>0\) and set aside the original bad strips: right negative score within \(O(\varepsilon)\) of zero; the \(R_t\) boundary \(S_3-t=O(\varepsilon)\); any left score just below its strict center; and the prospective tied low fourth score just below zero. Their image lies in a fixed generic \(K\) of rank \(O(\varepsilon)\). The other comparisons have a definite positive margin, sufficient for a common sufficiently fine score list. They can be checked on bounded primitive rectangle grids in each original column's own frame, leaving part of this margin before taking the rank and primitive limits. The tied equalities themselves are exact same-frame equalities on the original two bands, not grid approximations.

## 3. Exact full raw rates, including without type tests

For \(p=2,7\), use both original highs on \(\mathcal B_2\), and neither on \(\mathcal B_1\). The new selected determinant on \(\mathcal B_2\) is \(45\) on the two tied lanes and is a unit at these two primes. For every other prime, put high \(1\) on \(\mathcal B_1\) and high \(2\) on \(\mathcal B_2\), replacing opposite low offers. The retained low \(q\) in each band is multiplied by a unit entry \(2\) or \(7\). These sections have the **same** aggregate original profile and the same two centers. Their costs give the upper rate (4), and conditioning each section on the actual endpoint scores and optional label frequencies loses \(O(MN^{-1/2})\) rank, \(M=m^N\), by the conditional one-slot laws and independence of the disjoint copies. The same-depth length error is \(o(NM)\) and the tensor index is the one-slot index times \(Nm^{N-1}\), by the primitive product calculation. This also supplies near-full rank for the whole window.

For the lower bound fix \(p\), \(b=v_p(q)\), and price every high fourth original label, both signs of both early pairs, by \(p^b\). Keep \(Z=X+Y\). The priced nominal index adds \(b(A_1+A_2)\) to the nominal \(2a_ta_V b\), where \(A_i=\Phi((V+d_i/2)/\sigma_L)\). Its priced full scalar loss is exactly that index. Indeed on both tied cells every priced high low-lane projection is a same-threshold raw multiple of the corresponding nominal low lane, with coefficients given by the relevant entries of \((p^b/q)(7,2)^t\) or \((p^b/q)(2,7)^t\), integral at \(p\). These are concurrent original witnesses on \(H_{12}\) or \(H_{2t}\) and \(P'_L\). The whole integral residual vector, after subtracting these low multiples, lies **generically** in the strictly earlier high-minus or low-first components, by §2. Thus it belongs to the preceding primitive grade, regardless of possible nonunits in any auxiliary coordinate expression. The raw substitutions do not project by a rational inverse.

To justify equality of scalar loss, discard the fixed bad strips into \(K\) as in §2. For each grade the full raw contributions lie in the nominal raw grade plus the preceding primitive level and the primitive lift of \(K\cap F(u)\), where \(F(u)\) is the generic flag at that level. Take this intersection generically first and lift; no finite-depth commutation of an intersection with reduction is needed. The fixed nominal strict map contains a fixed prime power \(p^L\) of the ambient. By generic inverse uniqueness \(p^L\Lambda_p F(u)\) is in its nominal raw image at every level. The bad lift can therefore cost at most \(L\) times the successive ranks of \(K\cap F(u)\) modulo its preceding primitive part. These bounds telescope to \(Lr(K)\). The nominal graded charges telescope to the nominal index by the exact pre-reduction identity: the intersection of its selected image with the preceding primitive lattice is the image of its preceding primitive source. The first and last errors are bounded by \(L\) times the endpoint missing ranks. Expand the common score lists, then send the strips to zero. The whole-flag formula of AP-007.23e gives the priced scalar lower bound, and the nominal raw section gives the reverse. This establishes the scalar equality before invoking any endpoint or counting bound.

For untyped windows use the tilted direction
\[
                     D=X+d_1\,1_{\mathcal{H}},
\]
where \(\mathcal{H}\) is the group of all high fourth original labels, including both signs. In \(Z+uD\), the right scale becomes \(1+u\) and each high fourth shift gains \(ud_1\). The extra tie displacement of \(h_1\) into the lows is zero; that of \(h_2\) is \(u(d_1-d_2)>0\). Thus the one-sided first-order maximum is obtained by selecting \(h_2\) throughout \(\mathcal B_2\), which is precisely what the stated profile does. This first-order assertion can be obtained directly by the same primitive margin check. Off the tied cells, the possible perturbed excess is confined to the \(O(u)\) boundary strips of §2 (wrong-side high right lag can exceed the old gain only near a boundary), and enters by at most \(O(u)\) in score. On good tied pieces choose \(h_2\) and a same-score mate in \(\mathcal B_2\); all remaining good offers then lie in that selected flag at their own threshold. The modular rank estimate on the \(O(u)\)-rank bad strip times its \(O(u)\) score width gives a quadratic error. Hence
\[
 \frac{J(Z+uD)}m=\mu+u(\alpha_R+d_1\rho_{\mathcal{H}})+O(u^2),
 \qquad m\rho_{\mathcal{H}}=A_1+A_2+2C .
\]

An admitted word whose \(\mathcal{H}\)-frequency exceeds \(\rho_{\mathcal{H}}+\chi\), for fixed \(\chi>0\), satisfies one tilted upper cut a positive linear distance above its output mean for small fixed \(u>0\) and all large \(N\). This is an actual same-column inclusion from the two right/left endpoint tests. Output convolution and its variance bound give exceptional rank \(O(M/N)\) and raw length \(o(NM)\); no sum over probabilities of exponentially many words is used. On the other words, multiply the **whole** original good raw image by \(p^{\lceil bN(\rho_{\mathcal{H}}+\chi)\rceil}\) to put it in the priced good raw image, by the literal high-label counts. The latter is contained in the priced scalar cut at \(N(\mu-2\eta_N)\). AP-007.24b's fixed-dilation estimate for that cut, followed by its large-dilation limit, yields the normalized lower rate from the priced nominal scalar loss minus \(b(A_1+A_2+2C)\), after the negligible rank and exceptional-length corrections and \(\chi\downarrow0\). This is precisely (4). The same proof with the optional original frequency tests has no additional error. The genuine padded exact-type orbit follows using the typed-prefix lower and relaxed untyped-prefix upper containments of the earlier rectangle comparison.

## 4. Why one neutral section cannot realize all the rates

Work in the band-neutral class of §1. A score-inert spectator can be supplied by an original unused AP-007.20d plane, whose axes and diagonal give a primitive two-coordinate chart at all depths and whose weights in both score tests are zero. The following rank argument allows arbitrary primitive subobjects on such a spectator, and does not rely on testing only pairs of lines. Let \(u\) be the tied rank assigned to \(h_1\) on \(\mathcal B_2\). On \(\mathcal B_1\) it has rank \(C-u\). The prescribed gain \(C\) of \(h_2\), available **only** on \(\mathcal B_2\), forces that whole primitive source lane there. Write \(r_3,r_4\) for the retained ranks of the two low original offers on \(\mathcal B_1\). The generic section ranks and the total individual low counts give
\[
               r_3+r_4=C+u,\quad u\le r_3,r_4\le C,\qquad
    \text{low ranks on }\mathcal B_2:\quad C-r_3,\ C-r_4 .
\]

On these two tied grades first factor out \(q\) from each original retained low source. For uncapped indices this contributes \(2C v_p(q)\), independently of the selected primitive domains, by the scalar index rule before the generically full normalized map. The outside strict contributions are fixed, so the remaining integral index is exactly the excess over the primewise rate (4). The normalized low coefficient vectors are the two axes.

At \(2\), the first high vector \((7,2)\) reduces to the first axis, and the second high vector \((2,7)\) reduces to the second. On \(\mathcal B_1\) the second lane has rank at most \(r_4\), so the depth-one deficiency is at least \(C-r_4=r_3-u\). On \(\mathcal B_2\) the first lane has rank at most \(u+(C-r_3)\), yielding at least \(r_3-u\) again. The same argument modulo \(7\), where the alignments reverse, gives two deficiencies of at least \(r_4-u\). These are lower bounds on actual mod-prime images, hence on the respective uncapped excesses.

On \(\mathcal B_2\) quotient by the **full primitive** second high lane, whose coefficient \((2,7)\) is primitive. In this actual quotient of two coefficient rows, \(h_1\) is multiplication by \(45\) on its primitive rank-\(u\) domain: the functional \((7,-2)\) takes \((7,2)\) to \(45\). The normalized low images have integer scalar coefficients \(7,-2\). After removing the \(45\) from the high domain, the remaining map is still integral and generically full. Its nonnegative index shows an excess of at least \(2u\) at \(3\) and \(u\) at \(5\), regardless of the primitive spectator choices in the other original labels.

The joint weighted excess is consequently at least
\[
     2(r_3-u)\log2+2(r_4-u)\log7+u\log45
     \ \ge\ 2(C-u)\log2+u\log45
     \ \ge\ 2C\log2 .
\]
This bound is sharp: take \(u=0\), retain the original low 3 in \(\mathcal B_1\) and the original low 4 in \(\mathcal B_2\), with the full indicated high source in each. The two actual normalized determinants are \(2\) up to sign.

The argument permits band-upper-triangular filtered comparisons with the same primitive associated graded sources and targets. Indeed their uncapped index is the sum of the two graded indices, by the exact primitive successive quotient calculation (or ordinary triangular determinant on the two integral coefficient blocks), before any reduction. In particular adding a lift into the earlier physical band cannot remove the lower bound. We claim no impossibility for a comparison crossing the two scored bands in a genuinely nontriangular way, or for a different source assignment that does not retain the individual labelled primitive graded domains. Such a comparison would require additional marked compatibility; identifying the two bands solely by their equal rank is not score-preserving.

## 5. The common real budget

Use shared positive prices \(x,y,h_1,h_2\) for \(\ell_3,\ell_4,h_1,h_2\), respectively. The two local Cauchy--Binet polynomials of (2) are
\[
 \begin{split}
 P_1 &= q^4xy+q^2(4x+49y)h_1,\\
 P_2 &= P_1+q^2(49x+4y)h_2+2025h_1h_2 .
 \end{split}
\]
They use exactly the shared original \(h_1\) price and the same original low prices on both bands. In the prescribed profile the four combined counts across unit bands are each one. The local joint capacity is therefore the infimum of \(\log(P_1P_2/(xyh_1h_2))\), times \(C\). For fixed other prices the infimum in \(h_2\) is its limit at infinity, reflecting that its entire available band is selected. Put \(w=h_1/q^2\). After removing \(q^4\) the ratio is
\[
 \frac{(xy+(4x+49y)w)(49x+4y+2025w)}{xyw}.
\]
Minimizing over \(w>0\) by AM--GM gives \((45+\sqrt{D})^2\), where
\[
 D=\frac{(4x+49y)(49x+4y)}{xy}
   =196(x/y+y/x)+2417\ \ge\ 53^2 .
\]
Equality is possible at \(x=y\) with the minimizing \(w\). The exact local common budget is \(C(4\log q+2\log98)\). Twice the best common log index on the two cells, in the same normalization, is \(C(4\log q+4\log2)\). The reserve \(2C\log(49/2)\) is strictly positive even after the unavoidable compatibility excess. This is a joint calculation, not an average of independently optimized band prices or prime prices.

For the full original array \(B\), evaluate the ordinary \(\log\det(B\operatorname{diag}(z)B^t)\) at a single set of positive original prices. On each tied band keep its actual minor sum with all other earlier lanes fixed. Outside keep the nominal minor from its actual right and left sector. The left positive bands for the two high apertures and the low aperture are nested in the same \(S_1/S_3\) frame, and the outer graph is the same at their respective strict centers because their centered first threshold is always \(-U\). Thus their original product ranks legitimately average the minor bounds. The four tying columns contribute the displayed two polynomials with the **same** shared prices, and all other price terms cancel against the nominal marginal weights. Subtracting the full normalized section profile and taking the infimum gives the same local reserve in a lower bound for the full-array capacity, with twice the outside nominal index added to both sides. No equality in that full-array lower bound is claimed.

**Source and verification.** The building blocks are the original [AP-007.20d graph](rational-projective-heights-inside-one-row.md), the [critical preceding-grade comparison](the-prime-three-rate-on-the-critical-face.md), and the [two-prime actual count and padding proof](exact-two-prime-tradeoff-on-original-rectangles.md). The coefficient layout (1) is the interacting-tie \(7,2\) variant; only the early score times and their companion delays are split. The determinant and index claims for (2) use the explicit entries \(7,2\) and determinant \(45\); the band claim uses the original right expansions and the nonzero \(R_t\) graph residues recorded above. The result is a statement about one actual multiband chart, not a universal no-go for neutral stabilization or a statement about arbitrary raw selections.
