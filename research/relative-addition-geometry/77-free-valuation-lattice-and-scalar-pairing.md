# RA189 — Exact phase-sensitive free carrying, and a scalar reduction of A223

E-034 / CP-E25. Credit C33/AP167 (45892fb0af4d40c369c5df5b6158ea7b69f9680e): its falling-factorial inertia calculation gives a phase-independent bound on the ENTIRE off-coefficient H^1 restriction, including torsion and the actual root restriction. The bound is sublinear at each fixed weight on the original Tate residue set. The refinement here determines the free marked-evaluation lattice by a smaller finite computation and gives an explicit nontrivial phase example. It does not remove the free quotient complex or determine the original marked degree.

## 1. Exact free valuation lattice

Let p!=ell, R=Z_ell, K=Q_ell, and use the actual uncarried three-channel common-bottom coefficient U in J=Sym^k H(1), with k even. Write R_* for its original single root channel in this paragraph only. Use the actual tame coordinates

    tau(B)=B, tau(X_i)=X_i+s_i B,
    F(B)=p B, F(X_i)=X_i+f_i B

on H, with the final twist (1) on degree k. Here s_i=v_p(q_i)>0 and f_i is the actual residue-unit phase (up to the allowed changes by (p-1)R). The tame pro-ell inertia group and the arithmetic Frobenius quotient suffice for ell-primary cohomology in these Tate models. All twists in the following formulas retain the final twist.

For E=U, J (the full symmetric coefficient), or R_* let E_<k be the saturated sublattice of lower top-degree monomials, and P_E=E/E_<k its free top lattice. In these three cases (tau-1)E_K=(E_<k)_K by the directional derivative computation (or the falling-factorial basis). Define C_I(E)=E_<k/(tau-1)E. There is an actual exact sequence

    0 -> C_I(E) -> H^1(I,E) -> P_E -> 0.

The identification H^1(I,E)=E/(tau-1)E uses evaluation at tau. The Frobenius action on it is the one induced by F'=p^(-1)F, because F tau F^(-1)=tau^p, so evaluation of the conjugate cocycle modulo tau-1 introduces p^(-1). It is the identity on P_E, not multiplication by p. The connecting homomorphism for invariants is the finite matrix map

    d_E:P_E -> C_I(E)/(F'-1)C_I(E),
    t -> (F'-1)lift(t).

In particular define L_E=ker d_E. The Hochschild–Serre exact sequence (the procyclic unramified quotient has ell-cohomological dimension one) makes H^1(G_p,E)->H^1(I,E)^F onto. Its kernel is H^1 of that quotient with inertia-invariant coefficients, which is finite: the Frobenius eigenvalues on E^I are among strictly positive powers p^j, none equal to 1. Thus the rational valuation isomorphism identifies the **actual free integral-image lattice** of H^1(G_p,E) with L_E. This is an exact determination in terms of finite groups and integral linear maps. The formula includes all nontrivial f_i; it does not diagonalize F by a nonintegral basis change.

For U, AP167 gives the finite inertia group explicitly in its integral falling-factorial basis. For J choose an integral unimodular change of the three top labels so that the shear vector is (g,0,0), g a generator of (s_1,s_0,s_*). This changes the top basis for the calculation of J only; the original pure top subspace is retained with its actual inclusion. The falling factorial in the translated top variable, with ordinary powers of the other two top variables and B, gives the difference coefficient j g for a factor of translated degree j. Hence C_I(J) is a direct sum of R/(j g), with a summand for each target lower-degree monomial and j one more than its translated degree. In particular it is killed by ell^(v_ell(g)+floor(log_ell k)), and

    ell^(v_ell(g)+floor(log_ell k)) P_J  subset L_J subset P_J.

For the original endpoint depths (odd and dyadic Tate), g has ell-valuation v_ell(2), since the first and third half-depths are d and d+1. Therefore this bound for the full joint free valuation lattice is uniform in the contact depth, even with a nontrivial phase. It does not make the *pure* free lattice equally large.

Integral local Tate duality identifies the free quotient of H^1(G_p,E^D) with L_E^vee. The map on free evaluations J^D->U^D is the restriction of those functionals. With the actual pure top rational subspace P_U,K in P_J,K, its exact finite cokernel is the dual (as a finite R-module, via K/R) of

    (L_J intersect P_U,K) / L_U.                    (189.1)

Indeed L_J intersect P_U,K is primitive in L_J, so every integral functional on it extends to L_J. This proves the claimed exact lattice formula, rather than a bound on a chosen basis of functionals. The condition of fixing the entire original root H^1, not only its free evaluation, can also be retained without changing definitions: if G_E=H^1(G_p,E^D), put T_0=Tor(G_U) intersect ker(G_U->G_(R_*)). The precise obstruction group to prescribing all free evaluations AND the original root class is

    G_U / (image G_J + T_0).

The kernel of the map from G_U to the tuple of these prescribed data is exactly T_0 by local duality. Thus this group is a quotient of the full restriction cokernel of AP167, not a new uncharged enlargement. Formula (189.1) alone does not compute this stronger group or the two original global cup homotopies.

In particular AP167's full bound, on the original uncarried coefficient with actual phase, already yields economical carrying preserving the full root class also when its depth is highly divisible. We retain its actual finite cokernel and all of AKS34's quotient determinant, and do not claim a cheaper general full root-fixed group from (189.1). At a fixed weight the summed scalar cost is O_k(h/log(2+h)), and the length bound is O_k(h/log(2+h)); the proof and actual hypotheses are AP167's, not a new extrapolation from AT-1.

## 2. A closed formula at large coefficient primes with a unit phase

Suppose ell>k, ell divides p-1, and f_i is an ell-adic unit (a genuine residue unit phase with nonzero least ell-digit). This includes a single unit phase common to all channels; we do not choose independent unattainable phases. The full J has C_I(J)=0 by the preceding calculation (g is an ell-unit). Thus L_J=P_J.

For U, the common bottom is killed in C_I(U) because (s_1,s_0,s_*)=R. The channel with a_i=v_ell(s_i) has its lower top-degree blocks with bottom degree j=1,...,k-1, each modulo s_i. The falling-factorial basis is congruent to the original monomials modulo s_i, and all small integer factors j are units. In these coordinates the matrix A for F'-1 on the lower block is triangular with diagonal p^j-1 and first subdiagonal p^j (k-j) f_i, j=1,...,k-2. The connecting column of the top generator has first entry k f_i. Let b=v_ell(p-1)>0. All the diagonal entries have valuation b (ell>k), while the indicated subdiagonal entries are units. The minor using the first k-2 lower columns and last k-2 rows is a unit modulo ell, so the integral lower-block cokernel is cyclic of order ell^((k-1)b) (for k=2 the same conclusion follows from its single entry). Adding the top column gives a unit minor using that column and the first k-2 lower columns, by reduction modulo ell. Hence the class of the connecting column generates the cyclic cokernel. Modulo s_i it has order ell^min(a_i,(k-1)b). The blocks are independent. If the phase is an ell-power in the residue group one uses the general finite matrix formula; in particular a trivial ell-primary phase can be removed by an integral shift and gives zero connecting column.

On the unit-phase locus this proves

    L_U = direct_sum_i ell^min(a_i,(k-1)b) R,
    coker(free J^D -> free U^D) = direct_sum_i C_(ell^min(a_i,(k-1)b)).

This is exact for every depth under the stated large-coefficient-prime and phase hypotheses. For a concrete genuine family take p=11, ell=5, k=4, d=5^a (a>=1), and the primitive triples

    (A,B,C)=(32*11^d,23,32*11^d+23).

Their first cusp coordinate x=A/C has v_11(x)=d and normalized residue x/(11^d*16)=2 modulo 11. The other integers are >1 and gcd(A,23)=1. The true two lifted endpoints have normalized half-nome residues equal to that of the root endpoint, by the AP167/RA184 Tate product and endpoint expansions. Consequently the actual squared period residue is 4 modulo 11 in all three channels, of order 5. A consistent residue generator gives a unit f_i modulo 5. The shear vector is (2d,22d,2(d+1)). Therefore

    L_U=5^min(a,3) R^2 + R,
    free carrying cokernel = C_(5^min(a,3))^2.

This is a genuine free obstruction at a nonzero phase, unlike RA180's phase-trivial unbounded full-cohomology example. It requires the stated factor for all free evaluations (and hence for arbitrary root-fixed prescriptions), but saturates at 5^3 rather than growing with the depth forever. It is consistent with AP167's stronger full-cohomology bound. No uniform assertion of unscaled marked carrying with nontrivial phases is possible.

## 3. A223: reduce the prescribed pairing to an actual scalar compact-support primitive

Keep the original AT-1 fixed-fiber S, T and L=T^D, and the actual strict order-16 class x of A210/A223. CB101/AP163 have proved existence of the prescribed F6 lift; F7 (equivalently F8) remains equivalent to d even. The following reduction avoids needing a new higher primal cocycle (which A223 obstructs at T/128), though its scalar primitive still needs to be evaluated.

Let u be the actual e_3 in L(-1)/4. It is invariant, since the e_3 line transforms cyclotomically modulo four in the original global basis (A223). The specified y_low is u cup kappa_4(mu). The actual integral unit Kummer cocycle kappa(mu) lifts its finite reduction. Hence the integral coefficient boundary satisfies the cochain identity

    delta_4(y_low)=delta_4(u) cup kappa(mu),

by expanding d of the product with an integral lift of u. Here delta_4(u) is the degree-zero boundary in H^1(L(-1)), with representative (g*tilde u-tilde u)/4. No hypothetical global degree-one lift of y_low is used.

For an exact compact-support computation choose A210's actual strict representative z_x=2 beta modulo 32 and its actual local primitives v_w. Use the finite/infinite coefficient embeddings with T/32 mapping to T_disc=T_K/T by division by 32. The compact-support class x_c is represented by (z_x/32,(v_w/32)_w), with the usual shifted localization cone and the modified real term. Apply the boundary

    partial_4:H^1_c(G_S,T_disc)->H^2_c(G_S,T/4)

of multiplication by four on T_disc. It is explicitly computed by lifting z_x and v_w as COCHAINS modulo 128, dividing the global differential and each local discrepancy by 32, modulo 4. In particular this definition does not require the forbidden mod-128 cocycle. Compact-support Bockstein adjointness, equivalently the product differential in the shifted localization cone, gives up to the conventional sign

    <delta_4(y_low),x> = tr_c(y_low cup partial_4(x_c)).

Contract with u by the actual invariant map T/4->Z/4 (the twists cancel), to define gamma_c in H^2_c(G_S,Z/4). The desired pairing is then tr_c(kappa_4(mu) cup gamma_c), up to that sign, which does not affect its order-two value. These are actual finite cochain maps on the prescribed representatives.

There is a useful scalar simplification. The global component gamma of gamma_c is strict, by definition of compact support. Its class vanishes in H^2(G_S,Z/4): finite Poitou–Tate identifies the strict kernel with the dual of the locally trivial H^1(G_S,mu_4), and the latter is zero over Q for this S. Indeed Kummer classes unramified outside S have fourth-power valuations outside S; local triviality at all allowed finite places supplies the remaining fourth-power valuations, and the real condition supplies the positive sign, so the rational class is a fourth power. This uses the genuine S and modified real term, not local sufficiency for L/128.

Consequently there exists a global scalar 1-cochain omega modulo 4 with d omega=gamma. Write gamma_w for the contracted local degree-one discrepancy of the compact-support representative just described. Then gamma_w-omega_w is a scalar local 1-cocycle. The exact numerical task is now

    sum_{w in S} inv_w( kappa_4(mu)_w cup (gamma_w-omega_w) ).

Any global scalar primitive gives the same sum by reciprocity. The value is 0 or 1/2 in Q/Z by A223's known order-two boundary identity, and determines d parity with the prescribed identification. The scalar global 2-cocycle is explicit from the actual lower strict representative, its local primitives and the coefficient action modulo 128. If one computes through a finite quotient, the needed scalar primitive is a lift to the central extension by Z/4 defined by that scalar cocycle; the vanishing just proved is a genuine global solvability statement for this scalar embedding problem. It does not assert that a primitive factors through an arbitrary old radical overgroup.

This is a smaller **cochain target** than constructing both F9 stable-basis lifts, and avoids pretending that the strict higher primal lift exists. It is not an evaluation: we have not constructed omega or computed these local scalar invariants. The full CB102 maximal Kummer/class-group quotient was not executed, and the earlier fixed-radical tests do not decide this scalar embedding problem with its actual local decomposition maps. No new higher global cocycle, value of d, next b digit, or exact two-zero scalar is claimed. The first b digit zero remains proved. RA185's exact relative carrying groups are not this distinct pairing.

### Publication refresh: the more practical A41 target

Read the refreshed A41 checkpoint at e93e89a650b0df483140b80337602a7ab36eef81. A230–231 independently derive the invariant e_3 cup identity and an exact scalar exponent-eight central embedding problem on a quotient of order at most 512, with actual Artin arguments. Their subgroup of index sixteen leads to the explicit field Q(u,v,r), u^4=119/215, v^2=2u(1+u^2), r^2=96/215, and a complete narrow ray-class method including class-group torsion. This is a more concrete computational route than §3's general scalar mod-four compact-support primitive, which is an alternative contraction of the specified Bockstein, not a claim of superiority or independent computation of the bit. Credit also C33/AP168's distinct scalar degree-three nullhomotopy reduction. The next arithmetic priority is the actual A231 scalar Artin/ray calculation (or a proved complete smaller computation). PARI/GP, Sage and cypari2/libpari were not present in the working runtime when checked; no installation or ray-class computation was attempted, and no numerical local invariant is claimed.
