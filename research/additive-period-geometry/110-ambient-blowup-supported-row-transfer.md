# AP177 — Bypass ordinary row descent by a genuine ambient supported pushforward

C35 / C-036. Use AP176's obstruction, AP111/118/125–126/164–166, RA187 and A232. The operation here is on the actual **ordinary open-complement support** of the original raw Cartier equation. It does not identify this support with the original logification fiber or solve the comparison to its higher supported FW–Nygaard coefficient. In particular it does not purport to lift the saturated row cochain to the ordinary row ring, which AP176 now excludes.

## 1. The actual compact ambient modification

On the original Tate row base B write b=r^(dl) (or the actual nonunit old root of AKS33), a=eps u^l a unit, b regular. Put X=P^1_B, with affine coordinate Z on the chart containing the zero section. The literal monic row C is the effective Cartier divisor with affine equation Z^M-b^M a=0, disjoint from infinity. Blow up X along the actual ideal

    J=(b,I_0),

where I_0 is the ideal of the zero section. Write h:W=Bl_J X -> X and E for its exceptional Cartier divisor. The center T=Spec(B/b) at zero is contained in C. This is not a blowup of C along its possibly nonregular center: the center in the AMBIENT X is a regular pair, because b is regular in B and Z is the smooth coordinate.

On the first affine chart of W write Z=bV. Its coordinate ring is B[V]. On the other chart write b=Z s, with ring B[Z,s]/(Zs-b). On the first chart the actual total transform of the raw equation is b^M(V^M-a); on the second it is Z^M(1-s^M a). Since a is a unit the strict transform D is contained in the first chart (and on its overlap with the second V and s are inverse units). It is precisely the original saturated row

    D=Spec B[V]/(V^M-a).

It is an effective Cartier divisor in W, and the actual equality of total Cartier divisors is

    h^*C = D+M E.

This includes the full multiplicity M, not just the reduced support. Every ring equation is the actual one on this row. The second unit root W_0^M=1-Z, if used to represent the Kummer cup, pulls back with 1-Z=1-bV; no separate unit parameter is substituted. Any additional original Cartier equation pulled back from the target is retained as its full derived inverse image. The assertion here does not identify any two independently given theta equations.

There is a universal proper Cartier factorization of h. Over B_univ the p-completion of Z_p[b,a,a^-1], X_univ=P^1 with the displayed center, its ideal is the image of the rank-two bundle O_X plus O_X(-1) under the two equations b and zero-coordinate. The blowup is the incidence hypersurface in the associated projective-line bundle over X (locally equation Z s_0=b s_1). The two affine charts just computed prove it is exactly this hypersurface and regular Cartier in the bundle. The universal X, center, W and D are smooth over Z_p: W is the blowup of a smooth codimension-two center, and the equation for D eliminates a. The universal h-factorization and D immersion pull back to the actual B by derived base change. For the latter blowup square this can also be verified on the two charts: B_univ[V] is flat over B_univ, B_univ[Z,s]/(Zs-b) is free over B_univ on 1, the positive powers of Z and the positive powers of s, and the center is the quotient by the regular element b in B. The Cartier factorization is the regular equation in the projective bundle after this base change. Thus the proof does not need a blowup-excision theorem for an arbitrary nonregular center of the raw row.

## 2. Actual ordinary supported transfer, before the scalar equalizer

Work first in the ordinary solid syntomic gauge category of AP164/RA183 (Kipp's proper base change, additive orientation, Cartier cycle-class and projective bundle trace). As in AP111/126 use the SAME universal positive orientation on both Cartier embeddings. If K_X(Y) denotes the proper pushed unit of Y over X, the graph-incidence Cartier Gysin of W into the projective-line bundle P over X followed by oriented P-integration gives a specified morphism

    h_#: K_X(W) -> 1_X.

Over the complement of the center W is the graph of an actual section of this projective-line bundle. The restriction of h_# there is the identity under the isomorphism: the oriented cycle of a section integrates to one, by the projective point normalization and PBF (AP111/AP164). This is an actual pulled-back universal morphism, not the false assertion that the coherent scalar conductor inverse is integral without cost. It is not necessary to assume the exceptional dualizing sheaf of arbitrary ramified nonflat morphisms is trivial. On the named raw scalar evaluation tests of AP125/126/165 the same proper Cartier deformation, orientation and PBF produce this morphism in the diagram of raw endpoint complexes with their native Frobenius linearizations. This is the precise scope of the existing proper scalar comparison; no new six-functor theorem on arbitrary log schemes is used.

The actual Cartier Gysin for D in W similarly gives a specified map

    K_W(D)(-1) -> 1_W

in Kipp's oriented notation (the twist here includes the codimension-one cohomological shift). Push it to X and compose with h_#. Write U=X-C for the ordinary open complement of the actual raw row divisor. The constructed composite

    K_X(D)(-1) -> K_X(W) -> 1_X

has a specified null restriction to U. Indeed D is disjoint from h^-1 U, and proper base change identifies the restriction of its pushed unit with zero. This supplies a canonical homotopy from the zero-source diagram, not a division by the conductor. Since U is disjoint from T, W_U=U and the just computed restriction of h_# is identity. By adjunction for U->X and the defining fiber, we obtain the actual ambient-support map

    K_X(D)(-1) -> Fib(1_X -> j_* 1_U).

With the same coefficients and shifts this is also the natural map of relative mapping spectra on X. Tensor the construction with the actual perfect higher coefficient pulled back from B, use the projection formula on the proper factors and form the given weighted row map on D. The support statement does not require the weight section to extend to W or C: it is a map out of the proper pushed D term. Thus it applies to the actual symmetric-four weighted row of AP171 (and the other weights on their defined perfect gauge diagrams), including both relative difference summands of AKS33. Every given map/homotopy of the **constructed** row diagram is carried by this exact functor. The class on the row, the source and the actual support fiber are specified separately. This yields an unscaled class in the ordinary ambient support even though AP176 proves there is no corresponding class on C with the same ordinary coefficient pulling back to the saturated row.

The map uses finite proper Gysin and projection operations on the original raw ambient divisor, not a proposed equivalence of the ordinary Čech nerve of C->D. It therefore neither drops nor asserts vanishing of the positive Tor groups of RA187. The full equation h^*C=D+ME is retained in the construction. Ordinary open-complement support, of course, depends only on the underlying closed subset. One cannot infer an equality of its cochains with log support along the full Cartier ideal from that equality of divisors.

## 3. Exact normalization of its ordinary total trace

Compose the ambient-support map with forgetting support and the oriented projective-line integration X->Spec B. With the twists matched, this is a scalar morphism g_*1_D->1_B where g:D->Spec B is the original saturated monic row. It equals the normalized monic trace of AP164, including at the bad locus b=0.

Here is a check before making any singular-base comparison. Work over B_univ as in section 1. The source D_univ and B_univ are connected smooth formal schemes of the same relative dimension over Z_p; the special fibers are connected. Thus the smooth cancellation and prim adjunction of AP164/AP111 apply to their finite monic map g. Its morphisms g_*1->1 form a discrete free rank-one Z_p-module (the weight-zero H^0 on the connected source); the usual normalized monic trace is a generator by AP164's universal power-map construction. After restricting to b invertible, h is an isomorphism and the saturated row is the raw row by the genuine unit coordinate change Z=bV. The indicated composite is exactly the same Cartier monic Gysin and integration, so equals the normalized monic trace there. Restriction is injective on the rank-one morphism group, because the normalized trace still sends the unit to M on that nonempty open. Hence the equality holds on the universal base. The unique homotopy there pulls back to the actual finite p-flat tests. This uses a common universal smooth morphism calculation, not generic injectivity of weight-four cohomology on the nonnormal C. Projection formula gives the same equality for each actually pulled-back perfect coefficient, with the actual weighted cup as input from D. The ordinary trace so obtained agrees with AP166's exact distribution and saturated finite-precision tails after total integration; the equality does not prove a raw row-level distribution law or ordinary row descent.

## 4. A concrete distinction between the remaining support and the one just constructed

The original raw logarithmic support of AP125 is a fiber of ordinary cochains to the actual logification/root nerve, with the specified source Cartier equation. There is a natural map from that logarithmic support to the ordinary open-complement support used here (AP118). The reverse map is NOT a general equivalence on singular pairs. In order for the constructed ordinary supported weighted class to lift to the original logarithmic fiber it must have the specified nullhomotopy after pullback to that exact logification (including its two native Frobenius endpoints).

In the ambient modification the pullback of this logification is the log structure of the **single total equation** D+M E, or its compatible root-stack refinements. It is not the independent logification by D and E. Passing to the latter introduces additional characteristic-monoid directions at D cap E. One cannot conclude that the Gysin from D factors through the single-total-equation logification just because its restriction to E is killed by the Kummer factor. AP176 gives a concrete test against this gluing step. More explicitly, on the b-chart the thick exceptional equation is b^M=0, not b=0; on it 1-bV need not be an Mth power. In the actual p=5 depth-one chart, reduction modulo p on this thick exceptional fiber has a further quotient F5[r]/(r^M), V=3; the unit 1-3r is not an Mth power (all Mth powers are constants). Hence vanishing on the reduced exceptional branch does not supply the needed full Cartier homotopy.

The exact new task is to lift this **ambient supported map** along the original raw log-to-ordinary support comparison, with the actual theta/source and pure ideals and both original given cup homotopies. One may use the full derived blowup/root diagrams of the single total Cartier equation or a genuine different log transfer; the already proved ordinary support map and its total trace provide a normalization target. Do not equate separate reduced-branch vanishing with this lift, or use A232's nonunit coherent inverse without its cost. On the actual p=5 calibration the Bockstein obstruction of AP176 must be accounted for. On potentially good wild 2 preserve AP158–159's nonabelian action and different. Neither the independent degree inequality nor any central gate follows from this partial supported construction.

Source scope: Kipp, *A six-functor formalism for syntomic cohomology*, [arXiv:2608.15744](https://arxiv.org/abs/2608.15744), Proposition 1.5.3 (smooth blowup excision), 1.5.6 (coefficients), Construction 1.5.8 and §1.6 (actual cycle map and oriented smooth integration), as used in AP111/126/164 and RA183; relevant accessible text inspected. We need only the ordinary regular Cartier/projective-bundle construction, not abstract blowup excision for C. Bhatt–Lurie first-Chern-class orientation as in AP176. The explicit ambient geometry and the normalization proof are supplied here; no independent raw-prismatic-stack computation is claimed.
