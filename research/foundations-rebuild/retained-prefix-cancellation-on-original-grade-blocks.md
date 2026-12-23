# Retained-prefix cancellation on original grade blocks

**AP27BL, early orientation.** The original early return can cancel a direct same-grade term only through a specific retained, same-input signed kernel. If the true unweighted variation on a fixed separated rectangle is sublogarithmic, this cancellation must have a positive Gaussian profile in the scale-and-center mean. Neither that hypothesis nor a bound for the retained kernel is proved.

Use the [original AP20d zero chart](rational-projective-heights-inside-one-row.md#1-integral-coordinates-from-three-physical-paths), its [ordinary reconstruction](../intrinsic-comparison/ordinary-reductions-from-positive-volumes.md), and the [actual reverse radial orientation](orthant-measure-and-separated-return-rank.md#3-the-reverse-orientation-and-the-opposite-completion). All identities are generic and separately at absolute ordinary depth one at three. The [companion forward article](finite-readouts-for-original-forward-grid-variation.md) gives a retained-tail test and the finite signed readout of the unweighted grid sum.

## 1. Ordinary prefix determinant and exact localization

Use the original AP20d/14d residual row \(A\), in the reverse orientation \(E_{21}\to E_{31}\to E_{32}\) of AP27BF §3 and the [original early-return comparison](nonvanishing-early-return-on-original-radial-grades.md). The actual residual underlying map is the identity up to a single unit sign, irrelevant to the ranks below; fix the identity sign throughout. On any radial grid the map \(M=U'D'\) has the genuine upper \(D'\) through the common \(B_1\) prefix and lower \(U'\) through the common \(A_3\) tail, both with ordinary same-grade diagonal isomorphisms. Let \(L_b\) be the actual ordinary projector onto \(B_1(b)\) along \(A_3(b)\), the intermediate \(E_{31}\) prefix. These are commuting nested projectors in that original frame. Write \(P_I\) for restriction to the original \(E_{21,I}\) source and \(Q_J\) for the original \(E_{32,J}\) readout. A row or column labelled \(B\) below instead denotes the entire radius prefix \([0,b)\) in its own chart.

The square prefix \(M_{BB}:B_1(b)\to B_2(b)\) is \(\pi_{B_2(b)}^{A_3(b)}|_{B_1(b)}\). Both prefixes are genuine ordinary complements of \(A_3(b)\), so the inverse is \(\pi_{B_1(b)}^{A_3(b)}|_{B_2(b)}\), with no division and no new choice of section, and
\[
 R_b:=Q_J L_b P_I=M_{JB}M_{BB}^{-1}M_{BI}
\]
as literal ordinary maps. The formula holds at each depth by reducing this same inverse. It is not a product of the ranks of separate legs.

For \(J=[l,l+h)\), let \(F=Q_J(L_{l+h}-L_l)P_I\), and choose \([l,l+h)\) to be the receiver bin of a coarse mesh and \(I=[l+3h,l+4h)\). Here \(F=U'_{JJ} D'_{JI}\) exactly, with \(U'_{JJ}\) the ordinary grade isomorphism through the common \(A_3\) quotient. Because \(Q_J\) kills \(A_3(l+h)\), the full **actual** block is
\[
 M_{JI}=F+R_b+Q_J(L_l-L_b)P_I\qquad (0\le b\le l).
 \tag{1}
\]
The last summand factors through the actual primitive intermediate \(E_{31,[b,l)}\) and therefore has rank at most
\(\epsilon(b,l):=\Phi(l)-\Phi(b)\) in each of the two fixed sorts. This is a true collar, not a dimension bound on an arbitrary difference of reduced kernels. It also equals the two-step Schur collar obtained after first eliminating the actual prefix \(B\); (1) identifies the factor directly.

Take a compact genuine positive radial interval \(K\) of positive length, with \(2\sup K\) below the two W gaps and interior wide enough for the coarse bins at the heights used. The [original same-side positive scaled-gap profile](original-gaussian-projection-profile-and-rank-variation.md#3-a-nonzero-profile-at-every-fixed-scaled-gap-for-generic-rank-and-p3) applies to \(D'_{JI}\) in the negative \(S_1\) score with gap \(5h/2\) after fitting its two moving bands inside the actual bins. Thus in each sort separately there are \(c_\star>0,h_\star>0\) such that \(r_\star(F)\ge c_\star h\) uniformly for \(I,J\subset K\), \(0<h\le h_\star\). The \(F\) block is a true same-side atom of the intermediate comparison; no such lower is assumed for \(M_{JI}\).

## 2. Simultaneous cancellation with its sign and original retained kernel

Compute in one fixed sort, with \(S=E_{21,I}\), \(T=E_{32,J}\), \(r=r_\star\). For maps \(F,R_b:S\to T\), set
\[
\begin{split}
 C_b &:= F(\ker (F+R_b)),\\
 \Delta_b &:= r(C_b)-r(R_b|_{\ker F}).
\end{split}
\]
Here \(r(C_b)\) is the anti-diagonal image length: take the image of the **joint** marked map \(x\mapsto(Fx,R_bx)\) in \(T\oplus T\), intersect it with the unit-signed anti-diagonal \(\{(u,-u)\}\), and project to its first coordinate. In the depth-one sort all intersections and kernels are taken there from the reductions of the displayed ordinary maps; no equality with reduction of a generic kernel is used. At the generic point use the analogous genuine \(\mathbb Q\) map.

Rank-nullity, applied to the addition map on the joint image, gives the **exact** identity
\[
 r(F+R_b)=r(F)+r(R_b|_{\ker F})-r(C_b)=r(F)-\Delta_b.
 \tag{2}
\]
Indeed projection of the joint image to its first coordinate has kernel isomorphic to \(R_b(\ker F)\), and its kernel under addition is the stated anti-diagonal. Ordinary image-rank contraction applied to (1) yields the usable bound
\[
          r(M_{JI})\ge [\,c_\star h-\Delta_b-\epsilon(b,l)\,]_+ .
 \tag{3}
\]
One can optimize the right side over actual prefix cutoffs \(b\). In particular \(\Delta_b\le r(R_b)\), but (3) does not charge a remote image merely because it is large: only signed outputs from the *same* original input in the retained kernel count, and any remote output coming from the direct kernel explicitly subtracts from cancellation. Equivalently, if a block has \(r(M_{JI})<c_\star h/4\) and \(b=l-\kappa h\) with \(0<\kappa<c_\star/(4\phi(0))\), (1)–(2) force
\[
       r(C_b)-r(R_b|_{\ker F})>c_\star h/2 .
 \tag{4}
\]
This necessarily persists beyond the discarded genuine collar of width \(\kappa h\). It is stronger than treating the presence of remote source rank or of a global low-rank completion as a witness to actual cancellation.

Neither the same-grade isos nor the positive BI early return prove (4) or its negation on the actual fine blocks. If \(b=l\), there is no collar and (2) gives an exact signed cancellation diagnostic for the full early map; a genuine disjointness claim would concern the displayed joint image and anti-diagonal, not the two individual receiver images.

### Literal primitive graph for the retained cut

This test can be expressed without taking a kernel of a sum of unnamed maps. Split the real intermediate primitive row as
\[
 A=B_1(b)\oplus E_{31,[b,l)}\oplus E_{31,J}\oplus A_3(l+h).
\]
Write \(H=Q_J|_{E_{31,J}}\), the original ordinary unit, and \(G_b=Q_J|_{B_1(b)}\). Define the **actual ordinary graph**
\[
 \mathcal K_b=\{\,x-H^{-1}G_bx:x\in B_1(b)\,\}
       \ \subset B_1(b)\oplus E_{31,J}.
\]
It is primitive because projection onto the first displayed summand is an isomorphism and the second is a genuine complementary row. Then in the same fixed sort
\[
 \begin{split}
 \ker(F+R_b)&=S\cap\big(\mathcal K_b+E_{31,[b,l)}+A_3(l+h)\big),\\
 \ker F&=S\cap\big(B_1(l)+A_3(l+h)\big).
 \end{split}
\]
The graph is computed in the ordinary tower from the actual prefix and genuine grade inverse; the only intersections to be tested afresh at depth one are those with the **original** source \(S\). In particular this is a finite marked rank test for a specific overlap even when its generic and raw cut lengths differ. It does not evaluate that overlap from the pairwise Gaussian marginal ranks.

## 3. Quantitative multiscale test and exact limitation

In one fixed actual radial \(K\) choose a fine mesh \(\theta\) and aligned coarse heights \(h=4^k\theta\le h_\star\); use all full coarse pairs \(J=[l,l+h),I=[l+3h,l+4h)\) lying in a smaller compact positive-length subinterval of \(K\). For sufficiently small \(h\) there are \(\asymp_K 1/h\) pairs at each height. Every coarse pair is the literal block sum of its marked fine subblocks, whose unweighted ranks sum to at least its rank. The radial difference belts \([2h,4h]\) are disjoint across the chosen heights. Thus (3) gives
\[
 \mathcal V_{\star,\theta}(-K\times K)
 \ge \sum_{h=4^k\theta\ \le h_\star}\sum_{l\ {\rm selected}}
           [\,c_\star h-\Delta_{b(l,h)}-\epsilon(b(l,h),l)\,]_+ .
 \tag{5}
\]
The notation \(-K\times K\) gives the reflected physical score box up to the exact input-output and label reversal of the early orientation. The proof compares only actual fine-cell ranks in that orientation, in one sort at a time. This is not a weighted rank or a difference of two separate variation norms.

For instance it suffices to find a fixed fraction of scales and a fixed fraction of their centers where \(\Delta_{l-\kappa h}\le c_\star h/2\), with the above \(\kappa\), to force \(\Omega(\log(1/\theta))\) genuine unweighted separated growth. Conversely bounded growth forces the explicit retained signed cancellation (4) on all but a bounded total number of scale-normalized exceptions: for a common constant \(C\), the sum over scales of \(h\#\{l:\Delta_{l-\kappa h}\le c_\star h/2\}\) is at most \(4\mathcal V_{\star,\theta}/c_\star\). More precisely, if \(N_h\) is the number of selected centers at height \(h\), then \(hN_h\asymp_K 1\) uniformly over the retained scales. If \(\mathcal V_{\star,\theta}=o(\log(1/\theta))\), averaging \(\#\{l:\Delta_{l-\kappa h}\le c_\star h/2\}/N_h\) **uniformly over the scales** gives \(o(1)\). In particular for every fixed positive fraction of centers, only \(o(\log(1/\theta))\) heights have that many exceptions. This is not the fraction obtained by counting all pairs equally, which would overweight the finest height. The statement localizes exactly what would have to be checked after the prescribed early-return lower rules out a globally rank-vanishing completion on the BI box. It neither provides nor assumes the needed estimate for those canonical retained kernels.

## 4. A necessary Gaussian profile, if the actual separated variation is sublogarithmic

The direct term has an exact fixed-shape scaling profile. For \(h=1/T\) and common physical score midpoint \(-m\), let
\[
 q_{\star,t}(m)=h^{-1}\rho_\star\left(
 [-m-2h,-m-h],[-m+h,-m+2h]\right),\qquad h=e^{-t},
\]
where the two actual source/receiver charts are the same negative-\(S_1\) charts used for \(D'\) above, after the literal physical permutation of AP27BF §3. These bands have width \(h\) and center separation \(3h\). This is the original projected rank, not a phase average. In particular for the selected \(I,J\),
\[
                  h^{-1}r_\star(F)=q_{\star,\log(1/h)}(l+2h).
\]

Here is the fixed-shape extension of the AT argument, preserving its original table and orders of limits. Apply the [static spectator transport](spectator-transport-and-obstructions-for-original-curvature.md#2-slice-an-actual-synchronized-spectator-without-eliminating-its-spill) with \(\lambda=e^{-(t-s)}\) to these exact two bands; both widths and the center separation scale by \(\lambda\), while the spectator translates the same common center. Dividing by the respective widths gives \(q_{\star,t}\ge P_{t-s}q_{\star,s}\) for the AT Gaussian density semigroup. The integrated mass is at most \(1\), by the source-band width bound and integrating in its center. Therefore it increases to \(a_\star\in[0,1]\). For \(t\ge s\) the change in all four endpoints before dividing is at most \(6|e^{-t}-e^{-s}|\) summed; the individual cutoff distance is \(\phi(0)\) times its shift. Add the rescaling cost, at most \(\phi(0)(1-e^{s-t})\), to see the uniform temporal Lipschitz bound \(7\phi(0)|t-s|\). At bounded time the spatial Lipschitz bound and Gaussian tail bound follow from the same four cuts. These are precisely the inputs to the [original Gaussian-profile proof](original-gaussian-projection-profile-and-rank-variation.md#2-positive-defect-integration-and-a-uniform-pointwise-conclusion): OU mass convergence first gives \(L^1\) convergence to \(a_\star\phi\), and AT's integrated positive-defect estimate plus the temporal modulus gives uniform convergence. There is no assumption of a uniform spatial modulus at unbounded time.

Moreover \(a_\star\ge2\Lambda_\star(5/2)>0\) in the two claimed sorts. In the AT moving formula take gap \(5h/2\) and parameter \(m+h/4\). Its actual two band centers are then exactly \(-m-3h/2,-m+3h/2\); their widths \(2zh,(1-2z)h\) are at most \(h\) for each phase \(0\le z\le1/2\). The static cut contains each phase in its original frames. Thus \(q_{\star,t}(m)\ge2I_{e^t,\star}(m+h/4,5e^{-t}/2)\), and AP27AT's uniform convergence and positivity give the claimed bound. It follows that
\[
          r_\star(F)/h=a_\star\phi(l)+o(1)
\]
uniformly on the selected compact radial interval as \(h\downarrow0\).

Now take the full actual prefix \(b=l\). By (1)–(2) \(\Delta_l=r_\star(F)-r_\star(M_{JI})\) exactly. Write \(H_\theta\) for the set of geometric heights used above and \(N_h\) for the number of selected centers at height \(h\). The rank of the actual coarse \(M_{JI}\) block is at most its constituent fine-cell rank sum, and the belts are disjoint, so
\[
 \frac1{|H_\theta|}\sum_{h\in H_\theta}\frac1{N_h}\sum_l
  \left|\Delta_l/h-a_\star\phi(l)\right|
 \le o(1)+\frac{C_K}{|H_\theta|}\mathcal V_{\star,\theta}(-K\times K).
 \tag{6}
\]
The uniform shape errors average to \(o(1)\) since only boundedly many retained heights exceed any fixed positive number and \(|H_\theta|\asymp\log(1/\theta)\). For the remote prefix \(b=l-\kappa h\), the rank-distance inequality from (1) and (2) gives \(|\Delta_b-\Delta_l|\le\Phi(l)-\Phi(b)\le\phi(0)\kappa h\). Consequently sublogarithmic actual variation forces the full-prefix **signed normalized cancellation** to have the positive Gaussian profile \(a_\star\phi(l)\) in the scale/center mean (6); a remote cut after deleting \(\kappa h\) has at most the additional explicit error \(\phi(0)\kappa\). The coefficient is not evaluated, and this is a necessary profile only. In particular (6) does not itself control the genuine cross-zero product at a fixed positive scalar gap.
