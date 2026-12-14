# RA229–231 — Frobenius contraction and integral torsion on the actual derived overlap

E-046 continuation; F0.5c-E, F0.7b derived native comparison. Initial main CP093 9603129d23deab9d32995ed745fe58d7094222dd; start E36 f4cf6739a407e88b07954423598fbe4c41ce2fe1; scope issue #11 comment 7701549976. Direct inputs CP087-O, AP203, E35/RA223–225, E36/RA226–228, T04/T17, CP093-P and C47/AP215–217. New essential ingredient: Antieau–Mathew–Morrow–Nikolaus (AMMN), [On the Beilinson fiber square](https://arxiv.org/abs/2003.12541), Theorem 6.17 (55) and Lemma 6.19, with the animated formal syntomic extension of Bhatt–Lurie. We obtain a uniform finite exponent on an actual full integral vertical complex (weights 1,2,3), and **decide the entire first-bottom absolute larger-coefficient cup in a nonempty strict-precision chamber**. No assertion of an integral lift of the specified relative paths; on the contrary those paths still have the nonzero CP093-P obstruction. We do not decide the small or broad schedules, the other three sectors, or the original independently marked fiber.

## 1. RA229 — Actual contraction of Frobenius on the full derived residual bar

Retain the actual inverse-factor chart of AP199, including its distinct high and inverse W roots. Use M=5^n, r^M=5, V^M=a=eps u^ell, Z=r^v V, U=1-Z, v=d ell and d=1,2,5 on the actual channels. D is the actual p-complete finite free p-flat monic algebra over the root DVR, including the splitting roots at the marked value. For the inverse factor ell=1. The comparisons below work at positive low contact g v<=M, g=5^e>=5.

Recall A_g^base=B[Y]/(Y^(M/g)-a), Y=V^g, C_g=A_g^base[X]/(X^g-r^(vg)Y) with X mapping to Z, and D=A_g^base[V]/(V^g-Y). These are the actual monic orders of CP087-O/AP203. Write R_g=D tensor^L_(C_g) D (p-completed), epsilon:R_g->D its diagonal and iota:D->R_g its first-factor section. In this note S_w(R) is the integral formal syntomic complex RGamma_syn(Spf R,Z_5(w)); S_(w,m)=S_w tensor^L Z/m. Write
    V_w(R,D)=fib(S_w(R)->S_w(D)).
It is split off S_w(R) by iota. In weight two its H^1 for R_g is A_g in E36. This diagonal fiber is distinct from the strict-precision fiber and from the original two independently marked fiber.

### The correct derived residual ring

Use the actual base-changed monic diagram
    P_g=D[X]/(X^g-Z^g) = D tensor_(A_g^base) C_g,
    O_g=D[T]/(T^g-1) = D tensor_(A_g^base) D.
The displayed ordinary tensors compute the derived ones because the monic algebras are finite free over A_g^base. The two maps from P_g send X to Z in D and to ZT in O_g, and fix first D. Associativity of these actual animated pushouts gives
    R_g = D tensor^L_(P_g) O_g.
This is the actual alternate presentation used in RA220, not a homology-level substitution.

Put D_5=D tensor^L_Z5 F5, ordinary because D is p-flat, and R_5=R_g tensor^L_Z5 F5. In particular R_5 is an animated F5-algebra, not its ordinary truncation, and not a reduction of the coefficients of S_w(R_g). Derived base change in the actual presentation gives the two-sided simplicial bar over D_5. In simplicial degree q the ring is the ordinary free monic algebra
    D_5[X_1,...,X_q,T]/(X_i^g-Z^g, T^g-1).
Here q=0 gives O_(g,5). All the tensor factors used for the terms are free over D_5; thus these actual rings compute the derived terms of the bar. Its augmentation to D_5 sends all X_i to Z and T to 1. Its section fixes first D_5.

**Claim.** The actual absolute Frobenius to the power e on R_5 factors through the diagonal as
    Frob_(R_5)^e = iota_5 Frob_(D_5)^e epsilon_5.      (229.1)
This is an equality in the homotopy category of animated F5-algebras, with the displayed simplicial model supplying the factorization. Indeed on every bar term the power-g map sends X_i to Z^g, T to 1, and d in D_5 to d^g. Both sides therefore agree on all its generators. These are equal maps of the whole simplicial diagram; realization proves (229.1). This proves more than vanishing on positive homotopy groups or agreement on pi_0. It uses no lift of Frobenius on the original mixed-characteristic base.

The proof is natural under the actual strict arrow G->h with h dividing G, using the common exponent log_5 G in the two presentations. The P and O maps fix X and T, and the equations for G follow from those for h. It also works after any common p-flat monic first-factor extension used here, including adjoining W^M=U or both genuine W roots. For a finite number of actual arms R=tensor^L_D R_(g_i) with common first D, use the product of their bar diagrams, equivalently iterated realization. The same proof gives (229.1) with e=max_i log_5 g_i, since each smaller equation also implies the corresponding larger-power equation. No multiplicative loss in the number of arms is needed for this particular residual contraction.

### Precise use of the equal-characteristic syntomic theorem

Use AMMN, [On the Beilinson fiber square](https://arxiv.org/abs/2003.12541), primary [March 27, 2020 text](https://www.imo.universite-paris-saclay.fr/~matthew.morrow/Antieau%2C%20Mathew%2C%20Morrow%2C%20Nikolaus%2C%20On%20the%20Beilinson%20fibre%20square.pdf), Lemma 6.19. On ordinary quasisyntomic F_p-algebras the absolute Frobenius action on Z_p(w) is multiplication by p^w. We use its natural equality: in the quasiregular semiperfect description the ordinary Frobenius is p^w times the divided Frobenius, which agrees with inclusion on the defining syntomic fiber, and descent gives the equality. In particular this applies naturally on polynomial F_p-algebras. For the extension to animated F_p-algebras use Bhatt–Lurie, [Absolute Prismatic Cohomology, arXiv:2201.06120v1](https://arxiv.org/html/2201.06120v1), Propositions 7.4.6 and 7.4.8 and the BMS comparison at the beginning of Section 7: the actual formal syntomic functor agrees with the BMS functor on the ordinary qsyn charts and preserves sifted colimits in the p-complete derived category. Restricted to animated F_p-algebras it also preserves sifted colimits, so the natural equality extends from polynomial F_p-algebras by animation. One can equivalently apply the equality to the actual simplicial bar using its functorial construction. This is a statement on formal syntomic cochains, not a claim about an arbitrary uncompleted algebraic Spec version.

Apply it to (229.1). On S_w(R_5) multiplication by 5^(we) equals the map factoring through S_w(D_5). On its split diagonal fiber the latter is zero. Therefore
    5^(we) id on V_w(R_5,D_5) = 0.                    (229.2)
The identity here is in the p-complete derived category, not merely on H^0. For the multi-arm residual chart the same bound holds with the maximum e. Note that (229.2) is not yet a mixed-characteristic coefficient bound.

## 2. RA230 — Explicit annihilator on the full integral vertical complex in weights <=3

For the mixed-characteristic actual chart we prove
    5^(we + b_w) id on V_w(R_g,D) = 0,
    b_1=1, b_2=4, b_3=8, w=1,2,3.                   (230.1)
The bounds are sufficient, not claimed optimal. In particular every integral cohomology group of the full vertical weight-two complex is killed by 5^(2e+4). We give the integral comparison proof, since deriving this from a few finite Hodge coordinates would be invalid.

### Two mixed-characteristic module bounds

Let I=fib(R_g->D) in D-modules. CP087-O's actual underlying monic resolution after tensoring has terms A_g=D[T]/(T^g-1), with alternating differentials Z(1-T), Z^(g-1) N_g, where N_g=sum_(i=0)^(g-1) T^i. The even term splits into D*1 and the augmentation ideal, whose basis is 1-T^j for 1<=j<g. The odd term splits into D*N_g and the prefix basis sum_(i=0)^(j-1) T^i for 1<=j<g (the coefficient of T^(g-1) in N_g is one). Multiplication by 1-T sends the prefix basis to 1-T^j and kills N_g; the norm maps 1 to N_g and kills the augmentation ideal. Thus the split augmentation fiber of this actual resolution consists of the two-term blocks [Z] and [Z^(g-1)] in their respective degrees. Since g v<=M, both scalars divide 5 in D. Multiplication by 5 on each block is nullhomotopic by the corresponding integral scalar division. Consequently
    5 id_I = 0 in D(D).
This holds for the full unbounded connective resolution and after p-completion; it is stronger than the assertion that its individual homology groups are killed by 5.

Next use the actual AP203/RA213 relative cotangent
    E_g=L_(D/C_g):
    D q_R -> D q_T + D q_Z -> D omega
in degrees -2,-1,0, with entries (Z^g,-g Z^(g-1))^t and (g,Z). Since g/Z is integral, use the basis s_g=q_T-(g/Z)q_Z, q_Z. This splits E_g into [Z^g] and [Z]. Again both divide 5, so 5 id_(E_g)=0 as a morphism of complexes. Unlike a calculation only at the diagonal, the global relative cotangent is given by the actual pushout base change
    L_(R_g/D) = R_g tensor^L_(D,right) L_(D/C_g).
It is therefore killed by 5 as an R_g-module. Here and below we use the p-completed cotangent if the pushout has been completed.

These two bounds hold after the indicated common monic flat first-factor extensions, by base change. They also hold on the actual common-base multi-arm tensor: the split underlying module is D plus the finite direct sum of tensors with at least one augmentation-fiber factor, and every such factor is killed by 5 as a morphism. The relative cotangent is the direct sum of the base-changed relative cotangents of the arms, by the actual coproduct formula. Hence the number of arms does not increase either of these two annihilators.

### Hodge filtration of the actual split diagonal difference

Use L_(R/Z_5), L_(D/Z_5) (absolute base), not only the relative-over-first-D complexes. These are the completed cotangents, and exterior powers below are derived and completed. In degree a of the Hodge filtration let
    H_a=fib(Lambda^a L_(R/Z_5) -> Lambda^a L_(D/Z_5)).
The harmless Hodge degree shift is omitted. For a=0, H_0=I. For a=1, transitivity gives R tensor_D L_(D/Z_5) -> L_(R/Z_5) -> L_(R/D). The fiber of the composite of its first term to L_(D/Z_5) is I tensor_D L_(D/Z_5), killed by 5. The remaining relative cotangent is also killed by 5. Therefore 25 kills H_1 as a morphism.

For a=2, the usual finite exterior filtration of this cotangent triangle has associated terms
    R tensor_D Lambda^2 L_(D/Z_5),
    (R tensor_D L_(D/Z_5)) tensor_R L_(R/D),
    Lambda^2 L_(R/D).
This follows by the tensor-square filtration and its alternating idempotent (2 invertible at 5); no smoothness or projectivity of the underlying animated overlap is assumed. The first term maps to Lambda^2 L_(D/Z_5) by augmentation, so the fiber of that composite is I tensor_D Lambda^2 L_(D/Z_5). The other two terms contain a factor killed by 5; the exterior square is a retract of the tensor square. They are therefore each killed by 5. Forming the full fiber gives a finite three-step filtration, hence 5^3 kills H_2.

In these arguments the elementary rule for a triangle X->Y->Z is that if scalars a and b kill X and Z as morphisms, then ab kills Y: b id_Y factors through X by exactness, and multiplication by a kills that factorization. Thus the proven bounds are bounds on maps of complexes, not just on cohomology groups. Finite filtration and exactness of derived tensor and p-completion justify the multiplication of these charges. In summary, for a=0,1,2:
    5^(a+1) id_(H_a)=0.                               (230.2)

### Integral low-weight comparison, with the derived reduction justified

Let B_w(R)=L Omega_(R/Z_5)/Fil^w_H L Omega_(R/Z_5), p-completed truncated derived de Rham, with the finite Hodge filtration. The analogous functor on R_5 also uses the absolute base Z_5 (equivalently the p-completed absolute cotangent over Z), **not** the relative cotangent over F5. We use AMMN Theorem 6.17, equation (55), in the range 1<=w<=p-2=3:
    fib(S_w(R)->S_w(R tensor^L F5))
        = fib(B_w(R)->B_w(R tensor^L F5))[-1].         (230.3)
To justify the scope, start with p-complete polynomial Z_p-algebras, where AMMN applies and reduction is ordinary, and their natural map (55). Both sides are left Kan extended to the animated p-complete domain: the syntomic functor is the BL formal functor as above (AMMN Theorem 5.1 and Construction 5.33 give the left Kan extension from p-complete polynomial rings); derived reduction preserves sifted colimits; the truncated p-completed derived de Rham functor is obtained by animation of the polynomial construction and has its finite cotangent exterior filtration. Finite fibers commute with sifted colimits in the stable p-complete derived category. Thus the natural equivalence extends to the actual animated R and D. In particular we do not apply the ordinary qsyn theorem directly to the generally non-qsyn ordinary truncation of R, or identify derived with ordinary reduction on R. The uncompleted polynomial version followed by derived p-completion gives the same extension. The low-weight restriction in (55) is essential for the following integral bound.

Take the relative diagonal fiber of (230.3). Put J_w=fib(B_w(R)->B_w(D)), and similarly J_(w,5) after derived ring reduction. This gives a triangle
    fib(J_w->J_(w,5))[-1] -> V_w(R,D)
                           -> V_w(R_5,D_5).
All maps are actual natural comparison maps. The first term has a finite filtration with layers given by the fibers of the relative Hodge-layer comparisons. For a=0, this is fib(I->I tensor^L F5)=I by the coefficient triangle (the displayed reduction is derived); killed by 5. For a=1,2, the source layer is killed by 5^(a+1) from (230.2). The reduced-ring layer is killed by 5: each exterior cotangent is a module over its actual animated F5-algebra even with absolute cotangent base Z_5, and the map and its fiber are F5-linear. Thus the comparison fiber is killed by 5^(a+2). Combining the finite filtration gives
    b_w = 1 + sum_(a=1)^(w-1) (a+2)
        = w(w+3)/2 - 1
for w=1,2,3. Together with (229.2) this proves (230.1), including for the full actual common-root extensions and multi-arm chart with e the maximum.

No assertion that the integral vertical syntomic complex has a finite free presentation is made. Its uniform annihilator here follows from a finite comparison filtration, exact underlying monic homotopies, and residual Frobenius on the entire derived bar. It neither discards higher Tor nor bounds a real or field norm. It is not a general nilpotent rigidity statement for mixed-characteristic rings. In particular the bounded exponent is a result, not an assumption deduced from a vanishing rational determinant.

## 3. RA231 — Absolute saturation and the actual prescribed-path distinction

Let G=kh, L_2=M/G=5^N2, L_1=M/h=5^N1, k=5^s, h>=5, G>=25 and v<=L_2. Write e_G=n-N2=log_5 G. Work at the actual inverse factor ell=1 (or the stated primitive row), and first-bottom sector with C_1=4(2ell)^3. All classes and comparison maps use the genuine coefficient inclusion k->L_1.

### All-class coefficient image above the integral annihilator

The following elementary coefficient consequence is useful on any actual complex C with 5^B annihilating H^q(C). Suppose N2>=B, c=k L_2. Let x in H^q(C tensor^L Z/k). Its integral connecting boundary beta_k is in H^(q+1)(C)[k]. Then
    i_(k,c)(x)=0 iff beta_k(x)=0.                      (231.1)
In fact beta_c i=beta_k (left vertical identity in the multiplication triangles). Conversely if beta_k(x)=0, write x=red_k(y) for an integral y. Then i(x)=red_c(L_2 y)=0 by the actual annihilator hypothesis. Equivalently beta_c identifies the image of i with H^(q+1)(C)[k] by exactness. This is a statement about the image of one coefficient inclusion; it does not assert that every finite class dies, since the finite Tor terms are essential. Apply it in the split vertical complex V_w, with B=w e_G+b_w for w<=3.

### Actual first-bottom absolute vanishing chamber

Recall E35/RA223–224: the genuine integral cross-symbol Y=K(T) cup K(U) has order dividing 5 on R_G, and the integral boundary of the primitive-coefficient cup at G reduces to that of the smaller quotient-phase cup with multiplier h. Since h is divisible by 5, the integral boundary of the actual smaller first-bottom P=P_(1,k) in H^1(V_2 tensor^L Z/k) is zero. Hence the full class, not merely its selected Hodge pair, is red_k(Pi) for some genuine Pi in A_G=H^1 V_2(R_G,D). In particular no extra generation hypothesis for higher-weight classes is used.

**Theorem.** In the actual strict chamber
    N_2 >= 2(n-N_2)+4,                                 (231.2)
the first-bottom larger absolute cup P_(1,L1) is zero, with the original coefficient inclusion. This holds for v=1,2,5 and the stated low-contact rows. Indeed (230.1) annihilates Pi by 5^(2e_G+4), which divides L_2 under (231.2). This proves the exact E35 torsion saturation test affirmatively: Pi itself belongs to A_G[L_2]. Therefore
    P_(1,L1)=red_L1(L_2 Pi)=0.
By exactness of the integral coefficient sequence, there exists a genuine xi in H^0(V_2 tensor^L Z/L_2) with integral boundary Pi. Its connecting image for the actual finite sequence k->L_1->L_2 is red_k(Pi)=P. This solves the full absolute Bockstein, including the additional absolute layer, in this regime. At v=1,2 the forced q_R dr coordinate of RA222 proves that such a solution is outside the earlier product correction family. This conclusion is existence of an actual cohomology class from exactness and a proven annihilator, not an explicit cochain representative.

The first adjacent schedule meeting this sufficient estimate is n=10, N_2=8, N_1=9, G=25, h=5, k=5, M=9765625, L_2=390625, L_1=1953125. These are genuine indices of the actual strict diagrams, including the inverse row at d=2 whose independent primary mod-five trace is retained from the pinned AP199/IR40/RA204 tests. No arithmetic primary trace is recomputed here. P at k=5 is nonzero of exact order 5 by CP091-M, including v=5. Condition (231.2) is sufficient, not claimed necessary, and **is not a broad schedule**: e_G>=s+1 implies N_2>s, hence N_1<2N_2. In particular this does not decide the earlier small M=125 case or any of the broad-precision schedules. The exponent is an upper bound and may be far from optimal. The actual integral boundaries in the other three sectors have not been computed; no assertion of their absolute vanishing follows from this theorem. Formula (231.1) supplies an exact criterion for weight three as well, but no bound for weights four or five is claimed here.

### Target torsion, and the true canonical path remains nonzero

Apply (230.1) to the target R_h. Its integral diagonal group A_h is killed by 5^(2 log_5 h+4), which divides L_1 in (231.2). The actual integral candidate tau of E36/RA228 (228.2), with connecting image the canonical integral path boundary, is therefore a genuine L_1-torsion representative; this is now a torsion conclusion, not just a Hodge equality. Equivalently by the vanishing just proved and exactness of the actual finite precision fiber, the specified canonical relative class x_L1 is the connecting image of a degree-zero target class at L_1. The integral coefficient boundary of that target class supplies a target L_1-torsion element whose precision connecting image is the prescribed CP093-P boundary, including the forced selected absolute coordinates. These arguments preserve the full actual connecting class. They do not assert that the target element is in the earlier integral weight-one product subgroup, or compute its exact integral order.

On the other hand T17 proves the **canonical finite relative** class x_L1 is nonzero, and CP093-P proves its integral boundary is nonzero. Its selected detector in the V_h=[Z^h] summand is (L_1/Z^h) eta_1 Z modulo L_1; integral boundary is +/-eta_1 Z modulo Z^h. Both are nonzero of detector order five at v=1,2,5. At adjacent k=5 the true classes themselves and the actual integral boundary have exact order five. Thus in (231.2) one has on the SAME actual row and coefficient:
    first-bottom absolute cup = 0,
    specified finite precision-relative cup != 0,
    integral boundary of the latter != 0.
In particular no integral lift with that canonical relative path exists. This is an actual demonstration of the absolute/relative distinction, not a hypothetical counterexample from a free module model. It does not make the finite higher marked comparison of T17 disappear.

### Actual W-path invariant now exists, and the joint two-path lift

Retain the actual inverse W^M=U and the actual common two-restriction square R_G->R_h, R_G->R_(G,W), with both maps to R_(h,W). The actual smaller two-path class of C47/AP216 uses the identity precision path and the chosen inverse-root trivialization W^(M/k), with their compatibility furnished by the product of the actual fibers. Its true coefficient inclusion to L_1 is the C47/T17 two-path class, nonzero since forgetting the W path gives x_L1. Its absolute image is zero by (231.2).

Let J_m be the homotopy pullback
    S_(2,m)(R_h) times^h_(S_(2,m)(R_(h,W))) S_(2,m)(R_(G,W)).
The actual two-path fiber is fib(S_(2,m)(R_G)->J_m). The true two-path class at L_1 is in its H^1, and its image in absolute H^1 is zero. Exactness therefore gives a genuine degree-zero element of J_(L1) whose connecting image is the specified two-path class. This is existence of a simultaneous correction with the compatibility path on the common target, not two unrelated chosen projections and not a vanishing of the nonzero two-path class itself. Finite pullbacks commute with derived coefficient reduction in the stable category. The integral coefficient boundary of this element gives an L_1-torsion element of H^1 of the integral pullback with connecting image the actual integral two-path boundary. In particular the W-restricted precision boundary is zero, with its actual compatibility. These exact-sequence constructions do not compute explicit cocycles or identify these paths with either of the original independently marked endpoint maps.

More specifically the W-cover lower invariant required by RA225 (225.3) now exists in this chamber. Compare a global nullhomotopy of the absolute larger cup with its actual W^h nullhomotopy on R_(G,W). Their difference is the class z_L1 in H^0 of the W-cover at L_1, with the actual prescribed deck difference on the double defect. RA225 shows that its reduction at L_2 cannot be the reduction of a global degree-zero class: otherwise coefficient exactness and the ordinary characteristic-five H^0 injection give the forbidden smaller-coefficient deck difference. This proves existence of a nonzero quotient invariant of precisely that type, not an explicit formula, a claim of independent descent, or a classification of its possible values.

The primary inverse-factor trace remains independent and retained. C49's AP221–223 exact homotopy cost and derived relative exterior nullity, C48's conditional delayed ordinary residue obstruction, and C47's actual supported relative class are complementary constraints. None gives a cheap return to B after the charged high conormal, nor do we divide that charge in the present result. This proof concerns genuine affine vertical syntomic operations with integral and finite coefficients on the actual chart. It does not identify the original two independently prescribed marked homotopies, all original source ideals or the independent real comparison. The high-precision theorem supplies a useful true native derived coefficient test, not a general asymptotic tensor restriction statement or a major conjecture.

## Verification and next task

Primary sources checked at exact scope: AMMN arXiv:2003.12541 Theorem 6.17 (55), Lemma 6.19, Theorem 5.1 and Construction 5.33; BL arXiv:2201.06120v1 Propositions 7.4.6, 7.4.8 and the formal BMS comparison. The extension from polynomial rings, bar factorization, integral homotopies, finite filtration and coefficient triangle arguments above are new derivations on the actual monic diagram, not additional imported hypotheses. The reviewed E35 integral symbol and T17/CP093-P canonical paths are essential prior inputs.

Reproduce with node research/relative-addition-geometry/check_e37_frobenius_torsion.js. Executed exact integer arithmetic: 295740 bar monomial-power comparisons (g=5,25, bar degree 0..2, sample root bases with M=125,625), 776 binomial congruences, 3720 prefix-matrix entries, 3 filtration cost tests, 1290 precision checks, 480 coefficient-model tests; total 302009 recorded diagnostics. The bar sample takes a=1 only for arithmetic reduction checks; the symbolic identity proves the actual unit-coefficient result. Strict schedules through n=20: 50 sufficient, 1090 not covered, all 615 broad schedules excluded by this sufficient inequality. These tests are arithmetic corroboration, not a computation of syntomic spectra or a verification of AMMN itself. The actual all-class existence and vanishing are obtained by proof and exactness. Independent mathematical review and kernel verification not obtained.

Next: improve the exponent (or compute the exact integral torsion and source saturation at the actual small/broad schedules), determine the remaining higher-sector integral boundaries, and compute explicit finite joint paths rather than only their existence. Use the independent primary trace and actual C/T comparisons to construct the original two-mark supported fiber or prove a precise obstruction, retaining field, inverse, wrapped and real costs. No RAG-P1 completion or qualifying major breakthrough alert.
