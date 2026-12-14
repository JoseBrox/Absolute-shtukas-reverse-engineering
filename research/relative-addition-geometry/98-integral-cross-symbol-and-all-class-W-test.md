# RA223–225 — Integral cross-symbol boundary, integral lift of the first-bottom transgression, and the all-class inverse-root primitive test

E-045 / F0.5c-E, derived F0.7b. Initial main CP092 bc3ed8065ee2aae44a5e3664b91531a2868f2654; starting E34 c7d3def6f72ad8063e55ad51dcda2bdc1304550f. Scope issue #11 comment 7695662002. C46 f0fb16812127062be6dc3da25ae22654be44e1cb; refreshed C47 b9505383371326e6b693a1ace4cce00bb7022a52, AP215–217 read in full. Direct inputs CP091-M, CP092-M, E33/RA218–219, E34/RA220–222, AP203, AP199 and C46/AP212–214. This note gives an exact integral weight-two symbol calculation on the actual animated overlap, an actual integral lift of the entire first-bottom smaller-coefficient cup (including its absolute component), and a necessary and sufficient reformulation of the outstanding absolute coefficient Bockstein in terms of torsion of genuine integral syntomic H^1. A separate new inverse-W test treats all degree-zero classes at the smaller coefficient, not just the previously excluded weight-one products. Neither decides the true larger-coefficient cup or constructs the original two independently prescribed marked homotopies.

## 1. RA223 — The integral cross-symbol has exact order five at v=1,2

### Chart and conventions

Use the actual marked-value specialization of one channel at p=5, and in particular AP199's surviving low-contact inverse factor, with its own V,Z,W and index ell=1. Put

    M=5^n, r^M=5, v=d ell, a=eps u^ell, V^M=a,
    Z=r^v V, U=1-Z, W^M=U.

Here d=1,2,5 on the actual three channels, and the unit radicands over Z_5 are kept separately. B is the actual finite free p-flat monic coefficient-splitting base (including T_M with T_M^M=u^2 on this channel); D=B[V]/(V^M-a) with the actual p-completion. The inverse factor's W is distinct from the original high-coordinate W_hi. As in CP091-M take

    1<=N2<N1<n, L_i=5^Ni, G=M/L2, h=M/L1>=5,
    k=G/h=L1/L2=5^s, 1<=v<=L2, ell prime to 5.

Thus Gv<=M, (G-1)v<M, and both G and h are divisible by 5. On A=B[Y]/(Y^L2-a), D=A[V]/(V^G-Y), C_G=A[Z]/(Z^G-r^(vG)Y), use the actual animated overlap R=K_G=D tensor^L_(C_G) D. In particular keep its higher Tor, not an ordinary replacement. Its ordinary intermediate root algebra D[T]/(T^G-1) maps to R, where T=V'/V. Its actual pi_0 is

    R_0 = D[T]/(T^G-1, Z(T-1)).

Let S_w denote the integral absolute syntomic complex of the indicated actual animated affine, p-complete, and S_{w,m}=S_w tensor^L Z/m. Write K(z) in H^1(S_1) for the integral weight-one class of a unit z, K_m(z) for its finite reduction, and [t]_m in H^0(S_{1,m}) for a specified m-torsion section from an actual ordinary unit-root chart. These operations are the ones of Bhatt–Lurie (BL), Absolute Prismatic Cohomology, [arXiv:2201.06120v1](https://arxiv.org/html/2201.06120v1), Notation 7.2.7–10, Theorem 7.5.6, Theorem 7.6.2, Proposition 8.4.14 and Remark 8.4.16, including naturality of the integral coefficient boundary. In particular the weight-one H^1 class of a unit of an animated ring depends only on its component in (pi_0 R)^times: use the actual map from the animated unit space to the degree-zero cohomology of its associated étale G_m complex, shifted by [-1]. This statement is about the integral unit classes, not the higher null paths. For the torsion section pulled back from an ordinary chart, its integral coefficient boundary is the integral unit class, up to the fixed common orientation.

Consider the integral class of weight two
    Y_cross=K(T) cup K(U) in H^2(S_2(R)).
This is NOT the phase cup P_{1,k}, which has degree one and finite coefficients.

### Integral Steinberg identity on the animated chart

We justify the Steinberg-symbol calculation on the actual H^2, rather than implicitly replace the animated overlap by its ordinary truncation or assume a comparison of all syntomic groups with Milnor K-theory.

First prove the integral Steinberg identity on the universal regular scheme X=Spec Z_5[t,t^-1,(1-t)^-1]. This scheme is regular and flat over Z, hence p-torsion-free and F-smooth. Bhatt–Mathew, [Syntomic complexes and p-adic étale Tate twists](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/syntomic-complexes-and-padic-etale-tate-twists/5CEB0663B118E5CB3C2F16BD9C17CFB0), Theorem 1.8 (also Proposition 5.2 at mod p) gives a fiber in cohomological degrees >=3 for the weight-two finite étale comparison with the generic open. Taking global sections preserves this lower bound, so H^2 of each finite syntomic coefficient injects into H^2 on X[1/5]. The theorem concerns the syntomic sheaf on the scheme (not an unsupported generic-injectivity assertion on the singular formal overlap). Its integral comparison likewise has fiber in degrees >=3 by inverse limit. Use BL 8.4.1–3 for the actual scheme/formal comparison, and the established identification of the syntomic complexes on these ordinary regular schemes.

The generic cup K_m(t) cup K_m(1-t) is zero for every m=5^b: on the finite étale root cover y^m=t one has norm(1-y)=1-t; the projection formula and K_m(t)|_cover=0 prove the identity. The generic integral cup is zero as well. Indeed H^1 of the generic weight-two finite coefficient is finite (Hochschild–Serre over Q_5, local finite Galois cohomology of the finite module, and the rank-two geometric H^1 of the punctured affine line). The inverse system is Mittag–Leffler, so there is no intervening lim^1 term in integral degree two. By the integral comparison injection, K(t) cup K(1-t)=0 on X. Naturality to the formal syntomic complex and then to an animated affine gives the actual integral Steinberg identity for any unit t with 1-t also a unit in pi_0. Such a unit and invertibility of 1-t give a map from the localized polynomial ring to the animated affine, by the universal property of the polynomial ring and localization. Thus the biadditive integral unit cup on R induces a group homomorphism

    K_2^M(R_0) -> H^2(S_2(R)),  {a,b} -> K(a) cup K(b),

where K_2^M uses the tensor presentation modulo Steinberg relations. We do not invoke a map of algebras R_0 -> R, nor identify the target with K_2^M. Only this specific symbol map is used. It is also valid after the finite étale extension of scalars below.

### Dennis–Stein calculation with an actual integral bound

R_0 is finite over Z_5 and semilocal (after all prescribed finite free monic unit-splitting extensions). Its residue fields may have only five elements. Make a common unramified quadratic extension O=W(F_25) of Z_5 and base change R by it. The resulting ordinary pi_0 is again semilocal and all its residue fields have at least 25 elements. This is a 5-fold stable ring: for five unimodular pairs, the residues of the candidate second argument avoiding the at most five forbidden values can be chosen independently, and CRT gives a common choice. Use the classical presentation theorem of van der Kallen–Maazen–Stienstra and Dennis–Stein identities, in Matthew Morrow, [K2 of localisations of local rings](https://arxiv.org/html/1205.0860v1), Remark 3.3, Theorem 3.7 and section 3.3. We can therefore compute the ordinary Milnor symbol in ordinary K_2 with the genuine Dennis–Stein symbols, then apply the symbol map just proved. No conjectural higher-weight generation statement is used.

Set x=T-1 and b=-Z in the ordinary pi_0 ring after this extension. Then xb=0 and 5x=0, since r^v x=0 and M>=v. In additive K_2 notation the Dennis–Stein identities give, for xy=0 and 1+y a unit,
    <x,1+y> = <x,1>+<x,y> = <x,y>,
and the expression with a unit in the second slot is {1+x,1+y}. Thus {T,U}=<x,-Z>. On the annihilator of b, the pairing <-,b> is additive in its first slot: apply antisymmetry and the additive relation in the second slot, whose extra product term vanishes. Hence

    5 {T,U} = <5x,-Z> = 0.                              (223.1)

More specifically the multiplicative relation in the second slot, with Z=r^v V and x r^v=0, gives

    {T,U}=<-xV,r^v>=v <-xV r^(v-1),r>.                 (223.2)

The equality follows by expanding the second power repeatedly; each summand is the same symbol. The new first slot is also killed by 5 and annihilates r. It follows by the same additivity that the last symbol is killed by 5. Thus {T,U}=0 if 5 divides v. These calculations are valid on the ordinary quotient of the actual animated chart (including its actual monic roots); the symbol map carries the identities to the integral syntomic target. Return from the common unramified extension by actual fpqc descent: it is a Galois finite étale cover of degree 2, the full syntomic complex is p-complete, and invariants under this group are exact because 2 is a 5-unit. In particular its restriction on cohomology is injective. This is descent along this specific prime-to-five cover, not division by a wild trace or an assumed syntomic K-theory transfer. We obtain 5Y_cross=0 on the original R, and Y_cross=0 if 5 divides v.

For the converse retain the actual absolute-over-Z_5 diagonal Hodge complex of CP091-M/RA222. Its split first-factor summands include C_r=[D q_r -> D dr], derivative M r^(M-1), and C_V=[D q_V -> D dlog V], derivative M. The actual relative cotangent E_G has q_R in degree -2, q_T,q_Z in degree -1, omega in degree 0, with d q_R=Z^G q_T-G Z^(G-1) q_Z, d(q_T,q_Z)=(G,Z) omega. This is the genuine transitivity cone, not the cotangent of the diagonal scheme alone. The actual dlog(T) has image omega, and
    dlog(U)=-(Z dlog V + v r^(v-1) V dr)/U.
Project the integral weight-two Hodge comparison to (C_r tensor E_G)[-2]. In degree two the coordinate dr omega has cohomology exactly
    D/(M r^(M-1),G,Z)=D/Z.
The equality uses the low-contact inequalities, not a division by the residue-field characteristic. The integral cross cup projects there, up to exterior sign, to v r^(v-1)V/U. At 5∤v this is nonzero and of exact scalar order five, since D is finite free over the root DVR and 5 lies in (r^v). This is an integral Hodge calculation: in degree two there is only the indicated form coordinate, whose incoming boundary ideal is the displayed ideal. It proves

    ord(Y_cross) = 5 for 5∤v,
    Y_cross = 0 for 5|v.                              (223.3)

In particular at the actual inverse contacts 1 and 2 the order is exactly five, while at contact 5 this *integral symbol* is zero. This last assertion is not a vanishing assertion about the finite phase cup. Independently the same lower-order detector survives on the ordinary specialization S of C47/AP215: at x=y=0 map its ordinary differentials to (F_5[r]/r^v) dr plus (F_5[r]/r^v) dx, setting dy=0. All the defining derivatives vanish under this map. The two-form coefficient of the cup is a unit times v r^(v-1). This shows that the integral symbol calculation is not an artifact of an exotic higher homotopy generator, while the actual group and coefficient-lift statements above and below remain on R.

## 2. RA224 — Actual integral lift of the first-bottom cup and the exact remaining torsion-saturation problem

Let C_1=4(2ell)^3, a 5-unit. The true first-bottom phase at the smaller coefficient is precisely CP091-M's

    P = P_{1,k}=C_1[T^(4h)]_k cup K_k(U) in H^1(S_{2,k}(R)).

At the *primitive root coefficient* G consider the actual class
    Q=4 C_1 [T]_G cup K_G(U) in H^1(S_{2,G}(R)),
where the subscript of K_G(U) here means the coefficient modulus G, not the algebra R. Its integral coefficient boundary beta_int,G is
    beta_int,G(Q)=4 C_1 Y_cross
by the coefficient product identity (the unit factor K(U) is integral). The actual reduction from G to k maps the torsion section [T]_G to [T^h]_k, so red_{G,k}(Q)=P. For the integral boundary of this reduction, the map between the multiplication triangles has multiplier G/k=h on the left integral copy, identity on the middle integral copy. Thus

    beta_int,k(P)=h * 4 C_1 Y_cross=0,                 (224.1)

since 5 divides h. This is a calculation of the **full actual integral Bockstein**, not just its selected Hodge coordinate. At 5∤v the primitive Q itself does not lift integrally (its integral boundary has order five), while its actual quotient-phase reduction P does. At 5|v the primitive integral boundary is already zero. This distinction between primitive and quotient coefficient is essential.

By exactness there is an actual integral class Pi in H^1(S_2(R)) reducing to P. One can give another exact construction: choose an actual S in H^1(S_{2,5}(R)) whose integral coefficient boundary is 4 C_1 Y_cross, using (223.1). Then Q-i_{5,G}S has zero integral boundary and hence lifts integrally. Its reduction to k is P, since the composition of coefficient inclusion 5->G with reduction G->k is the zero coefficient map (G/5 is a multiple of k). This argument does not choose a Hodge or Nygaard vector and assert it is syntomic. The lift exists in the actual weight-two complex by the cohomology sequence. It is nonzero; its finite reduction has the CP091-M5 and RA222 absolute coordinates (and, independently, C47/AP215's ordinary absolute detector). In particular at the actual depth-two inverse factor, it realizes the full missing absolute *degree-one* component, not only the relative one. No existence of a lower-coefficient H^0 class mapping to it has been inferred.

The exact coefficient problem can now be isolated in a single genuine integral group. Let
    F=fib(S_2(R)->S_2(D)),
    A_int=H^1(F),
using the actual diagonal restriction. The first-factor inclusion is a section on cochains. Hence this is a split fiber and the inclusion identifies A_int with the kernel on H^1. The finite reductions of this split fiber compute the corresponding finite kernels (not an unproved assertion about general homotopy fibers). The phase P restricts to zero on the diagonal. Subtracting the pullback of Pi's diagonal restriction leaves the finite reduction P unchanged and puts Pi in A_int. Denote the resulting integral class also by Pi. It is vertical on the actual generic comparison (R[1/5] is the diagonal D[1/5]); no conclusion that its integral order is bounded, or that it is rationally torsion, is taken from this generic restriction.

In the actual coefficient sequence 0->Z/k->Z/L1->Z/L2->0 the inclusion is multiplication by L2 on representatives. Therefore the true larger coefficient cup P_L1, in the split finite diagonal fiber, equals

    P_L1 = red_L1(L2 Pi).

Here equality also holds after forgetting that split fiber; no assumed equivalence with the original independently marked fiber. Since L1=k L2, exactness for multiplication by L1 gives the following **equivalence for all genuine higher-weight corrections**:

    P_L1=0  iff  L2 Pi in L1 A_int
            iff  Pi in k A_int + A_int[L2].            (224.2)

The second equality is elementary: L2 Pi=L1 a is equivalent to Pi-k a annihilated by L2. The coset Pi+k A_int is independent of the chosen integral lift (kernel of red_k on H^1 equals k A_int). Equivalently, on the finite diagonal fiber the complete image of the coefficient connecting map from H^0(F tensor^L Z/L2) in H^1(F tensor^L Z/k) is exactly the reductions of A_int[L2]. This follows from the natural square of multiplication triangles: first take the *integral* boundary for L2, then reduce modulo k. The integral boundary maps onto A_int[L2] by exactness. Thus the missing H^0 Bockstein is exactly a torsion-saturation question on the single actual weight-two integral vertical group. This equivalence is not a computation of that group or a new estimate of its torsion.

In particular it remains to determine whether the actual coset Pi+k A_int contains L2-torsion. Proving that it does not would prove P_L1 nonzero; proving that it does would give a genuine lower-coefficient H^0 Bockstein class by the same exact sequence. Unlike the weight-one-family quotient obstruction of E34, this tests the *whole* H^0 in weight two. We have established the integral lift, not that it is torsion of the required order. Nor do we prove a lift of the specified relative path from the strict precision map K_G->K_h, which is not the diagonal retraction.

There are genuine restriction divisibility constraints on this lift. On the actual inverse-root cover R_W=R tensor_D D_W (D_W=D[W]/(W^M-U)), the true smaller cup P is null with the specified W^(M/k) Kummer path. On K_h it is null by the identity of the quotient torsion section. Thus the corresponding restrictions of Pi belong to k H^1 of the respective integral syntomic complexes. This is actual divisibility by the coefficient sequence, not a new chosen lift of the prescribed two-restriction homotopies. C47/AP216 constructs the genuine smaller-coefficient supported class in the total fiber of these two maps on the base-changed original high ambient. Our integral lift in the split diagonal fiber does not yet lift AP216's two prescribed paths. We analyze a new necessary restriction on the inverse-W path below.

## 3. RA225 — All-class W primitive obstruction and the remaining large-coefficient invariant

This part works in every sector j=1,2,3,4, on the actual low-contact chart above. It is an obstruction on the *specified smaller-coefficient W-deck component* for all actual degree-zero classes on the W-covered overlap, not just the excluded product subgroup of E34/CP092-M. Its consequences at L1 are explicitly necessary conditions only.

### Exact cycle ideal in the actual diagonal W-cover detector

Adjoin the actual inverse factor's W root by the genuine finite flat monic extension of D. At the new diagonal the cotangent relative to B splits into the actual first-factor complex and E_G, by base change of the actual first factor and diagonal retraction. The first-factor normalized W relation q_W is W^M/U-1, and its derivative is
    M dlog W - dlog U.
In the relative-to-B projection, modulo k the derivative is (Z/U)dlog V, since M is zero. In the absolute-over-Z_5 projection it also has the coefficient v r^(v-1)V/U on dr. Every other first-factor derivative is zero modulo k (the marked radicands are constants, and M is divisible by k). The relative-arm derivative of q_R is Z^G q_T modulo k, while d q_Z=Z omega. These are actual finite free diagonal Hodge presentations as in CP091-M/RA222, after faithful flat first-factor W base change; no use of a bounded perfect model for the whole animated algebra.

For arbitrary z in H^0(S_{j+1,k}(R_W)), consider its diagonal Hodge image and the coefficient B_W of
    Gamma_(j-1)(q_V) q_W q_T
in degree zero (after the usual weight shift). We claim the relative cycle condition forces
    B_W in (r^((G-1)v)) D_W/k,
and the absolute cycle condition forces
    B_W in (r^((G-1)v+1)) D_W/k   if 5∤v.             (225.1)

These are exact ideals of possible coefficients of cycles in these respective diagonal Hodge complexes, not asserted to be their syntomic images. To prove necessity, examine the degree-one coefficient of Gamma_(j-1)(q_V) dlog V q_T in the differential. The only possible contributions are B_W Z/U and Z^G times the coefficient of Gamma_(j-1)(q_V) dlog V q_R, with the appropriate tensor signs. All other base derivatives are zero modulo k; q_Z produces omega instead of q_T. Products with more than one W conormal cannot contribute to this monomial. Therefore Z B_W belongs to (Z^G) modulo k. Since Gv<=M<=Ms, the monomial coefficient ideal in the root DVR modulo k is exactly (r^((G-1)v)); this holds over the full D_W finite free root extension. For the absolute detector, the independent degree-one monomial with dr instead of dlog V yields the additional condition
    v r^(v-1) V B_W in (Z^G) mod k.
If 5∤v this is the depth (G-1)v+1 condition. If 5|v, this condition gives no stronger bound (v<=L2 and Gv<=M). The converse for the isolated diagonal Hodge complex is explicit: for any such B_W take the indicated degree-zero monomial and add the two terms with q_R and the two form coordinates, with integral coefficients chosen by the two displayed divisibilities, to cancel its differential. The other derivative entries on these terms vanish mod k. Boundaries entering B_W cannot enlarge its possible cycle ideal; the necessity is valid for every actual Hodge cycle representative. This is not a construction of higher-weight syntomic classes. In particular B_W reduces to zero modulo Z, even for v=5 and irrespective of higher-weight generation assumptions.

### Functorial comparison to the actual ordinary defect and its W deck

Let
    R_def=(D_W/Z)[T]/(T^G-1).
This is the actual ordinary defect chart of R_W (T invertible), with the actual map of animated algebras R_W -> pi_0 R_W -> R_def. At the marked specialization, it is an ordinary characteristic-five complete intersection relative to the p-flat B: impose r^v, the monic V relation, W^M-1, and T^G-1. Equivalently impose Z, V^M-a, W^M/U-1 and T^G-1; the normalized W equation is a genuine lift of the defect equation. The defining sequence is regular by regularity of r^v on B, the unit V, and the successive monic equations. The actual root-splitting coefficients in B are retained. Write q_c for the additional defect relation. Pull the relative cotangent back along evaluation T=1 to the actual first-factor defect D_W/Z. Use the full derived cotangent first, then its actual two-term presentation on this complete intersection. In degree -1 write q_V, q_c, q_W, q_T with the normalized W equation convention.

The map from the R_W diagonal cotangent to this target sends q_V and q_T to their named conormals, and q_W to the normalized W conormal (equivalently q_{W^M-1}+a multiple of q_c in the alternative basis); q_Z maps to zero at T=1 and q_R to zero in degree -2. For justification use the derived two-function zero locus of RA220 before its comparison to R, over first D_W, with defining functions T^G-1 and Z(T-1). In the defect ideal the latter belongs to (Z) with coefficient T-1; that coefficient evaluates to zero at T=1. The raw extra relative relation of degree -2 maps into the two-term cotangent complex, which has no degree -2 term. The first-factor maps are just the actual monic equation maps. These free cotangent presentations compute the derived pullbacks and the indicated map: there is no identification of cotangent of R with the cotangent of its ordinary truncation. One may choose the chain representative via the above polynomial equations; its values on the degree-one relation cells give the stated maps, and the degree-two relation goes to zero by the chain condition. Thus the coefficient of Gamma_(j-1)(q_V) q_W q_T of the image of any actual z is B_W mod Z, namely zero. No other source monomial can supply this target monomial. Base and relative degree-zero forms do not change into conormal generators. At the target all relative differentials vanish after finite coefficient projection to the discrete characteristic-five ring (G,M vanish and Z=0). So the selected coefficient is well-defined and is a cohomology coordinate.

On this ordinary defect the true smaller-coefficient primitive for the inverse W root is
    Theta_j = B_{j,k} cup [W^(M/k)]_k,
with the exact binomial coefficient B_{j,k} of CP091-M1 and E33/RA218. Its indicated Hodge coordinate is
    C_j j (j-1)! 4^j
up to a fixed sign, hence a unit. Indeed the higher binomial terms vanish in the characteristic-five Hodge detector by their L2 powers. The chosen W^(M/k) has relation W^M-1 (on the defect); the coefficient of the normalized W conormal is one, with a possible q_c component not relevant to the selected coordinate. This proves that Theta_j cannot be the restriction of any actual H^0(S_{j+1,k}(R_W)) class. In the relative restriction cokernel its connecting class has nonzero order-five Hodge image. We do not infer its full order or injectivity of any arbitrary animated cohomology restriction.

More importantly the result is independent of adding any W-invariant correction to the primitive. On the actual ordinary double-W defect
    R_def,2=(D_W/Z)[T,H]/(T^G-1,H^M-1),
the two W pullbacks are W and WH. At the diagonal T=H=1, the normalized W conormal changes by q_H (since the normalized W relation for WH is the product of those for W and H), all other indicated relation generators are fixed, and the coefficient evaluations agree. In the corresponding relative Hodge detector the difference of the two pullbacks has coefficient on Gamma_(j-1)(q_V) q_T q_H equal to the single-W coefficient on Gamma_(j-1)(q_V) q_T q_W, up to the same fixed sign. Divided powers with more than one W conormal cannot contribute to the monomial with exactly one H conormal and no W conormal. No q_c or q_T maps to a new q_H. Thus the actual difference of the two restrictions of any z as above has zero coordinate there. The specified smaller-coefficient inverse-W transgression component
    y_j = B_{j,k} cup [H^(M/k)]_k
has a unit coordinate there (RA218/CP091-M). Consequently

    There is no z in H^0(S_{j+1,k}(R_W)) whose two
    pullbacks have difference y_j on the ordinary double-W defect.    (225.2)

This is an all-class obstruction, not just an obstruction to extending the specific root-of-unity product primitive or to using the negative-weight-one product subgroup. It is consistent with the previously proved nonzero smaller cup and does not by itself prove a new larger-coefficient nonvanishing. Unlike the earlier absolute dr unit-leading test, (225.2) holds also at v=5, for the stated smaller-coefficient W-path problem; it is not an absolute Bockstein obstruction at depth five.

### Exact necessary new invariant at the larger coefficient

Write i for the genuine coefficient inclusion k->L1 and red for L1->L2. The true larger-coefficient cup is i_*(P_{j,k}). Its W-null path is obtained by the genuine coefficient inclusion and the actual W^h root. The component of its deck difference on the double-W defect is i_*y_j, by the actual bilinearity and coefficient compatibility already used in E33/CP091-M and C47/AP216. On the ordinary characteristic-five double defect H^0 coefficient inclusion is injective by the QRSP descent argument of RA218. The deck component is not assumed to be a nonzero class of the totalized higher Čech complex.

If i_*(P_{j,k}) vanishes on R, compare an actual global nullhomotopy with the given W-root nullhomotopy on R_W. Their difference is a class z_L1 in H^0(S_{j+1,L1}(R_W)) and its deck difference restricts to i_*y_j on the double defect (choose the fixed sign convention for null paths). This follows by the actual cochain/fiber comparison: both primitives have the same differential; the pullbacks of the global primitive agree on the double cover. The same assertion results from a genuine lower Bockstein preimage and its W restriction, by the coefficient triangle. Suppose red(z_L1) lies in the image of
    H^0(S_{j+1,L1}(R)) -> H^0(S_{j+1,L2}(R_W)),
the map being pullback and reduction. Subtract that base class, without changing the deck difference, to arrange red(z_L1)=0. Exactness then gives z_L1=i_*z_k for an actual z_k in H^0(S_{j+1,k}(R_W)). On the ordinary double defect injectivity of H^0 coefficient inclusion forces its deck difference to equal y_j. This contradicts (225.2). Hence **any vanishing of the true larger cup requires a class z_L1 whose lower reduction is nonzero in the genuine quotient**
    H^0(S_{j+1,L2}(R_W)) /
       im[H^0(S_{j+1,L1}(R)) -> H^0(S_{j+1,L2}(R_W))].    (225.3)
Its deck difference after reduction is zero on the ordinary double defect, since red i=0. This quotient condition is new and applies to all candidate higher-weight Bocksteins with the prescribed W-root path. In particular a candidate cannot be adjusted merely by global classes to become a pure smaller-coefficient W correction. No claim is made that every deck-invariant lower-coefficient class descends, or that a descended lower class lifts to L1. Higher coherences in the genuine animated W nerve remain essential. We have not proved that the quotient condition (225.3) is impossible, or constructed a class satisfying it. Thus the full higher-weight Bockstein, including the original marked homotopies, remains open.

## 4. Actual supported interface and costs

C47/AP215–217 independently proves actual absolute nonzero smaller-coefficient detection on an ordinary specialization, constructs the vertical supported class on the base-changed original high ambient by the genuine relative Chern class with its actual precision and inverse-root paths, and excludes its primitive ordinary high Cartier residue return under the stipulated trace realization. These are the correct supported objects to retain together with the separate surviving primary inverse-factor trace. Our RA224 lift is of the first-bottom *underlying pre-W cup* (and in the split diagonal fiber), not an integral lift of C47's specified total fiber. RA225 concerns its actual inverse W path, not the original two marked endpoint maps. Neither proves descent to B or a primitive high raw return. Preserve C46's impossible generic-compatible ordinary second projection, AP214 high Cartier conormal and distinct W_hi, all genuine higher normalization Tor and RA209/210/216 inverse and wrapped costs. The integral order-five symbol boundary, smaller-coefficient primitive obstruction, and exact torsion criterion do not estimate the primary trace or global field/real metric. No independent degree, no full original two-mark fiber or RAG-P1 completion.

## Verification

Reproduce: node research/relative-addition-geometry/check_e35_integral_cross_symbol.js. Executed isolated ECMAScript exact integer arithmetic: 297250 root-DVR basis image tests of the relative and absolute cycle ideals, 100 coefficient-map tests, 132 contact-depth tests, 704 unit divided-conormal tests and 93000 ordinary defect multiplication-coordinate tests (391186 recorded diagnostics). The root-DVR calculation uses the actual shift of the basis r^j and its scalar factors 5^floor((j+e)/M), not a computation of full syntomic spectra or K_2. The integral symbol identity is instead proved by the actual unit cup and classical Dennis–Stein relations; the full finite-weight-two integral lift follows by the coefficient exact sequence; and the all-class W test is a necessary natural Hodge projection. Primary references checked at the specified scopes (BL, Bhatt–Mathew, Morrow above); independent proof review and kernel verification not yet obtained. No major completed-breakthrough alert.

**Next exact targets.** Determine whether the actual integral vertical group A_int has the torsion representative specified by (224.2), and whether its lower-coefficient class yields the indispensable quotient invariant (225.3) with the required full W paths. A proof of impossibility would give full first-bottom nonvanishing, while an actual such torsion class would solve its absolute coefficient Bockstein and still require the prescribed relative paths. Then use C47's genuine supported diagram retaining the primary trace separately, and identify the original two source/endpoint/Frobenius maps and marked fiber, with an independent all-place comparison.
