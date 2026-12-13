# CP087-P — Derived identity cotangent detection of the actual native root phase

**F0.7b / F0.7a / F0.5c, elementary native derived realization on a specified group-scheme diagram.** Main D-007, base a8c4c53b60641be7427f438bde2c82a71be6ca76. The actual input is [AP202](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5a48836b1c30a3d3b0001b1ffbb69abd35f29b59/research/additive-period-geometry/135-native-phase-obstruction-coherent-evaluation.md), [AP200 §5](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5a48836b1c30a3d3b0001b1ffbb69abd35f29b59/research/additive-period-geometry/133-native-equivariant-relative-monic-transfer.md), [RA208](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b451b7b81582e9791f10f3729f857fc4219301ca/research/relative-addition-geometry/93-native-monic-packet-graph-and-balanced-cost.md) and [A268–270](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/ccf655865f8ceed06d88e98b03589b40447acf38/checkpoints/CP-A51-native-graded-packet.md). Credit these for identifying the actual finite Tate root action, its phase and full splitting groupoid; [S11-N](native-monic-derived.md) for the residual ordinary root-stack comparisons. Our new deduction identifies a **derived**, phase-sensitive native linear realization of the multiplicative translation maps themselves. It does not construct an exact fully faithful realization of all finite gauges, their higher tensor products or original supported cup homotopies.

## P1. The identity cotangent complex remembers the complete character

Work over A=Z_p, or a p-flat coefficient base A such as the actual A=Z_5[e]/(e^2) disk of AP171 (for faithfulness of the scalar phase group over Z_p assume A is faithfully flat). All relative cotangent complexes in this note are relative to A; base and log transitivity terms of an absolute coefficient are not erased by this separate detector.

For m=p^n, let G_m=mu_m over A with its actual unit coordinate x and identity augmentation x=1. The derived pullback of its relative cotangent complex to the identity is the two-term complex of free A-modules

$$
C_m=e_m^* L_{G_m/A}=[A\,u_m\xrightarrow{\ m\ } A\,v_m],
\quad |u_m|=-1,\quad |v_m|=0 .
\tag{P1}
$$

Here u_m is the conormal generator x^m-1, and v_m=dlog(x). This is the ordinary complete-intersection cotangent formula: the monic regular equation has differential m x^m dlog(x) on the quotient. Both terms are free, so identity pullback is computed by the displayed complex even at wild levels. In particular H^0(C_m)=A/mA and H^{-1}(C_m)=0 before finite coefficient reduction, by p-flatness. This is a relative derived invariant of the actual group scheme; it is not a choice of tensor norm.

For l=p^N dividing m, let g=m/l. Every character map mu_m -> mu_l over Z_p is specified by x_l -> x_m^{ga} with a modulo l. More generally the same family exists after base change to A. Its actual induced cotangent map C_l -> C_m in the conormal presentation is

$$
u_l\longmapsto a u_m,\qquad v_l\longmapsto ga v_m.
\tag{P2}
$$

Indeed x_m^{ma}-1 has linear conormal coefficient a on x_m^m-1 (also for negative a by unit inversion), and dlog of a power gives ga. The chain condition is ma=lga. Replacing a by a+lb changes the displayed chain map by the chain homotopy sending v_l to b u_m: the differences in degrees -1 and 0 are lb and mb respectively. Thus the derived map depends only on the actual character, not on the representative. Composition multiplies the indicated exponents, with the corresponding conormal coefficients; multiplication of characters adds maps. For a root-level refinement mu_{m'} -> mu_m with m'=hm the cotangent map is (1,h), hence at fixed l the conormal coefficient a stays unchanged under every such refinement, even when h is divisible by p.

In fact over Z_p this functor detects all character maps between these root group schemes:

$$
\operatorname{Hom}(\mu_m,\mu_l)
  \ \simeq\ 
\operatorname{Hom}_{D(A)}(C_l,C_m)
  \ \simeq\ A/lA
\quad(A=\mathbb Z_p).
\tag{P3}
$$

The first identification is contravariant via (P2). For the second, since the free complexes resolve A/l and A/m, the degree-zero derived Hom is ordinary Hom(A/l,A/m). The annihilator of l in A/m is gA/m by p-flatness, so multiplication by ga gives A/l. For general p-flat A this computes the full A-linear Hom of the complexes; the constant character subgroup Z/l embeds for faithfully flat A. No assertion about all group-scheme morphisms over a disconnected or nontrivial base beyond the specified character family is needed.

At derived coefficient reduction mod l the two terms in C_m have zero differential. The map on H^{-1} is multiplication by a, of exact order l/gcd(l,a) over the actual faithfully flat base. The map on H^0 has coefficient ga and can be zero even for primitive a. In contrast, the underived coherent evaluation AP202 annihilates the corresponding nonzero additive Tate-point family by its primitive-function calculation. Thus the derived conormal, not the ordinary evaluation or only H^0 of the reduced cotangent, retains the entire finite phase. The statement remains true at any larger geometric root order with fixed output l. This directly uses the intrinsic group law and derived cotangent; no external tensor spectral assertion is invoked.

## P2. Compatibility with the actual group-action nerve

For products of root groups the identity cotangent complex is the direct sum of the above complexes. Under multiplication G_m x G_m -> G_m the pullback on both generators is the sum of the corresponding generators at the two sites: for u_m use x^m y^m-1=(x^m-1)y^m+(y^m-1) and pull back to identity, and for v_m use dlog(xy). Projection and identity maps select or insert zero terms. All these are chain maps before coefficient reduction, without division by m.

In the identity-linearized cosimplicial cotangent diagram of the ordinary group nerve, simplicial degree s has C_m^{direct sum s}. Codegeneracies delete one component. The normalized cochain term (intersection of kernels of all codegeneracies) vanishes for s>=2 and is the full C_m for s=1, with no s=0 term. Hence the relative linearized bar detector retains C_m in simplicial degree one, with no further primitive-function cancellation. The same holds for any finite product of these root groups. This is a statement on the **identity cotangent of the group nerve**, not a computation of the whole nonlinear nerve, its syntomic totalization, or the original supported cohomology. In particular it gives a genuine functorial linear detector available before a proposed comparison with higher gauges.

## P3. Application to the actual compensated Tate action

Return to p=5, m=M=5^n, l=L=5^N, g=M/L, and the actual depths (d_*,d_0,d_1)=(1,5,2). In the fixed-lift closed test of AP202 the phase character for the i-th top-one generator is

$$
\mu_M\longrightarrow\mu_L,\qquad \xi\longmapsto \xi^{-2gd_i}.
$$

Thus its derived conormal coefficient at output L is exactly -2d_i. This gives independent native detection of the actual individual phase exponents (the gauge-to-relative-Hodge identification is still the separate AP202/Bhatt–Lurie input). For the full splitting comparison groupoid AP200 §5 identifies the translation character on the i-th top-one lift as

$$
(\xi,\kappa_*,\kappa_0,\kappa_1)\longmapsto
  \xi^{-2gd_i}\kappa_i^{-g}.
$$

Its identity conormal vector is -2d_i in the root component, -1 in the i-th deck component, and zero in the others. In particular each full phase is primitive, including the depth-five channel. Restricting along the moving lift kappa_i=xi^{-2d_i} gives zero, exactly as RA208 obtains in its moving root frame. The full phase does not disappear; the change of coordinates on the full product group has the invertible corresponding integral transformation on these cotangent complexes. This is an elementary native explanation of the distinction between the two legitimate splitting conventions.

**Do not turn this into a false closed stabilizer statement.** The deck group moves the splitting variables T_i; it is not an action fixing the closed field point with all T_i set equal to 4. The full vector above is the phase of the actual change of splitting, expressed on its comparison groupoid, not a simultaneous section criterion at a point fixed by that deck action. The fixed-root AP202 section test is the actual closed stabilizer test.

For the first two grades of the actual symmetric-four coefficient, AP202's action gives the directional derivative D=partial_X*+5 partial_X0+2 partial_X1. Multiplication by the conormal phase is faithful on the specified bottom translations by P3. In the unimodular coordinates U=X*, A_0=X0-5X*, B_0=X1-2X*, D=partial_U. On the homogeneous degree-k polynomial module on three top variables, the exact elementary factors of this derivative over Z/5^N are multiplication by j with multiplicity k-j+1 for j=1,...,k, and the k+1 degree-k monomials independent of U are in the kernel. This follows by differentiating each monomial U^j A_0^a B_0^b. The order of the associated cyclic image is 5^max(0,N-v_5(j)); there is no tacit division by k! for general k. This calculation is an actual first-two-grade result at k=4 by AP202; for other k it is an algebraic test only until the specified integral symmetric quotient and action are realized. At k=4 it recovers the rank-five kernel and ten order-L image factors. On the three pure top fourth powers the factors are 8d_i, with the actual projected orders L/gcd(L,8d_i).

On the **full change-of-splitting phase array**, the independent deck coordinates instead give the three derivatives partial_Xi with coefficient -1. Their joint polynomial map detects every degree-four coefficient: Euler's identity sum X_i partial_Xi P=4P has unit coefficient 4 over Z/5^N, so this joint derivative is split injective on the degree-four top (rank 15). This is a coefficient-array statement on the indicated trivializations, NOT a proof of absence of equivariant sections with moving base coefficients or an assertion about the two original marked cup obstruction maps. The actual native maps must still carry the separate base/deck descent.

## P4. Foundation consequence and remaining bridge

There is now a phase-sensitive intrinsic extension of the ordinary graded comparison calculus: retain the identity cotangent of the actual group scheme and the actual character maps (P2), including their chain homotopies. It recovers exactly the lost multiplicative translations in AP202 and is compatible with root refinement and independent splitting changes. This is a genuine derived group-scheme result with an actual native input, not a tensor added to force a target inequality.

A faithful realization of the entire gauge or higher supported mapping complex would require **much more**: the relation of this detector to the actual filtered comparison, the higher cup products, non-linear extension data, the full conormal/Tor of the original source ideals, the two distinct Frobenius endpoints, and both prescribed marked nullhomotopies. The identity cotangent functor does not automatically preserve an arbitrary F-gauge tensor or calculate its cohomology. AP202 supplies a separate relative Hodge projection on its pinned inputs, not an inverse functor or a theorem identifying it with all the native maps. The next concrete task for C/E is to construct that typed link on the actual trace-specific higher replacement, and retain the precision-transition class in [CP087-O](multiplicative-overlap-transitions.md). Do not declare the F0.7b bridge or independent finite-real inequality complete.

**Verification.** The [exact checker](../../computations/CP-087/check_phase_overlap.js) was executed in the available ECMAScript runtime and checks 10500 character-map/homotopy cases, 4500 refinement cases, 4500 moving/deck identities and 21840 derivative elementary-order cases. Proofs above are general elementary calculations, not a finite-test inference. No actual higher syntomic or Lean verification.
