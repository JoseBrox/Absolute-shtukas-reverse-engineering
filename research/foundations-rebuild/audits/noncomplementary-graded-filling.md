# Repeated noncomplementary overlaps: the four actual grades

For a fixed pair \(U,V\), write \(I=U\cap V\), \(J=U+V\) **generically**, and put
\[
  i=r(I),\qquad a=r(U)-i,\qquad b=r(V)-i,\qquad o=1-r(J).
\]
The mixed filling problem has four generic cell grades, with masses \(i,a,b,o\). The two middle grades carry the actual prime defect of \(U,V\); the bottom and outside grades can be separated by **strict primitive tower maps**, without splitting the original raw lattice. This gives a new uniform repeated-site theorem for nonzero meets and proper joins, conditional on explicit gate bounds. It is not a reduction of arbitrary incomparable cut diagrams to independent copies.

At each physical site require one pair and the literal cut roster \(0,I,U,V,J,M\) (subsets of that roster are fine). Coincident placements use the same pair. Write \(P_I,P_J\subset O\) for the primitive lifts and
\[
  \delta_s=\sum_p\log p\ \ell(P_J:P_U+P_V)
\]
for the existing normalized all-prime defect. The sums here use the original generic normalization, not renormalization to the middle quotient. Ignore empty grades. For \(a,b>0\), one sufficient bound at each site, for both filling and ordered columns, is
\[
   \delta_s\ \le\ \frac12\left[a\log\frac{1-i}{a}
                             +b\log\frac{1-i}{b}\right].             \tag{1}
\]
Under (1), the sharp AP34a mixed filling estimate \(e_n=0,\ g_n=mC(E)\) holds for the stated literal boxes, with arbitrary permitted coupled base covariance. It also gives all [ordered scalar tests][ordered] on this literal roster, even without the extra \(L\) term. For the mixed filling estimate alone the following weaker hypothesis suffices, site by site: \(\delta_s\le[-r(U)\log r(U)-r(V)\log r(V)]/2\). In particular (1) is weaker than applying the complementary scalar gate after normalizing to the middle, whose bound is \(\tfrac12[a\log((a+b)/a)+b\log((a+b)/b)]\). The two bounds agree only when there is no outside grade (or the middle is empty).

## 1. Strict grades before any entropy comparison

In one fixed site, write a current generic relation as
\[
  S=A\boxtimes M+B\boxtimes U+C\boxtimes V+D\boxtimes I,
  \qquad A\subseteq B,C\subseteq D ,
\]
where the displayed inclusions mean \(A\subseteq B\), \(A\subseteq C\), \(B\subseteq D\), \(C\subseteq D\). The coefficient relations are in all the remaining sites together, so can themselves be generated and nontrivial. Each literal full filling column adds the same coefficient column to these relations. Adding a literal \(J\)-row contributes to both \(B,C\), which is exact since \(J=U+V\) generically. The generic graded pieces for \(I\subset J\subset M\) are
\[
  D\boxtimes I,\qquad
  B\boxtimes(U/I)+C\boxtimes(V/I),\qquad
  A\boxtimes(M/J).
\]
On the actual primitive lifts the same graded pieces hold. The top image lifts through \(P_A\boxtimes O\). In the middle, the primitive image lies in \(P_D\boxtimes(P_J/P_I)\): its projection to the quotient by \(P_D\) vanishes generically and the quotient is flat. Lift through \(P_D\boxtimes P_J\). The preimage of the middle generic relation there is contained in the original relation because it contains \(D\boxtimes I\). The bottom follows by primitive intersection. These uses of the [primitive product and length identities][products] do not make \(P_U+P_V\) equal to \(P_J\).

For the relative image of the actual \([I\ v_j]\), the generic kernel parameter \(\{z:v_jz\in S\}\) has the same four-term form with respective rest coefficient subspaces \(v_j^{-1}A,v_j^{-1}B,v_j^{-1}C,v_j^{-1}D\). Its primitive lift has the exact graded kernels by the same argument. Hence a domain element whose image drops to a lower grade can have its high grade removed by subtracting an actual kernel lift. This proves strictness of the image filtration, so its finite relative lengths add across grades of the **tower**. For a literal restricted column in the ordered test, intersect the kernel form with its primitive input \(P_{R}\boxtimes P_L\). The rest kernel coefficients are then intersected with the original rest label \(R\); in the top, middle and bottom quotients the local lifts stay in \(P_L\), where \(L\) is the literal local cut. In the middle one lifts inside \(P_L\cap P_J\) modulo \(P_L\cap P_I\); the residue along the common bottom is absorbed in the already present \(D\boxtimes I\). This proves the same strictness without treating arbitrary truncated reductions as ordinary intersections.

Iterate over distinct sites. The outer and bottom grades are ordinary flat factors, while the actual middle quotient is \(P_J/P_I\), with generically complementary \(U/I,V/I\) and the true defect, renormalized by \(a+b\) only in that conditional middle. Thus each stratum uses the **same original filling columns** on the remaining grade relations. This derivation works with arbitrary overlaps between placed copies that retain one pair at a common site; it never replaces the inherited module by a saturated coordinate lattice before taking its index.

## 2. Pay the actual middle defect, not its gross conditional cost

Apply the [conditional rejection calculation][rejection] in the middle strata, **before** its entropy payment. At a fixed prefix, the residual charge at a site is \(\delta_s\min(M_U,M_V)\) after weighting the middle stratum back into the original normalization. Here \(M_U,M_V\) are the conditional active-row counts on the appropriate exclusive branch, as in the complementary proof. The probability of the middle, \(a+b\), cancels the renormalization of \(\delta_s\). Prefixes and other strata are averaged with their actual product rank masses over the physical sites. For ordered columns replace those counts by the corresponding accepted counts on the matching exclusive branch; the complementary proof credits the rejected columns with exactly this convention.

By (1) choose \(\theta_U,\theta_V\ge0\), with sum \(\delta_s\), satisfying \(\theta_U/a\le\frac12\log((1-i)/a)\) and \(\theta_V/b\le\frac12\log((1-i)/b)\). Then
\[
 \delta_s\min(M_U,M_V)\le\theta_U M_U+\theta_V M_V .
\]
This is a nonnegative site fee \(w_U=\theta_U/a\) on the \(U\)-exclusive grade of a row named \(U\), and similarly \(w_V=\theta_V/b\) on the \(V\)-exclusive grade of a row named \(V\). It is charged zero on the bottom and outside. For each actual row support \(B\) let \(W_B\) sum its fees over the physical sites. The conditional averaging above is exactly the unconditional \(\mathbb E[1_B W_B]\). Crucially, one need not separately spend the marginal entropy of the smaller middle probability. On a row named \(U\) the local exponential moment is \(i+a\exp(2w_U)\le1\); for \(V\) it is \(i+b\exp(2w_V)\le1\). On the other permitted cut names it is their ordinary rank, at most one. Since each row is one literal box of disjoint site indices,
\[
  \mathbb E[1_B e^{2W_B}]\le1,\qquad
  \mathbb E[1_B W_B]\le-\tfrac12\mu(B)\log\mu(B)
\]
by conditional Jensen. A zero-mass event contributes zero. If \(a=0\) or \(b=0\), the cuts are nested generically, the primitive sum equals the larger lift, and no fee is needed.

Sum over the original mixed list's rows. In an \(E^k\) block this global row-surprisal bound scales by \(k r_E^{k-1}\), exactly as the expected Jacobi log-minor. Pay it once with the optimized base determinant entropy; the same block argument as [the unequal complementary result][rejection] gives the stated \(e_n,g_n\). For ordered columns with actual accepted event \(J_j\subset B_j\), keep the same \(W_{B_j}\); \(\mathbb E[1_{J_j}e^{2W_{B_j}}]\le1\), so Jensen costs no more than \(-d_j\log d_j/2\), precisely the original projection-determinantal capacity saving. Apply the source tower squeeze for the named finite caps. The conclusion about primitive images is not a same-depth strictness claim.

## 3. A larger gate for mixed filling alone

The exact same grade comparison lets the mixed filling proof use the original row membership, including the common \(I\) grade, rather than charge exclusively on the middle: let \(u=i+a\), \(v=i+b\) and use \(\theta_U=-u\log u/2,\ \theta_V=-v\log v/2\) in \(\delta_s\min(M_U,M_V)\le\theta_U M_U+\theta_V M_V\). For a row marked \(U\), its conditional contribution to \(M_U\) is the eligibility of the rest of that row; average the other grades and prefixes to recover its exact unconditional rest rank. Thus its charge is at most that rest rank times \(-u\log u/2\), the actual contribution to the original row surprisal from site \(s\). The same holds for \(V\). Summing recovers the original global entropy payment. Conditional Jensen on the admitted \(U\) grades gives \(a\log((1-i)/a)\le-u\log u\), with the corresponding \(V\) inequality, so this gate always includes (1). It does not imply the equivalent statement for ordered accepted column events: their probability on \(I\) can be smaller than on an exclusive grade because of the preceding span. Use (1) for the ordered proof.

## 4. A literal repeated control beyond the middle gate

In ordinary \(\mathbf Z^4\), take
\[
 I=\mathbf Z e_0,\quad
 U=\langle e_0,e_1\rangle,\quad V=\langle e_0,e_1+3e_2\rangle,\quad
 J=\langle e_0,e_1,e_2\rangle .
\]
All four atom masses are \(1/4\). The original primitive separation factor is \(3\), so \(\delta=(\log3)/4\); the smaller middle gate would require at most \((\log2)/4\). Bound (1) pays exactly \((\log3)/4\). Thus the case is genuinely beyond the conditional complementary gate, has both a true common intersection and a proper join, and can be repeated in the declared ordered literal roster. It is an ordinary admissible diagnostic, not a positive-defect pair extracted from the original marked source. A second such fixture in \(\mathbf Z^5\) has the same named generators but \(V=\langle e_0,e_1+4e_2\rangle\) and the additional outside axes. Here \(i=a=b=1/5,o=2/5\); the true defect \((\log4)/5\) again saturates (1) and is twice the conditional middle budget. No claim is made that arbitrary published scalar gates imply (1), that every four-grade cut diagram satisfies it, or that it pays whole-chart native identification.

The [exact replay][replay] uses the original mixed list \(E,E^2,\varnothing\), \(E=(U,V,M)\), with \(E\) on the first physical site and \(E^2\) on both, so there is genuine overlap. Number rows from zero. The first two filling columns are \(e_0+e_7\) and \(e_4+e_6\), followed by every coordinate column. Their supports are disjoint, so all split greedy determinants are units. In the actual primitive tower of the dimension-four twist-3 fixture, the two nonzero steps have unnormalized 3-adic lengths \(2,3\) in physical dimension \(16\). In the dimension-five twist-4 fixture they have 2-adic lengths \(4,6\) in physical dimension \(25\). The replay starts at the respective true raw ranks \(96,126\), uses primitive predecessor elimination with sufficient retained precision, and checks that every subsequent step has index zero. One may use the coupled base two-mark covariance \(G_{UV}=\tfrac12 I+\tfrac18{\bf1}{\bf1}^{\mathsf T}\), with separate unit, and weights \(1/10\) for the actual columns: their weighted trace is \(17/100<1/4\), the lower eigenvalue bound on the mixed base blocks. These are actual prime-index corrections on the true lattices, not from an artificial split or a finite-depth additivity assumption.


## 5. A repeated pair-once roster where the original scalar gate suffices

For the mixed estimate there is a direct case without an additional local budget. Take a base list with exactly one row named \(U_s\) and one row named \(V_s\) at each distinct paired site \(s\), full on all other sites in those rows, together with full unit rows. Suppose each pair has either zero meet or full join; the choice may vary across sites. The branch ranks need not be balanced.

The strict grading and rejection estimate of §2 alone bound its defect by \(\sum_s \delta_s\), at the base rate: \(\min(M_U,M_V)\le t M_U+(1-t)M_V\), \(t=a/(a+b)\), and after averaging over other grades the two literal rows at one base site have total rate \(t+(1-t)=1\). For a placed \(E^k\) block this becomes \(k r_E^{k-1}\sum_s\delta_s\). This estimate uses the original union sites and does not assume disjoint different copies.

In the actual one-row ordered test \((1,1,1)\) on \(U,V,M\), the only prime index is the defect \(\delta_s\) at the middle stage. The rank increments are \((u,b,o)\), \(u=i+a\), and the capacity plus the \(L\) terms equals
\[
  \tfrac12\big[H(u,b,o)+(u+o)H_{\rm bin}(i/(u+o))\big].
\]
The usual zero-mass conventions apply. If \(i=0\) or \(o=0\), this is exactly \(H(i,a,b,o)/2\) by the entropy chain rule. Since the literal \(U_s,V_s\) membership indicators have these four atom weights, the actual active-row set of the base has entropy \(\sum_s H(i_s,a_s,b_s,o_s)\). Independence used in this sum is between disjoint sites of this base, not between overlapping copies. The base determinant slack pays at least half that joint entropy for arbitrary permitted coupled covariance. This proves the sharp mixed estimate for this roster without a new site bound. If both \(i,o>0\), the displayed scalar bound can be strictly larger than half the four-atom entropy; one cannot infer this argument's budget from that test alone.

[replay]: ../../../computations/support/noncomplementary-graded-filling.js
[products]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4cb9fa1955351bf8ec3814a28169d5829d3a3200/research/foundations-rebuild/derived-products-of-integral-relations.md
[rejection]: unbalanced-complementary-defect-filling.md
[ordered]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/716c197657db0a48b8c884b4950c34d154f5e5e7/research/intrinsic-comparison/geometry-from-prime-power-tests.md#2-coupling-different-primes
