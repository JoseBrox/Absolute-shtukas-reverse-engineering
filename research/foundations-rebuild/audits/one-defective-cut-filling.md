# One actual incomparable collision in the mixed filling-column estimate

The [nested-cut estimate][nested] used exact common prime-power cells. Two cuts at a shared position need not be comparable, and their primitive sum can be smaller than the primitive lift of the generic join. The true defect can be retained. There are two extensions:

1. Two incomparable cuts with primitive local sum at every prime give exact cells and the unchanged bound, even at arbitrarily many such positions.
2. One actual defective position with two incomparable branches gives a controlled all-prime correction on the same mixed list, with \(e_n=O(1)\), \(g_n=mC(E)+O(1)\) for a fixed pair. The correction is a statement on actual primitive towers and their indices, not a simultaneous saturated splitting at each cap.

Write \(I=U\cap V\), \(J=U+V\). We allow the cuts \(0,I,U,V,J,M\) at the exceptional site and use the exact incidences, not just their ranks. Put
\[
  \delta_p=\ell_p(\Lambda_pJ:\Lambda_p U+\Lambda_p V),\qquad
  \delta=\sum_p\log p\,\delta_p .
\]
This is the actual index of the addition map on the two cuts; the source's all-prime index is finite on generated data. The local dimension and index units are those of AP-007.34a, with one full row of normalized rank one.

## The pure sum case gives exact cells without choosing atoms

If \(\delta_p=0\), the actual finite caps satisfy \(U_h+V_h=J_h\) and \(U_h\cap V_h=I_h\); the latter follows by modularity of length and the inclusion of the primitive \(I\) cap. To see the coefficient calculation, let the coefficient modules on the other positions be \(A\subseteq B,C\subseteq D\), with both \(B,C\subseteq D\). Form
\[
  Y=B\boxtimes U+D\boxtimes I,\qquad
  Z=C\boxtimes V+D\boxtimes I .
\]
The two sums lie in the actual \(U,V\) cylinders and both contain \(D\boxtimes I\), so their intersection is exactly \(D\boxtimes I\). Each own two-term sum has intersection \(B\boxtimes I\) or \(C\boxtimes I\). The intersection of \(A\boxtimes M\) with \(Y+Z\) is exactly \(A\boxtimes J\): one inclusion is the literal \(J\)-cylinder, and \(A\boxtimes U+A\boxtimes V=A\boxtimes J\) by [primitive-factor product lengths and modularity][products]. These statements hold for arbitrary finite coefficient modules on disjoint positions, not just primitive coefficient lifts. Thus the four cell weights are
\[
 (1-r(J),\,r(U)-r(I),\,r(V)-r(I),\,r(I))
\]
multiplying the lengths of \(A,B,C,D\) respectively, at each cap. The generic version is identical. Iteration with the nested cells gives the exact index formula and the same mixed covariance/determinant bound as before. No simultaneous physical choice of complementary atoms is needed. In the actual source geometry the [antipodal half split][antipodal] gives a concrete incomparable example: the two named halves have a primitive direct sum at each prime by their elementary pair law. A literal row condition \(J\) uses the middle three cells, and \(M\) uses all four.

## One actual defective site: grade first, then compare the middle lattices

First extract the exact cells on all the other positions, leaving one active coefficient problem at this actual site. Those other sites can be nested chains or any number of the exact defect-free diamonds just proved: their cell calculation allowed arbitrary coefficient modules at finite cap, including the actual intermediate modules from the exceptional site. In one such cell the relation is
\[
 A_0 M + A_U U + A_V V + A_I I,\qquad
 A_0\subseteq A_U,A_V\subseteq A_I .
\]
The four rational coefficient subspaces are those obtained by activating the corresponding literal coordinate rows and then adding the actual filling columns. The expression is equivalent to using the graded activation test for \(0,I,U,V,J,M\). Add the same new column \(vM\) to every cell, not a chosen substitute.

Use the actual filtration \(I\subseteq J\subseteq M\). Its three rational grades in the relation are \(A_I I\), the middle \(A_U(U/I)\oplus A_V(V/I)\) in \(J/I\), and \(A_0(M/J)\). Their primitive lattices are the **actual** grades of the primitive lift. For the middle grade, choose a unimodular coefficient basis adapted to the primitive ordinary \(A_I\) (no splitting of the physical \(J\)). Lift a primitive middle point inside \(A_I\cdot\Lambda_pJ\); its generic membership is the full inverse image of the middle relation there, since \(A_I I\) is already present. The outer grade similarly lifts through \(A_0\cdot\Lambda_pM\). These are primitive tower lifts using the [actual constrained inverse images][towers].

The actual filling image \(N=\Lambda_p S+v\Lambda_pM\) is strict for this filtration of towers. At the \(J\) boundary, either \(v\in A_0\), in which case its whole integral column is already old, or its coefficient class modulo \(A_0\) is nonzero and landing over \(J\) forces the column parameter into \(\Lambda_pJ\), by the generic quotient and primitivity. Inside \(J\) the same test modulo \(A_I\) forces the parameter into \(\Lambda_p I\) if \(v\notin A_I\); if \(v\in A_I\), any integral part landing inside \(I\) lies in the old \(A_I\cdot\Lambda_pI\). Thus the successive index of the actual filling image is the sum of indices of its three grades. This uses the finite-defect exact sequences of the **towers**. It is not a claim that arbitrary reduction of the unsaturated image \(N\) has strict grade intersections at one equal finite depth.

Only the middle grade requires a correction. Write
\[
  O=\Lambda_p J/\Lambda_pI,\qquad
  O'=(\Lambda_p U+\Lambda_p V)/\Lambda_pI
       =(\Lambda_pU/\Lambda_pI)\oplus(\Lambda_pV/\Lambda_pI)
       \subseteq O .
\]
Its quotient has length \(\delta_p\). The two branches really do split over \(O'\), an actual sublattice, not a fictional pair of atoms over \(O\). Let \(L_j,L'_j\) be the true primitive middle lifts at stage \(j\) in \(O^d,(O')^d\), where here \(d\) is the number of ambient rows, and \(t_j=\ell_p(L_j:L'_j)\). Let \(K_j\subset O\) be the domain of parameters \(z\) with \(v_jz\in L_{j-1}\), and \(k_j=\ell_p(K_j:K_j\cap O')\). Comparing the images of \(L_{j-1}\oplus O\) and \(L'_{j-1}\oplus O'\) by \((x,z)\mapsto x+v_jz\), with its actual kernel, gives
\[
  q_{j,p}-q'_{j,p}=t_j-t_{j-1}-\delta_p+k_j .
\]
Here \(q_{j,p}\) and \(q'_{j,p}\) are local length indices, before multiplication by \(\log p\). The formula follows because the index of the two imaged sums is \(t_{j-1}+\delta_p-k_j\). There is no assumption that \(\Lambda U+\Lambda V\) is pure. In the split branches the domain \(K_j\) is \(O\), the one primitive branch inside \(O'\), or zero according as \(v_j\) belongs to both, just one, or neither of the predecessor coefficient spaces. Hence \(k_j=\delta_p\) exactly on a redundant column in both branches and is zero otherwise.

If \(I_U,I_V\) are the sets of initial active coefficient rows in the two middle cells, then \(t_0=\delta_p|I_U\cap I_V|\), and at the full end \(t_{\rm end}=d\,\delta_p\). This telescopes to the following **signed** all-filling correction in the cell:
\[
 \delta_p\bigl[d-|I_U\cap I_V|
             -\#\{\text{columns accepted in at least one branch}\}\bigr].
\]
Individual stage differences can have either sign, but this net correction is nonnegative. Let \(C_j=(F_U(0)\cap F_V(0))+\operatorname{span}(v_1,\ldots,v_j)\), inside \(F_U(j)\cap F_V(j)\). Every column accepted in one or both branches also increases \(C_j\), which has exactly \(d-|I_U\cap I_V|\) total increases. The correction counts those increases in \(C_j\) already rejected in both branches. Equivalently it counts columns accepted by both branches while already in the prior joint span. It is bounded above by \(\delta_p\min(|I_U\setminus I_V|,|I_V\setminus I_U|)\), since at least the larger of the two missing ranks must be filled. This is a one-list bound on actual indices, not one \(\delta_p\) penalty per column.

Averaging over the other nested cells is legitimate by [primitive product lengths][products], using the one-site primitive systems as base rather than fictional coefficient replacements. The mean exclusive row counts are the actual total ranks of rows using the \(U\)-only and \(V\)-only cuts, divided respectively by \(r(U)\) and \(r(V)\). Taking the smaller mean is at most \((r_n+r_m)/(r(U)+r(V))\). Rank increments themselves have the exact generic four-cell values. Apply the unchanged covariance/Jacobi/entropy estimate of [the nested case][nested] to those split ordinary cells, and add the correction above. This proves
\[
 \sum_j(q_j+d_j\log a_j)\le L(G)+r_n nC(E)+r_m mC(E)
                    +\frac{\delta}{r(U)+r(V)}(r_n+r_m).
\]
Thus for lists with **one** genuine exceptional physical position and a fixed pair of cuts (or a finite invariant roster with bounded such constants), the finite estimate has an explicit per-rank correction. The actual entropy slack from the nested proof pays it for large \(n,m\): the bound from each \(E^k\) is \(r_k[k C(E)-kH(I_E)/(2r_E)+\delta/(r(U)+r(V))]\). If \(E\) uses a proper nonzero cut, \(H(I_E)>0\) since some marginal is nondegenerate. Its cell distribution inside an individual copy is unchanged by other placements, whose extra levels only refine the combined site. For sufficiently large \(n,m\) the displayed slack pays the constant, giving \(e_n=0,\ g_n=mC(E)\) for these lists even with arbitrary covariance. Otherwise there is no nontrivial used cut and hence no correction to pay. It is not an estimate for powers that themselves repeat the same defective incomparable pair internally at a number of sites proportional to the power. Nor does it assert that arbitrary incomparable cut configurations can be treated by independent two-cut corrections.

## A finite-scale payment from the very same columns

There is a sharper finite-scale statement for a complementary \(I=0,\ J=M\) pair and **diagonal** mixed-list covariance. Put \(t=r(U)\), so \(r(V)=1-t\). The source's ordered one-row estimate with \([1,1]\) on these two cuts gives \(\delta\le H(t)/2\): weights with \(a_U^2+a_V^2\le1\) and jumps \(t,1-t\) are optimized at \(a_U^2=t,\ a_V^2=1-t\). The addition map has the actual defect \(\delta\), and its target is already full (any formal appended ranking column has zero increment).

In one other-site cell, let \(A,B\) be the complementary row sets in the two split branch determinant bounds, and \(C=A\cap B\) with \(c=|C|\). Let \(D\) be the number of filling columns accepted in both branches. The exact tower correction is \(\delta(D-c)\). If \(W=G^{-1/2}(v_j a_j)_j\), then \(W W^{\mathsf T}\preceq I\), and because \(G\) is diagonal the original row restrictions are unchanged by this whitening. Write \(X\) for the \(D\) common columns of \(W\). Hadamard–Fischer bounds the squared determinants of the two normalized selected minors by \(\det(X^{\mathsf T}P_A X)\) and \(\det(X^{\mathsf T}P_B X)\), respectively: the remaining column Gram blocks have operator norm at most one. Let \(L=\ker(P_C X)\), of dimension at least \(D-c\). Compress both matrices to \(L\); Fischer's inequality and the contraction bound on the other block show that this does not decrease their determinant upper bounds. On \(L\) their sum is at most \(I\), because \(P_A+P_B=P_{A\cup B}+P_C\). Weighted log-determinant concavity on the two compressed matrices divided by \(t\) and \(1-t\) yields a negative contribution of at least \(\dim L\,H(t)\) in the weighted squared-determinant logs. Thus the original real minor bound has additional saving \((D-c)H(t)/2\), which covers the true prime correction \(\delta(D-c)\).

The saving comes from the same reused columns; it does not presume two optimal fillings or disjoint complementary row sets. Therefore this diagonal complementary one-site estimate pays the whole defect already at finite \(n,m\), leaving the usual elementary constant. For general coupled covariance, whitening need not preserve orthogonality of the two residual row spaces after their shared part; the same proof does work if the cross Schur complement of their common row block vanishes. It does not work without such an additional condition. For the normalized two-row matrix \(G=\left(\begin{smallmatrix}2/3&1/3\\1/3&2/3\end{smallmatrix}\right)\), residual rows opposite and \(v=(1,1)\), \(a=1/\sqrt2\), the actual covariance cap holds but both normalized squared residual minors are \(3/4\). The real debit is only \(\frac12\log(4/3)\), below \(\frac12\log2\). This is a counterexample to that pointwise real estimate for coupled \(G\), not to the total filling bound.

## The price of a false ordinary extension across growing powers

At a single ordinary physical site take \(M=\mathbf Z^2\), \(U=\mathbf Z e_1\) and \(V=\mathbf Z(e_1+p e_2)\). The generic meet is zero and the join is full, but the actual sum \(U+V\) has Smith factors \(1,p\). At every finite depth \(h\) the sum has a one-digit deficit (before dimension normalization), and the cap intersection has a spurious last digit. Already the two separate rows \(U,V\) with filling column \((1,1)\) give the full local correction. At two sites \((U+V)^{\otimes2}\) has factors \(1,p,p,p^2\); more generally with order \(s\) in place of one the normalized capped deficit is \((2\min(s,h)+\min(2s,h))/4\), not the sum of the two one-site capped deficits at all depths.

There is a genuinely growing ordinary countercheck, not just repetition of the elementary list. In \(E=(U,V,M;I_3)\) we have \(r_E=2\), \(C(E)=\log2/2\). For \(E^n\) group the literal rows by the subset of \(k\) physical factors using \(U,V\), with \(M\) on the other factors. In such a group of \(2^k\) rows the sum covector is generically injective on the original relation. Its **actual** integer image is \((U+V)^{\otimes k}\otimes M^{\otimes(n-k)}\), with normalized log-index \(k\log p/2\). Fill its kernel by the usual integral dyadic Haar columns, and take their reciprocal Euclidean lengths as the weights. These are one actual orthogonal filling with covariance sum a projection below the unchanged \(I\). Each new column is independent of the old source modulo the preceding additions. The primitive row-sum kernel on \(2^k\) rows has Euclidean covolume \(\sqrt{2^k}\); the Haar subgroup has covolume the product of those lengths. Its entire prime index thus cancels the real column weights except for \(-k\log2/2\). The exact objective of this fill, per rank of \(E^n\), is \(n\log(p/2)/4\), exceeding \(nC(E)=n\log2/2\) for \(p>8\). The filling estimate cannot hold in arbitrary ordinary integral geometry without further hypotheses.

**This is not a counterexample to the native theorem.** Already the original one-row [ordered comparison][ordered] on the sum of two half-rank cuts allows at most \(\log2/2\) for this corresponding index, whereas the toy pair has \(\log p/2\). It fails that scalar gate for \(p>2\). The point of the example is to rule out dropping true integral accounting or inferring the growing-collision estimate solely from a two-cut ordinary argument. The [exact replay][checker] checks the primitive-sum and same-column index, the capped two-site Smith control, and the per-rank sum over power groups. Paying the correction at many simultaneous positions by the same actual scalar/real slack, or proving a new native restriction on such overlaps, remains open.

[nested]: nested-cut-mixed-filling.md
[products]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/032b80960d267270d92991f4913d62f539ef9691/research/foundations-rebuild/primitive-products-at-every-depth.md#1-statement
[towers]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/716c197657db0a48b8c884b4950c34d154f5e5e7/research/intrinsic-comparison/geometry-from-prime-power-tests.md#3-pure-systems-and-prime-local-ledgers
[ordered]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/716c197657db0a48b8c884b4950c34d154f5e5e7/research/intrinsic-comparison/geometry-from-prime-power-tests.md
[checker]: ../../computations/support/one-defective-cut-filling.js
[antipodal]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/716c197657db0a48b8c884b4950c34d154f5e5e7/research/intrinsic-comparison/adelic-subquotients.md#L165-L177
