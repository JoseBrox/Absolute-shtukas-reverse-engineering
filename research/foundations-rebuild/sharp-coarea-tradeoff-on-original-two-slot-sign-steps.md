# Sharp coarea tradeoff on original two-slot sign steps

On two literal disjoint copies of the original AP20d zero-cut paths, all six matched quotient maps and the addition of the three positive step domains are primitive. Their real volume costs nevertheless have a sharp tradeoff. Write \(C\) for the mean inverse log-volume of the six quotient maps, \(A\) for the inverse log-volume of the triple addition into its actual span, and \(m\) for the rank of one positive step domain in a faithful finite physical realization. The normalized attainable frontier \((C/m,A/m)\) is
\[
 \left(\log\frac{2(1+r)}{3\sqrt r},\
       \frac12\log\frac{4(1+r)^3}{27r}\right),
 \qquad \frac12\le r\le1 .
\]
Under a common metric invariant under a transitive action on the three named paths, \(C\) is the cost of each matched quotient. The proof allows arbitrary invariant forms, including forms that mix multiplicity summands. These are sign-step cuts, not the continuously scored W cuts. A conditional localization to true continuous cuts on a smaller native carrier is given in §5.

## 1. Literal native sources and their primitive split

Use two disjoint copies of the original [AP20d §1](rational-projective-heights-inside-one-row.md) chart. The marks \(U_i^{(r)}=\{S_i^{(r)}\ge0\}\) on slot \(r=1,2\), \(i=1,2,3\), are the two axes and the literal diagonal graph in that slot's original primitive isomorphism \(H_r\simeq A_r\oplus A_r\). In particular all \(U_i^{(r)}\oplus U_j^{(r)}=H_r\) for \(i\ne j\) are exact ordinary splits at every depth, not merely generic. The diagonal \(\mathrm{GL}_2(\mathbb F_2)\) action on the four physical letters in each slot permutes the same three paths. Its physical weight and mark covariance are known; implementation by actual unitary operators on a faithful real model is an additional condition.

Take the original path's step \(Z_i^{(r)}\) to be its increasing two-step transform, \(+1\) on the upper zero cut, \(-1\) below. This defines a flagged score with only the given middle mark; it does not require one common scalar triple. Positive thresholds \(t\in(0,2)\) on \(Z_i^{(1)}+Z_i^{(2)}\) admit only \(+,+\), and \(-t\) admits all except \(-,-\). The exact marked disjoint convolution, or direct distribution of the two flags, gives
\[
 D_i=U_i^{(1)}\boxtimes U_i^{(2)},\qquad
 P_i=(U_i^{(1)}\boxtimes H_2)+(H_1\boxtimes U_i^{(2)}).
\]
Here the cut at \(-t\) includes the genuine score-zero pieces. These are sums of the **original primitive domains**, not an abstract replacement of the positive readings by scalar quadrants. For each fixed \(i\ne j\), use the actual pair splitting \(H_r=U_i^{(r)}\oplus U_j^{(r)}\) on each independent slot. Its four disjoint product terms split the original full lattice by [AP20d §1 and AP5c](primitive-products-at-every-depth.md). \(P_i\) is the sum of the three terms with an \(i\)-factor, \(D_j\) is the fourth, and the actual addition \(P_i\oplus D_j\to H_1\boxtimes H_2\) is ordinary primitive before reduction and at every prime and depth, including 2. Thus either quotient map or coordinate chart below may be used with these same source marks. No simultaneous scalar law for all three pairs was used.

Write \(E\) for the actual two-coordinate plane transported by each AP20d graph, \(l_1,l_2,l_3\) its two axes and diagonal, \(B=A_1\boxtimes A_2\), \(m=\dim B\) in a faithful finite realization. Then \(H= B\otimes(E\otimes E)\) has dimension \(4m\), \(D_i=B\otimes l_i\otimes l_i\) and \(P_i=B\otimes(l_i\otimes E+E\otimes l_i)\). This is the native tensor chart, not merely a generic model with the same ranks. The same equations hold for genuine physical rank normalization in a faithful sequence.

## 2. Exact dual determinant reduction in one fixed reference

Use the usual zero-tight \(E\) form \(\left(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\right)\) and write \(u_i\) for unit vectors in \(l_i\), \(v_i\) for unit vectors perpendicular to \(l_i\). Then \(\sum_i\Pi_{u_i}=3I/2\), and \(|\langle v_i,u_j\rangle|=\sqrt3/2\) for \(i\ne j\). At first use any reference multiplicity form tensored with the two plane forms. It is also permissible to use this form on \(S=B\otimes\operatorname{Sym}^2E=\sum_iD_i\) and any reference form on \(T=B\otimes\bigwedge^2E\), with \(S\perp_0 T\). The real equality \(H=S\oplus T\) is not an ordinary direct-sum assertion at 2: in the scalar chart the symmetric and alternating integer summands have index two in their ordinary sum. This does not affect the six ordinary \(P_i,D_j\) splits in §1. The symmetric triple sum \(D_1\oplus D_2\oplus D_3\to S\) itself is primitive, since the actual tensor lines \(e_1^2,e_2^2,(e_1+e_2)^2\) generate the symmetric integer lattice.

In that reference \(N_i=P_i^{\perp_0}=B\otimes v_i\otimes v_i\) and the old projection \(Q_{ij}:D_j\to N_i\) is \(3I_B/4\) using the unit beam coordinates. The crucial moment balance is exact:
\[
 \sum_i\Pi_{D_i}^{0}=\sum_i\Pi_{N_i}^{0}.                                \tag{1}
\]
Indeed on the plane tensor product expand \(\sum_i(I-\Pi_{u_i})^{\otimes2}\) and use \(\sum_i\Pi_{u_i}=3I/2\). Both sums vanish on \(T\), so the assertion also holds with the allowed reference modification there.

Let \(G>0\) be the relative operator of **one** chosen inherited physical metric against the reference, so \(\|x\|_G^2=\langle x,Gx\rangle_0\). Set
\[
 M_j=\Pi_{D_j}^{0}G|_{D_j},\qquad L_i=\Pi_{N_i}^{0}G^{-1}|_{N_i}.
\]
Do not substitute the restriction of \(G\) to the old normal for the new quotient metric. The ambient quotient \(H/P_i\), identified via the old projection with \(N_i\), has **inverse** metric \(L_i\). The new shortest representative of \(n\in N_i\) subject to old projection \(n\) is \(G^{-1}L_i^{-1}n\); its norm square is \(\langle n,L_i^{-1}n\rangle_0\). Equivalently, dual covectors annihilating the same original \(P_i\) are evaluated by \(G^{-1}\). Thus the exact squared-volume change of the actual quotient map \(D_j\to H/P_i\) is
\[
\begin{aligned}
 \det_{\rm vol}(D_j\to H/P_i)^2
    &=\frac{(9/16)^m}{\det M_j\,\det L_i},\\
 c_{ij}:=-\log\det_{\rm vol}(D_j\to H/P_i)
    &=m\log(4/3)+\tfrac12(\log\det M_j+\log\det L_i).
\end{aligned}                                                        \tag{2}
\]
All determinants on the right use old reference orthonormal coordinates in the same actual subobjects. Equation (2) is not a map to a newly selected source complement.

For \(X=X^*\) and an \(m\)-dimensional subspace \(D\),
\[
 \log\det(\Pi_D^0e^X|_D)\ge\operatorname{tr}(\Pi_D^0X),                 \tag{3}
\]
with equality exactly when \(X(D)\subseteq D\). In a unit decomposable exterior vector for \(D\), the determinant is the expectation of \(e^{\widehat X}\), where \(\widehat X\) is the Lie-induced action on \(\bigwedge^m H\). Scalar Jensen gives (3) and equality means the exterior vector has spectral variance zero. Projecting \(\widehat X\) of that vector to \(\bigwedge^{m-1}D\wedge D^\perp\) isolates the independent off-diagonal entries of \(X|_D\), which vanish exactly in the stated equality case.

Apply (3) to \(X=\log G\) for \(D_j\) and to \(-X\) for \(N_i\). Summing over six matched directed pairs, each subspace occurs twice, and (1) cancels the traces. Therefore in **every** common finite metric, even with no symmetry,
\[
 \frac16\sum_{i\ne j} c_{ij}\ \ge\ m\log(4/3).                         \tag{4}
\]
The product reference attains equality. This is twice the general matched-positive bound in the [preceding native symmetry comparison](native-path-symmetry-and-strict-physical-coarea.md#3-full-physical-covariance-forces-a-positive-coarea-even-at-w-apertures) for the same \(m\). It is special to the native two-slot axes/graph tensor and (1), not just its dimension count.

## 3. Individual bound, actual action and equality even with mixing

Under a faithful full unitary diagonal path action on the same \(H\), the six actual coareas are identical, hence (4) holds individually. In fact a linear action transitive on the three indices with the inherited metric invariant suffices even if there are two ordered-pair orbits. To see the required compatible reference, the **six** typed \(P_i,D_i\) marks already suffice. Their sum and intersection determine the real invariant spaces \(S=\sum_iD_i\), \(T=\bigcap_iP_i\). The identity \(T=B\otimes\bigwedge^2E\) follows since the three independent \(v_i^2\) span the symmetric plane space of dimension three. On \(S\), divide the supplied action by the canonical plane line permutation \(C_g^{\otimes2}\) (\(C_{(12)}=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(C_{(23)}=\left(\begin{smallmatrix}1&-1\\0&-1\end{smallmatrix}\right)\)). This residual fixes each of the three independent \(D_i\) and so is diagonal on their three multiplicity copies. But in canonical unit beam coordinates \(P_i\cap S\) has equation \(x_j+x_k=0\) for the other two indices: both evaluations of \(v_i^2\) are \(3/4\). Preservation forces the two other multiplicity maps to be identical. Thus the original action on \(S\) is \(T_g\otimes\operatorname{Sym}^2 C_g\), with \(T_g\) a genuine representation on \(B\). Average one multiplicity form under it, and average separately on \(T\), to get an invariant reference of the kind used in §2. No factorwise metric action or irreducible-block nonmixing is assumed. When the original action is known to be a tensor product of actions on the two slots, one can instead average the two original zero-chart multiplicity forms, obtaining product \(H_0\). More generally if the supplied action intertwines all six typed factor marks \(U_i^{(1)}\boxtimes H_2\), \(H_1\boxtimes U_i^{(2)}\), the same axes/graph argument in succession gives \(T_g\otimes C_g\otimes C_g\) on the full chart. None of these factorizations asserts that the marked physical permutation is already supplied by AP20d as an internal linear action.

In the invariant reference and inherited metric \(G\) commutes with the action. The determinants \(\det M_j\) are constant within the full orbit of the three \(D_j\); likewise \(\det L_i\) on the three \(N_i\). The numerator in (2) is the same for all six pairs. Thus all costs agree even under merely cyclic physical covariance, and each obeys the sharp lower
\[
 c_{ij}\ge m\log(4/3)\quad(i\ne j).                                    \tag{5}
\]
This covers arbitrary invariant forms, including forms that mix equivalent representation components. It is not a restriction to product Hilbert metrics.

Equality of the average in (4), or of a pair cost under transitive metric covariance, means equality in all six compression Jensen steps. In particular \(X\) preserves the three \(D_i\). Self-adjointness, the nonzero cross inner products \(\langle u_i^2,u_j^2\rangle=1/4\), and the identified same multiplicity imply that the three restrictions \(X|_{D_i}\) are identical on \(B\). They span \(S\), so \(X\) on \(S\) is one self-adjoint multiplicity operator tensored with identity; \(T\) is orthogonal and reducing. Conversely this preserves all \(D_i,N_i\) and attains equality. One may impose inherited invariance on the remaining \(T\) independently. This gives the entire equality condition in the indicated reference.

For a **prescribed product metric** \(g_1\otimes g_2\) rather than an arbitrary invariant form, even without symmetry the quotient identifies isometrically with \((H_1/U_i^{(1)})\otimes(H_2/U_i^{(2)})\), since the normal is the tensor of the two orthogonal normals. The actual quotient map is the tensor of the two original single-slot quotient maps. If \(d_r=\dim A_r\), the exact signed coarea is
\[
 c_{ij}=d_2 c^{(1)}_{ij}+d_1 c^{(2)}_{ij}.
\]
The [native zero-cut bound](native-path-symmetry-and-strict-physical-coarea.md#3-full-physical-covariance-forces-a-positive-coarea-even-at-w-apertures) in each factor gives the same sharp mean bound, with equality in that mean exactly when both factor forms are zero-tight. If an actual diagonal tensor product of finite-group actions is unitary in a product form, each factor form is invariant: proportionality of the two transformed positive factors would multiply by a reciprocal scalar, but the finite order gives scalar one. In particular the single-slot bounds apply pairwise in that situation. In that invariant product case, each factor's mean squared quotient singular is at most \(3/4\), so the mean squared quotient singular is at most \(9/16\) in the product. A general invariant form in (5) need not split this way; the determinant theorem for such a form gives a geometric-mean bound.

The determinant bound does **not** make every singular at most \(3/4\) in the presence of multiplicity mixing. Exact equivariant finite control: take multiplicity \(B\) with the three-dimensional symmetric-plane representation and let \(w\) be its invariant identity tensor with the chart's symmetric plane, \(\|w\|_0^2=3\). Take \(G=I+\lambda ww^*\), \(\lambda>0\), for the same actual typed step diagram in this finite control. With \(u=u_j^2,v=v_i^2\) in the multiplicity, the domain metric is \(I+\lambda uu^*\), and the quotient **dual** is \(I-\lambda(1+3\lambda)^{-1}vv^*\). These have determinant product
\[
   \frac{(1+\lambda)(1+2\lambda)}{1+3\lambda}>1.
\]
But on a nonzero vector perpendicular to \(u\) and not \(v\), the quotient's primal metric is larger than identity, while the domain metric is identity. The quotient map has some squared singular \(>9/16\). The recovered bound is strictly on the product of the singulars. This is a finite marked counterexample to the pointwise inference, not an assertion that the native Gaussian action has that multiplicity.

## 4. The exact tradeoff with triple addition

The preceding bound concerns one kind of map. To compare it with a genuinely different simultaneous operation, let \(A\) be the inverse log-volume of the **original** addition
\[
   \mathcal A:D_1\oplus D_2\oplus D_3\longrightarrow S=\sum_iD_i ,
\]
using the external orthogonal sum of the induced domain metrics and the induced metric on its actual span \(S\). Its ordinary index is zero by §2. The real cost is nonnegative by Hadamard's inequality. Write \(C=\frac16\sum_{i\ne j}c_{ij}\), and use the exact domain and dual compressions \(M_i,L_i\) from §2. Under a transitive metric symmetry \(C\) is each of the six costs, but the average result below does not require that condition.

The reference Gram of the three unit square directions has diagonal 1 and off-diagonal \(1/4\), with determinant \(27/32\). Thus
\[
 A=A_0+\tfrac12\left(\sum_i\log\det M_i-\log\det G_S\right),
 \qquad \frac{A_0}{m}=\tfrac12\log(32/27),
\]
where \(G_S\) is the primal form compressed to \(S\) in the old reference. In varying admissible metrics, removing the \(S,T\) cross block leaves \(A\) untouched and can only reduce \(C\): by Schur complementation \((G^{-1})_{SS}\succeq G_S^{-1}\), hence the original ambient quotient has larger dual metric than the quotient after removing the cross block. This comparison does not change the inherited metric inside any one computation. The block reduction preserves covariance when imposed, because the actual action preserves \(S=\sum D_i\) and \(T=\bigcap P_i\).

On \(S=B\otimes\operatorname{Sym}^2E\), use the reference trace line and traceless plane of \(\operatorname{Sym}^2E\). Set \(G_r=rI\) on the trace line and \(I\) on the traceless plane, tensored with identity in the multiplicity; keep the alternating direction orthogonal. The trace/traceless decomposition is a real one, not an ordinary recoding at 2. In \(G_r\) the source and dual Gram scalars are \((1+r)/2\) and \((1+r^{-1})/2\), and \(\det G_S=r^m\). Therefore \(C/m=c(r)\) and \(A/m=a(r)\), the two formulas in the introduction. If an actual unitary realization is required, the invariant reference constructed in §3 makes these trial forms invariant, including for a nontrivial multiplicity action. It need not make \(G_r\) a two-slot product metric.

For every \(\lambda\ge0\), the sharp lower bound for \((C+\lambda A)/m\) is
\[
 c(r)+\lambda a(r),\qquad r=\frac{1+\lambda}{1+2\lambda}.                  \tag{6}
\]
To prove optimality on the full metric cone on \(S\), write a competing form along \(G_r^{1/2}e^{sX}G_r^{1/2}\), \(0\le s\le1\), for self-adjoint \(X\). Log determinants of the source and dual compressions are convex in \(s\) by the exterior formula underlying (3); the full log determinant on \(S\) is affine. The calculation does not restrict \(X\) to product directions or exclude isotypic mixing.

Let \(\tau\) be the unit trace vector and write \(u_i^2=(\tau+w_i)/\sqrt2\), \(v_i^2=(\tau-w_i)/\sqrt2\). The three unit traceless \(w_i\) make an equiangular triple with scalar products \(-1/2\); their sum is zero, and their average projector is half the identity on the traceless plane. At \(s=0\) the averaged source projector has scalar trace and traceless weights \(r/(1+r)\) and \(1/[2(1+r)]\); the averaged dual projector has weights \(1/(1+r)\) and \(r/[2(1+r)]\). The coefficients of the traces of \(X\) in the derivative of \(C+\lambda A\) are therefore
\[
 \frac{(1+2\lambda)r-(1+\lambda)}{2(1+r)}
       \quad\text{and}\quad
 -\frac{(1+2\lambda)r-(1+\lambda)}{4(1+r)}
\]
on the trace and traceless sectors respectively. Both vanish at (6). Convexity proves (6) even for a competitor with arbitrary multiplicity mixing, and the block reduction gives the same lower in the ambient physical carrier.

For \(1/2<r<1\) the functions \(c(r)\) and \(a(r)\) are strictly decreasing and increasing, respectively. Their supporting inequalities (6) identify the exact Pareto frontier, not just examples of feasible tradeoffs. At \(r=1\), the minimum \(C/m=\log(4/3)\) forces \(A/m=\tfrac12\log(32/27)\) by the equality description in §3. Making the triple addition isometric gives \(A=0\); letting \(\lambda\to\infty\) in (6) gives \(C/m\ge \tfrac12\log2\), attained at \(r=1/2\). Here \(\lambda a(r_\lambda)\to0\) since \(a\) has zero derivative at \(1/2\). Hence neither objective's separately optimal choice also makes the other optimal. These are sharp statements on the metric cone of one marked diagram, not a way to change an independently prescribed numeric physical metric.

## 5. Transport and the continuously scored gate

The bound normalizes to \((1/4)\log(4/3)\) per full physical row dimension, or \(\log(4/3)\) per tail dimension. These constants survive any faithful two-slot refinement with the same exact half splits and compatible action, even when its invariant metrics vary. Genuine disjoint spectator products simply enlarge the multiplicity \(B\), keeping the six exact primitive splits and the balance (1), so the normalized lower remains the same. In a prescribed isometric physical product transport the actual coarea tensors with the spectator identity. This does not promote rank-preserving copy transport to a numerical Hilbert realization or to a claim about a concatenated longer sign-sum.

The literal continuous two-slot score has different cuts. At zero its cut is strictly between the two step gates: in a single compatible path frame, the centered Gaussian sum takes each sign on half of the two mixed-sign quadrants, so each rank difference is \(1/4\). For a finite positive threshold \(t\), a rectangle with first score \(>t+\epsilon\), second score in \((-\epsilon,0)\), gives genuine continuous upper rank on a mixed sign cell. A rectangle with both scores in \((0,t/3)\) sits in the sign-step positive \(D_i\) but not the continuous upper cut. Each has positive original rank by the disjoint Gaussian marginals in that one path. For the lower aperture \(-t\), both small negative scores give continuous upper rank outside \(P_i\), whereas one small positive and one sufficiently negative score give a cell in \(P_i\) not admitted by the continuous upper cut. These statements compare exact original primitive rectangles in the corresponding one path, not chart coordinates re-scored after a projection. Thus equality, or even containment of the two positive cuts on the whole carrier, is false without an extra localization.

There is an exact **conditional** continuous localization on a meaningful native interval. On each slot suppose the literal triple alignment of the [preceding native symmetry comparison](native-path-symmetry-and-strict-physical-coarea.md#3-full-physical-covariance-forces-a-positive-coarea-even-at-w-apertures) holds at two levels (both rank identities and ordinary splitting) \(0<a<b<3a\), with common actual multiplicity splittings \(A=A'_u\oplus A_u\) at \(u=a,b\). Then the actual marginal cuts are \(D_i(u)=A_u\otimes l_i\) and \(P_i(u)=A'_u\otimes E+A_u\otimes l_i\). For any \(i\ne j\),
\[
 D_i(a)\cap P_j(b)=(A_a\cap A'_b)\otimes l_i .
\]
This is the actual positive band \([a,b]\) in the opposite \(i,j\) frame; its complementary negative band for the \(i\) score is the same expression with \(j\). Their sum is the same primitive \(C=(A_a\cap A'_b)\otimes E\) for all pairs. It has positive rank because \(b>a\); the nested aligned multiplicities release their true window mass. On \(C_1\boxtimes C_2\), for \(b-a<t<2a\), the continuously scored same-path sum is at least \(2a\) on the two positive branches, has absolute score at most \(b-a\) on the mixed branches, and is at most \(-2a\) on the two negative branches. These are same-frame disjoint product estimates of literal original bands for each \(i\), so the actual paired continuous apertures restricted to this carrier are exactly the sign-step \(P_i,D_i\). If the faithful physical realization also supplies the invariant induced metric on this actual carrier, (5) then holds there. For differing bands on the slots, replace \(b-a\) by \(\max(b_1-a_2,b_2-a_1)\) and \(2a\) by \(a_1+a_2\). Neither simultaneous native alignment nor the metric is provided in AP20d/AP27W. This is not a statement on actual W's continuously scored sections, supporting thresholds, Gram payment, or optimal lift.

## Exact controls

The [two exact replays](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/main/computations/original-two-slot-coarea-tradeoff/README.md) check the primitive step diagram, the invariant metric controls, and the weighted frontier. These are finite calculations in the original tensor chart, not a continuous Gaussian Hilbert realization.
