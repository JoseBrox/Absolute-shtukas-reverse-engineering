# CP-A48 — Independent IR17 arithmetic replay and next fine boundary

A-040, F0.5c-A/F0.7a. Start A47 67a65dfce3237340fb7c76946ab20baee8dfb576; Main CP083 0de1eb34370c979fd11f9d58a76cc00c2c22576e (scope issue #10 comment 7665249642); publication refresh CP084 feabebe2a32923657e3bd864d8918e83ca1c8757. Read CURRENT, A-040, AGENTS, WORKFLOW, CB109, CP-S06, CP083-T and independent IR79 pin 328e472550620b4750ca10b53ce7845e4556503f, particularly IR2–3, IR9, IR15–18. Start C39 3a87dff68e9fc4bae46e994df17c5521a24142a9, E27 65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030, H06 fe71dd9a85feb4555cd7dfcdb8b4047f8706126f. Publication heads C40 b5fdc5cb4ff16501f10e49de711573f981c4e91d, E28 1ddf14964b1b69805d27f1ccf7f0313ad357d385, H07 64cf0ca844a184b471d5ada12ae038b2b882880a, S07 4d39ac0a589535681dd117daefca7a4d997e4a9c; latest non-A results not independently audited here. No main edit, merge or promotion.

A253 independently reproduces v2(b)=2 and 4|d, hence the exact zero ideal on the actual AT-1 fiber, on the pinned arithmetic inputs. Credit IR15–17 for the original determination. A254–255 give a new fine pairing for d/4. The value of that pairing and IR18's epsilon remain open. See [additional deductions](CP-A48-precision-and-contact.md) for A256–258.

## A253. Independent arithmetic replay of IR15–17

Use E_(96/215), lambda=96/215, mu=119/215, the actual marked basis, Tate/primal lattice T, dual L and strict 714 and 119 classes of A210. Use A243–244's actual y8* and all three original normalized marks eta,H',Z'. Keep the exact finite fine-group and stabilization assertions of A210/A223/CB93 as inputs.

The five new standalone JavaScript scripts in computations/CP-A48 were actually executed in the isolated ECMAScript tool, with matching JSON outputs staged. They independently implement the field arithmetic, modular elimination, tensor coefficients and evaluations. They do not execute the upstream Python scripts. The numerical input points, rational approximations and mathematical phase conventions are of course those of the cited proofs. The earlier Galois image, fine-group identification and integral moment construction are not rederived from scratch. This is scoped arithmetic replay plus review of the relevant mathematical interfaces.

### Strict boundary pairings

ir3_audit.js independently checks the 81 ordered tensor coefficients of the IR2c mod-eight Steinberg decomposition, the 32768 normal forms for the case-3 strict cocycle, all six omitted-offset contractions on the 16384 matrices of H modulo 32, the actual octic marked phases and local primitive equations. In the actual tame field calculations use the leading terms in the actual Tate frame and recover each cancelling factor from its product norm. For nonzero unit terms use F_(p^2) and the explicitly presented degree-eight extension containing the required roots of residue units, with exact two-primary unit logarithms. Retain the scalar primitive's root-product normalization and the transport of the other local primitive in each split quadratic completion. Direct substitution and row-span membership verify the local primitive equations and the independence of the *summed* Artin contraction from primitive choice.

The 576 retained 714 configurations reproduce IR3's grouped values:

| place | count | value modulo 32 |
|---|---:|---|
| 2 | 128 | 16 |
| 3 | 128 | 16 |
| 5 | 64 | 26 (label 7), 10 (label 15) |
| 7 | 64 | 28 |
| 17 | 128 | 16 |
| 43 | 64 | 26 (label 7), 10 (label 15) |

At 5 and 43 the determinant of the local basis change is minus the frame scale. The fixed Weil pairing exponent on the marked 32-division basis forces the SAME label. The sums are 128 and 96, both zero modulo 32. Independent combination of the tables permits a spurious nonzero value. The real contribution is zero by the positive Artin arguments in IR3.

ir15_audit.js expands all 49 ordered tensor coefficients modulo four, checks the row contractions on all 2048 marked matrices modulo 16, and solves and checks the local primitive equations. Its values in order (2,3,5,7,17,43) are

    (64,64,96,32,0,0) mod 128.

The small-place counts are eight each, the odd counts four, sixteen, sixteen, four; each odd result is checked for all eight right-root offsets (320 tests). The split-prime transfer of the local primitive and scalar character corrections are included. No failed offset test occurs. The sum is 256, zero modulo 128; the real contribution again vanishes on the specified arguments.

Thus the two long fine pairings of Delta_8=delta_8(y8*) vanish. IR15 and A244 identify this boundary in 4A[8] for the actual fine kernel A; the short factors are annihilated there. Perfect fine duality with the pinned actual strict 714 and 119 generators proves Delta_8=0. This verifies the actual lifting assertion used in IR16 and supersedes the older unresolved A47 reconstruction of d/2.

### Projected reference and next b digit

ir17_odd_audit.js reconstructs the actual A16 and B16 points and signed isogeny-chain eighth roots in the field of order 2857^2, with fixed primitive eighth root 1133. Verify their phase identities (IR16.7),(IR16.9) and the actual W root and mod-four Steinberg law (IR16.13–14) on all 2048 marked matrices modulo 16. The exact calculations include 30720 row-defect checks, 10240 Steinberg generator-edge checks, 163840 lower-reference recurrence checks modulo 32. The projected reference agrees with the prescribed lower projections, with the rational characters of IR16.4 retained.

Independently solve the actual local affine systems with the five rows and check their masked contraction by modular row-span certificates. The 64 retained odd local configurations (including all p=3 cases) give the masked bits:

| place | admissible Weil labels | local bit |
|---|---|---|
| 3 | 7,15 (also harmless unlinked labels in the broader local test) | 1 |
| 5 | 7,15 | 1,0 |
| 7 | 9,1 | 1,0 |
| 17 | 9,1 | 0,0 |
| 43 | 7,15 | 0,0 |
| real | -- | 0 |

The compatible labels at 5 and 7 are opposite modulo 16, not independent. Hence the masked sum is 1 in both compatible cases.

At two ir17_dyadic_audit.js independently implements the 32-element power basis of Q_2(zeta_8,xi) as exact modular arithmetic modulo 2^128, retaining coefficient denominators. Here xi^8=lambda; lambda is not a square in Q_2(zeta_8). The three supplied approximations M,R,U satisfy their power equations coefficientwise to valuation at least 16. The respective Hensel derivative valuations are 3,2,2; the resulting errors are small enough that the sign comparisons are determined. Both frame cases reproduce

    kappa_8(lambda^-1) = (2,1,2,5) or (2,3,6,7)
    S8/4 = (1,0,0,1)
    J/2 = (1,0,0,0)
    F/4 = (0,0,0,1).

The choices of signs of M and h in the linked root convention change the two relevant Artin sums trivially. The norm calculation gives residue 968 modulo 1024, whose rational squareclass is 2. Thus (h30+n,-5)_2=1; the extra eta term gives (-2,10)_2=1. Both are indispensable. The checker verifies 11520 coefficient contractions, including the term in the actual AP42a eta reference row which survives in degree 3. The valuation argument for the signed weighted root transfer is the IR17 signed-root analysis, including Q_2(sqrt(-10)), the l=3 norm and the vanishing l>=5 tail. The finite coefficient check alone would not prove the infinite moment identity.

The two dyadic extra bits cancel in (H'-eta)/32. The actual integral lift of y8* has eta divisible by 32, so passage to the primitive eta-kernel generator changes evaluations by multiples of 64. A243's two zero b bits and the new masked bit give

    b/4 = 1 mod 2,   d/2 = 0 mod 2.

This is v2(b)=2 and 4|d. By A211 the integral two-zero ideal is zero. The Smith conclusion for the two controlling rows is (4,32), as recorded in IR17/CB109. This concerns the fixed integral lattice, not a rational approximation or an optimized independent line.

## A254. CB109's local ambiguity survives integral local lifting

Use the projection rows P=(e0,e4,(1,4,6,4,1),4e1,4e3) in that order. IR16 gives explicit projected references P_i* modulo 64 and a genuine Y16* modulo 16. Its original integral lift Y has pointwise reduction y8* and the same projections modulo 32. The differences P_i(Y)-P_i* are 32 times actual rational quadratic characters (alpha0,alpha4,alphaSigma,delta1,delta3), since the projection defects coincide. These five characters are unramified outside S. The next d bit is

$$
d/4\bmod 2=(\alpha_4,2)_2.
$$

Indeed the local IR16 P4* reference gives h15 on the dyadic group after division by 32; its actual character there is the squareclass of 160+215s with s^2=mu. Since mu=1 mod32 and either s is +/-1 mod16, the unit is +/-1 mod8 and the Hilbert symbol with 2 is zero. IR15's primitive-kernel normalization gives the displayed expression. Use IR17's original marked Z' correction vanishing at this precision.

Consider the homogeneous direction D=(1,10,6,15,1) of CB109, in multiplicative squareclass notation. In next_digit_local.js compute the homogeneous projection spaces for an actual local class Z with coefficients L/128 and P_i(Z) modulo 8 equal to four times the prescribed generator bit. The exact tame relation, or real involution, is imposed, not just character constraints. There are 10272 projection-pattern tests: five odd primes, two frames each, 1024 patterns each, and 32 at infinity. Each odd pattern space has size 32, the real space size 4, and both frame spaces coincide at each odd prime. Explicit witnesses for D at all these places are in the JSON file.

These solutions have integral local lifts of their mod-eight reductions. At odd p the code checks that T/32 has no primitive invariant: for each of the 31 possible nonzero residual vectors the affine equations for an invariant lifting it are inconsistent. Hence (T tensor Q_2/Z_2)^{G_p} is killed by 16, and local Tate duality bounds the exponent of H^2(G_p,L) by 16. The boundary of the mod-eight reduction of a class modulo 128 is 16 times the boundary of that class, hence zero. Projection modulo eight is unaffected by coboundaries: the pure fourth powers are invariant modulo eight and the last two rows are four times invariant residual rows. For the real place D is zero and use the zero class.

At two let U0 be an integral local lift of (e0+e4) chi_10. The CB72 local Bockstein is zero on this residual because mu is locally square and (-1,10)_2=(10,10)_2=0. The local H^2(G_2,L) exponent is two by CB72, so the mod-four lift of that residual gives an integral one. Add 4U0 to the integral torsion cocycle (D(g)-1)e1/2, where here D(g) denotes the dual action matrix. The torsion cocycle has the pure projection triple (10,1,-10) after division by four (CB79), and residual e1 chi_-1. Adding 4U0 changes the triple by (10,10,1), and does not change the odd residual. Thus the resulting integral local cocycle has precisely the five requested local squareclasses (1,10,-10,-1,1), which equal D over Q_2. One can add eight times this local cocycle to Y at two, with the lower prescribed data unchanged. This changes (alpha4,2)_2 by (10,2)_2=1. The change in the b functional is zero.

The CB109 ambiguity is present even with integral local liftability at every place. No increase in separate local precision for this fixed projected problem can distinguish the alternatives using only local solvability. The corresponding global integral difference cannot exist: its odd residual would be (15,1), in I5 but not I_infty by CB93. New global information is required.

## A255. New fine boundary for d/4

Include the actual affine phases. Use IR16 notation and choose sqrt(30)=sqrt(2)sqrt(15) and a fourth root of 30 squaring to that value. This is a legitimate global choice; both signs of sqrt(15) are retained locally and all cochains refer to the same convention. In particular P3* and h30 are not independently assigned.

At each odd p use the actual Tate and marked matrices for both allowed frame scales and solve the affine local system with prescribed y8* modulo 8 and five lower projection values modulo 32. A particular solution gives readings modulo 64. Subtract the five explicit references in IR16.5 and IR16.12 using the local target-indexed J, linked roots of 15 and 30 and their norm signs. The code uses

$$
\begin{aligned}
 P_\Sigma^*&=8\big((3m^2-m)/2+3S_8+2J-2B+4(jB+j+h_{30})\big),\\
 P_3^*&=4m+16\kappa_4(30)+32jB
 \pmod {64}.
\end{aligned}
$$

The first follows from 4Psi=2(J+S8-B) in IR16.12. Divide the differences by 32 only after checking the prescribed lower readings agree. All choices of the particular local solution give the same coset modulo the homogeneous pattern space of A254. For p=3 include all eighth-root leading phases consistent with the finite matrix phase tests and both local signs of the relevant unit roots. At other places retain the actual leading root formulas and both signs of sqrt(15). This is an overapproximation of actual global choices, never independent realizability.

At infinity the common root-product normalization matters. The scalar m is 0 or 8, j=B=0, J is even, and S8=0 modulo eight on conjugation. For the last assertion choose auxiliary roots using the arguments of the factors 1-zeta_8^k xi, all of positive real part since |xi|<1. They have compatible principal eighth roots with product positive real mu^(1/8), and conjugation permutes them without added exponents. A negative chosen product root is accommodated by a shift of four in the product exponent; the change of S8 on conjugation is zero since kappa_8(lambda^-1) there is even. The choice of individual roots with fixed product has no effect on the Steinberg primitive. The target-indexed conjugates for the norm pair 6+sqrt(-714) have root product 5sqrt(30); their conjugation sign satisfies kappa_4(30)=2h30 in this linked convention. Thus the affine coset at infinity is zero. Independent real sign choices would introduce spurious affine systems.

The computed local affine cosets are encoded by the minimum packed integer of their binary generator values modulo the homogeneous space (first five bits for F, next five for inertia; at infinity one generator):

| p | Coset and Weil label |
|---|---|
| 3 | 91: labels 7,15 |
| 5 | 13:15; 141:7 |
| 7 | 10:9; 24:1 |
| 17 | 24:1,9 |
| 43 | 13:15; 153:7 |
| real | 0 |

The fixed Weil exponent forces identical labels at 3,5,43 and their negatives at 7,17. Only two compatible systems, (91,13,24,24,13,0) and (91,141,10,24,153,0), remain.

Expand all five rational characters on the seven S-unit basis squareclasses (-1,2,3,5,7,17,43). Exact elimination over F_2 gives rank 26, with 512 homogeneous solutions. Their projection to the two odd slots is bijective onto I5 (four A175 norm directions and five torsion residuals of CB93). For every homogeneous solution check both identities

$$
L_b=0,\qquad
(\alpha_4,2)_2=v_2(\delta_1\delta_3)+v_3(\delta_1\delta_3)\pmod2.
$$

Here L_b is the IR17 b functional. For the two compatible affine systems, both affine constants of the second identity are zero and both odd-slot affine spaces are exactly

$$
(\delta_1,\delta_3)\in (3,14)+I_5.
$$

Addition denotes multiplication of squareclasses in each slot. The particular 35-bit solution masks are 0x120858602 and 0x1209bba02 in the indicated slot/basis ordering; their odd coset representative is packed mask 2308, namely (3,14). The actual Y necessarily lies in the retained union. No assertion that every solution is realized globally. See next_digit_local.js and its output.

Define the actual continuous mod-sixteen reference

$$
y_{16}^{\#}=Y_{16}^{*}+8(e_1\chi_3+e_3\chi_{14}),
\qquad \Delta_{16}=\delta_{16}(y_{16}^{\#}),
$$

where delta_16 is the integral coefficient boundary from L/16. IR16 gives a genuine Y16*; the added term is a cocycle by triviality of the residual action. Since Y is integral and its odd differences from Y16* are the constrained characters, there exists c in I5 with Y mod16 = y16# + 8c. Coefficient naturality gives Delta_16=delta_2(c) up to sign, immaterial on the order-two subgroup. Thus Delta_16 belongs to 4A[8] by the same CB93/A223/A244 identification as Delta_8. Also v_2(3*14)+v_3(3*14)=0 mod2. The fine pairing with actual strict 714, normalized to a binary bit, is the c1+c2 functional, i.e. v_2(d1*d3)+v_3(d1*d3) on the odd residual pair of c. Therefore

$$
\boxed{d/4\bmod2=\langle\Delta_{16},x_{714}\rangle.}
$$

In terms of the pinned integral boundary group B, Delta_16 lies in 16B, and the same elementary-divisor argument as A244 now gives liftability of y16# to F8. Liftability to F9 (equivalently F10) tests the new bit, whereas F11 tests integral liftability. The latter requires the 119 pairing as well. This is a genuinely new specified boundary above the now integrally liftable y8*. Do not replace it by the older A47 degree-32 readout without accounting for the new coefficient/precision and cochain normalization. The new pairing is unevaluated.

## Reproduction and status

Run node on each of the five scripts in computations/CP-A48; compare their outputs with the adjacent JSON. The scripts use integer modular operations, explicitly presented finite-field or local power-basis arithmetic, and BigInt for wide coefficients and binary elimination. The standalone IR15 output includes the checked empty offsetFailure lists; no failed configuration is discarded as a purported arithmetic proof. No original IR Python script or Lean certificate is claimed to run.

The independent replay confirms IR17's exact ideal result on the pinned inputs. No evaluation of d/4 or epsilon, unrestricted weighted tail, complete supported comparison, or independent degree lower bound. Keep all central gates. See the [supplement](CP-A48-precision-and-contact.md) for A256–258 and next tasks.
