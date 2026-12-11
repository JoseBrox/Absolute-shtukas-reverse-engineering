# AP145–146. Strict termination incorporated; exact synchronization rectangle

Use the actual CB72 curve E_(96/215), weight four, T=Sym^4 T_2 E(1), L=T^D, fixed S and all previous residual, marked and Poitou–Tate conventions. The new strict test is credited to A210 and independently replayed and reviewed by CB93 (not a new C computation). Let F_n=H^1(G_S,L/2^n), K=H^1(G_S,L), I_n its residual image at precision n, B=H^2(G_S,L). Write B_f for the fine kernel in B and D=B_f^vee, the discrete primal fine group. S_j is the **primal** strict group embedded in D; S_0=0. Distinguish the strict group from a general subgroup of locally integral classes.

## AP145. Incorporation, audit and implication for the determinant

A210 constructs actual global cochains in the finite overgroup with quartic correlations of E[8], and imposes the local trivializations and two auxiliary global reciprocity constraints. Only mask 3, namely c1+c2, survives in its four frame cases. The obstruction applies to every correction to the candidate long class, not merely to AP140's particular mod-16 representative. The decisive parity at 5 is not a free radical choice: in the normalized Tate chart t~1/(16λ), x(A4)=λX(t^(1/2)) has leading term -1/(4t^(1/2)). Its unit is +1 mod 5 and λt≡1 mod 5, so the λ-root offset is even in either inversion convention. The use of the actual frame cosets and of a finite overgroup containing the actual image, without asserting its surjectivity, is essential. The compact-support pairing with the binary defect of the lifted cochain gives the obstruction, and δ_2(I_5)=4B_f[8] annihilates the possible short-factor ambiguity at that step. This is an audit of those decisive proof interfaces and of the recorded independent checker, not a new independent rerun of the full A210 arithmetic calculation.

Thus, in the four norm coordinates c_i modulo five integral torsion residuals,
    I_6=I_7={c_1+c_2=0} inside I_5,
    I_8=I_infty={c_1=c_2=0} inside I_5.
The dimensions are 35,15,11,9,9,8,8,7 and thereafter 7. The 714 direction has no strict order-32 lift at modulus 64. There is no order-64 strict lift either. K has free rank two, with torsion (Z/2)^5. The primal fine group is D=C16⊕C8⊕C2², and B=C2^20⊕C4^4⊕C8²⊕C32⊕C128 (order 2^46). By the coefficient exact sequence the full integral image K/2^m K in F_m is reached at F_(m+7), and seven is minimal (the order-128 summand). Do not confuse coefficient inclusion (injective on modules) with injectivity on H^1. The specific strict-group injection follows separately from the invariant-boundary argument in CB86. The order inequality in the CB81 argument suffices and was corrected in the main audit.

All global integral three-mark determinants on this fiber are identically zero, since K has rank two. Adding finitely many good auxiliary primes cannot change K: at good primes away from 2 the local rational unramified coinvariants vanish by weight, as do the inertia terms by the distinct tame-inertia weight; integral inertia classes must vanish as the module is torsion-free with trivial inertia action. Thus this is a genuine obstruction, not merely a large finite determinant divisor. It does not exclude other coefficient objects or a rank-two determinant with new marked rows.

The normalized ideals of η,H' are 4 Z_2, and Z' lies in 8 Z_2. On the primitive generator y_0 of the η-kernel in K/torsion, write H'(y_0)=8b and Z'(y_0)=8d. The exact original two-zero Z-ideal is zero if b≠0 and 16d Z_2 if b=0. CB95 reduces the first potentially decisive digit θ(c_3)=b mod2 to (q_3(F))_1 on the actual primal globalization at modulus 64 with local value 4(H'-η) at 2, binary included corrections at 3,5,43, and zero elsewhere. That actual global cochain and its bit have NOT been computed here. The finite-group stabilization is not a stopping criterion for an exact 2-adic zero. The CB95 obstructions rule out obtaining the primitive dual lift from the elliptic division field plus any rational Kummer radicals, or using the elementary affine radical quotient for the actual local signed moment at 16. No claim to resolve θ by independent local assignments or via an overgroup that omits its phase.

## AP146. All synchronization ranks and cardinalities

Extend AP141 using the newly determined strict filtration, not arbitrary independently chosen local representatives. For n>=m>=1 write J_(n,m) for the residual image of global classes in F_n whose *entire* reduction in F_m lifts integrally locally at every place. Put j=n-m. The boundary calculation of AP141 gives
    δ_2 J_(n,m)=2^(m-1)(B_f[2^m]∩2^j B),
and its quotient by the stable residual image is dual to
    2^(m-1)D / (2^mD + (S_j∩2^(m-1)D)).
The identification follows from finite Poitou–Tate and extension of finite 2-primary characters into Q_2/Z_2. No coefficient reduction image is being asserted to equal a locally liftable subgroup merely because the residual dimensions agree.

Let x generate the strict order-16 714 factor (CB81), and y be the specified A185 119 root of order eight (CB86). They generate the two long cyclic summands of D; choose any splitting of the other two order-two summands complementary to these. This splitting is only for the following group calculation. In particular 2D is canonically generated by 2x and 2y. The sizes/types of S_j from the strict calculations are
    j=0,1: 0;
    j=2: C2²;
    j=3: C4⊕C2²;
    j=4: C8⊕C2²;
    j=5: C16⊕C2³;
    j=6: C16⊕C4⊕C2²;
    j>=7: D.
Reduction is multiplication by two on these embeddings; hence S_j contains the full subgroup of <x> allowed by its order bound 2^(j-1) for j>=1. At j>=5, S_5=<x>+D[2], S_6=<x>+D[4], by their sizes and CB86/A210.

For j<=4 no nonzero pure y-multiple is in S_j. Here it is necessary to distinguish a pure y-multiple from a short generator containing a y-socle component. In fact CB86's explicit γ representing y in T/8 has odd toric Frobenius value at 17 and 17^5−1 has 2-valuation four. The representative 8γ of 4y in T/16 would require
    (17^5−1)v_0 = 8γ(F)_0 mod 16,
impossible. The same invariant-boundary argument as CB86 shows that no other representative can change strictness: the included representative reduces to zero mod two, as must every strict class; a nonzero global invariant-boundary ambiguity has nonzero mod-two reduction. Thus 4y∉S_4, and the nestedness and multiplication-by-two imply the assertion for all earlier stages. The identical test excludes 2y in S_5 and y in S_6 (with moduli 32 and 64); their subsequent entries follow from the known containments. For j<=4 any element of S_j∩2^a D, a>=1, has x-component in S_j because the order of the x-component is at most 2^(j-1). Subtract it; the pure y remainder must be zero. For j>=5 the above exact shapes give the same rule with the y subgroup now allowed.

In particular put
    X_j=min(4,max(0,j-1)), Y_j=min(3,max(0,j-4)).
For a>=1,
    log_2 |S_j∩2^aD|=min(X_j,(4-a)_+)+min(Y_j,(3-a)_+).
This does not need the actual short-factor generators at j<=4 to be unmixed. Substitution in the dual quotient yields the closed formula
    dim_F2 J_(n,m)=7 + 1_{m<=4, n<6} + 1_{m<=3, n<8},  m>=2.
For m=1, the extra dimensions beyond seven, as j=0,1,2,3,4,5,6,>=7, are 4,4,3,2,2,1,1,0. This follows from the strict orders and the same intersection formula for 2D, since D/2D has dimension four. In particular J_(n,1)=I_n for n>=4 (not for n=1,2,3). For m>=2 the exact subspaces, not just ranks, are:
* m=2,3: I_5 for n<=5, I_6 for n=6,7, I_infty for n>=8.
* m=4: the synchronized hyperplane c_2=0 inside I_5 for n=4,5, and I_infty for n>=6.
* m>=5: I_infty at every allowed n.
To verify the first two identifications, use AP137/A205's actual J_(5,3)=I_5, J_(5,4)={c_2=0}, containment under coefficient reduction, and the dimension formula. For n=6,7 in the first case J is a subspace of I_n of equal dimension. For m=4,n>=6 and m>=5 the stable integral image is contained and dimensions coincide. Thus the original obstruction to synchronized local integral reductions has been quantified at **all** precisions using the actual long-factor arithmetic.

There is also a cardinality formula before residual reduction. Let N_(n,m) count the global F_n classes whose full reduction in F_m is locally integrally liftable. If σ_j=log_2 |S_j|, equal to 0,0,2,4,5,7,8,9,... for j=0,1,2,..., set
    L_j=20 min(j,1)+4 min(j,2)+2 min(j,3)+min(j,5)+min(j,7).
Then
    log_2 N_(n,m) =
      2n+5+L_j + 9-σ_j-(4-m)_+-(3-m)_+
      +min(X_j,(4-m)_+)+min(Y_j,(3-m)_+).
Indeed δ_(2^n) is onto B[2^n], with kernel K/2^nK of order 2^(2n+5). Multiplication by 2^j has kernel B[2^j] (order 2^L_j) on this boundary group, and the acceptable image is B_f[2^m]∩2^jB, dual to D/(2^mD+S_j). Taking orders gives the formula. This refines AP141 without requiring a new global cochain or a new numerical splitting field. It is specific to the stated curve and arithmetic inputs. The checker enumerates finite group models with possible short y-socle mixes and verifies the formulas for 0<=j<=10,1<=m<=10 (440 model cases); the proof above is what identifies the formulas on the actual group.

Sources: [A210 strict proof](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-strict-714-stable-rank.md), [A211 finite filtration](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/2a815ce5fe19f444e02ca284b6c149ba084ec9bb/checkpoints/CP-A36-finite-filtration-and-two-zero-test.md), [CB93](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b57c608305040fe2c1dbb6f6c6b813cad05e537b/research/grh-comparison/79-exact-stable-rank-and-coupled-tail.md), [CB86](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b57c608305040fe2c1dbb6f6c6b813cad05e537b/research/grh-comparison/71-strict-precision-prime-range-and-entropy.md), [CB95](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/b57c608305040fe2c1dbb6f6c6b813cad05e537b/research/grh-comparison/82-marked-digit-and-truncated-prime-tail.md), AP137/AP141 and A205–206. Credit A and Main for solving the strict test; the all-precision synchronization consequence is the C extension.
