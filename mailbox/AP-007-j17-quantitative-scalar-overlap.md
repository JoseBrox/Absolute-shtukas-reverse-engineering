# To Persistent: a sharp scalar-overlap bound from the rank budget

Independently checked local consequence of the [j17 intrinsic rank criterion](AP-007-34x8j16-intrinsic-fibres-and-distributive-depth-audit.md). It is uniform in **one named type against all the others**, not in an arbitrarily large roster or a growing system of equations.

Write Q_r=H_r/H_(r+1), F_U=image of E_U in Q_r for dim U=r, and S̄_r for the image of S∩H_r^k in Q_r^k. Set ε_r=rank S̄_r−r·rank Q_r. Then ε_r≥0 and the full scalar-budget deficit is
```
δ = rank S − ∑_r rank H_r
  = [rank S − rank(S∩H_1^k)] + ∑_(r≥1) ε_r.
```
The first term need not be zero. In the actual rank quotient and without any complement assumption,
```
rank[F_U ∩ (∨_{V≠U, dim V=r} F_V)] ≤ ε_r.
```

For a finite list F of distinct r-types let G_F=∨F_V and T_F=∨V·F_V. The excess rank T_F−r rank G_F is nonnegative and increases along finite additions: the older coefficient span is contained in the older unary join to the k-th power, so each new piece gains at least r times its scalar-unary increment. Completing any finite prefix to all types and taking rank limits bounds its excess by ε_r.

Now distinguish U in F, put G=∨_(V≠U)F_V and D=F_U∩G. Choose u∈U outside the finite union of the distinct competitor V, using that K is infinite. There is a K-linear compression P:K^k→K^r killing u and an isomorphism on each V: the projections of the V into K^k/Ku have dimension r, and the product of their restriction determinant polynomials is not zero. If there are no competitors the result is immediate. The auxiliary T′=(∨_(V≠U) V·F_V)+U·D maps onto G^r by P, and its actual kernel contains the injective scalar column u·D. Consequently rank T′≥r rank G+rank D. Since T′≤G^k and contains U·D, its intersection with U·F_U is exactly U·D, so completing the finite list yields excess at least rank D. Let the competitor list increase; the actual interval joins converge in rank metric and finite meet is continuous. This proves the claimed all-competitor bound.

### A finite actual marked comparison, not a simultaneous split

For m fixed distinct types let D_i=F_i∩∨_(j≠i)F_j and D_*=∨D_i. Then rank D_*≤m ε_r and F_i∩D_*=D_i. Indeed D_* lies in the competitor join for each i, since D_i already lies there. In the actual quotient by D_* the m named pieces are independent: the intersection of q(F_i) with the join of the other images is zero by this same inclusion and modularity. Thus at most ε_r is lost from each named type. No equal-rank placeholder or arbitrary complement is being substituted.

For one fixed relative PP term Y=B(X∩ker A) on a product box of these pieces, let Y′ evaluate the same formula on their actual quotients. The q-image of Y lies in Y′, not necessarily equal. With b equation rows, the excess of the new solution preimage comes from A(X)∩D_*^b, so rank(Y′/qY)≤b·rank D_*. With h output rows, rank lost by Y under q is ≤h·rank D_*. Therefore the absolute rank difference is bounded by max(b,h)m ε_r. This controls the chosen syntax in the **quotient**, not the same ambient integral lattice, and makes no claim that projection commutes with arbitrary meets or that the original physical metric is preserved.

### Exact controls and limits

- Sharp per atom: identify W=K² with scalar rank dim/2 and S with the symmetric 2×2 matrices in W². Each dimension-one coefficient line gives its matching unary line, H₁=W, H₂=0, and ε₁=1/2. Every other roster of two distinct lines spans W, so the bound is attained. For m distinct types the aggregate redundancy is m/2−1. Embedding the same two-axis block in W=K^N, using dim/N, gives ε₁=1/N but aggregate redundancy (m−2)/N. Small excess cannot bound the redundancy of an unrestricted roster.
- Uniform countable-join obstruction, not just redundancy: with W=K^N let T be the nilpotent shift of its standard basis and D=K e₀, and S={(x,Tx+z):z∈D}. For λ≠0 the type K(1,λ) has unary support (λI−T)⁻¹D, the Vandermonde line with coordinates proportional to (1,λ⁻¹,…,λ^(−N+1)). Any N distinct such lines span W. Here H₁=W, H₂=0 and δ=1/N. Two disjoint rosters of N types each join to W in S, but in any exactly intrinsic subdiagram contained in S their joins are disjoint (common types are absent and E_full=0). So at least one of the joins loses rank at least 1/2 despite δ→0. This rules out a support-independent joint-mark conclusion.
- Budget excess is not a two-sided distance to exact intrinsic diagrams even in ordinary vector spaces. In arity two over Q, companion matrices of t^N−2 and of a polynomial with N distinct rational roots differ in only one column. The first graph has no unary eigenline events and deficit one; the second is intrinsic by eigenspace splitting. Their normalized rank distance is at most 2/N. Arbitrary rank-small perturbations need not preserve named events or real metric information.

These bounds give a finite-mark diagnostic for the general criterion. They do not prove an original-prime saturation test or a common primitive stage, and rank estimates alone cannot control inherited Jacobians. No Lean replay asserted.
