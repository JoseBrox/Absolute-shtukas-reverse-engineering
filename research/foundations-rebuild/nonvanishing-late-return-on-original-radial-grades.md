# Nonvanishing late return on original radial grades

**AP27BI.** On a fixed original lower-separated rectangle, every single completion of the prescribed forward late-return blocks has rank bounded below independently of the fine mesh. This holds both generically and in the original depth-one sort at \(3\). A primitive spectator, kept unchanged between source and full readout, distinguishes the original projection from its grade-diagonal comparison. There is no implication for the growth of the unweighted grid-rank sum.

Use the [original zero directions](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), the [original ordinary reconstruction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), and the [actual radial stages and rank-completion test](orthant-measure-and-separated-return-rank.md#2-a-separated-multiscale-obstruction-for-both-rank-completions). The [companion early-return proof](nonvanishing-early-return-on-original-radial-grades.md) concerns the reverse orientation.

## 1. Original source, unchanged spectator, and positive margins before normalization

Use the original zero chart \(X=A^2\) with the three ray directions \(\ell_1,\ell_2,\ell_3\) and actual graph projections of AP20d. In two actual disjoint copies use the following uncombined marked grades, with standard normal score units throughout:
\[
 I_0=[3/16,13/64],\qquad J_0=[0,1/64],\qquad R_s=[r_0,r_1]=[1/16,5/64].
\]
In copy 1 the original source is \(E_{21,I_0}\) on \(U_2(0)\), and its true receiving readout is \(F_1=E_{13,J_0}\) on \(U_1(0)\), with its actual original other grades as complement. Write \(f_1\) for the corresponding old zero-graph map followed by that actual receiver projector. Its generic rank and its original ordinary depth-one rank at \(3\) are both positive by the [original separated bound](raw-crossing-ranks-on-separated-original-score-bands.md#2-at-any-fixed-positive-gap-the-local-rank-is-at-least-quadratic-in-the-widths) on a compact genuine positive-gap set: the original input \(S_1\) scores are in \(-I_0\), and the receiver scores are in \(J_0\). One can use the explicit common lower
\[
 a_*=\frac{9\cdot10^{-13}}{256000\cdot64^2}.
\]
Indeed use the [original bounded seed](raw-crossing-ranks-on-separated-original-score-bands.md#1-a-raw-seed-with-genuinely-separated-source-and-receiver) of rank \(\beta=9\cdot10^{-13}\). For this rectangle the desired gap belongs to \([3/16,7/32]\), and the AV fine seed diagonals stay in \([7/2,15]\). Thus the spectator mixing ratio is at least \(1/80\) and less than \(1/10\). The bounded active centers and the desired centers in \([5/64,7/64]\) keep the Gaussian kernel argument of (AV §2) below 1 in absolute value, so the kernel is still \(>1/500\) (use \(\phi(1)>1/6\)). The same \(16/\zeta\) diagonal count and disjoint active-center intervals of width \(\zeta/2\), with \(\zeta=\min(|I_0|,|J_0|)/4\), give the displayed conservative bound, separately in both sorts.

On copy 2 use the **same original primitive grade** \(F_2=E_{13,R_s}\) as both spectator input and full spectator readout. It lies in positive \(U_1(0)\) physically. In the actual opposite **source** pair \((2,1)\) this is on the nonpositive side of \(S_2\), since \(U_1(0)\) is precisely the opposite to \(U_2(0)\) in that pair. We do not assign a scalar common law to the scores; this is the original zero complement. In the actual **target** pair \((1,3)\), \(F_2\) has genuine \(S_1\) score in \(R_s\). Write \(b_*=\Phi(r_1)-\Phi(r_0)>0\) for its rank.

Before choosing weights, choose the following genuine rational subobjects of the respective residual zero carriers:
\[
 W_1=\bigcap_i A_i(s)\ \cap\ \bigcap_j B_j(L_1),
 \qquad W_2=\bigcap_j B_j(L_2),\qquad H_i=W_i^2\subset X^{(i)}.
\]
Use their primitive ordinary lifts at three. The genuine rational rank losses from the half-row \(A\) are
\[
 \delta_1\le 3(\Phi(s)-1/2)+3\overline\Phi(L_1),
 \qquad \delta_2\le3\overline\Phi(L_2).
\]
Choose \(0<s<3/16\) sufficiently small and \(L_1,L_2\) sufficiently large so that each actual loss is at most \(\min(a_*/4,b_*/4,a_* b_*/64)\). These inequalities use the actual original marginal and subadditivity of rank. The primitive lifts are contained in all the indicated actual ordinary cuts; no fresh intersection is identified with a primitive lift. In every actual pair frame \(i,j\), \(H_1\) splits as the corresponding two zero-ray copies of \(W_1\), by the unit zero-chart change. On its positive ray the true \(S_i\) is in \([s,L_1]\), and on its negative ray in \([-L_1,-s]\). Likewise in each actual pair frame \(H_2\) has true scores in \([-L_2,L_2]\). These are separate same-frame assertions.

In copy 1 restrict the source grade by the rational intersection with \(\ell_2W_1\), and take its primitive lift \(S_1\). Then \(f_1|_{S_1}\) has rank at least \(a_*-\delta_1\) in each of the two sorts separately. In the generic sort the source loses rank at most \(\delta_1\); at ordinary depth one its primitive reduced subsource has that same difference of lengths, and the same old \(f_1\) readout can lose at most this difference. In copy 2 similarly use the actual primitive restriction \(F_2^*\) of \(F_2\) by \(\ell_1 W_2\); it has rank at least \(b_*-\delta_2\). The source product is \(S=S_1\boxtimes F_2^*\), and the fixed full target product for readout is \(F=F_1\boxtimes F_2\). In the ambient full two-copy unit the true compatible region \(H=H_1\boxtimes H_2\) has codimension at most \(2\delta_1+2\delta_2\), with the same bound for the depth-one length loss of its primitive lift by the primitive-factor product rule.

## 2. Normalize once; retain the true original source and target names

Choose fixed positive \(\lambda,\eta\) with \(\lambda^2+\eta^2=1\), \(\lambda>\sqrt{.99}\), \(\eta<1/10\), and
\[
                 \eta L_2<\min(\lambda s/2,1/200).
\]
Use the two actual disjoint copies and the [common normalized-copy equality](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md#6-recovery-of-the-balanced-comparison) (for instance fix \(\eta=q^{-1/2}\), \(\lambda=((q-1)/q)^{1/2}\) by grouping \(q-1\) equal copies for one sufficiently large integer \(q\)). In each actual opposite pair its combined score is \(\lambda S_i^{(1)}+\eta S_i^{(2)}\). On \(H\) the sign of the combined score equals its first-copy sign in each actual pair, because \(\lambda s>\eta L_2\). The two original global zero cuts in any pair consequently split \(H\) into the same first-copy ray factors tensored with \(H_2\), generically and at ordinary depth one. Therefore the original zero-graph projection \(U_2(0)\to U_1(0)\) along \(U_3(0)\), on \(H\), agrees exactly with the corresponding first-copy zero graph tensored with the identity on the spectator: both solve the same unique direct-sum equations. This is a restriction of the actual zero graph, not an invariance assumption for nonzero grade projections.

The product \(S\) is in the actual combined source grade-band \(E_{21,I_\eta}\); its outer endpoints can be chosen as
\[
  I_\eta=[\lambda(3/16)-\eta L_2,\ \lambda(13/64)+\eta L_2].
\]
This follows in the original \((2,1)\) pair on the disjoint copies. The target product \(F\) is in the actual combined receiver band \(E_{13,J_\eta}\), where
\[
  J_\eta=[\eta r_0,\ \lambda/64+\eta r_1].
\]
This follows independently in the true \((1,3)\) pair on both copies. The separate target product projector \(\Pi_F\) is the same-frame primitive projection onto \(F_1\boxtimes F_2\); it is absorbed by the enclosing combined receiver grade projector because these predicates split together in the actual target product frame. The bounds above give a fixed strict radial gap, source higher than receiver. A common fixed interval
\[
                         K=[\eta r_0/2,7/32]
\]
contains both in its interior, and the physical sign-restored score rectangle is \(-K\times K\). Every gap there is at most \(7/16\), below the two W anchor gaps: the [original W parameters](ordinary-clocks-on-a-nonfactorized-prime-aperture.md#1-three-moving-original-marks-and-the-compensating-profiles) give \(A_1,A_3\) quantile masses \(408/480,400/480\), so \(A_1/\sigma,A_3/\sigma>19/20\) by \(\Phi(19/20)<5/6\); its central \(V_j/\sigma<1/2\) by the original W bound \(v_j\le 2/3+128/48000\). For the first numerical inequality, \(\phi(0)<2/5\) and integrating \(e^{-s^2/2}\le1-s^2/2+s^4/8\) up to \(19/20\) gives \(\Phi(19/20)<5/6\). Thus these W gaps exceed \(9/20\). All endpoints, cuts and weights are fixed independently of the fine grade mesh.

The **actual full** forward product \(DU\) on \(S\), followed by \(\Pi_F\), consequently has rank at least
\[
     (a_*-\delta_1)(b_*-\delta_2)
\]
in each sort. Up to the one fixed unit sign, it is the product of \(f_1|_{S_1}\) and the original inclusion \(F_2^*\hookrightarrow F_2\). Thus the equality of image lengths used here at \(3\) is the product of one actual raw image with a [primitive factor under AP5c](primitive-products-at-every-depth.md#1-statement); the spectator does not contribute a second raw projected image. For this application the first map is a coordinate readout on its primitive graph: the original paired complementary projections give an ordinary graph isomorphic to its primitive source by the first coordinate, and the final projector is another such ordinary graph. Purity follows from this unchanged first-coordinate inverse and the torsion-free tower. All these generic and raw estimates are made separately.

## 3. Vanishing of the direct fine comparison on a large actual subsource

For a fine radial mesh, write \(U_0\) for the sum of the actual fine grade-diagonal quotient isomorphisms \(E_{21,c}\to E_{23,c}\) on the common \(U_2(0)\) line, before the \(D\) step. Use a sufficiently fine mesh of maximum bounded-cell width \(\theta<\eta r_0\) across the fixed source region. For each grade \(c=[l,u]\), the actual source projection into \(E_{21,c}\) in the \((2,1)\) product frame preserves the spectator's old opposite \(S_2^{(2)}\le0\) cut, since it is in that same frame. As the combined source score is \(\ge l\), this grade projection satisfies the first-copy true upper cut
\[
                              S_2^{(1)}\ge l/\lambda.               \tag{1}
\]
The grade-diagonal \(U_0\) term then projects into \(E_{23,c}\) in the *different* actual \((2,3)\) product frame. It still preserves (1) because it is the very same first-copy marked upper \(S_2\) cut, also in this latter frame. No preservation of the old lower complement from the first source frame is asserted or used.

In the latter frame split the spectator at its actual \(S_2^{(2)}\ge r_0\) cut. That component would make the combined score at least \(l+\eta r_0>u\), so it is zero in this fine \(U_0\) term. The retained spectator part in the latter original opposite pair is therefore in
\[
                    K_{\rm low}=U_3^{(2)}(0)+\ell_2 B_3^{(2)}(r_0).
                                                                    \tag{2}
\]
Indeed the nonpositive ray in the \((2,3)\) spectator frame is the true \(U_3^{(2)}(0)\); on its positive \(U_2\) ray the remaining radius prefix is precisely \(B_3(r_0)\) in the residual coordinates. The inclusions giving (1) and (2) are same-frame cut and grade facts. They hold before saturation in the chosen ordinary sort. All fine terms have their spectator in this same \(K_{\rm low}\), hence so does their sum \(U_0S\).

The projection \(U_0\) need not preserve \(H\). In the fixed sort restrict \(S\) to \(S_{\rm good}=\{x\in S:U_0x\in H\}\), using the actual quotient map by \(H\) after the actual \(U_0\). Its loss of rank or depth-one length is at most the ambient codimension \(2\delta_1+2\delta_2\). We do not assume primitivity of this preimage or replace its ordinary kernel by the reduction of a different generic kernel. The local restriction of the true zero graph from §2 now applies to \(U_0 S_{\rm good}\), acting only in the first slot and not changing (2). Formally, its restriction to \(H_1\boxtimes H_2\) acts by a first-factor graph times identity; intersecting there with the condition in (2) uses the AP5c rule with first primitive factor. No nonzero grade projector is required to preserve \(H_1\) or \(H_2\) individually.

The spectator \(F_2=E_{13,R_s}\) readout in the actual \((1,3)\) frame kills all of (2). It kills the entire spectator \(U_3(0)\) ray by the original opposite pair. A vector \(\ell_2 x\) with \(x\in B_3(r_0)\) projects along \(U_3(0)\) onto \(-\ell_1 x\), which is precisely in the earlier receiving prefix in the genuine \(E_{13}\) splitting. The receiver grade starting at \(r_0\) kills it as well. Thus
\[
                          \Pi_F D U_0|_{S_{\rm good}}=0.
\]
This equality is for a readout of the actual fine direct comparison, not for a re-chosen receiving complement, and holds in each sort. There is no issue with exact endpoints: the original Gaussian marginal gives zero length to endpoint score atoms in every actual pair frame.

## 4. Genuine lower rank for each prescribed forward completion

After the above restriction the original \(DU\) readout loses at most \(2\delta_1+2\delta_2\) of its previously verified image rank. In each sort it is therefore at least
\[
       (a_*-\delta_1)(b_*-\delta_2)-2\delta_1-2\delta_2
                               \ \ge\ a_* b_*/2>0.
\]
The numerical inequalities follow from the choices before normalization, and no small-\(\eta\) change to this bound is made. Since \(\Pi_F DU_0|_{S_{\rm good}}=0\), this lower is the actual rank of a witness in the prescribed return \(DU-DU_0\), up to a harmless unit sign. All source/receiver fine blocks of this witness are in the strictly downward direction \(j<i\) of the prescribed late-return comparison, because the two enclosing coarse grade unions have a fixed strict radial gap inside \(K\). Specifically take the full fine source-grade union meeting \(I_\eta\) and full fine receiver-grade union meeting \(J_\eta\), both inside \(K\). The rank of the resulting **fully prescribed rectangular block** of \(DU-DU_0\) is at least \(a_*b_*/2\), by restriction to \(S_{\rm good}\) and projection by \(\Pi_F\). That rectangle, including \(U_0\)'s true finite grade graph isomorphisms, is a finite old scalar marked formula whose rank transfers back by the synchronous-copy identity. It is the rank of the prescribed rectangle that transfers, not arbitrary completions or auxiliary witness spaces. Every single completion on the original \(-K\times K\) has at least that rank by taking this same original fully prescribed rectangle.

This is a nonvanishing **actual completion cost** on one fixed genuine lower-separated score box, not a prime-clock shift, a rank computed from a generic image at three, or a lower rate for the unweighted product. The reciprocal early orientation may be compared separately; nothing here identifies their fine blocks.
