# AP194 — The actual RA199 Bockstein path has a nonzero mixed-conormal obstruction

C40 / C-040, Main CP083 0de1eb34370c979fd11f9d58a76cc00c2c22576e. Start C39 3a87dff68e9fc4bae46e994df17c5521a24142a9. Inputs E27/RA199 at 65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030, AP171/176/181/192–193, AKS38–40 and IR36. This is a genuine necessary obstruction to realizing the **specified** RA199 matching path by a class on the full ordinary total Cartier quotient, at the enlarged precision, before any higher marked lifting. It detects a nonzero secondary class on reduction to the original precision, even where both scaled component classes vanish. It is not the graph obstruction of AP193; the two squares have different rings and the Gysin shift differs. The scalar supported consequence below has explicit realization hypotheses.

## 1. Actual closed component square, with original coefficients

Use the actual AP171 split coefficient, freeze the harmless relative parameter at its given marked point, and work before adjoining W (the second unit root), exactly as RA199. B is the root DVR with r^M=p, M=p^n, b=r^v, c=b^M=p^v, v=dl>0. Include the given finite flat unit-root splitting of the coefficient by T_i^M=u_i^2; write B' for this base. For the actual row put a=eps u_i^l and f=V^M-a. Let R be the p-completed B'[V,V^(-1)] with U=1-bV inverted. Define the original closed Cartier rings
    T=R/(cf),   S=R/(f),   E=R/(c),   I=R/(c,f).
c is regular on R and S, and f is regular modulo c (the monic equation, with the indicated unit localizations). Thus (c,f) is a regular pair, and all four immersions into R are regular. They are the actual component square T=S times_I E. Do not confuse this I with the graph J=R/c of AP190–193, or the whole exceptional projective line there.

For p=5,k=4,l=1 the original first-bottom projection has the weight-two class
    alpha=[A]_M cup K_M(U) on S,
    A=(V^4/T_i^2)^32.
Here A is the ordinary unit in R giving the actual finite Tate-line section on S. Its exponent on V is 128, and A^M=(V^M/a)^128 in R, since eps^128=1. This identity retains the original unit period and sign; it is not multiplication of a vector by an unrelated ordinary unit. The more general formula of this note applies whenever A is a unit with A^M=1 on S and (A^M-1)/f is a unit there.

Use RA199's exact multiplicative order p^s of U on E. Put h=s-n (nonnegative, as proved below), U_h=U^(p^h), and define its actual companion
    alpha_E=-K_M(A) cup [U_h]_M on E.
On I both A and U_h are M-torsion units. Let z=[A]_M cup [U_h]_M in H^0_syn(I,Z/M(2)). The actual coefficient Bockstein identity of RA199 is
    p^h alpha|_I - alpha_E|_I = beta_bar(z).
Keep RA199's specified matching path, given by the coefficient inclusion j_M: Z/M -> Z/M^2 and the canonical nullhomotopy of j_M beta_bar, with the product identification. Denote the resulting degree-one class in the ordinary syntomic homotopy pullback by Xi:
    Xi in H^1(P_(M^2)),
    P_L = holim(K_(2,L)(S) -> K_(2,L)(I) <- K_(2,L)(E)).
Here K_(2,L) denotes ordinary syntomic cochains of twist two with coefficient Z/L. In particular Xi includes the path; it is not just the two classes j_M(p^h alpha), j_M(alpha_E).

## 2. Reduction of the matching path, not just of the components

**Claim.** Under coefficient reduction M^2 -> M, the class Xi becomes the Mayer–Vietoris boundary of z, up to the common sign of the homotopy-pullback convention:
    red(Xi)= ± partial(z) in H^1(P_M).
The statement concerns the actual path of RA199, not every possible path joining its two components.

Proof: on a functorial flat integral cochain presentation of the finite diagram, represent z by a degree-zero cochain ztilde modulo M, with dztilde=M w, so w modulo M represents beta_bar(z). The cochain difference of the two indicated components before inclusion equals w+du modulo M for a degree-zero cochain u; the precise product homotopy supplies this equality. Multiplication by M in the mod-M^2 coefficient complex makes the difference the differential of ztilde+M u modulo M^2. This is the path specified by the coefficient-triangle nullhomotopy of RA199. Under reduction, the two included components are zero with their specified zero homotopies, and the path becomes z. Equivalently this is the Puppe identity for the coefficient triangle and the homotopy pullback. Changing the cochain lifts or the equality homotopy before inclusion changes this calculation only by boundaries and the image of the two component H^0 groups; their contributions under inclusion/reduction are zero or absorbed by the Mayer–Vietoris boundary. This proof uses flat replacements of complexes, not flatness of the geometric closed quotient I. It is valid with the actual derived coefficient reductions. QED.

In particular the statement that coefficient inclusion reduces to zero on the two component classes does **not** justify saying that the entire corrected homotopy-pullback class reduces to zero. The remaining boundary can be nonzero. We now detect it on the actual closed square.

## 3. A functorial relative Hodge quotient detects the mixed path

Use the multiplicative Hodge projection of ordinary syntomic cochains to the corresponding derived Hodge grade, as in AP176 and IR35 §3 (Bhatt–Lurie, Construction 5.5.3, Notation 5.5.4, Remarks 5.5.7/8.4.16 and Theorems 7.5.6/7.6.2 in weight one). We use its actual finite derived reductions and compatibility with products and coefficient triangles. Then use the natural cotangent map from the absolute cotangent to the relative cotangent over the **common ambient ring R**. This gives on every ring Q of the above square the natural additive comparison
    K_(2,M)(Q) -> H_M(Q):=(L wedge^2 L_(Q/R)[-2]) tensor^L Z/M.
We do not replace the ordinary prismatic diagram by a coherent module base change. This is a particular natural Hodge projection of actual cochains. All cotangents and modules can be taken p-completed. The regular quotient descriptions below are unchanged after completion on these noetherian bounded rings. The cited BL theorem scope is the same pinned multiplicative Hodge input as AP176/IR35; direct new PDF retrieval failed in this session. No new broader comparison theorem is being assumed.

For a regular closed quotient Q of R, L_(Q/R)=(ideal/ideal^2)[1] with its genuine conormal coordinates. Thus the relative weight-two Hodge complex before coefficient reduction is the discrete divided square of that conormal:
    H(T)=T gamma_2(e_cf),
    H(S)=S gamma_2(e_f),
    H(E)=E gamma_2(e_c),
    H(I)=I gamma_2(e_f) + I(e_f e_c) + I gamma_2(e_c).
The notation e_f e_c is the mixed divided-conormal product. This calculation is functorial for the natural conormal maps (and 2 is a unit on the odd-prime chart). In particular the images of H(S), H(E) in H(I) are exactly the respective pure summands. These are quotients of the actual regular equations, not a chosen formal square with unrelated relation generators. The map on the T conormal to the two branches is e_cf -> c e_f, f e_c, respectively. Their composites to I are zero. Since these relative weight-two objects are discrete, the conormal diagram gives the natural maps in the derived category without any extra unspecified positive-degree choice of square homotopy.

The H^1 group of the homotopy pullback of H_M(S), H_M(E) over H_M(I) is exactly
    (I/M I)(e_f e_c).
Indeed all three complexes, after actual derived reduction, have cohomology only in degrees -1,0, with H^0 the ordinary mod-M quotient. Apply the long exact sequence of their homotopy pullback at degree one; this is precisely the cokernel of H^0(S)+H^0(E)->H^0(I). The pure summands are both filled, and the mixed one is untouched. In contrast H^1(H_M(T))=0 since its integral Hodge complex is discrete. Thus **every** ordinary syntomic class on T at the original precision maps to zero in this mixed coordinate of the pullback. The derived Tor of the reduction is not omitted; it lies in negative cohomological degrees and does not change this cokernel calculation.

We recall the exact Hodge image of an actual M-torsion unit x. On the universal p-flat ring Z_p[X,X^(-1)]/(X^M-1), in the free cotangent presentation the relation generator e has differential M X^(M-1)dX=M dlog X on the quotient. The integral coefficient Bockstein of [X]_M is the Kummer class K(X), whose Hodge image is dlog X. The coefficient Bockstein in this two-term Hodge complex therefore identifies the Hodge image of [X]_M in degree zero modulo M with e, up to the common orientation sign. More explicitly H^0 of the reduced complex is the full relation line modulo M, and its Bockstein is the isomorphism to the degree-one differential line modulo M; no ambiguity from an integral degree-zero class occurs since the differential M times a unit is injective. For a map to a regular quotient of an ambient ring in which x has a chosen unit lift, the induced relative conormal map takes e to the class of x^M-1. Thus on I the two actual torsion sections of z have relative Hodge projections
    [A]_M -> A_f e_f,    A_f=(A^M-1)/f mod I,
    [U_h]_M -> U_c e_c,  U_c=(U_h^M-1)/c mod I.
These follow from the universal map, including the actual quotient relation, not from treating a torsion point as a scalar multiplier. They are valid on the p-torsion rings by functoriality and derived reduction of the universal comparison. Multiplicativity now sends z to
    ± A_f U_c e_f e_c mod M.
For the actual row A_f=128/a in I, a unit at p=5. By section 2 the reduction of Xi has this same mixed coordinate in H^1 of the Hodge pullback. This is an actual relative Hodge image of the specified matching path, not a choice of hypothetical extra class in a model mapping fiber.

## 4. Exact order of the obstruction

Let p be odd. Write F(x)=min(px,M+x) for the principal-unit depth recurrence of AP192. As in that proof, the leading term is unique (because (p-1)x=M is impossible for integer x), and its residue is the corresponding Frobenius power of the unit leading coefficient. RA199's exact multiplicative order on the unsplit polynomial chart is equivalently the smallest s with
    F^s(v)>=Mv.
This also follows by the exact binomial coefficient valuations and the independent power basis of the Laurent polynomial chart. In particular s>=n, since F^t(v)<=p^t v<Mv for t<n. Let
    nu=F^s(v)-Mv.
Then **0<=nu<M**. If s=n, F^n(v)<=Mv, so nu=0. If s>n, the last powering step is in the deep range: once a step is deep, all later steps are deep, and an entirely shallow chain reaches Mv at step n. Hence the final step adds M to a depth strictly less than Mv, giving the asserted strict upper bound. This proves the overshoot estimate at every odd precision and contact, not just the finite tests.

The polynomial U_h^M-1=(1-r^v V)^(p^s)-1 has leading r-depth Mv+nu. Its leading coefficient after division by c and by r^nu is a nonzero scalar times a V power, hence a unit on I (V is a unit, all higher terms divisible by r, and r is nilpotent there). This remains true on the actual finite free coefficient splitting base: the leading scalar is prime to p. Reducing the relation V^M=a does not cancel the unique lowest r-depth term. Consequently U_c is r^nu times a unit in I. The ring I/M is free over B'/p^min(n,v) with the monic V basis; B' is finite faithfully flat over the root DVR. Its ideal r^(M min(n,v)) vanishes, and no earlier power of r vanishes. Since 0<=nu<M, the additive order of A_f U_c in I/M is exactly
    p^min(n,v)
whenever A_f is a unit.

For the actual six input rows (l=1, first-bottom, v=(1,5,2)):

| M | v | s | h | nu | additive mixed obstruction order |
|---:|---:|---:|---:|---:|---:|
| 5 | 1 | 1 | 0 | 0 | 5 |
| 5 | 5 | 4 | 3 | 0 | 5 |
| 5 | 2 | 2 | 1 | 2 | 5 |
| 25 | 1 | 2 | 0 | 0 | 5 |
| 25 | 5 | 5 | 3 | 0 | 25 |
| 25 | 2 | 3 | 1 | 10 | 25 |

All are nonzero. In particular even when h>=n and the strict scaled input is zero, the **specified matching path** still has a nonzero mixed image. A clearing of component classes is not a clearing of this secondary class.

**Conclusion.** The actual RA199 Xi is not in the image of H^1_syn(T,Z/M^2(2)) under the natural comparison to P_(M^2). Otherwise its reduction would be in the image of H^1_syn(T,Z/M(2)), whose mixed Hodge coordinate is zero. The conclusion also applies directly to red(Xi) at original precision. The detected order is exact for this projected coordinate; we do not assert that it computes the entire cokernel of the syntomic comparison, or that its order is an upper bound for the full marked obstruction.

## 5. Typed supported consequence and limits

On the scalar regular-equation oriented Thom realization of AP125/126 and IR36 §§2–3, a weight-three supported degree-three class of the original total equation cf gives an ordinary degree-one weight-two class on its full Cartier residue T. This realization uses both native maps before forming syntomic cochains. Thus any proposed original higher supported lift whose first-bottom projection, after that Thom comparison and the genuine closed component restrictions, realizes **this RA199 class together with its specified path**, is obstructed, already without the two additional marked homotopies. This is a necessary test of that particular corrected route. It does not evaluate arbitrary alternative matching paths, nor the image after adjoining W on the second-root cover (where the Kummer trivialization changes the test); the actual descent back to the unsplit RA199 chart is essential. Nor does it rule out a construction defined only on a different admissible source, lacking this closed-component realization. A different path at M^2 can add a genuine H^0(I) class at that precision; its reduction would have to cancel the mixed coordinate. That is a new condition, not an asserted impossibility of every such change.

This is not an evaluation of AP193's J/p^N graph obstruction. AP193 is the *first scalar Nygaard* grade, with its degree-one graph term J=A/c on a different ambient incidence scheme. RA199's class is of twist two and degree one on the closed Cartier components; after the scalar Thom shift it has supported twist three and degree three. Its relative Hodge weight-two conormal test is an actual higher-sector test of that closed residue. One cannot equate the two diagrams or their cohomological degrees. Under the stipulated ordinary scalar Thom realization, the new obstruction stops the proposed route through the RA199 specified path before one needs to compute any further ambient graph map. To use AP190's full modification instead, construct a different actual higher realization and prove that its forgetful map does not impose this impossible closed-component path.

Keep the full original endpoint/source ideals, AP176 mixed ordinary-overlap cup, AP185–188's conductor tests, AP190–193's actual relative modification and all higher Tor, AKS38–40, A240/245 and AHE29. No identification of either original marked cup map or global arithmetic comparison is supplied by the conormal projection. No central promotion.

## Verification

Run node check_c40_mixed_conormal.js. It independently computes the unique binomial minimum and nu at the six calibrated rows and a bounded collection of other odd-prime rows (42 exact binomial expansions), and checks the overshoot recurrence on 21000 further inputs. All pass. The exact all-depth overshoot and mixed conormal order follow from the proofs above, not the finite scan. The computational test checks valuations and order exponents, not the actual syntomic cochain functor. The cochain reduction identity and functorial conormal calculation give the mathematical obstruction on the pinned Hodge/Thom inputs. No formal verification or independent specialist audit claimed.
