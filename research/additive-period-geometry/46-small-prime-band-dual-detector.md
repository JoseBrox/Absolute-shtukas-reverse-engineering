# AP77–78 — A simultaneous small-prime inverse budget and the marked dual lattice

C-010 / CP-C18. These estimates supplement CB45, AP69 and AP70; they do not prove an independent degree lower bound or close the entire exceptional-prime budget.

## AP77. Exact cyclotomic orders on a growing simultaneous subband

Use the actual unmodified bottom class s_{k+1,p} of AP48 with even k>=4, and j_p its order in the rational image of the integral local Tate H^1 line. At odd p the integral group is torsion-free: the tame action by -1 on twist k+1 is nontrivial mod p. Hence divisibility by p^r is detected by the reduction of this particular integral class, not by an artificial rational period basis.

**Lemma (p>=5).** For k congruent to -2 mod (p-1), j_p=0, without any restriction p>k+2.

Proof: restrict the mod-p moment to Q_p(zeta_p) as in AP48b. In a Tate trivialization the restriction is 2^k times the Kummer class of U=product_{a=1}^{p-1}(1+zeta_p^a)^{a^k}; the exponent a=0 does not contribute. The tame restriction is injective, although only nonzero restriction is needed here. Set pi=zeta_p-1. The normalized principal unit U 2^{-sum a^k} has the same Kummer class since the exponent sum is divisible by p. Mod pi^3 we may use the truncated formal variable X=pi-pi^2/2 (NOT the actual log of a root of unity). The truncated formal log of (1+exp(aX))/2 is aX/2+a^2 X^2/8. Since the sums of a^k and a^{k+1} vanish mod p and the sum of a^{k+2} is -1 mod p, the normalized product is

    1 - pi^2/8 mod pi^3.

Indeed p has pi-order p-1>=4, so discarded coefficients vanish at this precision. A pth power of a principal unit begins in filtration degree at least p, by binomial expansion; any root of a residue-one unit must itself have residue one in F_p. Thus the product is not a pth power. This proves nonzero reduction and j_p=0. This argument is the degree-two special case of the finite-root test of AP48b but does not require the coefficient weight bound of that proposition.

**Lemma (p=3).** For k>=4 with k=2 or 4 mod 6, j_3=1.

Proof: restriction mod 3 to Q_3(zeta_3) gives the product (1+zeta_3)(1+zeta_3^2)=1, since both nonzero residues have weight 1. Restriction is injective at degree 2, so j_3>=1. To test mod 9, restrict to K=Q_3(zeta_9), with pi=zeta_9-1 of ramification degree 6. This time restriction need not be injective, but a nonzero restriction still suffices. The Kummer product is U=product_{a=1}^8(1+zeta_9^a)^{a^k}, again up to the invertible factor 2^k on the Kummer class. The nonunits modulo 9 have zero exponent modulo 9; the unit exponents depend only on k mod 6. Reduce exponents modulo 9, which changes U only by ninth powers. In the exact Eisenstein quotient with polynomial

    Phi_9(1+pi) = pi^6+6pi^5+15pi^4+21pi^3+18pi^2+9pi+3,

the coefficients of U-1 in the basis 1,pi,...,pi^5 modulo 81 are respectively

    k=2 mod 6: (72,18,72,27,51,42);
    k=4 mod 6: (18,63,54,63,57,57).

These two certificates are finite integer polynomial computations, reproducible by check_c18.js. The valuation is exactly 10 in either case: the values 6 v_3(c_i)+i for nonzero coefficients have distinct residue classes modulo 6, their minimum is 10, and the precision 81 loses only terms of order >=24. A hypothetical ninth root has residue 1. Dividing by a suitable power of zeta_9, which generates U_1/U_2, places the root in U_2 without changing its ninth power. Cubing sends U_2 into U_6, and U_6 into U_12, by binomial expansion and v_pi(3)=6. This contradicts the exact order 10. Therefore the mod-9 class is nonzero and j_3=1. This is an actual cohomological order, independent of any use of a p-adic polylogarithm scalar. At 2 we use AP48a's exact j_2=0.

**Subband.** With the actual single CB45 band [L,2L], let B=max(5,floor(sqrt(log L))) for sufficiently large L, and

    m_B = lcm(6,{p-1: p prime, 5<=p<=B}).
    S_L = { k in [L,2L] : k = -2 mod m_B }.

This is one simultaneous selection for all primes, not independent weight choices. All selected weights are even, j_p=0 for p=2 and 5<=p<=B, and j_3=1. Since log m_B<=log 6+B log B=o(log L), its cardinality is at least L/m_B-1 and tends to infinity. In particular the CB42 real-rank threshold eventually holds throughout the subband. This need not preserve a positive fraction of the full retained rank, and any abundance hypothesis requiring that fraction must be reconsidered.

Apply AP69 on every active prime p<=B and k in S_L. Its actual normalized bottom has order nu_0=v_p(psi_0)+(k-2)v_p(2)-v_p(k!)+j_p before the AP54 saturation. We keep all these scalar factors and the saturation. With B_{p,k}, C^-_{p,k}, E, E', T and J_{p,k} as in AP69, one can bound B_{p,k} <= (k+1)^2 uniformly (for r>=k+2, 2^r-1>=(k+1)r, and the exponential outruns the linear term thereafter). Also C^- = O(k), the AP54 saturation allowance is O(1+log k) by its exact formula (or use its weaker sum bound), and J has fixed overhead only at 2 and 3. Equations (69.4–5) and the lower bound of AP69 give

    |b_{p,k}| << (k+1)^2+|v_p(u)|+|nu_0|+v_p(k(k-1))+A'_{p,k}+J_{p,k}.

This does not introduce a depth-dependent constant at the other primes. All scalar rational heights are O(k log(2+k)), by AP19–20's elementary Bernoulli height bound and the explicit formulas b_k=-4^k B_{k+2}/(2 k!(k+2)), r_k=2^{-k-1}-1, alpha=1/(b_k(1-r_k)), beta=1/(b_k(1+2r_k)), psi_0=alpha-beta, u=2^k alpha/k!. The sum of weighted absolute valuations of a nonzero rational is at most twice its logarithmic rational height. Factorials and k(k-1) satisfy the same budget. Thus the additional actual inverse budget on the controlled small primes, including their bad scalar normalizations, is

    sum_{p<=B active} |b_{p,k}| log p
      = O(k^2 B log(2+B)+k log(2+k)).

The constants are independent of contact depths (allow AP39's fixed degree constants at 2,3). Even summing this additional budget over at most K_* retained weights with K_*=O((1+h)^(1/5)) gives o(h), because B=O(sqrt(log K_*)) and the total is O(K_*^3 B log(2+B)+K_*^2 log(2+K_*)). AP70's additional cyclic saturation and the existing CB43 source comparison must be accounted for as before; no separate source denominator is canceled. The use of AP69/CB45 inherits their AP63 rational-period/GT24 hypotheses; the finite-root bottom nonvanishing tests themselves do not.

The ordinary good-normalization CB45 contribution stays controlled on this subband, since its window estimate was uniform for every weight in the original band. The residual primes B<p<=k+2, other bad normalization/source primes, and deep good primes with large or zero cyclotomic bottom remain unbounded in general. AP77 proves a growing simultaneous controlled exceptional-prime set and a quantitative subband estimate, not the full all-place inverse theorem.

## AP78. Exact dual of AP70's mixed local image and a reciprocity obstruction

Fix a coefficient prime ell and an active place p=ell in AP70, retaining its original rational coefficient V=T[1/ell], integral T, and the actual connecting plane P_p spanned by the images of eta and x_K (in the fixed AP70 notation). Let Lambda be the image of H^1(Q_p,T) in rational H^1. Use T^D=Hom(T,Z_p(1)) and let Lambda^D be its corresponding integral-image lattice. Integral local Tate duality gives a perfect pairing on the free lattices Lambda and Lambda^D: the duality of the two finite-cohomology complexes, with the invariant map in degree two, and the universal coefficient sequence show that the quotient by torsion of H^1(T^D) maps isomorphically to Hom(H^1(T),Z_p). In particular the rational local pairing identifies Lambda^D with the actual lattice dual of Lambda, not an assigned coordinate dual.

AP70.3–5 identify the full mixed local image L_mix with the image of Lambda in H^1(V)/P_p. Consequently its dual is exactly

    L_mix^vee = Lambda^D intersect P_p^perp.                         (78.1)

This follows by applying the perfect pairing to the quotient of a lattice by the saturated intersection with the rational plane. It uses both connecting classes, not just the selected direction. The reduced zero-valuation quotient L_quot is a sublattice of L_mix with index the AP70 cyclic saturation (70.5); dualizing reverses the inclusion and preserves that index. To restrict to the common indexed rank-one image, take the dual image onto that rational line, with its induced lattice, rather than treating every functional on the whole mixed cohomology as independently normalized. At the real place use the dual of the actual Hilbert quotient norm of AP70d (the norm of eta in its tensor factor becomes its inverse). Formula (78.1) identifies a concrete independent dual-target problem for D/main; it does not assert a global adelic dual family with lower-bounded degree.

A naive global dual construction has an additional reciprocity obstruction. At a *fixed* ell, for two global classes in H^1(Q,V_ell) and H^1(Q,V_ell^D) with finite ramification, the sum of local cup-product invariants is zero, by finite-coefficient Brauer reciprocity and passage to the p-adic limit after clearing denominators. Only finitely many places contribute (away from ell, the unramified pair has zero cup); the real invariant vanishes rationally. Thus a proposed globally defined dual class annihilating the marked plane and whose pairing with the specified global quotient class vanishes at every other place must pair trivially at ell as well. This does not forbid a dual construction retaining nonzero other-place pairings and their budgets. One cannot turn these fixed-ell identities into a product formula across varying coefficient primes. The real metric, active and inactive pairings, and the pure modification ideal must all remain in a proposed independent lower-bound argument. No slope lower bound follows merely from the dual-lattice identity. D/main retains that task.

## Verification

Run node research/additive-period-geometry/check_c18.js. Exact BigInt arithmetic in the ECMAScript isolate checked the two modulo-81 certificates, all even k from 4 through 160 in the two residue classes, finite power sums for primes 5 through 251, and the AP74 ideal-order iteration for h=1 through 12. These finite checks are not verification of local/global cohomology or comparison functors. Proofs above use the exact finite certificates only for two cases modulo 6 and the binomial/finite-root argument for arbitrary weights. Independent expert review and kernel verification pending.
