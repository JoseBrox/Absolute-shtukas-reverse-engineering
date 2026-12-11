# AP156 — Higher marked determinant precision and the enlarged A218-character obstruction test

C31 / C-032. Retain the actual rank-two global dual K and the normalization of A211/CB93/CB97. AP148 settles theta(c3)=0, hence b is even. The exact two-zero ideal is still unresolved.

## 1. A shorter finite stopping level for normalized marked minors

Let E_n be the image of the three actual local evaluations (eta,H',Z') on F_n, with each coordinate read modulo 2^n. Let E_K be the integral image. For n>=8 every residual of F_n is the reduction of K by A210. Subtract an integral class with the same residual; the difference is an included class from F_(n-1), with evaluations multiplied by 2. Iterating this gives the exact equality of subgroups

    E_n = (E_K mod 2^n) + 2^(n-7) E_7.

No lifting of each class in F_7 to an integral class is asserted. For F_7 the three evaluations are divisible by 4, and H'-eta and Z' are divisible by 8 (CB80, A210, CB93). Work with the normalized rows eta/4, (H'-eta)/8, Z'/8. Then for every m>=1 their joint image modulo 2^m is exactly the integral image already at F_(7+m). This avoids the longer seven-step stabilization of the **entire class** at the full unnormalized evaluation precision.

More precisely for two F_n lifts of the third and fourth residual directions, n>=m+7, the recursive subtraction above realizes each normalized evaluation column modulo 2^m by an integral class with its given residual (modulo torsion). They give a basis of the free rank-two K by Nakayama. The first/second normalized minor on the basis y1,y0 of A211 equals b, and the first/third equals d. On any such pair of lifts their residues modulo 2^m agree with b and d up to a common odd unit (the determinant of the basis change). In particular since b is even, **the next bit b/2 modulo 2 can be computed from any pair of actual F_9 lifts of the stable residuals** by the first normalized minor modulo 4. For d, its parity remains canonical already on F_7 as in A214; if it is even, its next bit likewise has the F_9 determinant test. This is a finite stopping bound on the actual marked minors, not an actual computation of these lifts or a finite decision of exact b=0. Do not equate the exact two-zero scalar with a finite vanishing residue.

## 2. Enlarged necessary six-character system using A218's genuine finite representative

On the fixed CB72 fiber let Y be an A214-adjusted actual lift of the residual e_3 chi_mu in F_n, n>=7. Let Y0 be A218's explicit genuine F4 representative of this residual. All its pure fourth-power projections modulo 8 agree with Y's. Hence Z=(Y mod16-Y0)/2 is pointwise a genuine global cocycle modulo 8; this division is valid since the residuals agree, and does not divide the full global Y. Use CB73's description of Z mod4, up to coboundary,

    e_1 kappa_4(d_1)+e_3 kappa_4(d_3)+2w.

The even coordinate rows mod4 are unchanged by a coboundary. The pure fourth-power projections of Z vanish mod4, so w_0=w_4=0 (Z_2 is even). Write the six global quadratic characters in order (A,B,D,R,E,F), where the first four are exactly A214/AP148's corrected characters and

    E=d_3=(Y_3-e_mu(g))/2 mod2,
    F=w_2=(Y_2-Y0_2(g))/4 mod2.

Here e_mu(g) is A210's actual signed quartic Kummer coordinate for mu (A218 verifies its sign is +1). A218's witness has Y0_1 divisible by four, Y0_3=e_mu mod4, and Y0_2 mod8 depends only on the elliptic matrix g mod8, since its radical translations all have coordinate 2 zero. These statements can also be checked by the 128-vertex section recursion using A218's five generator values and the mu-translation contribution in coordinate 3. Thus D=d_1. The identities involving E,F are legitimate quadratic characters, not guesses about the uncorrected higher cochain. They are computed from the actual Y in the fixed global marked basis; the same conjugation allowances as AP148 apply to each character.

CB73's necessary and sufficient modulus-8 obstruction equation on Z mod4 implies the three global Hilbert conditions

    (lambda,F+E)=0,    (mu,F+D)=0,    (-lambda mu,F)=0

in additive binary notation for squareclasses. Indeed the odd coordinates of the Bockstein of w give (lambda,w_2)=(lambda,d_3) and (mu,w_2)=(mu,d_1); the even middle coordinate gives (-1,w_2)=(mu,d_1)+(lambda,d_3). We impose all seven local Hilbert evaluations including 2 and the real place. These are additional actual global constraints derived from A218/CB73, not a purported lifting construction through A218's excluded higher overgroup.

At each of the five odd places use the exact tame relation on Y from AP148, and at infinity its involution relation. Impose the mod-2 residual, the three mod-8 pure projection conditions, Y_2=Y0_2 mod4, and read the six characters via their pointwise affine linear formulas, including the exact r0 phase. Test both allowed marked frame cosets at each odd place. The complete affine relation space on the resulting binary patterns is computed by modular row-span membership: for a consistent affine system A x=b over Z/2^n, a proposed affine row holds on all solutions iff its augmented row lies in the span of (A,-b), by Smith reduction (the finite module annihilator double-dual identity). The map to binary pattern coordinates on the affine solution set is affine linear because the preceding congruences ensure all displayed divisions are integral. Thus all affine equations characterize its exact pattern image. The verifier retains the union of the two allowed frame pattern spaces rather than only their common equations.

At modulus 128 and again 256 the common global linear equations on the 42 squareclass bits have rank 33, both before and after the three sets of additional CB73 Hilbert equations. Exactly 512 affine assignments satisfy them, and all 512 satisfy the local frame-union tests. They all give the already established theta expression equal to 1 (hence theta=0 after the A214 constant); exactly 256 give d parity zero and 256 give d parity one. For example in the order (A,B,D,R,E,F), with each character represented by a seven-bit mask on (-1,2,3,5,7,17,43), the two admitted assignments are

    (0,0,0,2,120,0),    (0,114,0,4,12,0).

They give the two different values of (B,2)_2. They satisfy the stated **necessary tests**, not the existence of genuine global lifts; no dyadic higher cochain lifting test or higher global strict-duality obstruction is silently imposed. The point of this enlarged calculation is to rule out deciding d by merely augmenting CB97's local-character pattern test with these particular A218 difference and CB73 constraints. New global lifting information is necessary for this route. The next b digit (normalized determinant modulo 4) and exact two-zero scalar remain open.

Verification: node research/additive-period-geometry/check_c31_six_characters.js, exact ECMAScript modular/BigInt arithmetic; executed at moduli 128 and 256 with all 512 global assignments at each precision, the complete affine local pattern tests in both frame cosets, and the 640 A218 section edges modulo 8. This does not compute a genuine F7/F8/F9 cocycle or verify a new global local-to-global lifting theorem.

Sources: [A211/A214](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1ef51766cc79dfb790588313a9d36aaabe83b3aa/checkpoints/CP-A37-four-frobenii-relative-shifted-determinants.md), [A218](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/19b9151f43e4b17ae8a9918c8dd095ec60208060/checkpoints/CP-A38-norm-pair-odd-phase.md), CB73, CB97, AP148. Their actual arithmetic identifications and rank theorem are inputs.
