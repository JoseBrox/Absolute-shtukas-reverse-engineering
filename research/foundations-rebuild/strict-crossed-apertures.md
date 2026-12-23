# Crossed strict left apertures in a common integral frame

The original four-label strict left sections admit simultaneous ordinary coordinates when both aperture parameters vary. The two physical projections need not commute. Instead, the congruence on the old paid band absorbs the spill onto the newly exposed one. This gives exact strict raw caps in one slot. After tensoring, a corner redundant in one slot can impose an extra digit. The original second coefficient row also has a different marginal clock from the full left plane. No supporting-window theorem for the crossed parameters is proved here.

## 1. The original strict source lists

Use the left tower and original opposite frames of [the two-aperture calculation](the-two-literal-left-aperture-graphs.md). Write
\[
 P_A=\{S_1\ge-A\},\qquad Q_A=\{S_2\ge A\},\qquad R_A=\{S_3\ge A\}.
\]
Fix positive aperture levels \(V_0<\cdots<V_m<A_0<\cdots<A_k\). Use one nonzero integer \(q\) on a given left label throughout the changes. At a chosen pair \((A,V)\), the four original strict sources in \(X=\mathbb Z^2\otimes M_L\) are
\[
       e_1P_A,\qquad e_2Q_A,\qquad wR_V,\qquad (e_1+q e_2)P_V,\qquad w=e_1+e_2.
                                                               \tag{1}
\]
Denote their raw span by \(L(A,V)\). On the original cyclic carrier these are the literal cuts for the four scores
\[
       S_1+U+2c,\quad S_2-U,\quad S_3-V+c,\quad S_1+V+c,\qquad c=A-U,
\]
at their center \(c\), with the original right section left unchanged. This identifies the source paths for the strict calculation. It does not show that the full score flag for the new parameters has these supporting sections.

Let \(Q_A^P\) denote projection onto \(Q_A\) along \(P_A\), and \(\Pi_V\) projection onto \(P_V\) along \(R_V\). For \((x,y)\in M_L^2\) in the standard coefficient basis, put \(b=y-x\). The exact strict raw condition is
\[
       (x,y)\in L(A,V)\quad\Longleftrightarrow\quad
       \Pi_V\big(y-Q_A^P b\big)\in qP_V.                      \tag{2}
\]
Indeed, write an original lift as \(x=a+r+v,\ y=d+r+qv\) with \(a\in P_A,\ d\in Q_A,\ r\in R_V,\ v\in P_V\). Then \(Q_A^Px=Q_A^Pr\), and the displayed residue is \(qv\). Conversely choose \(v\) from this divisibility condition, and lift \(Q_A^Px\) to \(r\in R_A\subset R_V\) using the original complementary \(R_A\) graph. The \(P_A\)-component of \(y-r-qv\) then has zero \(\Pi_V\)-projection, so lies in \(P_A\cap R_V\). Add that component to \(r\). The two remaining coordinates are on \(P_A\) and \(Q_A\), as required by (1).

The physical projections in (2) do not commute. In fact \(Q_A^P\Pi_V=0\) since \(P_V\subset P_A\). In the \(S_2,S_3\) opposite frame, \(Q_A\) and \(R_V\) are the disjoint tails \(S_2\ge A\) and \(S_2\le -V\), with a primitive complementary middle interval. Thus \(\Pi_V\) restricts to a primitive injection on \(Q_A\). The reverse product \(\Pi_VQ_A^P\) is nonzero and square zero, and this nonzero commutator is visible on the literal \(Q_A\) tail at ordinary prime depths. The integral raw coordinate change below does not diagonalize these physical projections.

## 2. A simultaneous integral syndrome for the two parameters

For \(1\le i\le k\) use the original bands
\[
      D_i=P_{A_i}\cap R_{A_{i-1}},\qquad E_i=P_{A_i}\cap Q_{A_{i-1}}.
\]
Write \(e_i:D_i\xrightarrow{\sim}E_i\hookrightarrow M_L\) for the actual graph obtained by projecting along \(P_{A_{i-1}}\) and inverting. The two primitive splittings of \(P_{A_i}\) by \(D_i\) or \(E_i\), and the splitting of \(Q_{A_{i-1}}\) by \(E_i,Q_{A_i}\), are the original ones. In the common frame \(P_{A_0}\oplus\bigoplus_i E_i\oplus Q_{A_k}\), the coordinates of \(b\) on \(E_i\) are \(e_i(\lambda_i)\). Hence
\[
       Q_{A_j}^P b=Q_{A_k}^P b+\sum_{i>j} e_i(\lambda_i).    \tag{3}
\]
For \(1\le\beta\le m\) put \(T_\beta=P_{V_\beta}\cap R_{V_{\beta-1}}\). Then \(P_{V_\ell}=P_{V_0}\oplus\bigoplus_{\beta\le\ell}T_\beta\) in the original \(S_1,S_3\) frame. The projections \(\Pi_{V_\ell}\) simply truncate this decomposition and kill \(R_{V_m}\), since \(R_{V_\ell}=\bigoplus_{\beta>\ell}T_\beta\oplus R_{V_m}\). Define the actual projected components of each \(e_i\) by
\[
       \Pi_{V_m} e_i=\kappa_i+\sum_{\beta=1}^m K_{\beta i},
       \quad \kappa_i:D_i\to P_{V_0},\quad K_{\beta i}:D_i\to T_\beta.
\]
Projection of \(Q_{A_0}\) along \(R_{V_0}\) is primitive and injective by the disjoint opposite tails. Since \(Q_{A_0}=\bigoplus_i E_i\oplus Q_{A_k}\), the actual old paid components \(\kappa_i(D_i)\) are jointly primitive in \(P_{V_0}\) and
\[
                   P_{V_0}=\bigoplus_i\kappa_i(D_i)\oplus F.                \tag{4}
\]
A complement \(F\) is the projection along \(R_{V_0}\) of \(Q_{A_k}\) and the original middle interval \(-V_0<S_2<A_0\). In particular the \(E_i\)-spill into the old band is nonzero when \(D_i\) has positive rank. No vanishing of the additional components \(K_{\beta i}\) is assumed.

Use the fixed integral shear \(y_0=y-Q_{A_k}^P b\). In (4) write \(z_i\) for its \(\kappa_i\)-coordinate, with \(\eta_\beta\) its coordinate on \(T_\beta\). Set
\[
                t_i=z_i-\lambda_i,\qquad
                \widetilde\eta_\beta=\eta_\beta-\sum_i K_{\beta i}z_i.
\]
This coordinate change on \((b,y_0)\) has an explicit integral inverse: retain \(z_i\), recover \(\lambda_i=z_i-t_i\), and add back the displayed \(\kappa_i\)-dependent correction on each \(T_\beta\). By (2)–(3) the old band tests at \((A_j,V_\ell)\) require \(z_i\) for \(i\le j\) and \(t_i\) for \(i>j\) to lie in \(qD_i\), with the residual \(F\)-coordinate in \(qF\). On an active \(T_\beta\), the actual residue is
\[
       \eta_\beta-\sum_{i>j}K_{\beta i}\lambda_i
       =\widetilde\eta_\beta+\sum_{i\le j}K_{\beta i}z_i
                             +\sum_{i>j}K_{\beta i}t_i.
\]
The two sums are already divisible by \(q\) under the original old-band conditions. Thus a single unimodular target frame gives the exact raw images
\[
 \boxed{
   z_i\in qD_i\ (i\le j),\quad t_i\in qD_i\ (i>j),\quad
   y_F\in qF,\quad\widetilde\eta_\beta\in qT_\beta\ (\beta\le\ell).
 }                                                                    \tag{5}
\]
All other axes are free. The argument works before taking ordinary reductions, and it keeps the original spills rather than identifying two different marked complement bands.

## 3. Exact caps and a tensor corner obstruction

Write \(a_T=r(P_T)\), \(\delta_A=a_{A_1}-a_{A_0}\) and \(\delta_V=a_{V_1}-a_{V_0}\) in a two-by-two rectangle. Ranks can be ordinary ranks in a finite lattice model or the corresponding ranks in the unit left row; in the Gaussian normalization \(a_T=\Phi(T/\sigma_L)\). For \(s\ge0\), set \(c_h(s)=\min(h,s)\). The ambient ordinary missing length at prime \(p\) and depth \(h\) uses reduction in \(X\); the relative cap \(C_{p,h}(L,K)\) for \(K\subseteq L\) uses \(L/p^hL\).

For the crossed endpoints \(I=L(A_0,V_1)\), \(J=L(A_1,V_0)\), and \(v=v_p(q)\), the ambient caps of their meet and sum are
\[
      (a_{V_1}+\delta_A)c_h(v),\qquad (a_{V_0}-\delta_A)c_h(v),
\]
and the caps of their meet relative to \(I\) and \(J\) respectively are
\[
                       \delta_Ac_h(v),\qquad
                         (\delta_A+\delta_V)c_h(v).             \tag{6}
\]
The meet tests both axes on the \(A\)-gap and all active \(V\)-bands of the larger \(V\); the sum drops the two paired axes and retains only the \(V\)-bands active at the smaller \(V\). For any finite collection from the separated levels at fixed \(q\), the same rule gives the ambient meet cap \((a_{V_{\max}}+a_{A_{\max}}-a_{A_{\min}})c_h(v)\) and sum cap \((a_{V_{\min}}-a_{A_{\max}}+a_{A_{\min}})c_h(v)\). In this integral frame the ordinary meets commute with ordinary reduction at every prime and depth. This is not a general statement for different marked windows.

Both other corners contain \(I\cap J\) in one slot. The upper corner's redundancy does not in general survive tensoring the separately generated images. Take a primitive \(z\)-axis of the \(A\)-gap in slot 1 and a primitive new \(V\)-band axis in slot 2. Their tensor has clocks \(v,v\) in \(I^{\otimes2},J^{\otimes2}\), and \(2v\) in \(L(A_1,V_1)^{\otimes2}\). Requiring the latter adds \(c_h(v)\) in the relative axes of the two-slot endpoint meet. This is one digit at every positive relative depth when \(q=p\). At ambient depth one that extra digit is invisible. The lower corner remains redundant because it contains \(I\) before tensoring. Here the tensor notation means the ordinary images of the fixed strict tensor maps, not an interchange of tensoring with meets.

## 4. The original second coefficient row

For projection \(\pi_2:(x,y)\mapsto y\) the exact one-slot image is \(Q_A+R_V+qP_V\). On the original \(S_2,S_3\) opposite frame, \(Q_A+R_V\) fills both tails and its primitive complement is the middle interval \(-V<S_2<A\). Since \(P_V\oplus R_V=M_L\), adding \(qP_V\) gives exactly \(q\) times the middle interval in the quotient. Thus the original projected paid rank is \(a_A+a_V-1\), in contrast with the whole-plane paid rank \(a_V\). These projected middle intervals all use the same physical frame.

Here is a fixed strict cyclic example at both \(2\) and \(7\). Use the same signed right columns and right quantiles \((2/3,3/4,5/6)\) as in the [three-companion cyclic comparison](three-companion-apertures-on-the-cyclic-rectangular-orbit.md), with \(q=(2,7,7,2,2,7)\) in pairwise plus/minus order. In reading 0 set the three \(A\)-masses to \((17/20,404/480,5/6)\); in reading 1 increase the middle one to \(406/480\). Start all three \(V\)-masses at \(2/3\), and change them by \((7,-2,-5)/4800\) in reading 1, using the same \(V\) on the plus and minus name of each right pair. In particular the pair-2 \(A\)- and \(V\)-parameters cross. These are fixed strict sources on the original paths; the allowed \(V\) is declared by pair.

At \(2,7\) the unchanged right map is integral invertible locally; its four signed block determinants are \(-1,3,3,1\), with only the original earlier spill. The original row projection is all three right rows times the second left coefficient row and commutes with the right map. For each of these primes the \(q\)-charged right ranks by pair are
\[
             r_2=(2/3,1/4,5/6),\qquad r_7=(1/3,3/4,1/6).
\]
Each vector has scalar product zero with \((7,-2,-5)/4800\). By (5), the full one-slot clock difference is centered at each prime: the \(A\)-move gives two opposite signs of equal physical rank and the \(V\)-moves sum to zero. The full strict tensor relative cap is consequently \(O(6^N\sqrt N)\), by the second moment of the sum of independent bounded slot clocks. At \(3\) all left \(q\) are units, so the two strict left images are full there and the original common right lattice is retained unchanged, without inverting it at \(3\).

For the projected tensor products \(B_0,B_1\), the moved \(A\)-interval contributes only the positive sign. In dimension \(3^N\), the mean difference per slot is \((406/480-404/480)r_{p,2}/3\). At every ordinary \(h\ge N\), the intrinsic cap is uncapped and
\[
 C_{p,h}(B_0,B_0\cap B_1)
   =N3^N \begin{cases}1/2880,&p=2,\\1/960,&p=7,\end{cases}
     +O(3^N\sqrt N).                                             \tag{7}
\]
Indeed on each common coordinate it is the positive part of the sum of slot differences, and the change from the positive part of the mean is bounded by the standard deviation. This linear term is a difference of marginal projected clocks. Relative to the worse projected endpoint \(B_1\) the extra leading cost is zero. It is not a positive excess above both projected marginal costs, and it is not a main term in a normalized full-row comparison.

## 5. Scope and replay

The proof concerns literal strict left sources on a fixed native tower, ordinary raw images and the expressly specified strict cyclic and tensor maps. It neither replaces raw images by saturation nor moves a score to a receiving path. It does not identify a supporting threshold for the new \(V\)-assignments, compare the actual full supporting-window images, or prove a norm or weighted Gram estimate for common lifts.

The [exact replay](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/main/computations/strict-crossed-apertures) uses finite integral models of the original primitive splittings with nonzero additional \(V\)-band spill. It constructs the four-label source matrices before changing coordinates: 88 exact source Hermite forms, 60 native sum Hermite forms and 720 prime-depth groups check the common syndrome. A separate chart that first clears the terminal graph verifies 12 more source Hermite forms and 144 ordinary caps in the original second coefficient row. The replay also verifies the exact two-prime clock arithmetic and the tensor corner. These finite controls check the coefficient algebra, not the physical support theorem.
