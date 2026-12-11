# RA194 — Reduced Hodge residue versus the two original Frobenius-depth jets

E-034 / H-001 / D interface. Use the actual AHE1–2 and AHE8 of H02 e52e55603a0d5b40212d2d13fc8dc38ac2ab4545, and AHE6–7's fixed-field stable-size barrier at small dyadic depths. This note gives a relation-sensitive local comparison on the genuine framed Legendre moduli chart, with an explicit finite charge for trying to use one common full-depth splitting. It is not a map identifying the Hodge extension with CB100 or a proof of either independent positivity gate.

## 1. Typed local moduli comparison

Work at p>=5 on the actual small-cusp Legendre chart E_x with equation y^2=X(X-1)(X-x). Use its given invariant differential frame, and the short Weierstrass/second-kind frame of AHE8 obtained by completing the square and shifting the x-coordinate. The actual invariants are

    c(x)=16(1-x+x^2),
    d_6(x)=32(1+x)(2x-1)(x-2),
    D(x)=c(x)^3-d_6(x)^2=27648 x^2(1-x)^2.

Here D=1728 Delta. The other cusps use their actual oriented charts; we do not identify their invariant differential frames without a change-of-frame map. In these coordinates AHE8's Gauss–Manin/KS form and nodal splitting centre are exactly

    B=(2c dd_6-3d_6 dc)/D = dx/[2x(x-1)],
    R(x)=d_6(x)/c(x),
    R(x)-4=2x(2x^2-5x-1)/(x^2-x+1).

These identities are by direct polynomial differentiation; dd_6 is the first differential of d_6. Thus R'(0)=-2, and the logarithmic coefficient of B in dx/x is a unit at the active cusp. On pZ_p, the divided difference of R at any two distinct arguments is -2 modulo p, since its denominator has unit constant term. In particular

    v_p(R(y)-R(z))=v_p(y-z)   for y,z in pZ_p, y!=z.     (194.1)

This is the actual residue direction of the Hodge splitting torsor, not a scalar readout added to the Kummer coefficient. For a fixed lift parameter T=12m-b_2, AHE8 gives the projected connection a_T=-dlog(D)/12-T B/12, or -dlog(c)/4+(d_6-Tc)B/(12c). Its displacement when the splitting varies at fixed moduli point is exactly -(delta T) B/12, retaining the nonzero KS direction. On the real moduli fiber AHE8's independent metric gives 2||a_T-a_Theta||_hyp=A|T-Theta|/(12pi), the full physical size of the specified lift. This comparison uses the *given* Hodge metric, not a new scalar norm optimized from the target height.

For clarity about the enhanced node conormal, at any prime where c is a unit one has the exact identity, writing Z=d_6-Tc,

    D=c^2(c-T^2)-2Tc Z-Z^2.

Hence (D,Z)=(c-T^2,Z)=(c-T^2,d_6-T^3) as local ideals. Both conormal directions must be retained. At an active cusp, the ordinary reduced residue lattice is the congruence T=R(x) mod p by AHE1/AHE8, whereas the pullback of the ordinary moduli jet requires T=R(x) mod p^(v_p(D)). No replacement of the actual regular-model ordinary lattice by the full discriminant-depth jet is made.

## 2. A new exact obstruction for the common full-depth splitting at the two actual endpoints

Take v_p(x)=d>=1. The two genuine unmodified Frobenius lifts are x_0=x^p, x_1=1-(1-x)^p. The binomial expansion gives v_p(x_0)=pd, v_p(x_1)=d+1; since p>=5, pd>d+1. Thus (194.1) yields

    v_p(R(x_1)-R(x_0))=d+1.                           (194.2)

The two actual discriminant depths in their specified common framed moduli coordinates are 2pd and 2(d+1), not the half-depths pd,d+1. The reduced-residue congruences T=R(x_i) mod p are compatible; both centres reduce to 4. In contrast the two full-depth ordinary-jet cosets

    R(x_0)+p^(2pd) Z_p,     R(x_1)+p^(2d+2) Z_p

are disjoint. They admit a common T after relaxing the smaller modulus from p^(2d+2) to p^(d+1); the minimum sum of the exponent reductions of the two moduli required for compatibility is exactly d+1. Indeed cosets with exponents e_0,e_1 meet if and only if their centre difference is divisible by p^min(e_0,e_1). By (194.2), compatibility requires min(e_0,e_1)<=d+1. The most economical such reduction is the smaller one. Equivalently, if one retains both full-depth lattices, the difference of any two admissible T_i has exact order d+1; its coefficient-level relative residue does not disappear. This is an affine-lattice charge on this specified common-frame splitting problem, not an obstruction to having two different actual coefficients with their own marked maps.

The first-order variation of AP171 is also retained. On R=Z_p[s]/s^2 replace x by x(1+s) in both lifts. The two linear coefficients of R(x_i(s)) are

    R'(x^p) p x^p,   R'(1-(1-x)^p) p x (1-x)^(p-1).

The first has valuation pd+1 and the second d+1. Thus the difference has exactly valuation d+1 also in its first relative coefficient. This checks the actual transverse relative deformation rather than an artificial equality of the endpoints. At the AT-1 p=5 cusp x=215/96,d=1, the unmodified half-depths 5 and 2 give discriminant moduli 5^10 and 5^4; the centre difference is exactly of order 5^2. The minimum full-depth common-frame congruence relaxation is two 5-layers. The calculation is independent of the unknown higher weighted FW mapping complexes; it must not be used to replace them by the Hodge residue torsor.

## 3. Relation-sensitive metric and precise limitation

Unlike RA190's Hodge-filtration reductions, the actual affine coordinate Z=d_6-cT detects the splitting T. But it is not itself the real Chern defect. The latter is (Z-Z_Theta)/c, where Z_Theta=d_6-cTheta, with the fixed geometric scale A/(12pi). The shift by the actual Chern splitting and division by c cannot be erased by using only the integral Pfaffian or Gram determinant of the conormal pair. In particular on an arithmetic point the integral image of the T-lattice under Z has an extra multiplier c in the chosen frame (and the reduced residue condition adds the actual p-layer). At good places c can be nonunit; the unit comparison in (194.1) is only on the active chart. This gives a concrete test for proposed independent finite-real conormal targets: the actual residue direction is retained, the full-depth common splitting incurs the above charge, and the real shift is the geometric Theta, not the nodal centre 4 or d_6/c. Treating the two centres as identical would remove genuine data.

We do not have a new nonzero affordable morphism to the higher compact-support marked object, nor an independent lower bound for the real affine Chern deviation on the admissible arithmetic progression. The latter is precisely H02's open problem; its low-dyadic AHE7 equality shows that stronger RMS separation alone does not solve the arithmetic degree inequality. The new comparison is on the genuine Hodge moduli torsor and its relative variation, not on a substituted global F-gauge. No arithmetic Chern inequality, generic semistability or polarization transfer is asserted on an unverified supported object.

Source and verification: H02/AHE8's explicit connection, moduli jet identification, reduced-residue lattice and geometric metric are used at their stated scopes. The Legendre identities and actual cusp divided-difference/valuation argument are proved above. The exact companion checker verifies the invariant and KS polynomial identities at the indicated finite integer inputs (not used as a substitute for the polynomial identity), plus the RA191/192/193 calculations. No re-certification of H02's near-splitting intervals or a numerical global size estimate is claimed.

## Publication refresh

AKS37 (CP080) supplies the actual pure flat Tate frame and the balanced-pencil negative control; C35/AP180 supplies an overlapping genuine reduced-residue local KS bridge. Credit these stronger typed geometric inputs. Formula (194.2) is a separate exact affine congruence-cost test in the common framed Weierstrass coordinates. It does not construct the required geometrically forced small m=1 or m=2 cup into CB100's actual D^2. The independent lower degree, actual simultaneous marked map and H's full-size inequality remain open.
