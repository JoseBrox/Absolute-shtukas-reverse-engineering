# Repeated complementary defects in the mixed filling estimate

The [one-defective-site calculation][one] leaves open precisely the case in which the number of defective sites grows with the tensor power. For **complementary** pairs a bound on the actual total tower length handles this growth. It works on one mixed list and its one sequence of literal filling columns. The prime lengths need not add at a common truncated cap depth.

Use the fixed elementary state \(E=(\bigoplus_i U_i,G_E)\) and the standard block covariances of the [AP34a criterion][criterion]. Coupling within \(G_E\) is allowed, subject to the original normalization. At each charged physical site all cuts that occur are either \(0,M_s\) or members of one fixed pair \(P_s,Q_s\), generically complementary, individually primitive, and with possibly nonprimitive sum in \(O_s\). In particular two overlapping placements must use the same pair on the same physical site. Within each tensor copy its sites are disjoint, as in the original product. Uncharged nested cuts can be conditioned on by the primitive cell calculation. Write \(\delta_s=\sum_p\log p\,\delta_{p,s}\) for the actual normalized local index of \(P_s+Q_s\) in \(O_s\). The complementary weights are their generic normalized ranks and sum to one.

Let \(u_i=r(U_i)\), \(r_E=\sum_i u_i\), and define the base charge
\[
  B(E)=\sum_i u_i\sum_{s\text{ fixed to one charged branch by row }i}\delta_s .
\]
An empty row contributes zero. If the overlap pattern or placements change the list of charged pairs, use the corresponding charge for each base copy, bounded by the same budget below. Let \(I_E\) be the actual random active-row set in the generic cells of one base copy.

**Result.** If \(B(E)\) is at most the optimized base determinant slack, the genuine mixed filling estimate holds with \(e_n=0,\ g_n=mC(E)\) for these lists. Two lower bounds on that slack are \(H(I_E)/2\) and \(-\sum_i u_i\log(u_i)/2\), for arbitrary \(G_E\). For diagonal \(G_E\) the exact slack is \(\sum_i H_{\rm bin}(u_i)/2\). Both conclusions are uniform in the number of repeated charged sites and the number of overlapping placed copies. In particular:
- For \(E=(P,Q,M)\), \(B(E)=\delta\). The source's actual ordered \([1,1]\) scalar comparison gives \(\delta\le H_{\rm bin}(r(P))/2\), and \(I_E\) is one of \(\{P,M\},\{Q,M\}\), so the arbitrary-covariance criterion applies, at any complementary weights.
- For a base using just one charged site, the unbalanced result also permits arbitrary duplicates of the \(P,Q\) rows and fixed zero or full rows. With \(a,b\) branch multiplicities and \(t=r(P)\), the inclusion and exclusion bounds below give \(2S(E)\ge\max(a,b)H_{\rm bin}(t)\). This pays \(2B(E)=2\delta(at+b(1-t))\). Placed powers still have arbitrarily many charged physical sites.
- For any permitted \(G_E\) and any number of complementary half-cut sites, the condition holds automatically. If a row fixes \(a_i\) charged site bits, then \(u_i\le 2^{-a_i}\), and \(\delta_s\le(\log2)/2\) by the same ordered comparison. Thus its charge is at most \(-u_i\log(u_i)/2\), covered even for coupled covariance. Repeated row labels do not change this argument. More generally the same test works if every branch fixed by a row has weight \(v\le 1/2\): \(H_{\rm bin}(v)\le-\log v\), and the row's weight is bounded by the product of those \(v\). For general unequal branching use the explicit budget, not the half-cut simplification.

## 1. Subsets of the actual branch cube

Work prime by prime. Condition on an uncharged primitive cell if needed, and let \(\Omega\) be the cube of choices at the distinct charged physical sites. Write \(X_B\) for the sum of the actual generic branch atoms in \(B\subset\Omega\) and \(\mu(B)=r(X_B)\), with unit rank one. In the actual unit lattice \(O\), use the original primitive lattice \(\Lambda X_B\). Define
\[
    t(B)=\ell\!\left(\Lambda X_B : \bigoplus_{\omega\in B}\Lambda X_\omega\right).
\]
Here and below local lengths have the same generic rank normalization as in the original tower. The branch lattices do not in general split \(O\). The product and exact sequence identities used below are the flat primitive product and length identities, not an assumption that reduction preserves an unsaturated sum.

We claim
\[
   t(B)\le\mu(B)\sum_s\delta_{p,s},
   \qquad
   t(B)=\mu(B)\sum_{s\ {\rm free}}\delta_{p,s}
   \quad\text{if \(B\) is a subcube.}                     \tag{1}
\]
To split at a site \(s\), let \(T_P,T_Q\) be the branch subsets on the remaining sites. Map the actual lattice \(\Lambda X_B\) to \(O_{\rm rest}\otimes(O_s/Q_s)\). Its image lies in \(\Lambda T_P\otimes(O_s/Q_s)\): the further quotient by \(\Lambda T_P\) is flat and the image in it is generically zero. The kernel consists of \(\Lambda(T_Q\boxtimes Q_s)\) by the primitive product/intersection identity. When reducing modulo the two actual branch lattices \(\Lambda T_P\otimes P_s\) and \(\Lambda T_Q\otimes Q_s\), the cokernel image is consequently a submodule of \(\Lambda T_P\otimes[O_s/(P_s+Q_s)]\). Its length is at most \(r(T_P)\delta_{p,s}\) and symmetrically at most \(r(T_Q)\delta_{p,s}\). The remaining atom index is \(r(P_s)t(B_P)+r(Q_s)t(B_Q)\). Induction proves the bound, since the smaller of \(r(T_P),r(T_Q)\) is at most their weighted mean \(\mu(B)\). Subcubes are actual products of chosen primitive factors and full factors; the rank-weighted product index is additive for the actual flat inclusions. This proves equality as stated. In particular \(\tau=t(\Omega)=\sum_s\delta_{p,s}\).

Equivalently, if \(O'=\bigoplus_\omega\Lambda X_\omega\), the projection index \(c(B)\) is the length of the image quotient of \(O\) and \(O'\) under the genuine quotient by \(O\cap X_{B^c}\). The restricted kernel and integral image give \(c(B)=\tau-t(B^c)\). It is submodular: in \(O/O'\) the support-\(A\) and support-\(B\) subgroups intersect in the support-\(A\cap B\) subgroup (subtract the components in \(O'\)); their sum is contained in the support-\(A\cup B\) subgroup. Thus \(t\) is supermodular and the projected \(c\) is submodular. This does not imply additivity of capped projected index at any fixed depth.

## 2. Compare the same sequence of columns, then pay the correction once

Let \(d\) be the number of literal coordinate rows and \(N\) the number of actual filling columns, including any redundant ones. For row \(i\) let \(B_i\) be its active cells. In each cell let \(F_j(\omega)\) be the span of the initially active row vectors and the first \(j\) filling columns; write \(J_j\) for the cells where column \(v_j\) increases it and \(R_j=\Omega\setminus J_j\). The generic cell decomposition gives \(S_j=\bigoplus_\omega F_j(\omega)X_\omega\) and the new-column kernel parameter subspace \(X_{R_j}\). Put \(L_j=\Lambda S_j\), \(L'_j=L_j\cap(O')^d\), and \(t_j=\ell(L_j:L'_j)\).

Apply the **same** relative image map \([I\ v_j]\) to \(L_{j-1}\oplus O\) and \(L'_{j-1}\oplus O'\). The kernel \(z\mapsto(-v_jz,z)\) is parametrized by \(\Lambda X_{R_j}\), and the restricted kernel by its branch sublattice. The quotient of the two images has length \(t_{j-1}+\tau-t(R_j)\). Taking the target index relative to that image therefore gives
\[
     q_{p,j}-q'_{p,j}=t_j-t_{j-1}-\tau+t(R_j).
\]
Here the split \(q'\) is the weighted **ordinary** local index on the primitive coefficient lattices of the generic cells, with the original \(v_j\), because \(L'_j\) splits in the direct sum \(O'\). These are identities for the actual stabilized tower lengths; no finite-depth cap intersection has been replaced by a saturation.

After all columns, \(t_N=d\tau\); initially \(t_0=\sum_i t(B_i)\). The generic rank identity is \(\sum_i\mu(B_i)+\sum_j\mu(J_j)=d\). Consequently for \(D(B)=\mu(B)\tau-t(B)\ge0\), the exact signed correction is
\[
  \sum_j(q_{p,j}-q'_{p,j})=\sum_i D(B_i)-\sum_j D(R_j).
\]
Dropping only the second, nonnegative sum gives the bound. Initial active sets are subcubes (or empty); by (1) their debit is exactly the active rank times the sum of the defects at their fixed sites. Summing over the tensor rows in a block \(E^k\) gives the upper bound \(k r_E^{k-1} B(E)\), because each within-copy placement contributes its own base rate and does not change the generic ranks of the other factors. Overlap between copies does not multiply the physical cell lattice: we used the single union cube and then summed its row charges. Conditioning on uncharged nested cells preserves these rank-weighted formulas by the same primitive cell recursion as [the nested case][nested].

The split indices and the real selected minors now admit that same ordinary covariance/Jacobi estimate on the one list. In a block \(E^k\), its raw contribution is bounded by
\[
   \frac{k r_E^{k-1}}2\ \mathbb E\log\det (G_E^{-1})_{I_E,I_E}.
\]
Write \(A=G_E^{-1}\), \(a_J=\det A_{J,J}\), \(Z(z)=\sum_J a_J\prod_{i\in J}z_i\), and \(Q_z(J)=a_J\prod_{i\in J}z_i/Z(z)\). For \(P\) the actual law of \(I_E\), the slack at the optimum is exactly
\[
  S(E)=r_E C(E)-\tfrac12\mathbb E_P\log a_{I_E}
      =-\tfrac12\mathbb E_P\log Q_{z_*}(I_E).
\]
The optimum has \(Q_{z_*}\)-marginals \(u_i\): differentiate \(\log Z(e^x)-\sum_i u_i x_i\). When the marginals are interior, this function is coercive, using the single term indexed by \(\{i:x_i\ge0\}\) and the strictly positive minimum of the principal minors. At endpoint coordinates the log-sum infimum is reached by suppressing the excluded or forcing the included coordinate. Delete the excluded coordinates and factor off the included principal minor; the remaining weights are principal minors of the positive Schur complement. Thus the same argument applies after removing the fixed coordinates.

Cross-entropy gives \(S(E)\ge H(I_E)/2\). There is a second bound which does not lose all the budget when many actual rows are correlated. The determinant generating polynomial for \(Q_{z_*}\), with \(L=\operatorname{diag}(\sqrt{z_*})A\operatorname{diag}(\sqrt{z_*})\), gives
\[
 Q_{z_*}(J\subseteq I)=\det K_{J,J},\qquad K=L(I+L)^{-1}.
\]
Indeed \(\mathbb E\prod_{i\in I}(1+y_i)=\det(I+\operatorname{diag}(y)K)\); compare the coefficient of \(\prod_{i\in J}y_i\). Hadamard gives \(\det K_{J,J}\le\prod_{i\in J}u_i\), and \(Q_{z_*}(I=J)\) is no larger than the inclusion probability. Taking the \(P\)-expectation therefore gives
\[
 S(E)\ \ge\ -\tfrac12\sum_i u_i\log u_i.
\]
Fixed included coordinates give factor one and excluded coordinates do not appear in the sampled set. This bound uses only the actual marginal ranks; it assumes neither negative dependence nor independence in the actual cell law \(P\). The negative-dependence inequality concerns the auxiliary determinant law only.

Also \(Q_{z_*}(I\cap J^c=\varnothing)=\det(I-K)_{J^c,J^c}\le\prod_{i\notin J}(1-u_i)\). The event \(I=J\) satisfies both the inclusion and exclusion bounds. For the duplicate-row example, on the \(P\)-outcome the larger of the two log losses is \(-\max(a,b)\log t\); on the \(Q\)-outcome it is \(-\max(a,b)\log(1-t)\). Taking the weighted mean gives the stated payment. In general the mean of the larger of the two losses is available, not their sum.

The block has available slack \(k r_E^{k-1}S(E)\). This is **one base payment**, not a new covariance saving charged separately to the same columns at each site. When \(G_E=\operatorname{diag}(g_i)\), the calibration infimum separates:
\[
  r_E C(E)=\tfrac12\sum_i[H_{\rm bin}(u_i)-u_i\log g_i],
  \qquad
  \mathbb E\log\det(G_E^{-1})_{I_E,I_E}=-\sum_i u_i\log g_i.
\]
It then leaves the sum of marginal binary entropies, without needing independence of the row indicators. Add the prime correction to the same real bound and apply the stated budgets. The empty blocks have their original \(L\) contribution only. The resulting block terms are \(r_n nC(E)+r_m mC(E)\) with \(r_n,r_m\) the total ranks, yielding the claimed AP34a parameters for the restricted lists.

## 3. Controls and remaining scope

For ordinary \(P=\mathbf Z e_0,Q=\mathbf Z(e_0+p e_1)\), the tensor-square Smith factors are \(1,p,p,p^2\). The normalized cap deficit is \(3/4\) at depth one and \(1\) at depth two, whereas adding the two depth-one one-site deficits would give \(1\) already. The [exact replay][replay] checks the actual support and projection quotient groups at \(p=2\) through three sites, all support subsets and projection submodularity, and checks the cap discrepancy. The repeated ordinary Haar fill of [the one-site note][one] at \(p=2\) saturates the correction budget on \(E=(P,Q,M)\): each selected Haar column is accepted in every branch of its row group, so no \(D(R_j)\) is left there. This is sharpness of the correction bound, not of the whole real–prime estimate. The cited native antipodal half split gives a genuine repeated-site example with zero defect; the ordinary positive-defect control is not claimed to be a named native example.

The theorem does not pay arbitrary incomparable noncomplementary collisions, prove the mixed bound for arbitrary \(E\) with coupled covariance, or give a common inherited metric on the original project. It closes the growing-site issue in the stated class rather than extending a bounded-total-defect estimate by fiat. Independent mathematical audits were made of the exact tower calculation and the entropy payment; the replay is not a Lean formalization.

[nested]: nested-cut-mixed-filling.md
[one]: one-defective-cut-filling.md
[replay]: ../../../computations/support/repeated-complementary-defect-filling.js
[criterion]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/032b80960d267270d92991f4913d62f539ef9691/research/foundations-rebuild/print/powers-of-one-elementary-system.tex#L134-L223
