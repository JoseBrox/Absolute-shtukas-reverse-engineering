# Two interacting ties in one marked right sector

Two tied repairs need not have independent arithmetic prices. The original marks below give two source columns with two simultaneous receiving directions on one primitive cell. Each isolated repair saves \(k\) units of dyadic index, but making both saves only \(2k-1\). This interaction persists in the full raw endpoint windows, even when no individual label counts are imposed.

## 1. The original chart and the statement

Use the three pairwise opposite marked scores \(S_1,S_2,S_3\) of [AP-007.20d](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths) at each end, on disjoint supports. Take \(0<s<t\), put \(d=t-s\), and set \(t_1=t_2=s,\ t_3=t_4=t\). The right plus score in pair \(r\) is \(S_1+t_r\); the right minus score is \(S_3-t_r\) for the first three pairs and \(S_2-t\) for the fourth. The four minus columns are the standard vectors \(e_r\), and the plus columns are
\[
 b_3=e_3+e_1,\qquad b_4=e_4+e_2,\qquad b_1=e_1+b_3+b_4,\qquad b_2=e_2+b_3-b_4 .
 \tag{1}
\]
For each right label take the original four left columns \(C(q_r)=(e_1,e_2,e_1+e_2,e_1+q_re_2)\). The low left scores are \((S_1+U,S_2-U,S_3-V,S_1+V)\). Both signs of each of the first two right pairs are high; add \((d/2,d/2,0,d)\) to their scores. Require \(V>0\) and \(U>V+d/2\). The high and low strict left centers are \(d/2\) and \(0\), respectively. For integers \(k\ge1,\ j\ge0\), put
\[
 q=2^k7^j,\qquad q_{3+}=q_{4+}=q,\qquad q_r=1 \text{ at every other right label}.
\]
Thus an original column has coefficient \(b_r\otimes c_i(q_r)\) or \(e_r\otimes c_i(q_r)\), as appropriate. The total number of coefficient rows is \(m=8\).

Let \(a_s=\Phi(s/\sigma_R)\), \(a_t=\Phi(t/\sigma_R)\), \(a_V=\Phi(V/\sigma_L)\), \(a_H=\Phi((V+d/2)/\sigma_L)\), and \(C=(a_t-a_s)a_V\), using the standard normal cdf and the two original score variances. Write \(h_1=(1+,4),h_2=(2+,4),\ell_3=(3+,4),\ell_4=(4+,4)\). These denote four specific original columns, not interchangeable marks. Let \((\alpha_R^0,\alpha_L^0,\rho^0)\) be the endpoint means and individual profile of the unmodified strict section.

The joint supporting profiles have exactly the following form. In unnormalized rank, the gains \(x_1,x_2\) of \(h_1,h_2\) and losses \(y_3,y_4\) of \(\ell_3,\ell_4\) satisfy
\[
 0\le x_i,y_j\le C,\qquad x_1+x_2=y_3+y_4=\Theta .
 \tag{2}
\]
Other individual weights are unchanged. The normalized endpoint means are
\[
  \alpha_R^\Theta=\alpha_R^0-d\Theta/m,\qquad
  \alpha_L^\Theta=\alpha_L^0+d\Theta/m .
 \tag{3}
\]
Thus a single pair of endpoint centers can have several supporting label profiles.

Take the original endpoint windows in \(N\) disjoint copies, with thresholds \(N(\alpha_R^\Theta-\eta_N), N(\alpha_L^\Theta-\eta_N)\), where \(\eta_N\to0\) and \(\eta_N\ge2N^{-1/8}\). Optionally require the original label frequencies to be within \(\eta_N\) of the normalized profile in (2). Let \(e_{p,n_N}\) be the actual rank-correct raw charge at depth \(n_N=\lceil N^{5/4}\rceil\), as in [AP-007.24c §1](rectangular-cuts-at-one-supporting-direction.md#1-statement). The exact limiting rates \(D_p(\Theta)=\lim_N e_{p,n_N}/(N m^{N-1})\) are
\[
 \boxed{
 D_2(\Theta)=2k a_t a_V-k\Theta+(\Theta-C)_+,\qquad
 D_7(\Theta)=2j a_t a_V-j\Theta,\qquad
 D_p(\Theta)=0\quad(p\ne2,7).
 }                                                                       \tag{4}
\]
They also apply with the genuine exact-type padding of the [two-prime rectangle comparison](exact-two-prime-tradeoff-on-original-rectangles.md). These are limits for each fixed prime, not an interchange of a limit and a moving all-prime sum.

## 2. The actual sector and its six minors

Put \(P_u=\{S_1\ge-u\}\), \(R_u=\{S_3\ge u\}\), \(Q_t=\{S_2\ge t\}\), and \(H=P_t\cap R_s\). The original pair laws give primitive splittings \(M=P_s\oplus H\oplus R_t=P_s\oplus H\oplus Q_t\), with \(R_t\) the original graph \(w\mapsto w+\varphi(w)\) over \(Q_t\). The actual graph map \(\varphi:Q_t\to P_t\) and its inverse comparison are given by the complementary projections, at every depth. In right coefficient axes \(e_1,e_2,e_3\), subtract \(\varphi\) of the \(Q_t\)-coordinate from the \(P_t\)-coordinate, leaving axis \(e_4\) untouched. This is an integral shear with integral inverse. The strict right sections on \(P_s,H,Q_t\) now use the coefficient bases \((b_1,b_2,b_3,b_4)\), \((e_1,e_2,b_3,b_4)\), and \((e_1,e_2,e_3,e_4)\), of determinant one in each case.

On \(H\), the two high plus sources have expansions \(b_1=e_1+b_3+b_4\) and \(b_2=e_2+b_3-b_4\) in the actual basis. Their low receiving projection matrix is
\[
                         A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
\]
Write \(P'_L=\{S_1\ge -V\}\) on the left. On the common primitive cell \(H\boxtimes P'_L\), the two high fourth scores and the two low fourth scores agree in total: the right deficit \(d\) is exactly canceled by the added left shift \(d\). Both original low left fourth cuts are already selected on this left band, and the original high fourth positive cut contains it. The fixed high-minus directions and the low-first lanes have earlier scores away from the zero-rank band boundaries. The two free tied lanes have actual raw generators \(q e_1,q e_2,(1,1)^t,(1,-1)^t\) after removing those earlier directions in the primitive quotient.

Here is an exact whole-cell certificate. Put \(x=(1,0)^t,\ y=(1,1)^t,\ z=(1,q)^t\), and let \(c\) be a common integer price multiplier on all four high fourth labels, including the two high minus labels. In the fixed standard tensor coordinates, take the following six columns in order:
\[
 e_1\otimes x,\ e_1\otimes cy,\ e_2\otimes x,\ e_2\otimes cy,\
 b_3\otimes x,\ b_4\otimes x.
\]
Append two selected columns in the order induced by \((\ell_3,\ell_4,h_1,h_2)\), namely \(b_3\otimes z,b_4\otimes z,b_1\otimes cy,b_2\otimes cy\). The six exact \(8\times8\) determinants, divided by the common factor \(c^2\), are
\[
\begin{array}{c|rrrrrr}
\text{pair}&\ell_3\ell_4&\ell_3 h_1&\ell_3 h_2&\ell_4 h_1&\ell_4 h_2&h_1h_2\\
\hline
\det/c^2&-q^2&-cq&cq&cq&cq&2c^2 .
\end{array}
\tag{5}
\]
They follow by changing the right basis with determinant one and subtracting the first-coordinate lanes. In particular every pair is geometrically admissible, but the pair of high directions is nonunit at \(2\). The same calculation shows that the full raw two-lane lattice on this cell has one remaining dyadic unit of index even with all four unpriced offers: the two high vectors generate the parity sublattice, which already contains \(q e_1,q e_2\). This is one coupled raw matrix, not a choice between separately evaluated scalar contacts.

## 3. The supporting polytope is exact

The nominal strict section gives the full generic flag at criticality. To see the comparisons and their persistence under small perturbations, first examine the right negative sources. On \(P_s\), a high minus source has right advantage \(d+2(S_1+s)\) into either low plus receiver. On \(H\) the high plus sources have advantage exactly \(d\) into both low plus receivers, and their projections into the high minus directions have positive advantage away from \(X_{1+}=X_{2+}=0\). On \(R_t\), their source scores are \(-d-(S_3-t)\). There is an actual graph residue here: writing a source input as \(w+\varphi(w)\), its sheared right image is
\[
 b_1 w+e_4\varphi(w)\quad\text{or}\quad b_2 w-e_4\varphi(w),
\]
respectively. The residue is not assumed to be zero. Every strict receiving right score is nevertheless nonnegative, so the source depth gives right gain at least \(d+(S_3-t)\) on every nonzero receiving projection of this band.

Between high and low companions the generic left lag is at most \(d\), and at most \(d/2\) on left labels other than 4. In passing from one fourth coefficient to another, use the rational nested change inside the first and fourth left cuts; the first has strictly higher score on the same \(S_1\) input. Within a class, and from low to high, there is no positive left lag. If a transported receiving left score lies below its strict center, the whole receiving left section is available at the center. A positive-right source is already in its own receiving group. These facts give full generic equality with the nominal section at the critical scalar score. Outside band edges, the only nontrivial equality between incoming and receiving offers is the actual four-offer tie of §2 on \(H\boxtimes P'_L\).

For endpoint scales \(\lambda_R,\lambda_L\) near one and individual shifts \(\beta_i\), the relative displacements of the two high and two low offers in the tie are constant across this cell. After discarding an additive common term, write these four displacements as
\[
 L_{h_i}=d(\lambda_L-\lambda_R)+\beta_{h_i},\qquad
 L_{\ell_j}=\beta_{\ell_j}.
\]
Let \(\varepsilon\) bound the perturbations. Trim right negative scores within \(O(\varepsilon)\) of zero and the \(R_t\) boundary \(0\le S_3-t=O(\varepsilon)\); trim the left scores just below their own centers and the prospective receiving low fourth score near zero. All these are original score bands of total rank \(O(\varepsilon)\). Their coefficient images have a fixed sum \(K\) of rank \(O(\varepsilon)\). The preceding comparisons have a strict margin outside these strips, uniformly after perturbation. For example, on \(R_t\) the lag is bounded by the fixed constant \(d\), so the small scale perturbation can overcome its extra depth only in the stated thin boundary strip.

On the good part of the tie cell choose the two largest of the four displacements during each fixed perturbation. The generic determinant of each pair is nonzero by (5); every omitted offer is a combination of the selected pair and the earlier high-minus and low-first directions. The original nominal flag is contained in this repaired section's flag, because the two chosen tied scores are at least the omitted ones and those earlier directions have a strict margin. Elsewhere keep the nominal section. Write \(F_\varepsilon\) for its flag. The full flag lies inside \((F_\varepsilon(u)+K)\cap F_\varepsilon(u-O(\varepsilon))\) at level \(u\). Indeed good contributions have the asserted transport at their own threshold, and the bound \(O(\varepsilon)\) on extra score holds even in the trimmed strips by the same relative right and left comparisons. This statement can be checked on finite rectangles in each original column's score frame and passed to ranks by monotonicity and continuity of the Gaussian strips. By modularity, the integrated excess is \(O(\varepsilon)r(K)=O(\varepsilon^2)\).

Consequently the first-order geometric volume is the affine nominal section volume plus
\[
 C\left(\max_{\substack{I\subset\{h_1,h_2,\ell_3,\ell_4\}\\ |I|=2}}
             \sum_{i\in I}L_i-L_{\ell_3}-L_{\ell_4}\right).
\]
The six possible pair profiles are those of this one simultaneous cell. By convexity and the support-function characterization of the subdifferential, their convex hull is the entire joint supporting set. That hull is exactly (2), and direct score displacement gives (3). In particular (2) is not inferred by juxtaposing two independent one-offer marginals.

## 4. Selected sections for every prescribed supporting profile

On the tie cell the uncapped dyadic costs of pairs choosing \(a=0,1,2\) high offers are \(2k,k,1\); the \(7\)-costs are \(2j,j,0\). The nominal uncut indices, from the two low plus left charts and the unit right maps, are \(2k a_ta_V\) and \(2j a_ta_V\), respectively.

For \(\Theta\le C\) take mass \(C-\Theta\) of the low pair and mass \(\Theta\) of single-repair pairs. Allocate the latter by a nonnegative \(2\times2\) table with the prescribed high gains \(x_i\) and low losses \(y_j\) as row and column sums. For \(\Theta\ge C\) take mass \(\Theta-C\) of the both-high pair and allocate the rest by a single-repair table after subtracting \(\Theta-C\) from all four marginals. The new marginals are nonnegative by (2), and agree in total. These allocations use a finite partition of the actual right interval \(H\) into primitive subbands of the requisite ranks, each multiplied by the same \(P'_L\). They use the actual six pairs, not auxiliary coefficient vectors. Their uncapped costs are the right sides of (4), simultaneously.

In disjoint powers, intersect the selected primitive source words with the actual endpoint cuts and, when needed, the prescribed frequencies before taking their raw images. The one-slot finite rank mixture has the indicated means and finite variances; the cuts on the disjoint copies remove \(O(MN^{-1/2})\) rank, \(M=m^N\). The original score and count tests on each word are literal tests on its source. At common depth \(n_N\) the length lost is \(o(NM)\). The raw section before restriction has tensor index \(Nm^{N-1}\) times its one-slot index by [AP-007.5c](primitive-products-at-every-depth.md#1-statement). The admitted part is contained in the full window image. This proves the matching upper bounds and near-full geometric rank.

## 5. Calibrating the priced scalar flags

Keep the original total score \(Z=X+Y\) and price all four high fourth labels, a group denoted by \(\mathcal H\), by \(p^b\). Their nominal total rank is \(2a_H\). At \(2\), use \(b=k\) and \(b=k-1\). At \(7\), use \(b=j\). For \(b=k\) at \(2\), or \(b=j\) at \(7\), retain the nominal low pair on the tied cell, since both priced high vectors lie in the same low raw two-lane lattice. For \(b=k-1\) at \(2\), use the actual pair \(h_1',\ell_4\) on that cell, where a prime indicates the priced source. In the two tied lanes the other two offers satisfy the exact integral identities
\[
 q e_1=(q/2^{k-1})h_1'-\ell_4,\qquad
 h_2'=h_1'-(2^k/q)\ell_4 .
 \tag{6}
\]
Their coefficients \(2\cdot 7^j\) and \(7^{-j}\) are integral at \(2\). At \(7\) the analogous two substitutions into the nominal pair use \(2^{-k}\), a unit. The identities concern the original \(H\boxtimes P'_L\) witnesses at the same score. In the whole output vector the residues are integral and generically earlier in the high-minus or low-first lanes, with the margins checked in §3.

Thus the priced scalar losses are
\[
 \Delta'_{2,k}=2ka_ta_V+2k a_H,\quad
 \Delta'_{2,k-1}=2ka_ta_V+2(k-1)a_H-C,\quad
 \Delta'_{7,j}=2ja_ta_V+2j a_H .
 \tag{7}
\]
Here is the grade justification, which is needed because an index of a selected pair alone would only prove an upper bound. The preferred priced sections above have the same generic flag as the unpriced nominal section, since their selected distributions of the total score agree and they are contained in the full flag. On a sufficiently fine common level list, the good raw terms are in the preferred raw contributions plus the preceding primitive flag, by §3 and (6). The bad terms factor through the primitive lift of \(K\cap F(u)\) at the level \(u\); form this intersection generically first, rather than intersecting finite reductions. A fixed price and section have a finite prime-power annihilator \(p^L\) for the full selected index, as follows from the actual finite coefficient blocks, the unit graph shears, and the fixed nonzero determinant of each preferred pair. By uniqueness of the generic inverse, the same \(p^L\) times each primitive generic restricted output is contained in its own selected raw output. In each grade the extra length of the bad terms is then bounded by \(L\) times the successive rank of the primitive bad part modulo the preceding level. Summing costs at most \(Lr(K)\).

The selected ordered charges telescope to the selected uncapped index: if \(J_u\) is the selected raw part, its exact intersection with a previous primitive level is the selected raw part of that previous level, by generic injectivity and the primitive source domains. This is a pre-reduction identity. The omitted top charge is bounded by \(L\) times the top-cut rank, and the bottom tail by \(L\) times the remaining rank, so expanding the lists removes both. Let the bad strips shrink. [AP-007.23e](the-prime-loss-of-a-whole-flag.md#1-statement) gives the scalar lower bound matching the priced selected index. In the second dyadic calibration the tied cell costs \(2k-1\) instead of \(2k\), as follows from (5). Adding the nominal price costs gives (7).

## 6. Remove the prices without a frequency hypothesis

The original windows themselves bound the number of priced labels at leading rank. Let \(D=X+d1_{\mathcal H}\). Increasing the right scale by \(u\) and all high fourth shifts by \(ud\) leaves the four tied offers tied. The supporting-envelope estimate of §3 therefore gives
\[
 \frac{J(Z+uD)}m=\mu+u(\alpha_R^\Theta+d\rho_{\mathcal H}^\Theta)+O(u^2),
 \qquad
 \rho_{\mathcal H}^\Theta=(2a_H+\Theta)/m,\quad \mu=J(Z)/m ,
\]
where the displayed derivative is independent of the chosen supporting profile. Fix \(\chi>0\). Any admitted original word exceeding \(N(\rho_{\mathcal H}^\Theta+\chi)\) occurrences of \(\mathcal H\) lies in one actual tilted upper cut above its output mean by a fixed positive multiple of \(N\), for sufficiently small fixed \(u>0\) and all sufficiently large \(N\). This follows by adding the right rectangle lower bound to \(d\) times the count lower bound and then using the original total rectangle lower bound \(N(\mu-2\eta_N)\). The same-frame primitive inclusion holds on each column; the output convolution of [AP-007.24b](one-cut-formula-for-the-full-mixed-determinant.md#2-geometric-concentration-and-the-upper-estimate) and its variance bound give exceptional rank \(O(M/N)\), hence length \(o(NM)\). This is a single output tail, not a sum of probabilities over word labels.

On the remaining good words multiply the whole common-depth raw image by \(p^{\lceil bN(\rho_{\mathcal H}^\Theta+\chi)\rceil}\). It lands in the priced raw image because every original word is priced by \(p^{b\#\mathcal H}\). This costs at most \(M\lceil bN(\rho_{\mathcal H}^\Theta+\chi)\rceil\) in length. The priced images are contained in the priced scalar cut at \(N(\mu-2\eta_N)\). The fixed-dilation bound of [AP-007.24b §3](one-cut-formula-for-the-full-mixed-determinant.md#3-a-one-sided-inclusion-at-the-primes) at this relaxed threshold gives the scalar priced lower rate. The change in threshold costs \(O_T(\eta_N)\) after normalization at each fixed dilation, and the near-full rank from §4 absorbs the missing-rank correction. Let \(\chi\downarrow0\). Subtracting \(b(2a_H+\Theta)\) from (7) gives the two dyadic bounds \(2ka_ta_V-k\Theta\) and \(2ka_ta_V-(k-1)\Theta-C\). Their maximum is the dyadic expression in (4). The \(7\)-bound matches its affine upper rate. At all other fixed primes the selected witnesses are units, giving zero.

This is a lower bound for the full untyped raw image, not merely for a selected basis or a type-constrained subimage. It holds also after adding the original frequency tests by the same near-full-rank upper witnesses. The exact-type padded orbit follows from the typed-prefix lower containment and relaxed untyped-prefix upper containment of the two-prime comparison, which now give identical rates.

## 7. A literal-section obstruction at a fixed profile

A variant of the same cell separates the primes' preferences even when **all** individual frequencies are fixed. Keep the four times, marks, and left scores as above. Replace the first two plus columns by
\[
 b_1=e_1+7b_3+2b_4,\qquad b_2=e_2+2b_3+7b_4 ,
\]
and take \(q=2^k3^\ell7^j\) in the two low plus left arrays. The middle receiving matrix is now \(\begin{pmatrix}7&2\\2&7\end{pmatrix}\), of determinant \(45\). All original score comparisons used to identify the tie persist: both right bases are unit, and on \(R_t\) the high-plus graph residues are respectively \(2e_4\varphi(w),7e_4\varphi(w)\), still covered by the same source-depth margin. The six actual determinant certificates, in the order of (5) with \(c=1\), are \(-q^2,-2q,-7q,7q,2q,-45\).

Fix the symmetric profile \(x_1=x_2=y_3=y_4=C/2\). Consider literal sections choosing two of the four original offers on each part of the actual tied cell and retaining all other witnesses. The low-low and high-high choices must each have mass \(W\). The two mixed choices using diagonal receiving entries \(7\) have a common mass \(u\) each; the two using off-diagonal entries \(2\) have a common mass \(v\) each. These equalities follow from the four individual counts, and \(u+v+W=C/2\). Conversely every such nonnegative triple is realized by splitting \(H\) into literal subbands as in §4.

By the six minors, the uncapped tie-cell contributions at \(2,7,3,5\) are respectively
\[
 kC+2v,\qquad jC+2u,\qquad \ell C+2W,\qquad W .
\]
Thus the individual minima at \(2,7,3\) cannot be realized by one literal exact-profile section: that would require \(u=v=W=0\). The smallest total prime-weighted excess over the separately attainable minima is \(C\log 2\), attained at \(v=C/2\); the excess expression is \(2v\log 2+2u\log 7+2W\log 3+W\log 5\). This is an incompatibility among **literal witness sections on the same cell**, not a no-go for arbitrary raw selection, signed combinations, or the full raw window. Formula (4) is the proved full-window result for the matrix in (1), not for this variant.

**Source pins and checks.** The original marks are [AP-007.20d at f3fed68d](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f3fed68d27d7466f53edeb3c2a5f3b077128984b/research/foundations-rebuild/rational-projective-heights-inside-one-row.md) and the asymmetric score setup is in [the three-pair chart at 9a49fbe1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9a49fbe1306dc467634756a87520ac0a5f75d3d8/research/foundations-rebuild/sharp-score-transport-in-a-three-pair-cycle.md). The count and padding convention is pinned at [42e76a65](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/42e76a651987ca28275f166c11bc2d2eebcf84fe/research/foundations-rebuild/exact-two-prime-tradeoff-on-original-rectangles.md). Both right determinants and all six symbolic cell determinants in each chart were checked independently of the flag argument. The relative score comparisons, graph residue, price identities and count allocation were cross-checked independently.
