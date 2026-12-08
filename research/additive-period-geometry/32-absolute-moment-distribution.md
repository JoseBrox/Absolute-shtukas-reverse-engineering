# AP58 — An absolute distribution test for the higher period identification

> **C15 status update.** [AP63](37-monodromy-vertical-specialization.md) gives a new rational specialization proof by horizontal monodromy and actual moment contraction, using modern Guo–Yang/Liu–Zhu theorems. The historical comparison-ring identification described below is still uncertified; the rational explicit formulas now have a separate proof with those stated theorem dependencies, pending independent review. This does not identify the full horizontal integral coefficient or remove its source ideal.

**C-007, CP-C14.** The distribution theorem below is in actual Galois cohomology and its intrinsic semistable parameter spaces. It does not need the disputed comparison-preserving map in AP47. The analytic rigidity statement gives a smaller, precise alternative to that gap; it is not itself a proof of analyticity or of the modern annular connection identification.

## AP58a. Distribution including the coefficient prime

Let K/Q_p be finite, w in K with 0<|w|_p<1, L_w the rank-two Kummer extension and P_k(w) the actual integral moment of AP34a with coefficients Sym^k L_w(1). For a positive integer m let R_m(w) be the finite étale root scheme z^m=w. There is a natural map on every factor
\[
 L_z\longrightarrow L_w,\qquad \text{top}=1,\quad\text{bottom}=m
\]
induced on the finite Kummer coefficient by (a,Z) -> (a,Z^m). Denote its symmetric power, including the unchanged final twist, by Ψ_m. Then
\[
 P_k(w)=\operatorname{Tr}_{R_m(w)/K}\bigl(\Psi_m P_k(z)\bigr).
 \tag{58.1}
\]
The transfer is sum of actual corestrictions over the field factors; it involves no inverse degree. In particular m=p is allowed.

To prove this before taking the limit, use coefficient modulus M=p^r. The iterated finite root scheme z^m=w, X^M=z is X^{mM}=w. Under X -> Y=X^m it maps to Y^M=w with fibers X^m=Y. The finite section (1,X) maps to (1,Y). The norm of 1-X over that fiber is 1-Y, by the monic polynomial evaluated at 1. Thus the Kummer class trace, multiplication by the fixed transported coefficient (1,Y)^k, projection formula and composition of the finite étale transfers give precisely P_{M,k}(w). Everything works even when p divides mM, since the finite root schemes are over the characteristic-zero fields and all roots in question are nonzero and different from 1. The equality is compatible with the M-reduction and transition norms, giving (58.1).

Write s_{k,j}(w) for the actual Hodge-adapted filtered-minus-Frobenius-fixed parameter, j=0,...,k, in the conventions of AP22/AP38. These parameters exist without their proposed explicit values: all the relevant rational local extensions are semistable by AP22a and their projected Kummer valuations are zero. The top projection of the moment is κ(1-w). In the intrinsic eigenframe a_w,b_w the pure basis is a_w^{k-j} b_w^j times the final Tate twist; in the Hodge frame replace a_w by a_w+log_p(w)b_w. The logarithm has log_p(p)=0 and is extended to every finite K. This is the frame correction of AP38, proved for the pure rank-two Kummer representation itself and not for the relative polylogarithm.

The map L_z -> L_w sends the eigenvectors a_z,b_z to a_w,m b_w, since the Tate eigenvalues differ and the maps on top and bottom are 1 and m. It has the same diagonal scaling m^j in the indicated Hodge frames because log_p(w)=m log_p(z). Corestriction of the parameter of a zero-monodromy-top extension is the field trace: the exponential exact sequence
\[
0\longrightarrow \mathbb Q_p\longrightarrow B_{\rm cris}^{\varphi=1}
\longrightarrow B_{\rm dR}/B_{\rm dR}^+\longrightarrow0
\]
after tensoring with the coefficient identifies these parameters with the Bloch–Kato exponential image (there is no phi=1 pure invariant and Fil^0 of the pure is zero, as in AP22/A96). Its connecting map commutes with corestriction, by the coset-sum formula on cochains. Equivalently trace the strict filtered extension after restriction to a common Galois splitting field and use additivity of the unique fixed and filtered lifts. The resulting trace in the indicated rational Hodge basis is the ordinary field trace. Thus (58.1) gives the **unconditional** identity
\[
 s_{k,j}(w)=m^j \sum_{z^m=w}s_{k,j}(z).
 \tag{58.2}
\]
The sum is over geometric roots in an algebraic closure, or equivalently the sum of field traces over factors of R_m(w). This is an identity of actual period parameters, not an asserted formula for them. The case k=0 has s_{0,0}(w)=log_p(1-w), in agreement with the sign convention in AP38.

## AP58b. Single-annulus rigidity

Here is a precise **sufficient** analytic comparison test. Fix p,k. Suppose that for each j there is a rigid analytic function f_j on the closed annulus
\[
             p^{-2}\le |z|_p\le p^{-1}
\]
over Q_p, whose values at every classical point over every finite extension K are the actual s_{k,j}(z) above. This is an analytic compatibility requirement, not merely interpolation at Q_p-valued points. Then (58.2) already forces
\[
 f_j(z)=c_{k,j}\operatorname{Li}_{j+1}(z),
\qquad \operatorname{Li}_r(z)=\sum_{n\ge1}z^n/n^r
 \tag{58.3}
\]
for constants in Q_p, and the same formula holds at every actual classical point with v_p(z)>=1.

Indeed for each integer m>=1 the finite étale power map from the annulus to the annulus m<=v_p(w)<=2m gives the rigid analytic field trace of f_j, times m^j. At every classical point its value is (58.2). On intersections these functions agree, by agreement at all finite-field-valued classical points and the identity theorem for reduced affinoids. The nested-overlap annuli cover v_p(w)>=1 with w nonzero, giving a rigid analytic function on that punctured disk. In its Laurent expansion f_j(z)=sum_{n in Z} a_n z^n, (58.2), after base extension to a field containing the mth roots of unity, gives
\[
                  a_n=m^{j+1}a_{mn}\quad(n\in\mathbb Z).
\]
The equality is of analytic functions on the domain; it can also be checked by comparing Laurent coefficients on any smaller closed annulus. Taking m>=2 kills a_0. Taking n=1 gives the positive coefficients a_m=a_1/m^{j+1}. Taking n=-1 gives a_{-m}=a_{-1}/m^{j+1}; along m prime to p this cannot satisfy Laurent convergence even on the initial annulus unless a_{-1}=0. This proves (58.3).

The constants are determined by one additional connection compatibility on the same initial annulus:
\[
 f_0=\log_p(1-z),\qquad
 z\,df_j/dz=-(k-j+1)f_{j-1}\quad(1\le j\le k).
 \tag{58.4}
\]
The first formula is unconditional by top Kummer projection. If the second holds, differentiation of (58.3) gives c_{k,j}=-(k-j+1)c_{k,j-1}, hence c_{k,j}=(-1)^{j+1}(k)_j. Thus the full intrinsic formula (38.1) follows, including the pure Hodge-to-eigenframe shear, and application to the actual sum AP34b gives all AP32 coordinates. The argument works at p=2 and does not normalize the separate pure ideal source factor AP36.

This reduces an independently verified replacement for AP47 to two sharply scoped tests on **one** annulus, for the actual modern realization of the multiplicative moment: (i) rigid analyticity of its intrinsic Hodge-adapted parameter functions over all finite fields, and (ii) the triangular derivative relation (58.4). AP53 supplies actual associated annular analytic log-prismatic coefficient crystals; their mere existence does not prove (i) or (ii). The classical relative isocrystal connection has the indicated recurrence for its explicit primitive, but one must identify the modern comparison's fixed lifts and filtered frame before importing that recurrence. In particular a locally analytic function on Q_p-valued points alone is insufficient for the Laurent argument. This is a genuine unconditional distribution result and a conditional uniqueness theorem, not certification of the older period-ring map. It also suggests that proving the comparison on the initial annulus for all finite extensions, rather than at every depth separately, suffices.

The proof uses the actual AP34a trace and Kummer coefficient map, local finite étale norm and trace, AP22a/A96's intrinsic semistable classification and the standard Bloch–Kato exponential exact sequence. No historical or modern comparison-ring identification beyond those absolute parameter spaces is asserted. The period-function normalization remains exactly the open comparison task.
