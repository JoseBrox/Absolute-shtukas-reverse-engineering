# CP-059 / CB63–64 — Selmer rank budget and the exact integral localization obstruction

**Scope:** D/main, F0.5c. Keep the actual coefficient V=Sym^k H_ell(1), its Tate dual, and the distinguished AP70 plane in the indexed cohomology. These are deductions on actual local conditions, the usual finite-coefficient Poitou–Tate theorem and the global Euler characteristic. They refine CB52/CB57/CB60; they do not supply a global detector or a real determinant comparison. No independent degree lower bound or AP4.

## CB63. Exact rational Selmer dimensions

Fix a retained even k>=4 and a coefficient prime ell (active for the marked detection assertion). Put V=Sym^k H_ell(1) with its covariant Tate convention and V^D=V^*(1). Work over Q with a finite ramification set S containing ell, infinity, and all primes of bad reduction. All dimensions below are over Q_ell. Let m be the number of active finite places, and put delta=1 if ell is active and 0 otherwise. Write

    G=H^1(G_{Q,S},V),  G^D=H^1(G_{Q,S},V^D),
    F=ker(loc:G -> direct_sum_{v in S} H^1(Q_v,V)),
    F^D=ker(loc:G^D -> direct_sum_{v in S} H^1(Q_v,V^D)),
    u=dim F,  u_D=dim F^D.

Here F and F^D are the rational fine (all-localizations-zero) kernels, not the ordinary Bloch–Kato finite Selmer groups. The latter are denoted S_f and S_f^D below. At rational positive cohomological degree the real-place groups vanish, including at coefficient prime 2. At finite levels use the usual modified Tate cohomology at infinity.

The actual local computations of CB51/CB60 give:
- At an off-coefficient active place, H^1(V) has dimension one, its valuation functional is an isomorphism, and H^2(V) has dimension one. H^0(V)=0 and H^0(V^D) has dimension one. At off-coefficient potentially good places all these spaces vanish.
- At the coefficient prime H^1(V) has dimension k+1+delta, H^2(V) has dimension delta, and H^0(V)=0. Its ordinary finite subgroup has dimension k+1, and is the zero-valuation subgroup if active. For V^D the finite subgroup is the orthogonal complement of this finite subgroup under local Tate duality.
- H^2(V^D) has dimension zero at all finite places in S, by H^0(V)=0. The global invariant spaces of V,V^D vanish: restrict to any good Frobenius away from ell and use the nonzero Weil weights. No irreducibility assumption on a residual representation is needed.

Complex conjugation on H_ell has one eigenvalue of each sign (its determinant is the cyclotomic character). Consequently V^+ has dimension k/2, V^- has dimension k/2+1, and the negative eigenspace of V^D has dimension k/2. With the just specified local dimensions, rational Poitou–Tate and the global Euler characteristic imply

\[
 \begin{split}
 \dim H^2(G_{\mathbb Q,S},V)&=m+u_D,\\
 \dim H^2(G_{\mathbb Q,S},V^D)&=u,\\
 \dim G&=m+k/2+1+u_D,\\
 \dim G^D&=k/2+u .
 \end{split}                                                    \tag{63.1}
\]

Here is the derivation. The exact rational Poitou–Tate tail identifies the kernel of global-to-local H^2 for one coefficient with the dual of the fine H^1 kernel for the Tate-dual coefficient, and global H^2 maps onto the sum of local H^2 because the dual global invariant space is zero. Use local duality to compute that sum as m or zero. The rational Euler characteristic is dim H^0-dim H^1+dim H^2=-dim of the negative real eigenspace. These are statements on rational vector spaces; they follow from finite-coefficient Poitou–Tate and the finite Euler characteristic by compatible limits and inverting ell. Finite local/global cohomology in degrees 0,1,2 makes the limits in those degrees well behaved (finite coefficient systems are Mittag–Leffler), and the completed groups are finitely generated over Z_ell by compact Nakayama and the coefficient exact sequences. The finite groups at the real place for ell=2 are bounded torsion and disappear rationally. Alternatively (63.1) follows by the rational Selmer rank formula. Source interfaces: Milne, Arithmetic Duality Theorems, second edition, I.4.10 (printed pp.56–57) and I.5.1–5.2 (pp.67–68); the rational formulation of the Euler and finite-Selmer rank relations in Tony Feng, Bloch-Kato Conjecture: Baby Version, Props.1.5,1.8–1.9, Stanford BSD seminar, 3 Feb 2016, pp.3–5. The relevant pages were checked in the source images.

### All valuation rows and the finite Selmer rank

Use the actual unnormalized valuation functionals from AP19 at the m active places, with the correct original-base dyadic convention. Let R_all:G -> Q_ell^m be the full valuation row map (including ell if active), and put D_all=m-rank R_all. By CB60 and the off-coefficient local condition, the actual ordinary finite Selmer group S_f(V) is exactly ker R_all. Thus

\[
 \dim S_f(V)=k/2+1+u_D+D_{\rm all}.                         \tag{63.2}
\]
The dual finite Selmer localization lies in the sum of the m valuation-functional lines. By the rational Poitou–Tate orthogonality/existence statement of CB52, its localized image consists exactly of the annihilator of im R_all in this row dual. This is dimension D_all. The fine kernel is F^D, so
\[
 \boxed{\dim S_f(V^D)=u_D+D_{\rm all},\qquad
        \dim S_f(V)-\dim S_f(V^D)=k/2+1.}                 \tag{63.3}
\]
This is unconditional on the stated actual local coefficient inputs. In particular the ordinary primal finite Selmer group cannot vanish in this scope. The hypothetical "even if the ordinary finite Selmer group vanished" in CB60c is not a possible simplification here; its *localized image* could vanish, but that is a different assertion involving u. This corrects that illustrative conditional, not CB60's local duality or localization criterion. No vanishing of the positive-weight dual Selmer group is assumed.

### Exact dimension of the relaxed image and the remaining transversality

Now take ell active. Drop the ell row to get R_off of CB52. Put
\[
 D_{\rm off}=m-1-\operatorname{rank}R_{\rm off},\qquad
 C_\ell=\operatorname{res}_\ell(\ker R_{\rm off}).
\]
There is an exact sequence with kernel F, since all other rational localizations of ker R_off vanish by CB51. Therefore
\[
 \begin{split}
 \dim\ker R_{\rm off}&=k/2+2+u_D+D_{\rm off},\\
 \dim C_\ell&=k/2+2+u_D-u+D_{\rm off},\\
 \dim C_\ell^\perp&=k/2+u-u_D-D_{\rm off}.                 \tag{63.4}
 \end{split}
\]
In the last line the annihilator is in H^1(Q_ell,V^D), whose dimension is k+2 by the actual local Euler characteristic. By CB52 this annihilator is exactly the image at ell of global pure dual classes. Moreover D_all-D_off is zero or one; it equals one precisely when the ell row adds no rank. Thus C_ell is the localized finite Selmer group plus the one additional direction described in CB60 exactly when D_all=D_off; otherwise there is no additional direction.

Let P_ell=span(eta,H) and W_ell=span(eta,H,Z) be the actual localized marked plane and three-class span (AP65/AP70). They have dimensions 2 and 3. Put t_ell=dim(C_ell intersect P_ell). The space of localizations of global relaxed duals annihilating the marked plane has exact dimension
\[
 \dim(C_\ell+P_\ell)^\perp
       =k/2-2+u-u_D-D_{\rm off}+t_\ell.                  \tag{63.5}
\]
A detecting member exists if and only if
\[
 \dim(C_\ell\cap W_\ell)=t_\ell.                          \tag{63.6}
\]
Indeed W_ell/P_ell is the actual one-dimensional quotient, and containment of its generator in (C_ell+P_ell)/P_ell is equivalent to C_ell intersect W_ell gaining a dimension beyond C_ell intersect P_ell. This restates CB60.3 in a rank-sensitive form; it is not inferred just from the three indexed residue equations. A dimension-positive space in (63.5) can still have every member vanish on Z.

For illustration of the quantitative obstruction, under the explicitly additional conditions u=u_D=D_off=0, C_ell has dimension k/2+2. At weight four, if C_ell intersects P_ell trivially, (63.5) is zero, so no relaxed detector exists even rationally. If there is a nontrivial intersection, (63.6) still has to be tested. For higher weights a dimension allowance is possible, not a proof of (63.6). These are conditional rank tests, not predictions of genericity or proofs of a Jannsen/Bloch–Kato vanishing. In particular one cannot remove the fine primal contribution u from (63.4) or simply assume the primal finite Selmer rank is zero. The known real Hodge regulator of the indexed class space is not a proof of the required local/global Selmer transversality.

If a detector does exist, CB60 shows it is non-de-Rham at ell; C21/AP92 shows that its two global marked cup obstructions are independent, and CB57 retains the separately charged conductor layer for reduced-dual normalization. Formula (63.6) specifies the remaining rational existence problem. The integral part is refined next.

## CB64. Exact finite defect of lifting an integral relaxed tuple

Fix an actual coefficient lattice T in V, its integral Tate dual T^D, and W=V/T. Work with the same finite S. The result below concerns full localization tuples at the coefficient prime ell and the other places in S. It does not conflate rational-image lattices with integral cochain representatives, or identify norms across distinct coefficient primes.

Use the discrete groups
\[
 C=H^1(G_{\mathbb Q,S},W),\qquad
 C_{\rm loc}=\bigoplus_{v\in S}H^1(\mathbb Q_v,W).
\]
Let D and D_loc be the images of the corresponding H^1 with V-coefficients in these groups. By the coefficient exact sequence these are divisible groups of finite corank and
\[
 C/D=H^2(G_{\mathbb Q,S},T)_{\rm tors},\qquad
 C_{\rm loc}/D_{\rm loc}
       =\bigoplus_{v\in S}H^2(\mathbb Q_v,T)_{\rm tors}.   \tag{64.1}
\]
Here the finite real positive-degree groups are included with the usual conventions. These identities use finite generation of the completed H^2 as in CB52 and the identity H^2(T)[1/ell]=H^2(V). In particular D and D_loc are the maximal divisible subgroups, because the quotients in (64.1) are finite. Denote the localization map on C by rho. Put A0=rho(D), A1=rho(C), and
\[
 B_{\rm loc}=\bigoplus_{v\in S}H^1(\mathbb Q_v,T^D),\qquad
 \Lambda_{\rm loc}^D=B_{\rm loc}/(B_{\rm loc})_{\rm tors}.
\]
Integral local Tate duality identifies B_loc with the Pontryagin dual of C_loc, and its torsion subgroup is exactly Ann(D_loc). This is the compact/discrete pairing, with Q_ell/Z_ell target. It follows by passage to the finite duality pairings between T^D/ell^n and W[ell^n]. At infinity use the modified groups; for H^1 at real places these agree with ordinary positive-degree cohomology.

Let \(\mathcal A\) be the intersection of \(\Lambda_{\rm loc}^D\) with the rational annihilator of the full primal global H^1 localization under the rational cup pairing. Let \(\mathcal I\) be the image in this free local lattice of the *actual* integral global H^1(G_{Q,S},T^D). By the same local pairings,
\[
 \mathcal A=\operatorname{Ann}(A0)/\operatorname{Ann}(D_{\rm loc}),\qquad
 \mathcal I=(\operatorname{Ann}(A1)+\operatorname{Ann}(D_{\rm loc}))
                     /\operatorname{Ann}(D_{\rm loc}).          \tag{64.2}
\]
For the first equality note that rho(D) is the mod-integral localization of the whole primal rational H^1. Pairing integrally with its arbitrary rational multiples modulo Z_ell is equivalent to rational annihilation, not just integrality of one pairing. For the second use compact/discrete Poitou–Tate exactness. To see the required integral image assertion without a surjectivity hypothesis on transition maps, reduce an annihilating integral tuple modulo ell^n. Every finite primal class with W[ell^n]-coefficients maps to C, so finite Poitou–Tate supplies a finite global dual lift at each n. The finite sets of possible lifts, with their actual reduction maps, have nonempty inverse limit by compactness (all finite initial conditions have a solution using a high enough level). Continuous cohomology with T^D is that inverse limit, using finiteness of the finite coefficient H^0 systems. Conversely integral reciprocity shows any such global lift annihilates A1. This proves the integral assertion for full tuples; rational-image equality permits altering the local torsion representatives.

By elementary Pontryagin duality of subgroups (the circle here is the discrete Q_ell/Z_ell pairing), (64.2) yields the **exact finite lifting defect**
\[
 \boxed{\quad
 (\mathcal A/\mathcal I)^\vee
       \simeq (A1\cap D_{\rm loc})/A0 .
       \quad}                                                  \tag{64.3}
\]
Indeed the dual of the sum of two closed annihilators is the intersection of the subgroups, and quotienting Ann(A0) restricts that pairing to classes modulo A0. The annihilators are closed in the compact dual; their sum is compact and thus closed. All groups on the right are subquotients of discrete cofinite groups.

There is a useful description solely in terms of the torsion of H^2 and the localization kernel with W-coefficients. Put
\[
 K_2=\ker\!\left(H^2(G_{\mathbb Q,S},T)_{\rm tors}
              \longrightarrow\bigoplus_{v\in S}
                     H^2(\mathbb Q_v,T)_{\rm tors}\right),
 \quad
 K_1=\ker(C\xrightarrow{\rho}C_{\rm loc}).
\]
Let \(\partial:C\to H^2(G_{\mathbb Q,S},T)_{\rm tors}\) be the coefficient boundary. By (64.1) the preimage of D_loc is \(\partial^{-1}K_2\), and \(\partial(K_1)\subseteq K_2\). Localizing it and quotienting by rho(D) gives
\[
 \boxed{\quad
 (\mathcal A/\mathcal I)^\vee \simeq
                  K_2/\partial(K_1).\quad}                      \tag{64.4}
\]
For completeness, the kernel of the map from \(\partial^{-1}K_2\) to (A1 intersect D_loc)/A0 is precisely D+K1. Quotient first by D and use (64.1). This proves (64.4) including the possible cancellation by genuine fine discrete classes. The group is finite; consequently \(\mathcal I\) is a full sublattice of \(\mathcal A\). Neither its length nor exponent is asserted to be uniformly bounded as the arithmetic fiber and k vary.

This improves the sufficient clearing factor in CB52: one need not kill the entire torsion subgroup of the global H^2. The least power of ell clearing *every* integral-image tuple in the rational annihilator is exactly the exponent of \(K_2/\partial(K_1)\). For a specific tuple it is the order of its class in \(\mathcal A/\mathcal I\), with its actual local pairing to (64.4). This is a finite defect after allowance for the local torsion choices, not a lifting theorem for prescribed integral cocycle representatives. It gives a determinant-index formula as well: the logarithm of \([\mathcal A:\mathcal I]\) is the length of that quotient times log ell. If K2=0, or if it is generated by the indicated discrete boundaries, there is no extra integral-image lifting defect at this coefficient prime. No assertion that these hypotheses hold is made.

One may allow optimization of the off-coefficient integral compensators. If \(\pi_\ell\) projects to the ell component, the additional integral-image obstruction after allowing all off-ell changes in the annihilator is exactly
\[
 \pi_\ell(\mathcal A)/\pi_\ell(\mathcal I)
   \simeq \mathcal A/(\mathcal I+\ker(\pi_\ell|_{\mathcal A})).
                                                               \tag{64.5}
\]
This is a finite quotient of the defect in (64.4); analogous projections to the prescribed marked functional may reduce it further. It is not a uniform estimate for the actual lift. To normalize to the reduced lattice, still pay the conductor compensation in CB57 or change the allowed off-place lattices and explicitly account for that change. Even an exact lift in this sense does not identify a real metric on global non-de-Rham classes or prove an independent lower bound.

## Verification and limits

The companion finite script checks the rank and exact quotient identities in explicit linear/group models. Those are not computations of the actual global Selmer groups or of the finite defect K2/partial K1 for an elliptic fiber. The proofs use the actual local cohomology of CB51/CB60, AP19/AP65/AP70, standard local Tate and finite Poitou–Tate duality (Milne I.2, I.4.10, I.5.1–5.2; source pp.28,57,67–68), the ordinary coefficient exact sequences, and exactness of finite inverse limits as stated. No independent expert review or kernel proof. The decisive global gaps are the noncontainment (63.6), quantitative control of (64.4) on the actual tuple lattices, and an independently defined finite-real comparison retaining the distinguished marks, non-de-Rham defect and cyclotomic bottom. No GP, abc, AP4 or RAG-P1.
