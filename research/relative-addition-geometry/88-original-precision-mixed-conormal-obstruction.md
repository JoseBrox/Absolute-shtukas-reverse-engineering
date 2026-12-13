# RA201–202 — Original-precision mixed-conormal obstruction and the surviving secondary path

E-038 / CP-E28, Main CP083 0de1eb34370c979fd11f9d58a76cc00c2c22576e. Start E27 65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030. Use actual AP171–172, AP176–177, AP181, RA195/197/199, C39/AP190–193 at 3a87dff68e9fc4bae46e994df17c5521a24142a9. This computes a genuine original-precision obstruction in the ordinary **closed thick component square** for the prescribed projected row, and an actual original-precision secondary path. It covers all four positive-bottom sectors. It does NOT identify the original absolute higher supported joint two-mark mapping spectrum with that square. The distinction from AP193's first scalar ambient-supported grade is explicit in RA202.

## 1. Actual ring and cohomological detector

Freeze the AP171 first-order parameter at the actual marked point (equivalently, the arguments below are relative to the p-flat coefficient base and work before freezing). Use the actual p=5,l=1,k=4 three endpoint rows separately. Let M=5^n, n=1,2, r^M=5, t=5^d u, v=d=1,5,2, b=r^v, a=eps u, c=b^M=5^v. Take the actual finite flat coefficient-splitting base B, including T_i^M=u_i^2 of AP171. In particular B is faithfully flat over the root DVR B_0=Z_5[r]/(r^M-5) (the base variation can be included). On AP177's actual b-chart, BEFORE adjoining the second-root torsor W, put
    R=B<V,V^-1,(1-bV)^-1>, f=V^M-a, U=1-bV,
    S=R/(f), E=R/(c), I=R/(f,c), T=R/(cf).
Completions are p-completions. This is RA199's exact closed component square, with all of c retained. The sequence 0->T->S⊕E->I->0 is exact: c is regular on S, f regular modulo c, and both are regular in R. All relative coefficients below are over the actual B; no equation between the unequal endpoint units is imposed.

Write K_{w,M}(Q)=RΓ_syn(Q,Z/M(w)) for the actual ordinary absolute syntomic complex of Q, and H_{w,M}(Q) for the following particular **natural detector complex**:
    H_{w,M}(Q) = (LΛ^w L_{Q/B}) tensor_Q^L (Q/M) [-w].
Here Q/M is the discrete quotient, not derived reduction. There is a natural map K_{w,M}(Q)->H_{w,M}(Q). First take the actual multiplicative syntomic-to-derived-Hodge comparison of Bhatt–Lurie, Remark 8.4.16, Construction 5.5.3, Notation 5.5.4 and Remark 5.5.7; then take the natural map of absolute cotangents to relative cotangents over B, and the map Q⊗^L_Z Z/M -> Q/M. All complexes can be p-completed before finite reduction. This is a projection for detecting nonvanishing, not an assertion that the discarded Tor groups are zero. On these actual complete intersections the relative cotangents are finite free two-term complexes, so the last base change is exactly termwise reduction in their divided-power/exterior presentations. We rechecked the relevant Bhatt–Lurie arXiv:2201.06120v1 HTML §§5.5,7.5–6,8.4 (PDF retrieval unavailable); the stated maps and weight-one identification are also the verified AP176/IR35 inputs.

For these rings the relative cotangent has the one ordinary variable V and the appropriate relation generators q_f, q_c:
    S: q_f -> M V^(M-1) dV,
    E: q_c -> 0,
    I: q_f,q_c -> M V^(M-1) dV,0.
These are the actual polynomial regular-relation presentations before reduction; the variable inverse is just localization. In the indicated detector at modulus M every differential is zero. In degree zero of H_{w,M}(I) there are independent divided-power monomials Γ^w(q_f,q_c) over I/M; in degree one there are Γ^(w-1)(q_f,q_c)dV. The maps from S and E are exactly the pure q_f and pure q_c terms, respectively. All powers below are divided powers, with the appropriate ordinary multiplication factors; for j<=4, j! is a 5-unit. We use both conormal directions, not only the ordinary differential or the reduced component. These conormal directions f,c are the row-support directions, not an identification with AHE's separate moduli D,Z.

### Actual finite Tate sections in this detector

On the universal finite flat p-complete ring Z_5[X]/(X^M-1) the Hodge image of [X]_M in H^0 of weight one is the relation generator q for X^M-1 (up to a fixed unit sign convention). Indeed the weight-one Kummer identification, BL Theorems 7.5.6 and 7.6.2/Proposition 7.6.1, sends the coefficient Bockstein of [X]_M to dX/X. The integral cotangent relation has differential M X^(M-1)dX; it is injective, so division by M in this p-flat model determines the finite relation coordinate exactly. Naturality, including the actual finite coefficient triangle, computes the image of any actual M-torsion section g by the polynomial conormal of g^M-1. This argument uses a universal p-flat ring BEFORE mapping into I; it does not divide a differential by M in I, which is not p-flat.

On S and I the actual split weight section of AP171 has bottom coordinate
    eta=V^4/T_i^2 in mu_M.
Since T_i^M=u_i² and a=eps u_i, its Mth power minus one has polynomial relation (V^M/a)^4-1. Consequently its Hodge image is exactly (4/a)q_f (common orientation sign). For any unit the Kummer class has Hodge image its dlog. Therefore on I the four genuine positive-bottom sectors
    alpha_j=C_j [eta]_M^j cup K_M(U),
    C_j=binom(4,j) 2^(4-j), 1<=j<=4,
of the actual fourth symmetric row have images in H^1(H_{j+1,M}(I)):
    -C_j j! (4/a)^j b/U · gamma_j(q_f) dV.                 (201.1)
The coefficient is a unit times b, because l=1 and 5 is prime to all the indicated integer factors. The binomial symmetric multiplication here is the actual split AP171 gauge product. The j=0 sector is the actual scalar top (2l)^4 K_M(U) and does extend to E, by the unit U on E. We have not replaced the full symmetric coefficient by weight one.

## RA201. Exact underlying original-precision obstruction for all ordinary exceptional companions

For each j let
    P_j=holim(K_{j+1,M}(S)->K_{j+1,M}(I)<-K_{j+1,M}(E)),
    F_j=fib(K_{j+1,M}(E)->K_{j+1,M}(I)).
The exact comparison triangle is F_j -> P_j -> K_{j+1,M}(S) -> F_j[1]. Thus the original obstruction to an arbitrary ordinary weight-(j+1) exceptional companion of the strict alpha_j is
    o_j=partial(alpha_j) in H^2(F_j).
Equivalently it is the image of the class of alpha_j|_I in the quotient of H^1(K_{j+1,M}(I)) by the actual image of H^1(K_{j+1,M}(E)). No assumption of ordinary higher-weight excision for T is used. Even the existence of this companion with a matching homotopy is a necessary condition for a lift on T with that given strict class.

The detector of the preceding section takes the projection onto gamma_j(q_f)dV in H^1(H_{j+1,M}(I)). It kills every restriction from E, so factors through this obstruction quotient. By (201.1) it gives precisely the coefficient in the actual I/M module. Its exact additive order is 5^e, with
    e=max(0,ceil((M min(v,n)-v)/M)).
Indeed I/M is free in the V-power basis over B/(5^min(v,n)); r^v has exact order r-valuation v until the indicated truncation, by faithful flatness over the root DVR. A unit does not change order. Thus the six original-precision detector orders are:
    M=5:  (5,1,5)
    M=25: (5,25,25)
in endpoint order (1,5,2), for EACH of j=1,2,3,4.

This is a nonzero obstruction for every ordinary exceptional companion in that projected coefficient in five of the six cases, BEFORE making any choice of one of the two marked nullhomotopies. At the two M=5 nonzero cases and the two M=25 full-order cases the obstruction o_j itself has exactly order M: its image has order M and the actual coefficient is killed by M. At the root M=25 it has order at least 5 and at most 25; the detector order is exactly 5, not a proof of the larger order. The zero case v=5,M=5 only says (201.1) vanishes there; no existence conclusion. For that endpoint the IR40–41 signed-trace tests remain binding. The assertion holds for both moving signs and over the actual split common coefficient; a simultaneous comparison on the original model preserving the prescribed split row would restrict to this test. Any comparison allowing different strict classes but the same integrated output needs a trace test, not this row-preserving criterion alone (RA204).

This is stronger in scope than RA197's first-bottom Hodge image of the integral Bockstein: it uses the finite class itself and allows ALL exceptional companions in its ordinary projected coefficient on the closed square. The independent q_c direction, and the derived mod-M-to-discrete projection, are explicit. It does not assert that every ambient supported map induces such a rowwise strict class. The exact support/degree of this ordinary comparison obstruction is H^2(F_j) on E over I, coefficient Z/M(j+1), on the actual full thick closed component square; after the scalar oriented Thom shift [-2] of IR36/AP125, when applicable, this is in degree four and the ambient twist has the extra Tate factor. We do not confuse this degree with AP193's scalar degree-one graph defect.

## RA202. Original-precision secondary path of RA199; all four actual weight sectors

Let s,h be RA199's exact multiplicative-order exponents for U on E. Thus h=(0,3,1) at both M=5 and25, s=n+h in the six cases. Put U_h=U^(5^h), an actual section of mu_M on E, and
    Q=(U^(M 5^h)-1)/c in R.
This is an integral polynomial: (199.1) proves divisibility coefficient by coefficient before taking the quotient. Its Hodge section coordinate on E is Q q_c, and on I the same coordinate, by the universal finite Tate-section calculation above. The polynomial Q is not the vanishing equation c and must not be discarded. On I define the actual degree-zero product
    z_j=C_j [eta]_M^j cup [U_h]_M, 1<=j<=4.
Its Hodge image is the mixed conormal monomial
    C_j j! (4/a)^j Q · gamma_j(q_f) q_c.                 (202.1)
This mixed divided-power term is in neither the pure S nor the pure E submodule. Hence it detects a class in
    H^0(K_{j+1,M}(I)) / (im H^0(K_{j+1,M}(S)) + im H^0(K_{j+1,M}(E))).
The connecting map into H^1(P_j) is injective on this quotient. This gives an actual secondary class with zero restrictions to BOTH components.

At j=1, this is precisely the reduction of RA199's specified enlarged-precision pair and its coefficient-boundary matching path. In fact write z_1=[A]_M [U_h]_M with A=eta^32. RA199's equality of classes is implemented by the multiplicative Bockstein homotopy. In a functorial flat cochain presentation a lift ztilde of the degree-zero product has d ztilde=M times the reduced Bockstein lift modulo M². Thus the path in the modulus-M² pullback between the two coefficient inclusions is represented by ztilde with the stated Kummer product identifications. Reduction modulo M sends both coefficient-included components to zero, with the canonical zero paths of red∘j_M, and sends the matching path to z_1. Equivalently this is the natural connecting identity from the multiplication-by-M coefficient triangle and the homotopy pullback. With the convention (199.2), the reduced element is the boundary of z_1, up to the common cone sign. This retains the specified matching path, not an arbitrary additional element of H^0(I). In particular the informal statement that the enlarged comparison reduces to zero must be qualified: its two restrictions reduce to zero but the joint pullback class can be nonzero. We correct E27 accordingly.

### Exact six-case orders

The r-order of Q on I/M is obtained directly from the actual binomial expansion (all five-adic coefficients retained). In the six cases the minimum of M(s-i)+v5^i is unique and is attained by one monomial of exponent 5^i. Since its V-power is a unit, reducing V^M=a cannot cancel that unique leading r-term. The exact r-orders of Q after division by c, in endpoint order, are
    M=5:  (0,0,2),
    M=25: (0,0,10).
All are below M min(v,n), so the coefficient in (202.1) is nonzero. Its order is
    M=5:  (5,5,5),
    M=25: (5,25,25).
The original-precision secondary classes in H^1(P_j) are nonzero at all six calibrations and all j=1,...,4, with these exact detector orders. Their actual order equals M when the displayed detector order is M; at root M=25 it is between 5 and25. In particular at j=1 even the cases where the prescribed strict component of RA199 was killed by its chosen clearing have a nonzero reduced matching path. This does not make their killed strict component nonzero or supply the missing original output.

### Why the first-bottom factor swap does not extend to the other sectors

On the actual I the coefficient Bockstein Leibniz rule gives
    beta_bar(z_j)
      = C_j [eta]_M^j K_M(U_h)
        + j C_j [eta]_M^(j-1) K_M(eta) [U_h]_M.
The first term is 5^h alpha_j|_I. For j=1 the negative of the second term is RA199's actual E companion (eta is an ambient unit, not necessarily a torsion section). For j>=2 this second term has mixed Hodge coordinate, up to a common unit sign,
    j C_j (j-1)! (4/a)^(j-1) (4/V) Q
                   · gamma_(j-1)(q_f) q_c dV.
It is nonzero at all six cases with the exact orders of (202.1). No class of K_{j+1,M}(E) has this mixed conormal coordinate in the detector. Consequently the specific Bockstein-swapped companion of RA199 cannot be extended to any of the other positive-bottom sectors at their original precision. The actual higher product z_j exists on I, but it does not give a new exceptional class on E. In particular one cannot use RA199 as a construction of the complete fourth symmetric row merely by taking powers. For j>=2 the enlarged-precision inclusion argument would first need an actual new exceptional input; no such input is supplied by the displayed identity.

## 3. Relation to the actual AP190 graph modification and to the simultaneous two-mark fiber

The closed component square used here is distinct from AP190's log modification branch square, as AP193 emphasizes. There is nevertheless a precise geometric interface, not an identification of their prismatic cochains. On the first chart of AP190, use coordinate s_0 and ring
    Y_1=R[s_0]/(c(s_0-f)),
    S_1=R[s_0]/(s_0-f), E_1=(R/c)[s_0],
    J_1=R[s_0]/(c,s_0-f) = R/c.
Their ring pullbacks along the Cartier cut s_0=0 are exactly T,S,E,I above, respectively. This is also a derived cut: s_0 is regular on all four rings, since f is regular modulo c and cf is regular on R (for Y_1, reduce a relation s_0 x=c(s_0-f)y mod s_0 and cancel cf, then s_0). Thus the graph correction J_1 of AP191 restricts to I, NOT to the reduced exceptional residue field. This describes the actual relationship of the two spaces. If keeping the inherited log generator s_0, the cut is strict in the prelog charts and its new relative conormal is common. On the explicit relative log cotangent presentations, its relation derivative is s_0 dlog s_0=0 on the cut. Accordingly the relation-square cofiber after the cut is I[1]: one can either cut the actual R[s_0]-linear relation complexes used in AP191 and add the common cut conormal, whose square is cartesian, or directly compute the non-common relation modules for (c(s_0-f)), (s_0-f), (c), (c,s_0-f). Their pullback has relation components c S and f E; the cokernel of T->c S⊕f E is the mismatch module I, using the same regularity. Retain the common W-root terms if added by actual flat monic base change. On this fixed relative log first derived Nygaard comparison, KY's first two conjugate stages of AP191 then give the comparison cofiber I in degree zero (with the stated common twists). This is a calculation on the closed **logged cut**; it is not the ambient-supported comparison or its Frobenius equalizer. AP193 itself uses graph J=R/c and the unchanged ordinary ambient R. In particular its scalar first-supported-grade cofiber J[-1] cannot simply be called the full weight-two component obstruction of RA201.

These observations give a typed necessary condition for a joint marked comparison. Use the actual two cup target shifts of AKS36 once those maps are supplied. Let an actual simultaneous marked mapping fiber with those maps, both original endpoint/source-ideal arrows and their chosen homotopies be given. If the proposed comparison admits the indicated forgetful restriction to the closed component diagram, followed by AP171's actual split projection with the prescribed strict row alpha_j, then functoriality of the comparison triangles sends its joint connecting class to o_j in H^2(F_j) (with the actual appropriate shift, or degree four in the stated scalar Thom convention). At five inputs o_j has the nonzero projection (201.1). No independent choice of the two marked homotopies can change that prescribed strict projection. Similarly any attempt to use RA199's reduced matching path as if it were the zero path must retain the secondary obstruction (202.1); its restrictions are zero but the actual joint pullback class is nonzero. These conclusions concern specified maps; they do not create an original joint comparison where none has been identified.

In particular we have NOT computed a value of AP193's canonical map into J/p^N for the original higher marked class: the required map from the actual weight-(j+1) syntomic component and its Gysin shift into that scalar first grade, with the actual two cup arrows, has not been supplied by AP190–193 or AKS36. Assigning the mixed-conormal coordinate in (202.1) directly to that unshifted scalar first-grade module would be a type error. The new closed-cut comparison and the actual higher Hodge detector give an explicit obstruction in their actual degree, support and coefficient, not that unsupported identification. A trace-specific comparison can have different strict residues; see RA204 for the independent signed-trace obstruction under its own hypotheses. An alternative coefficient must evade the exact restriction test, not just choose a different scalar path. The full actual two-mark mapping spectra, both original cup maps and their homotopies, and the actual two moduli conormal directions of AHE8/RA194 remain necessary. None of the derived overlap or positive finite-real charges is erased.

**Verification.** check_e28_mixed_conormals.js independently computes the actual inverse-nome units at precision 5^12, both signs, the reduced Q polynomial in the actual r,V power bases at all six inputs, and the coefficient orders for all four sectors. All 7860 binomial coefficient valuations and 7860 polynomial term checks, 48 sector cases and 28 scalar order checks passed in exact ECMAScript BigInt arithmetic. These check the ordinary relative Hodge formulas, not unprojected syntomic spectra or original marked nullhomotopies. The product and coefficient-boundary argument is a mathematical deduction on the verified BL/AP171/AP176 inputs. No gate passed.

## Publication refresh: C40/AP194–195 and the exact path stop rule

C40 independently obtained the specified-path reduction and, using the relative cotangent over the actual common ambient R rather than B, proves that H^1 of the reduced Hodge pullback is exactly its mixed conormal coordinate and that H^1 on T is zero. This excludes the specified RA199 Xi at M^2 on the full ordinary total Cartier quotient in all six inputs. Credit that stronger typed closed-square stop rule (AP194) and the uniform moving-index refinement AP195. RA201–202's four-sector calculation is complementary. RA205 further uses the over-B differential at M^2 before projecting to over-R to exclude arbitrary path changes with the two prescribed component classes fixed at three inputs. Neither square is the AP193 original ambient-supported scalar graph. No original full two-mark mapping spectra identified.
