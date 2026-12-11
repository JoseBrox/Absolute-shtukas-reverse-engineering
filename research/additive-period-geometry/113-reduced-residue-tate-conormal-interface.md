# AP180 — Exact local AHE8/Tate conormal interface, without changing the three endpoints

C35/C-036. Credit H02/AHE8 for the actual reduced-residue moduli jet torsor and independent Hodge metric, AP160/171 and AKS28 for the three original relative Kummer unit deformations. This gives a typed local comparison of the **vertical splitting-torsor variation** with the corresponding pure Tate logarithmic direction. It does not identify H's ordinary reduced-residue extension with the full supported weight-four coefficient or its marked regulator.

At p>=5 on a multiplicative Tate chart, use an integral invariant differential and the corresponding unit invariants c=c4,d=c6. Write D=c^3-d^2, T for the actual splitting coordinate of AHE8, and Z=d-Tc. For the actual Tate period q (the square of the half-nome in AP160), let

    J(q)=q^(-1)+744+196884 q+...,
    P(q)=q J(q) in 1+q Z[[q]],
    L(q)=q P'(q)/P(q)-1 in -1+q Z[[q]].

The standard integral Tate j expansion gives the exact log differential dlog j=L(q) dlog q. This converges on the actual small chart and L(q) is a unit. AHE8's projected connection therefore satisfies exactly

    a_T + (1/4) dlog c = (Z/(12d)) L(q) dlog q.              (1)

Here D is the smoothing equation with its actual depth, and Z is the splitting-residue numerator; neither is replaced by the other. The ordinary regular-model condition Z=0 modulo the reduced prime is exactly AHE8's condition, not divisibility by D. Pulling back the full-depth ordinary jet condition still costs the index p^(v_p(D)-1) stated there.

For the vertical tangent of the splitting torsor (keeping c,d,q fixed), variation by T -> T+epsilon gives

    a_(T+epsilon)-a_T = -(c/(12d)) L(q) epsilon dlog q.    (2)

The multiplier of epsilon in the canonical log q frame is a unit. Thus, with the indicated frames, the vertical derivative is an integral isomorphism to this log cotangent line. This uses precisely the KS map in AHE8; it is not an arbitrary rescaling of the marked Hodge metric. Equivalently on the enhanced family with independent variable xi=Z/d, the exterior derivative of (1) is

    d a_T = (1/12) dxi wedge dlog j
          = (L(q)/12) dxi wedge dlog q.

The identity is on the relative logarithmic chart. It shows the two independent conormal directions remain coupled in the projected connection, even though its residue vanishes on the reduced divisor for admissible ordinary splittings. It gives no ordinary unfiltered cup evaluation at a real point.

Apply (2) to each of the original three channels q_i(z) of AP160. Their relative unit extensions are the genuine Kummer periods U_i(z)=q_i(z)/q_i(0). With the trivializing differential dz at the fixed point z=0, their relative logarithmic derivatives are C_i=(d/dz)log U_i at zero. Thus the vertical derivative of the Hodge projected connection on this relative disk is

    delta_T a_(T_i)|_(z=0) = -(c_i/(12d_i)) L(q_i(0)) C_i delta T_i dz,

where c_i,d_i in this formula are the two **Weierstrass invariants**, not the contact depths. This formula uses the actual endpoint units, not an equal-contact endpoint. At the AT-1 p=5 row of AP171 the three half-nome derivatives modulo 125 are (46,5,21); for q=t^2 the corresponding C_i are (92,10,42) modulo 125. Hence the three multipliers of the vertical variations have valuations exactly (0,1,0) in the indicated integral Weierstrass frames, since all the other factors are 5-units. The middle Frobenius endpoint costs one genuine factor of 5 on the relative disk. This precise type/valuation statement uses the already executed AP171 calibration, not a new numerical real period calculation.

In the frozen relation of AKS28/AP160, the sum of the actual C_i with its Kummer relation coefficients is the nonzero deformation computed there. Equation (1) does NOT replace those coefficients by a common residue numerator: the three factors Z_i/(12d_i) and their variations are different and must all be transported. In particular this local calculation does not identify either original supported theta ideal, either native Frobenius arrow or either original marked cup homotopy. The AP176 mixed overlap obstruction is unaffected. Potentially good wild 2 still requires AP158–159, and this calculation at odd p does not modify that descent.

At infinity AHE8 supplies its exact norm identity for the Chern splitting on H's actual Hodge torsor. The above finite comparison does not imply a bound for the real regulator on CB100's marked line, or a rational global morphism identifying those two lines. AP179 and AP175 control finite degree-one carrying lengths but not full determinant/regulator terms. The missing global comparison must retain these costs and the independently specified real metrics. No central promotion.

**Publication update (CP080):** Main independently supplies the stronger exact integral horizontal Hodge correction on the canonical Tate frame in [AKS37](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/adb70887a6a3c0533b3d169d1b91439bb3ed592a/research/grh-comparison/103-marked-pencil-and-tate-hodge-interface.md), including the exact flat bottom v+(1-E2(q))w/12. The present vertical splitting-coordinate derivative and actual endpoint valuations complement that result, not a priority or stronger pure-frame claim.
