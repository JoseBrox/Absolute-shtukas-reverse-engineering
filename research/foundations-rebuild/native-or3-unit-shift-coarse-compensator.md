# A unit-shift compensator cannot forget one of the five labels

Use the [actual five-label unit-shift profile and bound](native-or3-five-point-shift-contrast.md). This note concerns genuinely stage-represented centered compensators; it does not assert such a representation for an arbitrary point of a generic cone. Let \(B\) be independent uniform on the ambient cyclic group \(\Gamma_k=\mathbf Z/P_k^{n_k}\) and \(D\) uniform on the literal labels \(0,\ldots,4\). Write \(v=v_{q,k}\) for the actual self-absorbing centered indicator family (\(v\le1\)). Its advanced stage squared norm is \(H=\log5\). For any strict partition \(Z=Z(D)\) identifying at least two labels, and any centered point \(w=w(Z)\) represented in that stage, define
\[
 \varepsilon_k=d(v(B)\dotplus w,\ v(B+D)\dotplus w).
\]
**There is a positive lower bound on \(\varepsilon_k\), uniform over strict \(Z\), over the respective \(w\), and over all sufficiently advanced stages.** In particular no exact absorbing ultralimit represented by such coarse-label points is possible. This is stronger than a fixed-stage incidence obstruction, which by itself gives no uniform rate.

## An entropy continuity bound that does not grow with the ambient group

For arbitrary jointly local \(U,V\) with uniform ambient marginals, and \(\Delta=U-V\), one has
\[
             d(v(U),v(V))\le2\sqrt{\operatorname{Ent}(\Delta)}.
\]
Use an independent uniform ambient mask \(M\). Adding the same independent \(v(M)\) preserves the distance by the [independent product distance rule][product]. By self-absorption, the two masked points equal \(v(U+M)\dotplus v(M)\) and \(v(V+M)\dotplus v(M)\), so their distance is at most that of the unpadded shifted points. The ambient \(V+M\) is independent of the entire finite raw record carrying \(\Delta\). The [information absorption rule for an arbitrary shift][order], applied to that uniform raw record and the function \(\Delta\) of it, gives equal joins of the two shifted points with \(\operatorname{Info}(\Delta)\). The triangle inequality and the [entropy norm formula][entropy] give the claimed bound, with no uniformity assumption on \(\Delta\).

## Uniformly bounded local moves on colliding fibres

Take \(N\) independent repetitions \(D_i\) of the same literal five labels, with their own \(w_i=w(Z_i)\), and a further independent uniform label \(T\in\{0,\ldots,4\}\). Let \(W_N\) be the sum of those independent \(w_i\) and \(G=v(B)\dotplus W_N\). Compare \(B\) with \(B'=B+12(T-2)\). The spectral family is invariant under ambient unit multiplication; \(12\) is a unit eventually, and constant shifts leave the uniform evaluation invariant by the same shift rule. The original distance squared tends to \(2(H-\lim c_k(q))\), at least \(2(H-\beta)>0\). Adding the common independent \(W_N\) preserves this distance, even though \(B,B'\) themselves are correlated.

Here is a finite construction using constants fixed before taking the stage limit. On the event with a first colliding fibre \(Z_i\) (one containing at least two raw labels), choose two such labels with positive gap \(u\in\{1,2,3,4\}\). In the ambient cyclic coordinate \(u^{-1}B\), cut into blocks of length \(L\) with at most one smaller tail. The desired translation is by the integer \(t=12(T-2)/u\) of magnitude at most 24. Within each full block, rotate by \(t\) and reflect \(T\mapsto4-T\); preserve every raw \(D_j\) at the endpoints. This is a permutation since the reflected \(T\) uses the opposite rotation. On the short tail keep the old ambient index, reflecting or leaving \(T\) consistently. When no collision exists do nothing. The maps preserve all \(Z_j\).

The permutation on each block is a product of elementary moves preserving either \((B,Z_i)\) or \((B+D_i,Z_i)\). Indeed the first kind connects different \(D_i,T\) at fixed ambient index. For adjacent indices in the \(u^{-1}B\) block, the two chosen labels differ by \(u\), so the second kind connects those indices with the corresponding two labels, preserving \(B+D_i\). The graph on \(D_i,T\) and the at most \(L\) ambient indices is connected. Edge transpositions generate each specified block permutation, with a bound depending only on \(L\) and the five labels. They can be run in parallel on all disjoint blocks, grouped by block size and fixed label case, and separately for the at most \(N\) first-collision choices. The resulting total number of moves is bounded by a constant \(K(N,L)\) independent of the ambient group size. All these moves are balanced local permutations of the common finite uniform raw pattern.

The first kind fixes \(v(B)\dotplus w_i\). The second fixes \(v(B+D_i)\dotplus w_i\), hence moves \(v(B)\dotplus w_i\) by at most \(2\varepsilon_k\) by isometry and the triangle inequality. The other \(w_j\) stay fixed, and their addition is nonexpansive. Independent-product splitting licenses using this grouping of \(G\). Thus the constructed permutation moves \(G\) by at most \(2K(N,L)\varepsilon_k\).

Write \(\widehat B\) for the moved ambient index. Except on all-singleton fibres or a block boundary, \(\widehat B=B'\). The singleton fraction is at most \(3/5\) for a strict partition of five labels. The total bad probability is bounded by
\[
 (3/5)^N+O(24/L)+O(L/|\Gamma_k|).
\]
The possible differences \(\widehat B-B'\) on bad events are ordinary bounded shifts of size \(O(L)\) in the original cyclic group, including wrap corrections by multiples of the chosen gap, not arbitrary ambient residues. The entropy is therefore bounded by \(h(e_k)+e_k\log(C L)\) for that bad probability or an eventual upper bound \(e_k<1/2\) and an absolute constant \(C\). Both ambient marginal variables are uniform. The preceding entropy inequality and contractivity after adding \(W_N\) bound the discrepancy with \(v(B')\dotplus W_N\). First choose \(L\) large and then \(N\) with \((3/5)^N\le1/L\); both are fixed across stages. The entropy error is then arbitrarily small, whereas the original shifted distance is bounded below. This forces a fixed positive lower bound on \(\varepsilon_k\). Neither replication count nor required number of elementary moves grows with the stage prime in this argument.

## What this leaves possible

Even without the coarse-label restriction, every centered \(D\)-fixed compensator absorbing the unit shift also absorbs its full first-grade prefix \(p\). If \(W_0=\|v_p\|^2=\log(m/s)\) and \(j_p\) is that prefix's actual projected sum, the full-prefix zero covariance and the same norm expansion give
\[
 d(j_p,w)^2\le\|w\|^2-W_0,\qquad
 \langle j_p,w\rangle\ge W_0
\]
for an exact absorbing limit. The actual full-prefix information pairing equals \(W_0\); thus \(w=\kappa\operatorname{Info}(D)\) would require \(\kappa\ge1\). These necessary conditions leave room for an anisotropic centered point that distinguishes all five labels and has squared norm below \(H\). Neither the existence of such a compensator nor the sign of the original unit covariance follows. No charged-height assertion is made.

Two independent source and finite-permutation checks. The ultralimit exclusion requires bounded stage representatives with the stated \(Z\)-dependence; a lifting theorem for arbitrary generic dependence is not claimed.

[product]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Basic.lean#L394-L419
[order]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Order.lean#L249-L254
[entropy]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Entropy.lean#L167-L173
