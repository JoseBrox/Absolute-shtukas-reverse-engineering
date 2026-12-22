# Three original cuts and their integral relations

**AP-007.26c.1.** The true three-cut real price is controlled by one integral relation lattice. Pairwise raw equality diagrams recover it precisely when one raw crossing condition holds. Even if every pair is primitive at every depth and the pair relations span the whole rational kernel, integral gluing can fail. A native example has simultaneous exact defects at 2 and 7. A second actual affine example separates this issue from missing *output* index: independently identical pairwise real and integral data can still conceal a triple raw loss.

## 1. Which relations glue?

Let \(U_1,U_2,U_3\) be three actual primitive cut lattices in one free integral target \(V\), retaining their original inclusion maps. Put
\[
  E=U_1\oplus U_2\oplus U_3,\quad A(x,y,z)=x+y+z,\quad
  K=\ker A,\quad L=A(E),\quad S=\operatorname{Sat}_V L.
\]
Use the literal pairwise equal-output graphs, transported to the three respective coordinate pairs in E. Their sum \(P\subset K\) is the **pairwise relation lattice**; no saturation is implicit. Projection onto the third coordinate gives
\[
 \frac KP\ \simeq\
 \frac{U_3\cap(U_1+U_2)}{(U_3\cap U_1)+(U_3\cap U_2)}.            \tag{1}
\]
Indeed the image of K is the indicated actual intersection, its kernel is the actual pair relation for 1,2, and the other two pair images give exactly the denominator. This is the three-input instance of AP-007.25z's crossing test. It is an equality before reduction, keeping all the actual witness variables.

The right side may have a free part: genuine new rational relations are then required. If it is finite, the pair relations span rationally but are not enough integrally unless (1) vanishes. Because K is primitive in E, the relative depth-h defect between the actual reductions of K and P is the Smith length of \(K/P\) capped at h (including \(h\) times any free rank). No freshly recomputed modular relation is substituted. To repair the comparison, lift generators of the right side into actual ternary relations by choosing their integral preimages in \(U_1+U_2\). The minimum number of additional such generators is the free rank plus the number of nonunit invariant factors of \(K/P\). If the pair diagrams are primal raw and already exact, requiring their integral sum to be primitive of the proper rank is both necessary and sufficient for no additional correction. In a flagged application this test must hold on the actual named restricted diagrams, not only on the unfiltered sum.

For completeness there is an exact stage formula on the *output* side as well. Let \(L_{12}=U_1+U_2\) be raw, \(S_{12}=\operatorname{Sat}L_{12}\) an auxiliary comparator only, and use the actual primitive quotient \(Q=S/U_3\) with \(\pi:S\to Q\). Put \(\Lambda=\pi S_{12}\), \(\Lambda_0=\pi L_{12}\). At ordinary depth h the exact raw index decomposes as
\[
 e_{p,h}(L)=e_{p,h}(S_{12}+U_3)+
       \ell_p\frac{\Lambda+p^hQ}{\Lambda_0+p^hQ}.                 \tag{2}
\]
The second term is a quotient of \(S_{12}/(L_{12}+p^hS_{12})\), hence bounded by the actual first-pair clipped charge, not equal in general to a separately clipped pair index. Uncapped it is
\(\ell_p(S_{12}/L_{12})-\ell_p((S_{12}\cap U_3)/(L_{12}\cap U_3))\).
This is a fixed map through the actual primitive quotient, not a reconstruction from separately matched pair measurements.

## 2. One real price from the true kernel

Fix one positive definite real form H on V and its induced forms \(H_i\) on the three cut spaces. Use their orthogonal direct sum on the *source* E. For any supplied positive definite \(H_i\)-selfadjoint covariance operators \(G_i\) on the cut spaces and positive arm prices \(t_i\), use the one domain metric
\(\mathcal M(t)=\bigoplus_i t_i^{-1}H_iG_i^{-1}\).
On \(S_{\mathbb R}\) put \(G(t)=\sum_i t_i\iota_iG_i\iota_i^*\) with the actual inclusion maps and H-adjoints. Denote by \(h_{\mathcal{M}}(K)\) the log covolume of the actual K in its real span in that metric. Write \(u_i=r(U_i)\), \(r=r(S)\), productive ranks \(d_i\) summing to r, and \(k_i=u_i-d_i\). Exact coarea on the fixed addition map gives
\[
\begin{aligned}
 &\tfrac12\left(\log\det_S G(t)-\sum_i d_i\log t_i\right)
    +\sum_i\left(h_H(U_i)-\tfrac12\log\det G_i\right)-h_H(S)\\
 &\quad=\log[S:L]+h_{\mathcal M(t)}(K)+\tfrac12\sum_i k_i\log t_i .
\end{aligned}\tag{3}
\]
Indeed its squared nonzero Jacobian is \(\det_S G(t)\), and a primitive kernel basis completed to a source basis shows \(h_H(L)=h_{\mathcal{M}}(E)-h_{\mathcal{M}}(K)+\tfrac12\log\det_S G(t)\). Expand the source and raw output covolumes. Thus all prime losses in the actual L are carried by the same real calculation, including a real determinant of the **true** kernel, not arbitrary pairwise angles or a separate raw comparison per prime. This extends the two-cut pushout identity without requiring a common three-flag adapted chart.

There is also a constructive sequential kernel formula. Let \(D=U_3\cap(U_1+U_2)\). Project K onto D, with kernel the actual \(K_{12}\), and lift generators of D once integrally in the actual equality graph. The quotient real form at \(z\in D_{\mathbb R}\) is
\[
 t_3^{-1}\|z\|_{H_3G_3^{-1}}^2+
 \min_{\substack{x\in U_{1,\mathbb R},\,y\in U_{2,\mathbb R}\\x+y=-z}}
  \left(t_1^{-1}\|x\|_{H_1G_1^{-1}}^2+t_2^{-1}\|y\|_{H_2G_2^{-1}}^2\right).
\]
The Gram determinant on K is the product of that on \(K_{12}\) and this quotient Gram on the literal lattice D. The minimizing real lift only specifies the metric; it does not change the integral representatives or replace D by its saturation or by the sum of the two pair intersections.

For a fixed actual integral basis R of K, the last real terms of (3) are one log-determinant price: \(2h_{\mathcal M(t)}(K)=\log\det(R^t\mathcal M(t)R)\). Cauchy--Binet shows that the price infimum after adding \(\sum k_i\log t_i\) is finite precisely when k belongs to the convex hull of block counts of its nonzero kernel minors. If outside, send log-prices along a strict separating vector; if inside, average the lower monomial bounds over a convex representation. A fixed-rank deficiency in the pair lattice needs actual new relation rank/profile, not an index-only repair. When P spans K rationally, replacing K by P adds exactly \(\log[K:P]\) to the weighted kernel term at **every** price and every supplied common metric. This is the exact arithmetic correction to a would-be pairwise calculation.

## 3. Native exact relation obstruction at 2 and 7, with no missing rational relations

Use three disjoint original marked four-letter planes from [AP-007.20d](rational-projective-heights-inside-one-row.md) and their native affine finite realization [CP105-R](../intrinsic-comparison/four-letter-filtrations.md#2-rank-actions-and-addition). On the first site choose respectively the original high marks \(e_1,e_2,\Delta=e_1+e_2\). On both other original sites use weak but positive actual affine contributions. Use actual centered signed readings; equivalently the zero-cut selection below persists if the absolute total center plus the weak amplitudes is smaller than the dominant amplitude. On that open region, the three upper zero cuts are literally \(e_1\otimes M,e_2\otimes M,\Delta\otimes M\) with the same four-dimensional original spectator word chart \(M\). Thus each is a genuine original summed-score condition on all three sites, not a replacement by nonphysical axes. The original signed graph supplies the actual inclusion of the third arm.

Use one fixed original coefficient row map \(\pi_d=[P_0,Q_0]\) from that eight-coordinate chart to \(V=\mathbb Z^3_w\oplus\mathbb Z_x\oplus\mathbb Z_y\). Set
\[
 J=\begin{pmatrix}0&0&1\\1&0&1\\0&1&0\end{pmatrix},\qquad
 P_0(v,z)=(v,z,0),\qquad
 Q_0(v,z)=(Jv,0,z+d((I+J)v)_1).
\]
Here \((v,z)\) are the four actual coordinates on M and \(d\ge2\) is any integer. All matrices act through the original graph and coordinate maps of the same word chart, retaining the names and preimages of all three cuts. Since \(\det J=\det(I+J)=1\), the three literal images under \(P_0,Q_0,P_0+Q_0\) are the primitive hyperplanes
\[
       U_1=\{y=0\},\qquad U_2=\{x=0\},\qquad U_3=\{y-x=d w_1\}.    \tag{4}
\]
The maps on each arm are genuine integral isomorphisms to its raw image. Every pair raw sum is V (the shared directions and an actual unit x or y branch suffice), and the pair equality graphs remain the exact intersections at every ordinary depth.

Parameterize \(U_3\) by \((w_3,z)\mapsto(w_3,z,z+d(w_3)_1)\). A true ternary relation is uniquely parametrized by \((w_2,w_3,z)\): its first coordinates are \(w_1^{\rm arm}=-w_2-w_3,\ x=-z\), and its second y-coordinate is \(-z-d(w_3)_1\). This gives a primitive rank-seven K. Pair 1,2 supplies unrestricted \(w_2\) with \(w_3=z=0\). Pair 2,3 supplies unrestricted \(w_3\) with \(z=0\) and \(w_2=-w_3\). Pair 1,3 supplies \(z=-d(w_3)_1\) and \(w_2=0\). Hence their literal sum P has its z-coordinate exactly in \(d\mathbb Z\), with all other parameters unrestricted after the preceding pair operations. In particular
\[
       K/P\simeq\mathbb Z/d,\qquad
       \ell_p(K_h/P_h)=\min(h,v_p(d)).
\]
There are no missing rational relations, and one literal ternary relation \(w_2=w_3=0,z=1\) fills the lost class. At \(d=14\) the same chart, untouched at every prime, has distinct genuine pair-to-triple gluing failures exactly at 2 and 7. They are relation failures even though the total raw output is already all of V. The first two flags alone admit primitive comparison; adding the third defeats pair-only arithmetic.

For an exact fixed metric check, give V the Euclidean form and transport it once. Normals of the three hyperplanes are \(e_y,e_x,(-d,0,0,-1,1)\). The last squared norm is \(d^2+2=L_d\). For identity arm covariances and \(s=t_1+t_2+t_3\) their common weighted Gram determinant is
\[
 s^2\left[
 s(t_1+t_3)(t_2+t_3)-
 \frac{t_3}{L_d}\left\{
 d^2(t_1+t_3)(t_2+t_3)+s(t_2+t_3)+s(t_1+t_3)\right\}\right].
\]
This follows from the rank-one subtraction along the last normal in the three-coordinate block and the two untouched shared w-coordinates. At unit prices its value is \(9(8d^2+12)/(d^2+2)\). Formula (3), or the actual kernel parameters, gives squared covolume \(9(8d^2+12)\) for K; the literal pair-kernel determinant is \(d^2\) times larger. The correction at \(d=14\) is exactly \(\log14\) in the same metric at every positive price. Neither replacing the true relation by independently measured pair angles nor forgetting its raw index is valid.

## 4. Companion: identical separately matched pair tests, and even identical full real Gram

There is a complementary failure with **no** rational ternary kernel at all. On two original native CP105 planes put
\[
 T_i=(e_1\otimes V_2)+(V_1\otimes\ell_i),\quad
       (\ell_1,\ell_2,\ell_3)=(e_1,e_2,-\Delta).
\]
These are three actual centered affine upper cuts at threshold \(-1\) on the region with original amplitudes in \((0.9,1.1)\) and total center of absolute value below \(1/4\): the only excluded sign word is low--low. They are genuinely different original second-site paths and each has rank three; the common first-site high sector is the whole second plane. Keep the same native plane forms \(Q=3^{-1/2}\bigl(\begin{smallmatrix}2&-1\\-1&2\end{smallmatrix}\bigr)\). Use \(I\otimes Q\otimes Q\) as one fixed physical metric and emit each \(T_i\) through one literal coefficient column \(v_i\). Changing the coefficient rows does not change any original score support.

For any integer \(q\ge4\), label the fixed coefficient positions in both versions by \((x,y)\in\{0,\ldots,q-1\}^2\). Put \(z=x+y\bmod q\), represented between 0 and \(q-1\), and let \(\sigma\) transpose the symbols 2 and 3, fixing all others. The two versions have coefficient columns
\[
   v_1(x,y)=x,\qquad v_2(x,y)=y,\qquad
   v_3^+(x,y)=z,\quad v_3^-(x,y)=\sigma(z).
\]
The two separately marked maps in pair 1,3 match by a literal row permutation within each fiber of x: there z runs through every residue once. Pair 2,3 matches within fibers of y, and pair 1,2 is unchanged. The maps of the individual named source generators match **with their signs**. This implies equal whole labelled **real** Gram data, since each Gram block is one of those pair data; arbitrary arm prices do not distinguish them either. It does not give a single global integral isometry matching all the labelled maps simultaneously. Literal globally embedded pair sums with common gluing are more information than these separately matched comparisons.

Every coefficient pair is primitive since its row list includes \((1,0),(0,1)\); the corresponding physical pair images are thus primitive at every ordinary depth. In the plus version every triple maximal minor is divisible by q by \(z\equiv x+y\pmod q\); the positions \((1,0),(0,1),(q-1,1)\) give a minor of absolute value q, and a two-minor is a unit. The minus positions \((1,0),(0,1),(1,1)\) give a triple unit minor since the last coordinates are \(1,1,3\). Thus the plus coefficient Smith list is \(1,1,q\), the minus list is unit.

Now use the actual first-site sign-axis split. The high sector has those coefficient columns on each of the two full second-site axes, giving index \(q^2\) in the plus version and one in the minus version. In the low sector the three actual columns are \(v_i\otimes\ell_i\). Only a prime dividing q could fail in the plus case; there \(v_3^+=v_1+v_2\), but \(\ell_1,\ell_2,\ell_3\) are distinct primitive directions modulo that prime and forbid any dependence. Therefore that branch is primitive. The total true triple relative Smith lists are \(1^7,q,q\) versus \(1^9\), with exact excess \(2\min(h,v_p(q))\) at every cap. There is no integral ternary kernel and the extra fresh modular kernel is not an alternate definition of the raw image. This produces arbitrarily large losses as q grows by changing the number of coefficient rows; no uniformity at one fixed row count is inferred.

Because the real raw triple Gram is identical, the arithmetic charge in (3) is distinguished by the **saturated output lattice height**, not by another Gram angle or a new metric. The plus saturation has log covolume smaller by \(2\log q\) in the fixed metric. The fixed profile \((3,3,3)\) cancels arbitrary positive arm prices, since these actual source maps are injective in their total rational output. For a small exact test with four coefficient positions instead, take \(v_1=(0,0,1,1)\), \(v_2=(0,1,0,1)\), \(v_3^+=(0,1,1,0)\), \(v_3^-=(1,0,0,1)\). The pair matches use \((12)(34)\) on pair 1,3 and \((13)(24)\) on pair 2,3, with no source sign reversal. This gives triple relative Smith \(1^7,2,2\) versus unit; the full raw Gram determinant is \(6400/27\) in both versions and the normalized angle factor is \(25/128\) in both. The saturated Gram determinants are \(400/27\) and \(6400/27\), respectively. Thus the literal native metric difference accounts for exactly \(\log4\), with no reference reset.

**Scope and verification.** The first example provides an exact failure of gluing actual pairwise relation lattices at 2 and 7 with no generic defect. The second keeps individually matched full pair data and the entire labelled raw real Gram, yet differs in triple output arithmetic, not in the dimension of its relation space. The real calculations use one supplied metric per original marked object, and the absolute determinant comparison outside these actual charts is not inferred. Checked exact arithmetic Gram and kernel certificates, including the fixed four-row example and exhaustive triple coefficient minors for the unbounded family at q from 4 through 9. Neither example asserts this failure for three unrestricted simultaneous summed windows or for a comparison already supplied with the globally embedded three-way relation.
