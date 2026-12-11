# AKS22–23 — Exact pre-dlog phase obstruction and common three-channel Kummer coefficient on FL19

F0.7a / F0.5c-D, CP-074. Base CP-073 b57c608305040fe2c1dbb6f6c6b813cad05e537b. Complement [AKS18–21](86-global-kummer-root-stack-and-degree.md). We use the **actual** local Tate half-nomes of FL4 and all three FL19 channels, with the selected small cusp coordinates. This is not a claim that the actual higher theta/prismatic coefficient is an ordinary toric 1-motive on the global base. The residue prime p equals the coefficient prime in the local compression theorem; at other primes the rational Kummer space has different rank.

## AKS22. Exact global Kummer matching criterion and the actual six-place failure

Let S be a finite set of rational primes containing the coefficient prime ell. The actual free global Kummer class space unramified outside S is

    H^1(G_(Q,S),Q_ell(1)) = Q_ell^S

with independent basis kappa_ell(q), q∈S. This follows by the Kummer exact sequence on Spec Z[1/prod S] with Pic=0, inverse limit of finite Kummer sequences and rationalization. At a place q≠ell the rational local valuation identifies H^1(Q_q,Q_ell(1)) with Q_ell; at ell the two coordinates are valuation and principal-unit log (usual Kummer theory for Q_ell^×). Thus a prescribed tuple of local Kummer classes at the places of S is globally realizable if and only if its actual principal log at ell equals

    sum_(q∈S) v_q^specified log_ell(q),

using log_ell(ell)=0. The valuation vector fixes the global class uniquely. The criterion is rational and does not resolve integral torsion at other primes. For actual positive integral valuation vector it is equivalent to checking the principal log of the unique positive S-unit with those valuations. In particular this retains the unit phase rather than testing only a residue cotangent.

Apply to AT-1, S={2,3,5,7,17,43}, with cusp coordinates x=96/215 at 2,3; x=215/96 at 5,43; x=119/215 at 7,17. Put x_*=x, x_0=x^p, x_1=1-(1-x)^p. Write t_i for the actual Tate half-nome at x_i, so that q_i=t_i² is the local Tate parameter with the specified toric orientation (FL4; any quadratic splitting twist disappears in even symmetric weight). The nome identity is

    x_i=16 t_i f(t_i)^8,
    f(t)=prod_(j>=1) (1+t^(2j))/(1+t^(2j-1)).

Let d_(p,i)=v_p(t_i). On this actual fiber they are (1,6,2) at 2 and (1,p,2) at the five odd active primes, in the order *,0,1. For each i define the forced global valuation surrogate n_i=prod_(p∈S)p^(d_(p,i)). In particular n_*=153510 and n_1=23565320100; n_0 is specified by the exponent vector. Normalize the local principal log by s_p=p at odd p and s_2=4. The following orders are exact:

    p      v_p((log_p t_* - log_p n_*)/s_p),
           v_p((log_p t_0 - log_p n_0)/s_p),
           v_p((log_p t_1 - log_p n_1)/s_p)
    2      1,0,0
    3      1,0,3
    5      3,0,0
    7      0,0,1
    17     0,0,0
    43     0,0,0

All 18 mismatches are nonzero. For the squared periods q_i the differences are doubled, so the orders at 2 increase by one; rational nonmatching is unchanged. For each ell∈S and each channel there is therefore **no global S-unramified rational Kummer class** matching these actual local Tate periods at all six places. This is independent of FL19's stronger ordinary global elliptic representation obstruction and also distinct from AKS21's auxiliary support of the rational second endpoint. It explains why local-channel coupling cannot be replaced even by a single ordinary global Kummer period with the exact original valuations. It does not exclude global relative groupoids with local endpoints or an enlarged support at a stated price.

### Certification of the local arithmetic

The exact checker uses N=16 digits before log normalization. At each x_i, compute d=v_p(x_i/16)>0 and the p-unit u=(x_i/16)/p^d. The iteration z -> u f(p^d z)^(-8) on units is a contraction gaining at least d digits, by the integral power-series coefficients of f on pZ_p. Its unique fixed point gives t_i=p^d z. At modulus p^N truncate the product as soon as (2j-1)d>=N, which is exact on this quotient. The modular inversion iteration stabilizes within N+2 iterations. For unit logs, take the (p-1)st power and divide by p-1 at odd p, and at 2 remove the sign to land in 1+4Z_2. The log series truncated at 2N+2 is exact mod p^N: each later term has valuation at least j-v_p(j)>=N (at 2 there is an additional factor of 2 in the input valuation). Each divided term is computed modulo p^(N+v_p(j)) before division. Reducing the input unit modulo p^N preserves the log modulo p^N. Division by s_p leaves N-1 digits at odd p and N-2 at 2. Independently compute the unit exponent digit by digit in the cyclic principal unit group with generator 1+p (or 5 at 2); the normalized log of that generator is a unit. The two computations agree for all local and forced global units. Thus all orders listed here and in AKS23 are certified by nonzero residues, not floating p-adic estimates. The calculation uses FL4's classical nome formula at the selected Tate domains, not an assumed log-prismatic theorem.

## AKS23. Actual common-bottom local Kummer compression, exact saturation and retained root duals

Fix p=ell in S at a selected Tate chart and use the actual three local rank-two Tate extensions H_i=H_p(q_i), i=*,0,1, in the FL19 convention. Their common bottom is Z_p(1), and their top is Z_p. Form the **actual joint local 1-motive realization**

    0 -> Z_p(1) -> H -> Z_p^3 -> 0,

the pushout of the three H_i along their common bottom. It has Kummer connecting columns kappa_p(q_i); equivalently it is the p-adic realization of [Z³ -> G_m] with generators mapping to q_i over Q_p. This uses all the original endpoints, not the modified endpoint of AKS12. It is not a global elliptic 1-motive whose restrictions realize all original fibers.

Use the normalized free coordinates of H^1(Q_p,Z_p(1)) given by (valuation, log_p/s_p). At odd p there is no p-primary torsion in the unit group; at 2 the additional order-two sign is killed for all squared periods q_i. Hence the kernel of the actual connecting map on Z_p³ is precisely the kernel of the 2-by-3 matrix of free half-nome coordinates; multiplying all columns by 2 to get q_i does not change it. Denote the half-nome columns by c_*,c_0,c_1, and their signed minor vector by

    r=(det(c_0,c_1), -det(c_*,c_1), det(c_*,c_0)).

On AT-1 all three minors are nonzero and at least one is a unit at every p. Here is the exact finite calibration:

    p    valuations of signed minors (half-nome)   relation residues mod p^4
    2    (1,0,2)                                    (14,7,4)
    3    (0,1,0)                                    (55,21,22)
    5    (0,0,0)                                    (286,502,477)
    7    (0,0,0)                                    (1727,2169,1149)
    17   (0,0,0)                                    (47802,24708,16644)
    43   (0,0,0)                                    (2098716,1195682,593887)

The relation is primitive, its kernel rank is one, and the free connecting image of the actual squared periods has elementary exponents (0,0) at odd p, (1,1) at 2. This last assertion is about the free Kummer coordinates, not a claim about a higher symmetric cohomology lattice.

More generally work on any chart where two half-nome columns are a Z_p-basis and all three pairwise determinants are nonzero (the common bottom and the actual integral relation must exist; for the dyadic chart use squared periods to remove the sign). The primitive relation R_p=Z_p r⊂Z_p³ is the **integral** kernel of the connecting map. Its pullback extension splits, uniquely since H^0(Q_p,Z_p(1))=0. Thus H has a canonical invariant lift of R_p and the quotient

    H' = H/R_p

is an actual free rank-three Galois representation with common bottom Z_p(1) and top Z_p². Every original rank-two channel maps to H' injectively since its top column is nonzero. This is an integral compression, not the assertion that these three representations are pairwise isomorphic.

At even k>=2 take the actual FL19 raw coupled primal coefficient

    U_p=Sym^k H_*(1) ⨿_(Z_p(k+1)) Sym^k H_0(1)
                                  ⨿_(Z_p(k+1)) Sym^k H_1(1).

It is free of rank 3k+1 and maps canonically, through the actual channel morphisms and their common bottom, to W=Sym^k H'(1). Its kernel is exactly

    K = R_p⊗Z_p(k),

where R_p has trivial Galois action. In particular the kernel has rank one, is primitive, and is not an independent arbitrary scalar: its generator is the unique invariant lift of the actual Kummer relation multiplied by k-1 copies of the common bottom and the common twist. The image has rank 3k; the free cokernel rank is (k-1)(k-2)/2.

For the proof choose a unimodular pair of half-nome columns as a top basis. Let X,Y be any lifts of those two original channel generators to H'. After changing the third lift by a multiple of the common bottom, it is exactly aX+bY, with a,b nonzero integral coefficients obtained from the two remaining minors divided by the unit minor. These choices do not change any original channel or its image lattice (they are changes of triangular basis in the actual representations). Write b0 for the bottom basis. In the underlying free module W, decompose by top degree j using this chosen basis. At j=0 the common bottom maps identically; at j=1 the three top vectors map onto a rank-two space with the single primitive relation; at j>=2 the three vectors

    X^j, Y^j, (aX+bY)^j

in Sym^j(top) are linearly independent, as at least one mixed coefficient is nonzero. Multiplying by b0^(k-j) preserves this computation. In degree one the bottom-adjusted relation is exactly the invariant lift from H, so it has the stated Galois twist. The decomposition is a lattice-coordinate proof, not a splitting of the Galois filtration.

This gives the **exact integral image saturation** in W. At each j>=2 the torsion in the cokernel is a single cyclic factor with exponent

    g_j = min_(1<=i<j)(v_p binom(j,i) + i v_p(a)+(j-i)v_p(b)).

The other two pivots are units (the pure powers) and the remaining j-2 quotient directions are free. Let m=min(v_p(a),v_p(b)), D=abs(v_p(a)-v_p(b)). Then

    g_j = j m + D + v_p(j)        if D>0,
    g_j = j m + 1_(j is a positive power of p)    if D=0.

For D>0 factor p^(jm) and use binom(j,i)=(j/i)binom(j-1,i-1); iD-v_p(i)>=D with equality at i=1, taking i to count the coefficient with larger valuation. For D=0 the gcd of the interior binomial coefficients has p-order one exactly when j is a p-power: Lucas' digit rule gives a nonzero interior coefficient mod p unless j is a p-power; if j=p^t, the coefficient at i=p^(t-1) has order one by the factorial formula. This proves the claimed all-weight expression and the total saturation length sum_(j=2)^k g_j. In addition the individual channel corresponding to the third top vector has saturated-image index exponent m k(k+1)/2 in its own rational symmetric subspace (pure powers of a primitive top vector after extracting p^m); this individual index is not to be added again to the joint saturation.

For the actual fiber, choose the root/second-lift pair at 2 and the two lifts at the odd primes. The third top coefficient valuations (unordered) and weight-four joint saturation exponents are

    p    (v_p(a),v_p(b))    (g_2,g_3,g_4)     total
    2    (1,2)              (4,4,7)           15
    3    (0,1)              (1,2,1)           4
    5    (0,0)              (0,0,0)           0
    7    (0,0)              (0,0,0)           0
    17   (0,0)              (0,0,0)           0
    43   (0,0)              (0,0,0)           0

At 2 the first lifted individual channel has index exponent 10 at weight four; all other individual channels are primitive in their rational symmetric subspaces. This is a precise actual common-bottom coefficient comparison: at weight four the ranks are 13 -> 15, with image rank 12 and free cokernel rank 3 at each of the indicated p=ell. The finite index is not discarded when using a saturated image. The matrices are not claimed to be the original integral higher prismatic gauge lattices.

### The lost cohomological line and the original marks

Rationalize over Q_p. All the graded pieces of U_p, W, their image V=U_p/K, and the cokernel of V in W have strictly positive Tate twists (the common twist (1) is included). Hence these representations have no invariants. The kernel K has twist k>=2, so H^0(K)=H^2(K)=0 and dim H^1(K)=1 by local Tate duality and the local Euler characteristic. The two short exact sequences for U_p->V and V->W imply

    ker(H^1(Q_p,U_p) -> H^1(Q_p,W)) = image H^1(Q_p,K),

and this image has dimension one (the H^0(V) and H^0(W/V) terms vanish). Thus forgetting the joint relation has a real arithmetic cohomology consequence even after rationalization; it is not a harmless quotient of torsion.

For every original channel T_i=Sym^k H_i(1), its rational inclusion in W has cokernel filtered by positive Tate twists, so H^1(Q_p,T_i)->H^1(Q_p,W) is injective. By perfect local duality, the dual map from H^1(Q_p,W^D) onto H^1(Q_p,T_i^D) is surjective (D denotes the Tate dual). Moreover its image in H^1(Q_p,U_p^D) is exactly the annihilator of the one lost H^1(K) line, again by perfect local duality and the computed kernel. This is an exact codimension-one restriction on the coupled local dual, not a claim that all simultaneous marked cup conditions can still be met.

On FL19's arithmetic homotopy pullback at a fixed coefficient ell∈S, one can therefore replace the local module D_ell=U_ell^D by W^D at its matching place only, retaining the actual map onto the original root local dual on H^1 and leaving the other places unchanged. The rational projection onto the original global H^1 is still surjective (the local projections are surjective on H^1 and the defining cochain homotopy pullback realizes their matching). For the image in the original coupled arithmetic complex one must retain the additional annihilator condition and all actual connecting data; no claim that the prescribed two cups and primitive residual satisfy it. In particular CB51's global mixed reciprocity obstruction is not bypassed by this local compression. The original root cohomology survives locally and rationally, but an independent same-object degree and the global two-zero scalar do not follow. At p≠ell rational Kummer classes have only their valuation direction; the rank-two local compression calculation above is not applicable there. Never infer the marked 2-adic Frobenius bit at 3 from these p=3 computations.

The next genuine coefficient test is to compute the restrictions of the two actual marked cup classes to the canonical K-line and to compare the saturated mixed-monomial directions of W with the actual supported higher theta/Nygaard gauge on **both unmodified** endpoints. A genuinely nonabelian relative comparison must retain the Kummer phases and this connecting line, not merely its torsion dlog image (AKS16). The precise local coefficient compression and exact saturation are useful for that test, but do not constitute the required original supported comparison, global degree, or proof of AP4/GP/RAG-P1/ULS-P1.

Verification: CP-074's exact checker [check_kummer_base.js](../../computations/CP074/check_kummer_base.js) computes all local and global unit residues, minor valuations and relation digits, with independent finite exponent replay, and the exact symmetric content for 2<=j<=64. The universal coefficient claims follow from the written algebra, Kummer theory, the FL4 nome input and local Tate duality. No computation of the actual elliptic higher cohomology, its cup values on K, prismatic gauge, global CB95 primal class, or concentrated prime tail is claimed.
