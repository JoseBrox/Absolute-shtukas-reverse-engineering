# RA159–160 — Varying Poincaré norm, marked horizontal transfer, and full theta support

**Track:** F0.5c-E, E-021, interface C-023/A-023. Main CP-066 e820404a10d9e1662a34999868559e3fcbc56354; C27 d340a8eb83fe68ee64e425bede4d2173e919942d. Use the actual AP74/88/93/94/98/99/109/110/118–121 division diagrams on the good base; FL8 applies to a pulled-back fixed coefficient under its specified flat-test comparison hypotheses. The label below genuinely varies on the division schemes. We distinguish maps of coefficient schemes, their contravariant pullbacks on the two endpoints, and the base-pushed strict scalar trace. No identification of the ordinary and extraordinary full non-strict supported gauge trace is asserted.

## RA159. Norm and two integral horizontal maps of the actual varying labels

Let B be the good-field complete DVR of AP74, E/B the smooth proper elliptic scheme, A=E^∨, and P the marked nonzero two-torsion section. Write S_h=[2^h]^{-1}P and Q_h for the tautological point. For j=h+r, m=2^r, f:S_j→S_h, the division map is finite locally free of degree m², and m Q_j=f^*Q_h. Let L_Q be the rigidified Poincaré line on A corresponding to Q, and G(Q)=L_Q^× its semiabelian extension of A by G_m.

**Variable-mark norm.** There is an isomorphism of rigidified lines on A_{S_h}
\[
 \operatorname{Nm}_{1_A\times f}(L_{Q_j})\simeq L_{[m]Q_h}.
 \tag{159.1}
\]
Here the norm is the actual determinant norm of an invertible module along a finite locally free morphism, not a separate selection of roots or a norm of a scalar chosen lift. To prove it, first work universally with [m]:E→E, before pulling back to S_h. Its determinant norm commutes with arbitrary base change (the finite locally free norm and its norm on invertible sheaves, Stacks Project tags 0BD2 and 0BCX). The resulting line on A is rigidified at zero, using the given rigidifications and the normalized determinant norm. Its geometric fiber classes have degree zero: the norm of the line is the tensor product with multiplicities of degree-zero fiber lines. Thus it gives a section of the dual elliptic scheme by rigidified Picard representability. In characteristic zero, the sum of the preimages of Q under [m] is
\[
 m^2 Q'+\sum_{T\in E[m]}T=mQ.
\]
The torsion sum is zero: inverse pairs cancel, and the sum of the full two-torsion subgroup, if present, is also zero. This proves equality of the two dual-scheme maps on the characteristic-zero locus. The universal E is flat over B and the target is separated; equality extends over B. The rigidifications identify the lines themselves, canonically. Now base change to S_h. This order of argument is essential: generic density alone on an arbitrarily chosen nilpotent thick support would not prove the identity there.

The norm of a nonzero vector in L_{Q_j} on the finite cover gives a morphism from the corresponding relative Weil restriction of the fiber torsor to L_{[m]Q_h}^× on A_{S_h}. On the central torus it is the ordinary determinant norm. On the marked abelian coordinate the result is the Poincaré line at [m]Q_h, not Q_h. Since [m]_A^*L_{Q_h}=L_{[m]Q_h}, one obtains a map over multiplication by m on A to G(Q_h), rather than a unit-normalized map over the identity with unchanged mark.

**Two elementary maps on S_j.** By the rigidified biextension multiplication,
\[
 L_{Q_j}^{\otimes m}\simeq f^*L_{Q_h},
 \qquad [m]_A^* L_{Q_j}\simeq f^*L_{Q_h}.
\]
Hence there are actual homomorphisms
\[
 F:G(Q_j)\longrightarrow G(f^*Q_h),\qquad
 J:G(f^*Q_h)\longrightarrow G(Q_j),
\]
where F covers id on A and the m-power on the central torus, and J covers [m]_A and the identity on the torus. They are defined on the rigidified torsors, including every nilpotent base change. Their composites are multiplication by m on the corresponding extensions: this follows from the same biextension identity and rigidification, or the formula for the tensor-power multiplication on the fiber torsors. No equivariant splitting is used. On compactifications X(Q)=P_A(O⊕L_Q) they extend by the torus power map for F and by the pullback identification for J. F pulls each of the zero/infinity boundary divisors back to m times the corresponding divisor. J pulls each back with multiplicity one, including its defining section and opposite central character.

At every finite horizontal level N, these maps give actual equivariant diagrams of the multiplication torsors: J on compactifications and J on G[N] in each bar factor, and likewise F. Use AP110's quotient-stack identification, with the power map on boundary root lines for F and the multiplicity-one map for J. The resulting diagrams commute with all face, degeneracy and root-level refinement maps. This is simply functoriality of the multiplication law; it does not require m or N invertible, nor division by a ramification degree. In particular J gives **contravariant** cochain maps from the varying source label to the base pullback of the target label. On the two actual ordinary prismatic/Nygaard endpoints and the canonical and Frobenius maps this horizontal pullback commutes by functoriality. The absolute scalar bar construction uses AP110–121 at their stated scopes; we do not re-prove the comparison of the noncompleted gauge transgression here.

### Augmentation and its integral expense

At finite torsion level use the actual character extraction of AP110 (equivalently the Cartier-dual degree-one Kummer extension). In the direction J^*, the central residue/augmentation quotient has the identity map, and the rank-two abelian character submodule has multiplication by m. In the direction F^*, the central residue is multiplied by m and the abelian part is the identity. Both opposite boundary characters have the corresponding signs. At a geometric point of the characteristic-zero fiber the underlying integral rank-three lattice map J^* has Smith factors (1,m,m) over Z_l, with entries prime to l regarded as units. Indeed choose module splittings of the short exact sequences, not Galois splittings; the off-diagonal column can be removed by a unimodular left shear using the identity quotient. Likewise F^* has factors (1,1,m), with a unimodular right shear. The geometric lattice calculations do not assert a global equivariant splitting.

On the ordinary symmetric degree k, the factors of J^* are m^i with multiplicity i+1, 0≤i≤k. The determinant exponent is k(k+1)(k+2)/3. F^* has factors m^{k-i} with the same multiplicities and exponent k(k+1)(k+2)/6. At k=4 these exponents are 40 and 20. They can be read directly by the monomial expansion after the unimodular shears, which remain unimodular on ordinary symmetric powers. In particular the augmentation-one map does not preserve all abelian coordinates integrally in both directions. These are geometric coefficient indices, not claimed Smith factors of a global cohomology image or a determinant lower bound.

There is also a useful generic normalization check on the positive point tag. J covers [m]_A, so its pullback of the elliptic origin divisor class multiplies by m². This equality holds for the relative rigidified symmetric degree-one line modulo a base line, and over the given good DVR the base line is trivial. On k abelian factors the product of origin classes therefore multiplies by m^{2k}. For the generic scalar theta–point cup, with the AP94 norm identity Nm_f(theta_j)=theta_h, the projection formula shows that composing this horizontal pullback with the ordinary finite étale base trace gives m^{2k} times the prescribed theta–point class, not the unscaled class. This is the degree 2k+1 point-class test of the augmentation, not a replacement of the actual degree k+1 [4]Q moments. If one instead uses the generic torus-isogeny transfer of F, its degree-one trace equals J^* rationally by the composites and trace–pullback identity; in higher degrees that same identity carries the degree factors. A generic power or an adjoint identity alone cannot be used to cancel these factors in the original supported integral gauge.

## RA160. Full inverse-image supported trace of the varying coefficient, and exact thickness

Use h≥5 and AP88's nonempty-support case (P specializes to zero). The actual original thick theta support on S_h is
\[
 D_h^{base}=\operatorname{Spec}R_1[Z_h]/(Z_h^{24}),\qquad
 R_1=B/(z_P),\quad 2R_1=0.
\]
Here R_1 is not assumed reduced. Restore the smooth abelian or horizontal compactified factors by base change. AP93 gives the entire inverse-image Cartier support D_{j,h}^{full}=S_j×_{S_h}D_h, finite locally free of rank m² over D_h. It is the inverse image of the length-24 thick identity divisor of E_{R_1} under [m]. On the actual pole-free theta chart the original equations satisfy
\[
 f^*\theta_h=\theta_j c_{j,h}.
\]
This follows from the determinant norm identity and Cayley–Hamilton over the finite locally free source algebra, as in AP93. Both theta_j and the pullback equation are regular on the original division stages. The exact sequence is
\[
 0\longrightarrow\mathcal O/(c_{j,h})
 \xrightarrow{\ \theta_j\ }
 \mathcal O_{D_{j,h}^{full}}
 \longrightarrow\mathcal O_{D_j}
 \longrightarrow0. \tag{160.1}
\]
It is not a disjoint splitting or a log-power equality on the original characteristic-zero model. Since both outer support schemes on the right are free over R_1 of ranks 24m² and 24, the kernel is R_1-free of rank 24(m²−1) (the base R_1 is local Artinian, and the quotient is free). In particular reduction of (160.1) to the residue field is exact.

**Geometric special-fiber shape.** After passing to an algebraically closed residue field let s=1 for ordinary reduction and s=2 for supersingular reduction (the height of the one-dimensional elliptic formal group). The reduced kernel of [m] has m^{2−s} points and its local multiplicity at each point is m^s; the formal multiplication at identity has initial nonzero exponent m^s, and translations identify the other local charts. Hence the full pullback support has m^{2−s} local factors
\[
 \overline F[z]/(z^{24m^s}).
\]
The original source D_j is the identity factor truncated at exponent 24. In (160.1) the geometric kernel is the ideal (z^{24}) in that identity factor and the whole ring on every other factor. Its identity contribution has length 24(m^s−1) and the other contributions total 24m^s(m^{2−s}−1). This gives the precise ordinary/supersingular difference without assuming a cancellation of theta equations in the possibly nonreduced special fiber of S_j. These length statements also follow by computing the inverse-image Cartier scheme inside E over the residue field. In the nonempty-support case the original source is not the full pullback even when s=2, with a single geometric support point.

For completeness the power-map factorization on the reduced support can be bounded more sharply than the degree-only estimate in AP93 in the ordinary case: on the geometric residue-field algebra the nilradical is killed by 2^{ceil(log_2(24m^s))}-power Frobenius. Over R_1, if e_P is the length of R_1, the first Frobenius power sends the nilradical into the maximal-ideal extension, killed by the additional 2^{ceil(log_2 e_P)}-power map. This follows by reduction, the Frobenius homomorphism in characteristic two, and nilpotence of the maximal ideal of R_1. It is a bound for the nilpotent support, not an inverse to logification or a free trace-normalization theorem.

### Strict vertical trace with the *varying* coefficient

Equip the source with the full inverse-image **vertical** log chart f^*theta_h. The horizontal map J from RA159 extends over this chart, and is strict horizontally on the zero/infinity divisors and vertically for the common pulled-back generator. At every finite horizontal multiplication-torsor bar term it gives an actual pullback from the varying marked source to the pullback of the target's horizontal term. The subsequent vertical transition between the pulled-back target bar term and the target term is finite flat lci, the base change of f. In its vertical root nerve each term is again the strict pullback of the target root algebra. Choose the single AP75/93 projective regular-immersion factorization for the vertical map and base-change it to those terms. The supported Gysin/integration transfer of AP93 now applies termwise to this *pulled-back target* horizontal diagram. Composing with J^* gives the varying-label arrow on the full-pullback completed scalar log diagram, including its ordinary augmentation. The same chosen factorization gives compatibility with base changes and finite coefficient reduction at the scopes of AP93. The scalar syntomic arrow on the completed strict chart is obtained by the stated saturated descent of AP93 (on the two cochain maps there); the horizontal part alone is functorial also for the separate raw ordinary Frobenius endpoints. Where AP125–126/FL8's stronger flat-test endpoint comparisons are available for the base-pushed fixed target, the same termwise pullback argument preserves that diagram. This is not a new unconditional extension of those hypotheses or of the raw noncompleted vertical trace.

Thus the strict coefficient-bearing composition uses an actual **varying** rigidified mark before the base trace, not just a choice of two isomorphic scalar evaluations. Its generic normalization on the degree-one coefficient and the theta norm is the one in RA159, with the indicated point-class test. The scope of generic comparison of the formal strict scalar arrow is exactly that of the named AP93/AP98 inputs; no new ordinary–extraordinary comparison on arbitrary supported arrows is implied.

### The remaining non-strict support

At the original source there is a concrete common chart with two labelled generators: use the associated log structure of the monoid map N²→O, (1,0)↦theta_j, (0,1)↦c_{j,h}. The two principal log charts map from N by 1↦(1,0) and 1↦(1,1), respectively. This supplies a log refinement correspondence on the actual equations, without asserting it is a log-prismatic equivalence or that its two log pullbacks have an inverse. At points where both factors are nonunits the two generators are independent in this presented log structure; at other points the units must be removed in forming the associated log structure. Even in the one-component supersingular case, the extra thickness in (160.1) is real.

For each actual chart pullback keep its genuine two endpoints separately (including the Frobenius pullback of its Cartier/source ideal). The ordinary identity f^*theta_h=theta_j c_{j,h} computes the reduction on the actual thick support and the corresponding log monoid maps. It does NOT identify arbitrary prismatic lifts of those equations or assert their product equality after independent lift choices. The scalar Legendre-coordinate envelope of RA153–154 has a different coordinate from this vertical division support; no identification by setting x=z_j is justified. In particular the arrow on the full inverse-image support does not yet act on the original non-strict supported gauge; transporting from that source would require a compatible log refinement/norm on the two endpoints and the point normalization correction. FL7's stricter contraction obstruction and FL8's multiplier test remain binding. Pre-good-field descent is open.

## Verification

The exact checker verifies the monomial length counts and determinant exponents for the variable-mark coefficient maps, including the identity-factor kernel in (160.1). The proof of (159.1) uses the geometric rigidified norm, generic density on the universal elliptic scheme before base change, and the standard Picard/biextension identities; the check does not evaluate these functors or compute the filtered prismatic stacks. All assertions of filtered trace and support are delimited to the named input scopes.
