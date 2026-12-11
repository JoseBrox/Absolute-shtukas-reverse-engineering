# AP176 — A genuine ordinary weighted-product descent obstruction on the first overlap

C35 / C-036. Pins C34 c39c9efc522e98a668349c59ace02acd77b0d579, Main CP079 034aad07367f2936482a58effb79f72dffaf60cb, A41 adc4c6d2b8c97064f58e08ff07bff316e123d017, E25 5a50d8746fe3d1f175340df58e68ac0acaff4a5b. Use AP171–172, RA187 and A232. The positive-order finite row already has an ordinary **weighted cup** obstruction, not just a section obstruction. This excludes the direct ordinary raw comparison with the same pulled-back root-frame coefficient and the prescribed row maps. It does NOT exclude a different log coefficient, a supported pushforward with correction, or equality after the total original moment trace.

## 1. A useful scalar test in actual syntomic cohomology

For a discrete p-complete ring S, let K(u) in H^1_syn(S,Z_p(1)) denote the actual Kummer class of a unit u and K_M its reduction modulo M=p^n. Let [g]_M in H^0_syn(S,Z/M(1)) be the class of an actual M-th root of unity g in S. Then

    beta_M([g]_M cup K_M(u)) = K(g) cup K(u)

in H^2_syn(S,Z_p(2)), up to the immaterial convention sign for beta_M. Here beta_M is the connecting map of multiplication by M on the integral weight-two complex. This assertion is about the finite syntomic coefficient and its integral Bockstein, not the ungraded tensor product of two killed abelian groups. Indeed Bhatt–Lurie, Theorem 7.5.6, identifies the weight-one complex with the derived p-completion of RΓ_et(S,G_m)[-1]. In the unreduced G_m complex the connecting map on an M-torsion section in its modulo-M cone is its original unit class. Completing gives beta_M([g]_M)=K(g). Since the second factor is the reduction of an integral class, the cochain Leibniz identity for the coefficient triangle gives the displayed formula. No assertion that Z/M(2) is a finite flat group scheme is used.

The Hodge projection of the right-hand side is

    dlog(g) wedge dlog(u) in H^0(L wedge^2 L_(S/Z)^wedge_p).

For clarity this uses the **filtered** de Rham specialization and its Hodge grade, not the ordinary unfiltered de Rham cohomology class of this form. Bhatt–Lurie, Construction 5.5.3 and Notation 5.5.4, give the multiplicative filtered comparison; Theorem 7.6.2 identifies its action on units and Remark 8.4.16 gives the syntomic-to-derived-Hodge map. These statements apply to animated commutative rings, not only smooth rings; in characteristic p the target H^0 maps naturally to ordinary Omega^2_(S/F_p). Equivalently, on the universal smooth two-unit torus the images of the two Kummer classes are the two logarithmic differentials; pull the actual multiplicative comparison back to S and pass to H^0 of the derived Hodge grade. No Cartier-smoothness or regularity assumption is made on S. If this ordinary two-form is nonzero, the original finite weighted scalar cup cannot have been zero. One must not replace this test by the class in unfiltered ordinary de Rham cohomology, where the displayed wedge can be exact.

Reference audit: Bhatt–Lurie, *Absolute prismatic cohomology*, [arXiv:2201.06120v1](https://arxiv.org/pdf/2201.06120), Remark 5.1.2 and Prop. 5.2.3 (printed pp.115,120), Thm. 7.5.6 (p.184), Thm. 7.6.2 (p.186), Remark 8.4.16 (pp.201–202). The theorem statements and these PDF page images were inspected. The multiplication of the Hodge projection follows from the actual filtered algebra comparison, not from an inferred multiplicative structure on an isolated degree.

## 2. Apply it to the actual first-root overlap at p=5

Use the original AT-1 root channel x=215/96 at p=5, depth d=1, actual first row l=1, eps=+1 (the negative sign also works). AP171 computes t=5u and u mod5=3. M=5 or25. Base root atlas B with r^M=5. The ordinary literal and saturated row algebras are

    C=B[Z]/(Z^M-r^M u),
    D=B[V]/(V^M-u), Z=rV.

The actual ordinary truncated coefficient is pulled back from B. Adjoin the same finite flat splitting cover of AP171 (T_i^M=u_i^2) to all rings; denote its base by B'. The old proof of the section obstruction uses these same ordinary root frames. RA187 computes the ordinary first overlap as

    O=D tensor_C D = D[g]/(g^M-1,r(g-1)), V_2=g V_1.

Here and below the same B' base change is understood. The two pullbacks of the Kummer class of 1-Z coincide **because the actual Z is the same on the overlap**. The two finite sections a_1,a_2 have the same top value 2 and bottom ratio g^4 in the common split coefficient. Projection onto the first-bottom monomial in the fourth symmetric power is an actual map in this split gauge (ordinary symmetric multiplication over the mod-M coefficient ring; 4! is a unit at 5). After the final twist by the Kummer factor, the corresponding component of the difference of the two weighted cups is exactly

    alpha = [g^(4*4*2^3)]_M cup K_M(1-rV_1)
          = [g^128]_M cup K_M(1-rV_1)

in H^1_syn(O,Z/M(2)), with a possible inverse convention on g. In particular there is no contribution of another mixed monomial to this projection. This is a genuine degree-one weighted product of the actual maps of AP171, not an ordinary ring multiplication of a scalar V^4 by a logarithm. The use of the weight-one finite flat comparison identifies g^128 with the actual morphism into the finite Tate line; the two Tate lines in this projection multiply into the weight-two twist.

Specialize the first-order disk at its marked point, reduce to characteristic 5, and use the explicit ordinary ring test

    S=F_5[X,Y]/(X^2,XY,Y^2),
    r -> Y, V_1 -> 3, g -> 1+X.

This is a map of the actual overlap rings: r^M=0, V_1^M=3, g^M=1, r(g-1)=0. The coefficient splitting roots T_i may all be specialized to their actual residue roots 4, since u_i mod5=3 in each AP171 channel. For eps=-1 use V_1=-3. This test is intentionally nonregular; the absolute animated-ring syntomic and Hodge comparisons above are applicable. It can also be evaluated on the derived first overlap by the canonical map from that animated ring to its ordinary pi_0. Thus a homotopy equating the two actual pullbacks on the full derived ordinary overlap would imply equality on this test.

In Omega^1_(S/F5) the differential relations are X dX=0, Y dY=0 and X dY+Y dX=0. Taking exterior squares gives

    Omega^2_(S/F5) = F_5 (dX wedge dY),

because its coefficient annihilator is exactly (X,Y). In particular dX wedge dY is not zero. The Bockstein Hodge image of alpha is

    dlog((1+X)^128) wedge dlog(1-3Y)
      = -384 dX wedge dY = dX wedge dY in F_5.

(The units have constant term 1; the maximal ideal kills the two-form.) Hence alpha is nonzero on this actual test, for M=5 AND M=25. At M=5 its order is exactly 5; at M=25 this test only detects nonvanishing, not its exact order. The sign of the root ratio cannot affect nonvanishing.

Thus there is no ordinary cohomology class on C, with this same pulled-back fourth symmetric coefficient, whose pullback is the actual saturated weighted row class. The two pullbacks of such a class would agree, contradicting the preceding nonzero projection. This holds even before asking for the Frobenius endpoint homotopies or an unrestricted higher totalization. The argument is a necessary overlap test for the full derived descent and is stronger than AP171/RA183's obstruction for the weight **section** alone.

## 3. General range and relation to the defect-branch null

The same argument on an odd matching prime p with root atlas r^M=p, contact v=dl>0, and fixed same-frame k-th symmetric row gives first-bottom exponent c=4 k(2l)^(k-1). On the ordinary first overlap r^v(g-1)=0. Specialize unit roots to constants in a perfect residue field k_0 (allow a finite extension) and take

    S_v=k_0[r,X]/(r^M,X^M,r^v X),
    g=1+X, V_1=Vbar nonzero.

The module of ordinary two-forms is

    Omega^2_(S_v/k_0) = S_v/(r^v, v r^(v-1) X) (dX wedge dr).

Indeed the p-power equations have zero derivatives, and exterior multiplication of d(r^v X) gives exactly the two listed annihilator coefficients. The first-bottom Bockstein Hodge image is a unit times

    -c v Vbar r^(v-1) dX wedge dr.

It is nonzero whenever p does not divide c v and 1<=v<M: the monomial r^(v-1) is not in the displayed monomial ideal. This includes the stated actual p=5 row. This is only a sufficient nonvanishing criterion: if p divides c or v, or v>=M, failure of this Hodge detection says nothing about the original higher class.

The obstruction restricts to zero on r^v=0 (Kummer factor then 1), and to zero on g=1 (the section difference vanishes). That fact is fully compatible with RA187's observation about the individual defect branch. What fails is excision for this weighted product on their singular gluing. The form above is the mixed cotangent contribution at the crossing. It is not valid to infer a nullhomotopy on O from the separate trivializations. The exact derived overlap Tor of RA187 is still needed for a different derived/log carrying construction. No assertion that all of it is detected by this two-form is made.

This proof uses both of the specified finite coefficient factors in one cohomology operation. In particular the unweighted norm of 1-Z can still have the ordinary AP165 transfer and the saturated coefficient trace still exists by AP166/RA183. A weighted moment trace can kill this obstruction, or a differently defined higher supported coefficient can contain its correction. We do not infer nonvanishing of the total original theta moment or its pushforward. Any claim of **direct unscaled same-frame row equality before transfer** on the literal ordinary nerve, however, must now fail this exact p=5 test. The next comparison must explicitly account for this mixed boundary term, and not only its two restrictions, the coherent conductor map of A232 or the ordinary relative cotangent index AP172. Retain the original source ideals, both genuine endpoint/Frobenius arrows and both integral marked cup homotopies; potentially good dyadic inertia AP149/158–159 is unaffected.

No full supported comparison or project gate is closed.
