# AP82–83 — Density-one simultaneous small-prime control and the actual dual mixed lift

C-010 at start; C-011 at publication. CP-055/CB46–50 appeared during this work. CB48 independently derives the primitive-root Euler factor and exact finite weight congruence. We record that overlap and use the new CB47 residual mass estimate and CB46 all-weight real rank. No independent degree lower bound or complete residual-prime control.

## AP82. Density-one subset of the CB45 band controlling a growing prime cutoff

AP77 used an increasingly restrictive common progression of weights. The following replaces it by a density-one subset of the **already selected** CB45 band, with a non-effective slower cutoff. We need actual cohomological orders, not just nonzero rational period values.

Fix an odd prime p and the genuine AP48 class s_{k+1,p} for positive even k (retained k>=4). Its lattice H^1(Q_p,Z_p(k+1)) is torsion-free since H^0(Q_p,Q_p/Z_p(k+1))=0 (the cyclotomic character has an element acting by -1). Write j_p(k) for the p-divisibility order, infinity for zero.

### Specialization of a single actual Iwasawa class

Choose compatible primitive p^m-th roots zeta_m, K_m=Q_p(zeta_m), u_m=1+zeta_m. The units are norm-compatible for m>=2: the product of 1+xi over the p preimages xi of a fixed zeta is 1+zeta at odd p. Their Kummer classes define u in M_Iw=lim_m,cor H^1(K_m,Z_p(1)). Choose the group-ring convention via the induced-module realization with Galois action on the group-ring basis by left multiplication, so evaluation [g]->chi(g)^k is twist-k specialization. Equivalently invert evaluations for the inverse convention. Denote the specialization by u(k) in H^1(Q_p,Z_p(k+1)).

There is an exact Euler-factor identity

    (1-p^k) s_{k+1,p} = 2^k u(k).                               (82.1)

At modulus p^r compute the finite root trace at level m>r. On primitive roots of Z^{p^m}=-1 write Z=-zeta_m^a, a prime to p. Shapiro specialization gives the twisted corestriction of the Kummer class of 1+zeta_m with weight zeta_m^{a k} in the chosen torsion basis (then reduce to level r); the AP48 weight (Z^2)^k multiplies this by 2^k. On the nonprimitive labels a=p b, the lower root scheme at m-1 gives the same moment with tensor weight multiplied by p^k, since the lower root of unity introduces p in each of the k torsion factors in the upper basis. The Kummer class of the unit itself is simply reduced mod p^r, with no extra p. The label a=0 contributes zero for k>0. Norm compatibility of the full AP48 moment therefore makes the remaining part p^k s_{k+1,p} mod p^r. Pass to the inverse limit. This agrees with CB48's primitive-root identity. Both factors in (82.1) are units, so j_p(k) is precisely the order of u(k).

Here are the needed Iwasawa facts and their elementary justification. Inverse-limit Shapiro computes M_Iw as H^1 of the compact group-ring induced coefficient with twist 1: at finite levels induced/coinduced Shapiro identifies the projection with corestriction. Finite-coefficient cohomology is finite and continuous cohomology is computed by the compatible inverse limits (countable inverse systems of compact groups have zero lim^1). Likewise

    H^2_Iw(Q_p,Z_p(1)) = Z_p

with trivial cyclotomic action, by local Tate duality and the corestriction identity on invariants. Write Gamma_cyc=Delta times Gamma with |Delta|=p-1, Gamma=1+pZ_p. For a tame idempotent delta use the component M_delta over Lambda=Z_p[[T]], T=[gamma]-1 for a topological generator gamma of Gamma. Multiplication by T-t and evaluation at t in pZ_p give a short exact sequence of induced coefficients on the selected tame branch (split continuously as Z_p-modules), hence a specialization exact sequence. For t_k=chi(gamma)^k-1, k>0, the H^2 obstruction term killed by T-t_k vanishes: H^2 is either absent on that branch or is Z_p with T acting as zero, and t_k!=0. Thus

    M_delta/(T-t_k)M_delta ~= H^1(Q_p,Z_p(k+1))                 (82.2)

on the matching branch. The map is the weighted corestriction used in (82.1). Evaluation at T=0, allowing its H^2 obstruction term, in particular injects M_delta/T M_delta into a finite-rank local H^1 with the tame-twisted coefficient. Hence M_delta/(p,T) is finite. Compact topological Nakayama gives finite generation over Lambda: choose lifts of generators mod (p,T), iterate and use compactness. The iteration converges in the inverse-limit topology because on any fixed finite quotient (p,T)^N acts trivially for N large, by nilpotence modulo p of gamma-1 on the finite cyclic p-group quotients. No Iwasawa rank formula or main conjecture is needed.

### Non-torsion on every even branch; a fixed-prime vanishing-measure tail

Use the **ordinary-point comparison of AP43**, separate from the AP63 vertical comparison, only in its nonvanishing implication. AP43.1 and AP48 normalization identify vanishing of the rational bottom class with vanishing of the depleted polylogarithm at -1. By AP49 this value is the alternating-measure moment on Z_p^times with exponent -k-1. On a fixed even tame branch it is analytic in the p-adic weight, by integrating the corresponding power of the principal-unit part. It is not identically zero: at a negative even weight k=-m, m>=2 in the matching branch, AP49b's measure interpolation gives the nonzero number (1-2^m)(1-p^{m-1})B_m/m. Therefore infinitely many positive even integer k on each branch have nonzero actual class. This is also the analytic nonzero-anchor argument of CB48. We do not equate scalar valuations with the integral cohomological orders at arbitrary weights.

The corresponding u_delta is not Lambda-torsion: if nonzero f(T) annihilated it, then for all t_k except finitely many zeros of f in pZ_p the image would be zero by (82.2) and the torsion-free H^1. This contradicts the preceding nonvanishing. By finite generation there is a Lambda-linear functional l_delta:M_delta->Lambda such that F_delta(T)=l_delta(u_delta)!=0: choose a functional after passing to the fraction field, then clear the denominators on finitely many generators. No canonical Coleman map or independently bounded global norm is asserted.

If j_p(k)>=N, equations (82.1–2) imply

    F_delta(t_k)=0 mod p^N.                                    (82.3)

The functional descends under evaluation and preserves p^N-divisibility. Nonzero F_delta has finitely many zeros on pZ_p by Strassmann applied to F_delta(pX). Hence the Haar measure of {t:v_p(F_delta(t))>=N} tends to zero as N grows. On the fixed tame branch, p-adic weight parametrizes pZ_p by t_k via the topological generator and logarithm. Each finite congruence condition (82.3) is a union of residue classes modulo (p-1)p^e for some finite e, so its frequency on long intervals of integer even weights tends to the corresponding Haar fraction, uniformly in the initial endpoint. Summing over the finitely many even branches proves:

    For fixed odd p, the upper asymptotic fraction of positive even
    weights with j_p(k)>=N tends to zero as N tends to infinity.   (82.4)

This includes vanishing bottom classes. At p=2 use AP48a's j_2=0.

### Simultaneous selection and its exact scope

Use the single CB45 band [L,2L], L->infinity, L<=K_*=O((1+h)^(1/5)). For a fixed stage q>=2 let B_q->infinity (e.g. q+2). For each odd prime p<=B_q choose finite N_{p,q} by (82.4) so the union of excluded congruences (82.3), over those primes and even branches, has limiting fraction <1/(2q). Thus for all sufficiently large L the excluded fraction in [L,2L] is <=1/q. Choose strictly increasing unbounded thresholds L_q, also ensuring

    B_q log(2+B_q)<=log L_q,
    sum_{p<=B_q} N_{p,q} log p<=L_q.

Take the largest available q=q(L) with L>=L_q. Retain the even weights of that **same** band passing all its congruence tests. Then q(L)->infinity, B=B_{q(L)}->infinity, j_p(k)<N_{p,q(L)} for odd p<=B and every retained k, and the retained fraction in the CB45 band is 1-o(1). This is a simultaneous selection, not placewise different weights. It replaces AP77's sparse progression by negligible relative thinning within the selected band. It is non-effective as stated, since neither the functionals l_delta nor the cutoff thresholds have been effectively computed.

The late CP-055/CB47 estimate pays all noncyclotomic exceptional allowances. In its notation the remaining truncated cyclotomic mass J_{k,L,A} has contribution from p<=B at most sum N_{p,q(L)} log p<=L, since min(j_p(k),d'_p)<=j_p(k). Even the sum of this added raw contribution over all retained weights is O(K_*^2)=o(h). Alternatively, directly with AP69/AP77 and their hypotheses the controlled small-prime inverse mass per weight is bounded by

    O(k^2 B log(2+B)+k log(2+k)+sum_{p<=B} N_{p,q(L)} log p),

so the sum of that added bound is O(K_*^3 log(2+K_*)+K_*^2 log(2+K_*))=o(h). Charge the existing source factors and AP70 cyclic saturation separately. Do not infer summability of other CB45 per-weight bounds from this small-prime statement. The ordinary good-prime CB45 window bound is unchanged. CB46 now supplies the real rank for all even k>=4, removing the old conservative threshold.

This controls a growing prime set with negligible thinning **within the CB45 band**; the band itself may have vanishing relative size in the entire original cutoff. D retains the full-rank abundance check. All exceptional primes beyond B, large/zero bottom orders there and the larger-prime residual J_{k,L,A} remain open. No uniform positive-integer p-adic L-value theorem is asserted. The new inference beyond CB48's finite order congruences and nonzero anchors is (82.4) on the actual integral Iwasawa cohomology order, using the ordinary AP43 comparison only for non-torsion.

## AP83. The actual integral dual mixed coefficient realizes the marked annihilator

Fix the coefficient prime ell of AP70 and a finite local field K of characteristic zero, including the active field of AP78. Write T for the actual integral pure coefficient and T^D=Hom(T,Z_ell(1)). AP70 has the actual integral mixed extension

    0 -> T -> Tmix -> Z_ell^2 -> 0

with the two actual marked connecting classes, in the chosen integral normalization D_k(eta,x_K). Its Tate dual is the actual integral sequence

    0 -> Z_ell(1)^2 -> Tmix^D -> T^D -> 0.                      (83.1)

The modules are free, so dualization adds no denominators. Let P_K be the rational span of the two connecting classes in H^1(K,T[1/ell]). The connecting map H^1(K,T^D)->H^2(K,Z_ell(1)^2) is their pair of cup products, up to convention sign (Yoneda composition, or lift a cocycle using a module splitting of (83.1)). It retains both marked classes.

**Claim.** The AP78 local annihilator is exactly the image lattice of actual integral H^1(K,Tmix^D) under quotient and rationalization:

    im H^1(K,Tmix^D) = Lambda^D intersect P_K^perp.              (83.2)

Local Tate duality identifies H^2(K,Z_ell(1)) with Z_ell, torsion-free, by the compatible finite-coefficient invariants. A representative of a class in the right side therefore has zero integral pair of connecting maps: its rational pairings vanish, and their integral targets are torsion-free. A torsion ambiguity of a representative does not affect the maps for the same reason. Exactness of (83.1) gives an integral lift. Conversely any such lift has zero connecting maps. Thus (83.2) gives a genuine integral local dual coefficient realization with no extra AP78 lattice cost. Restrict to the indexed rank-one mixed image by its usual quotient of the dual lattice. The AP70 separate valuation correction and its dual index are unchanged; CB49 gives the exact local mixed inverse order rather than automatically a new budget.

Globally the exact obstruction to lifting a class in H^1(T^D) is the pair of global cup products in H^2(G_Q,Z_ell(1)^2) (or the corresponding finite-ramification site). Do not replace these by vanishing of just a selected local invariant, or infer integral global lifting merely from rational cup vanishing. This is a concrete global dual Selmer/extension problem on the actual coefficient. Retain AP70d/AP78's actual dual Hilbert quotient norm and its eta factor at infinity. Reciprocity still requires other-place pairings at fixed ell. CB50's new fixed-fiber varying-relation example reinforces the restriction: unmarked positivity, ranks or graded determinant norms cannot control the marked quotient. Abstract metric dualization just negates the existing log-covolume. No independent finite-real global dual family, degree lower bound or global cup-obstruction estimate follows. D retains that task; no AP4/RAG-P1 claim.

## Verification

AP82 uses AP43's ordinary-point nonvanishing comparison and AP48–49/CB48 finite-root moments and alternating measure, classical local Tate duality and Shapiro, with the needed Iwasawa finiteness/specialization argument given here. AP83 uses AP70/AP78 and exact integral representation cohomology sequences. CP-055's CB46–50 are cited as main inputs; the new CP-055 interval/cyclotomic scripts were not rerun here. No computation of syntomic/Iwasawa cohomology or independent review/kernel verification claimed. The argument for (82.4), not a finite enumeration of anchor weights, is the new abundance estimate.
