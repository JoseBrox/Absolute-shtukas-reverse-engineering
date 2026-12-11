# RA161 — Non-torsion derived obstruction to compatible finite boundary compensation

**Subsequent CP-E20 update.** Main CB91 strengthens the integral kernel description; CB93 now determines the original stable free rank to be exactly two, superseding the rank-three alternative in this historical note. The residual quotient remains unresolved on the single eta-kernel direction (CB93/95). CB89 strengthens the necessary support lower bound. See [RA167](59-marked-cohomological-cost-and-positive-moments.md). The exact finite calculations of CB93 were not newly rerun here.

**Track:** F0.5c-E, E-021. This is a fixed-fiber result and a stress test of a proposed boundary-derived globalization. Use the actual CP-066/CB76/80 and A35 A205/A208 inputs, not an extrapolation from finite digits to the integral two-zero detector. Pins: main e820404a10d9e1662a34999868559e3fcbc56354; A35 1e4201a24bb6cb6e924acbf01b8ce6b48ce9aabb. See A205 in checkpoints/F0-5c-A35-explicit-119-hyperplane.md and A208 in checkpoints/F0-5c-A35-finite-compensation-conductor.md. The new assertion is an exact derived inverse-limit obstruction and its pairing with the original dual, including the quotient by both marked conditions.

Let E be the actual Legendre curve E_{96/215}, T=Sym^4 T_2 E(1), L=T^*(1), S={2,3,5,7,17,43,∞}, and G_S=G_{Q,S}. At each precision use the **ordinary unrestricted** global degree-one group
\[
 C_n=H^1(G_{\mathbf Q},T/2^n),\quad
 B_n=\prod_{v\in S}H^1(\mathbf Q_v,T/2^n),\quad
 I_n=\operatorname{im}(C_n\to B_n),\quad K_n=\ker(C_n\to B_n).
\]
Use the usual real modification in the duality pairing (it agrees in the degree-one terms here). The transition maps are actual coefficient reduction, not chosen lift maps. Each global finite class has finite ramification support, but C_n is not being restricted to any common finite set of auxiliary primes. In particular compactness of the fixed-S groups cannot be applied to this tower.

Take W to be the span over Z_2 of the three scaled actual integral local representatives 2η,4H',4Z' from A208 at two, with zero at all other places of S. Use their fixed representatives in integral local cohomology and map by reduction into lim B_n. The normalized marks of CB76 span a primitive rank-three submodule of the local free cohomology, so W is free of rank three. A208 supplies, for every element of W and every n, a globalization with four good auxiliary primes of log support O(n+1). The primes and the finite globalizations need not be compatible. In particular W embeds in lim I_n.

## 1. The actual inverse-limit boundary and its evaluation

From the exact sequence of towers 0→K_n→C_n→I_n→0 take its derived limit. There is a canonical connecting map
\[
 \partial:\lim I_n\longrightarrow R^1\!\lim K_n.
\]
Concretely, choose any global finite representatives c_n of a compatible local tuple. Their discrepancies c_n−red(c_{n+1}) belong to K_n and form a representative in the cokernel of 1−shift on the product of the K_n. Changing the choices changes this representative by the image of 1−shift. In particular ∂(x)=0 if and only if there are compatible global representatives at all precisions, even with no fixed finite support restriction. This is the ordinary countable derived-limit sequence (cf. Stacks Project tag 0919 and the product-difference description); it is an actual arithmetic connecting map on the original coefficient T.

Let y∈H^1(G_S,L) be an integral global dual class. Its finite reductions define the functional
\[
 \lambda_y(x)=\sum_{v\in S}\operatorname{inv}_v(x_v\cup y_v)\in\mathbf Z_2
 \quad (x\in\lim I_n).
\]
Interpret the right side as the inverse limit of the finite sums. The real contribution has zero inverse limit. This functional factors through the image of ∂, integrally.

Proof: if x comes from lim C_n, one can choose compatible integral cocycles. Indeed compatible finite cohomology classes can be represented recursively by cocycles with matching reductions, by correcting each next cocycle with a lifted degree-zero coboundary. Equivalently use continuous cohomology and the Mittag-Leffler property of the finite H^0 groups. This gives an integral continuous global T-cocycle, without assuming its infinite-precision ramification support is finite. At every good r outside S its localization has rational degree-one class zero, by the good-reduction weight/Euler-characteristic calculation of CB51. Its cup with the integral y_r is zero integrally since H^2(Q_r,Z_2(1))=Z_2 is torsion-free. Thus every such localization has zero finite pairing at every precision, by reduction. Finite global reciprocity now gives λ_y(x)=0. Only finitely many places contribute at any particular finite precision, so this proof does not interchange an infinite sum and a limit. Exactness of the derived-limit sequence proves the factorization.

A205's stable integral hyperplane and rank lower bound imply at least one of the three actual normalized rows has a nonzero integral evaluation modulo eight. On the scaled W some α therefore has λ_y(α) nonzero (of order 2-adic valuation 3 or 4 in the A208 choice). Hence **∂(α) is nonzero and of infinite additive order**, even in the unrestricted-support derived limit. Indeed it is mapped to a nonzero element of the torsion-free group Z_2. The tower of kernels is not Mittag-Leffler. The varying auxiliary finite globalizations of A208 are not compatible global lifts; a derived comparison must carry their discrepancy. This goes beyond a failure of a fixed support, although it uses the same reciprocity obstruction.

## 2. Exact rational kernel on the prescribed three-dimensional span

Write Y=H^1(G_S,L[1/2]), and let
\[
 E_W:W[1/2]\to Y^\vee,\quad \alpha\mapsto(y\mapsto\langle \alpha,y_2\rangle_2).
\]
The dual here means a Q_2-linear dual. On W[1/2] the exact kernel of the rationalized derived boundary equals the kernel of E_W. One inclusion follows from part 1: every rational global dual over S becomes integral after multiplying by a common power of two, by the finite-rank coefficient lattice and compactness of G_S. Conversely a tuple annihilating the full rational dual over S lies in the image of rational global cohomology with the *fixed* support S, by rational Poitou–Tate localization exactness. This is the symmetric version of the argument in CB52: scale a local tuple integrally, kill the torsion obstruction in the dual H^2 of the fixed-S group, apply finite duality, and take compatible solutions by compactness of the finite fixed-S groups. A further fixed power of two makes the resulting lift integral and kills any differences of the chosen integral local representatives that are torsion at places of S. The reductions are then a compatible lift in lim C_n. Consequently ∂(α) is torsion in that case, as required. There is no uniform bound on this fixed torsion-clearing exponent here.

Thus the rational image of the derived boundary on W is canonically isomorphic to the image of the actual evaluation map E_W. It is finite-dimensional (of dimension 1, 2 or 3; A205 gives the lower bound 1). In the rank-three global alternative, A205's two independent integral digit rows already give dimension at least two; no third independent row follows. This is a same-coefficient derived obstruction, not an auxiliary torus functional. It remains a test, not an independent covolume bound.

Let P_W⊂W[1/2] be the two-dimensional plane of the actual marked constraints (span of η and H', equivalently the original marked η and homogeneous kernel in the CB76 normalization). Keep P_W and ∂(P_W) in the diagram. The residual quotient of the boundary is
\[
 \partial(W[1/2])/\partial(P_W)
 \simeq E_W(W[1/2])/E_W(P_W). \tag{161.1}
\]
It is nonzero if and only if a genuine rational global dual over S annihilates both original marked conditions and detects the remaining row. Indeed a linear functional separating E_W(Z') from E_W(P_W) is evaluation by an element of Y, using finite-dimensional double duality; the converse is immediate. Such a rational detector can be cleared integrally, though its primitive value and clearing expense would still have to be computed. A205 does **not** show (161.1) nonzero. Its one nonzero digit could be entirely on the marked plane. In particular this derived description cannot be used to pronounce the integral two-zero problem solved.

## 3. Quantitative boundary growth on precisely the nonzero rational image

For α∈W define e(α)=min_y v_2(λ_y(α)) over integral global duals y on S, with infinity when all evaluations vanish. The finite minimum exists when finite because the values are integral. For e(α)<∞, every globalization of α mod 2^n, zero at the other original places, on arbitrary good auxiliary support P_n requires
\[
 \sum_{r\in P_n}\log r\ge
             \frac{(n-e(\alpha)-5)\log 2}{10}
 \quad(n>e(\alpha)).
 \tag{161.2}
\]
This is the A208 lower-bound argument extended to the full span, with the functional attaining e(α). By reciprocity a good auxiliary pairing has order at least 2^{n−e(α)}. The integral unramified dual at r is a finite group whose order divides the 2-primary part of the determinant used in A208; the absolute integral determinant is at most (1+r²)^5≤2^5 r^10 by the weight-four Frobenius calculation. Summing log support gives the bound. A208's upper O(n+1) holds for every α in W, with the same four primes at a given precision. Thus every direction with nonzero rational derived boundary has optimal support growth Θ(n) as n→∞ at this fixed fiber. If e(α)=∞ then part 2 gives fixed-support integral globalization after a fixed scaling, not necessarily before it. This dichotomy describes the exact rational obstruction to a bounded-precision-to-infinite lift of the prescribed rows. It is not a uniform-in-height estimate or a new numerical Galois computation.

## 4. Consequence for the one-sided determinant strategy

The genuine local residual section of RA157 and the variable-mark strict supported arrow of RA159–160 do not themselves give an independent adelic lower bound. The former loses linear forward norm on the naive family lattice (157.3), even with good local logarithmic readout. The latter is not a comparison on the original non-strict supported coefficient and has explicit coefficient/point indices; finite corrections with no new rational cohomology cannot make those indices free (FL11). The inverse-limit derived boundary is now a genuine arithmetic object with a nonzero original pairing on some prescribed row. Its nonzero rational image requires unbounded auxiliary support to be represented by finite globalizations of the indicated kind. To use it on the **same residual determinant** one still needs (161.1) nonzero or a genuinely different comparison that does not require that global dual, and an independently defined metrized rational target. No nonnegativity or one-sided bound on such a target has been obtained.

For the unchanged product-formula test: at k=4 the actual CB41 line has degree log R_*−h+O(log(2+h)). A rational same-object line map to a target with log covolume ≥−o(h) must have summed positive forward log norms at least h−log R_*−o(h) when positive. This does not rule out an independently controlled one-sided comparison; it rules out claiming one by putting an independent scalar unit metric on the residual without paying this loss. The logistic exceptional families and FL11 retain their prior scope. RAG-P1 remains unsatisfied.

## Verification scope

The A205 digit rank test in the checker exhausts the seven two-planes of its stated stable residual hyperplane. This is only an exact linear algebra verification of the lower-rank implication. No fresh computation of A205's Galois cocycles, A208's auxiliary prime progressions, or the remaining strict divisions is claimed. The derived-limit and reciprocity arguments above are proofs on those named inputs.
