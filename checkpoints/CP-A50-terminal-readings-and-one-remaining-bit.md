# CP-A50 — Exact terminal residual readings and one remaining bit

Cornerstone A, operative A-041, F0.5c-A. Resume after delivery interruption: A49 already published at c82bd03ff491b2bf11f1912945da40f94da6a674 (parent). Main pinned at resume and publication 47b4dfa66ea4ff19304bdda0d527523572f5788d, CURRENT still A-041 (issue #10 scope comment 7666548671). A49 start main CP085 c62783876819e311faf8730f06d6e0cf69c45078. C41 0145dc1ce106ac583f2cb8e4a5a3babeafd64039, E29 68fb1b2791dfb84db3963228457ea4ae011ff9a3, H08 4ec0a090953c76ad3f5e1b2ccc6c543ccd936b1c, S08 052ec17e72e0bf67f0d9a36c23cf3a1867b56133, S007 audit head 049018bb916873be5ccaf0b0480f6b9f4ed0afdc refreshed; no full audit of those latest non-A results. IR79 frozen at 328e472550620b4750ca10b53ce7845e4556503f. Keep S-Alex.6's canonical socle formulation and A253/IR17's accepted zero ideal on the pinned inputs. No main edit, merge or promotion.

**Theorem on the pinned A210/A253/A255/A256/A259–261/CB73/80/93 inputs.** For the A256 designated terminal residual r=(15,-1190), the actual finite readings are

$$
W_6(r)=Z_7(r)=1.
$$

Consequently IR18's precision-boundary bit satisfies

$$
\boxed{\epsilon=1+(d/4\bmod2)\quad\text{in }\mathbb F_2.}
$$

The previous A49 narrow affine contradiction is corrected: the class was known at F7 (modulus128), not F8 (modulus256). The new calculation uses the exact precision and actual linked phases, and an actual compact-support pairing to determine the remaining ambiguous residual character bit. This is not a new inference from independent local solvability. The next d/4 bit itself remains open, so epsilon has not yet been assigned a numerical value. The exact integral two-zero ideal remains zero by IR17/A253.

## A262. Correct precision and the actual W6 bit

Use the A261 shifted residual r0=(-15,-15351), obtained from r by subtracting the specified integral torsion cocycle; the marks do not change. Fix an actual Y in F7 lifting r0, whose existence is CB93. Its five scalar projections are f_i=P_iY/4 mod4, in row order (0,4,Sigma,1,3). Use the actual reference

$$
f^*=(\kappa_4(\lambda)+2(h_0+AC),\,2h_4,\,2h_\Sigma,\,
         \kappa_4(-15),\,\kappa_4(-15351)).
$$

All root and norm signs have exactly A261's meaning, including the linked square roots and the three norm identities. The five differences f-f* divided by2 are actual quadratic characters alpha0,alpha4,alphaSigma,delta1,delta3. Their global existence follows from the equal scalar defects and lower reductions, not a local equation solver.

A49's diagnostic local solver accidentally imposed the tame relation modulo256. For the actual F7 class it is necessary only modulo128. Likewise the difference of two pointwise lifts with the same residual, divided by2, is a cocycle modulo64, not necessarily modulo128. This distinction is substantive at 17: the local H^2(G_17,L) exponent is sixteen. Indeed the upper bound is the A254 invariant calculation, and the toric fourth power with Tate twist is a primitive invariant modulo16 (17^5=1 mod16), giving the lower bound by local duality. There is no general reason that an F7 class can be taken to modulus256 locally with its mod16 reduction unchanged. The new calculation corrects both precisions, rather than broadening the root phases to inconsistent choices.

In computations/CP-A50/terminal_correct_precision.js solve the exact tame relation at modulus128 in the two allowed frames for each odd p, and the real involution at that precision. Impose the actual residual r0 and the actual mod8 projections (4 chi_lambda,0,0,4 chi_d1,4 chi_d3) of A261, using multiplication by64 and16 for these two precisions. The homogeneous projected-difference system uses modulus64 with the five projections constrained modulo8. Exact substitution verifies the particular local solutions. The new homogeneous pattern sizes are

| p | 3 | 5 | 7 | 17 | 43 | real |
|---|---:|---:|---:|---:|---:|---:|
| size | 32 | 32 | 32 | 64 | 32 | 4 |

The extra dimension at17 is precisely what the erroneous higher precision removed. The two frame spaces coincide at each odd p. The actual scalar reference signs are retained as in A261, with both signs of sqrt15, and all matched eighth-root phases at3. At the real place use the actual conjugation phase kappa4(lambda)=2, positive sqrt25585 (the marked M8 is real), norm signs h0=h4=hSigma=0 and the two odd quartic phases with sum0 modulo4. This follows from the linked product of their square roots being the positive real number 3 sqrt25585. No arbitrary real norm sign is allowed.

The 96 retained odd configurations give the affine coset representatives (74,25,10,24,28,1) in place order (3,5,7,17,43,real), now in the *correct* homogeneous spaces. Both common Weil labels 7,15 (negative at7,17) are retained. The global system on 35 rational character bits in the basis (-1,2,3,5,7,17,43) has rank26 and a particular solution mask 0x408d9a23. Its 512 homogeneous tuples project bijectively to the actual I5 in their two odd slots: the checker compares all 512 with the explicit nine-generator CB93 space. The actual odd-slot affine space is (3,3)+I5, squareclasses multiplied in each slot. On the homogeneous tuples the two functionals are

$$
L_b=(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2=0,\quad
(\alpha_4,2)_2=v_2(\delta_1\delta_3)+v_3(\delta_1\delta_3)\pmod2.
$$

On the affine coset the first constant is zero and the second constant is one. The complete system therefore gives the actual identities

$$
L_b=0,\qquad
(\alpha_4,2)_2=1+v_2(\delta_1\delta_3)+v_3(\delta_1\delta_3)\pmod2.
$$

Using the actual dyadic marked evaluations of A261, already including the two norm-reference constants, conclude

$$
W_6(r)=1,\qquad Z_7(r)=v_2(\delta_1\delta_3)+v_3(\delta_1\delta_3)\pmod2.
$$

In particular the inconsistent A49 diagnostic is resolved by a precision correction, not by choosing a favorable local phase. Actual existence of Y and the linked reference formulas imply the necessary affine restriction on its characters. No sufficiency for every member of that affine coset is asserted.

## A263. A known mod-four reference for the remaining Z7 reading

Use the actual mod-four reduction y of Y. As in CB73, since the residual is odd, in the chosen root convention

$$
y=e_1\kappa_4(-15)+e_3\kappa_4(-15351)+2w,\qquad w\in F_1.
$$

The pure lower projections give w0=w4=0. The odd-coordinate differences are w1=chi_delta1, w3=chi_delta3. These statements can be made pointwise after subtracting the prescribed representatives; the binary inclusion is equivariant. The exact CB73 Bockstein for existence of the mod-eight lift is

$$
(\lambda,w_2)=(\lambda,-15351),\quad
(\mu,w_2)=(\mu,-15),\quad
(-1,w_2)=(\lambda,-15351)+(\mu,-15)
$$

in binary local Hilbert-symbol notation at every original place (from the three middle rows, with w0=w4=0). Exact enumeration of the 128 rational S-squareclasses gives the unique w2=chi714. This extra independent calculation is included in terminal_correct_precision.js.

Define a literal mod-four global cocycle

$$
y_r=e_1\kappa_4(-15)+e_3\kappa_4(-15351)+
              2(e_2\chi_{714}+e_1\chi_3+e_3\chi_3).
$$

All terms are actual global cocycles: the two odd coefficient rows support the cyclotomic mod-four Kummer action, and the binary included coefficient is trivial. By A262, y-y_r is the coefficient inclusion 2c with c in I5. Its norm-coordinate functional c1+c2 equals the displayed valuation functional of delta1,delta3, since (3,3) has zero such functional.

Write Bglob=H^2(G_S,L), and use A210/CB93's actual strict 714 class x in H^1(G_S,T/32), its pairing with the fine kernel A, and the equality of that pairing on delta2(I5) with c1+c2. Because y lifts to F7, delta4(y) is in 32Bglob, by the coefficient sequence. It is fine: the local degree-two groups at the odd places are killed by16 by A254, at two by2 by CB72 and the modified real group by2. Its reduction in H^2(G_S,L/32) vanishes, so its fine pairing with this actual strict mod32 class is zero. Naturality of the coefficient inclusion gives

$$
\delta_4(y_r)=\delta_4(y)-\delta_2(c).
$$

Both summands are fine, and the second has order dividing2. Hence

$$
Z_7(r)=\langle \delta_4(y_r),x_{714}\rangle
$$

with the usual binary normalization of this order-two value. The boundary delta4(y_r) need not itself have order two; only the indicated value does. This is the crucial use of the actual F7 lifting condition, not a higher necessary-shadow test.

Use the exact rational identity (-15)(-15351)=645^2 mu. The A43 result delta4(e3 kappa4(mu))=0 and Kummer additivity in cohomology yield

$$
\delta_4(y_r)=
 \delta_4((e_1-e_3)\kappa_4(-15))+
 \delta_2(e_2\chi_{714}+e_1\chi_3+e_3\chi_{215}).
\tag{263.1}
$$

Here 3*645 has squareclass 215. Root choices in these Kummer classes affect only coboundaries. The equality is in integral degree-two cohomology, retaining the actual compact-support representative for x.

## A264. Exact Artin evaluation of (263.1)

Use A259–260's actual f1,f3 and the same strict primitive v_p for x=2 beta. Write t_i=(e_i^t rho-e_i^t)/4, F_i=4f_i, q_i=F_i-t_iv_p (mod32); for binary terms write p_j=beta_j-(e_j^t rho-e_j^t)v_p/2. These are ordinary local characters, with p_j of order dividing2. By A260 the trace representing (263.1) is

$$
\mathcal A_r=\sum_{p\in S}\left[
(q_1-q_3)(\operatorname{rec}_p(-15))+
p_2(\operatorname{rec}_p714)+p_1(\operatorname{rec}_p3)+
p_3(\operatorname{rec}_p215)\right]\pmod {32}.
$$

The trace is normalized by division by16 only after taking its value in {0,16}. The common sign is immaterial.

A major simplification is that the two Massey primitives in A259 share the same actual norm orbit. On any local Artin word their h00 terms cancel. Put Z1=beta2/8+beta3/8+beta4, Z3=beta0+beta1/8+beta2/8 mod2, and use the exact row/column product signs Trow,Tcol read from the marked E[8] frame. Then the difference of the global primitives is

$$
F_1-F_3 =
4(F_d-F_a)+16\big(B T_{\rm col}+A T_{\rm row}
 +(B+1)Z_1+(A+1)Z_3+\xi_1+\xi_3\big)
 +8\chi_{129}\pmod {32}.
$$

F_a is the signed upper-left Gauss logarithm of A234. The coefficient of16 is read modulo2. Thus no new square-root orbit for delta00 is needed; only the existing row/column signs and the rational norm corrections of A43/A259. Use their six rational norm identities and all indicated swaps in the same multiplicative root convention (-1,2,lambda^-1,mu,3,5,7), with the first four roots fixed by the marked i,sqrt2,1/r,s. The proof of the explicit primitives and their common normalization is A259.

### Actual odd-place computation, including the missing p=3 phase

The exact checker terminal_artin.js uses the A48/A49 finite-field routines, actual case-3 matrix/radical cochain, and normalized toric generators. For the rational argument u, the Artin word is F^v I^{v(p-1)/2-L} with t-normalized valuation and residue log (A230/IR3). Compute both its actual matrix to the precision needed for division by4 and the actual crossed cochain beta on the word. Use the same primitive v_p for all four summands; check its equations by direct substitution and prove independence of its choice by testing membership of the **sum** of contraction rows in the local relation row span.

At5,7,17,43 use the actual marked leading eighth roots of A43/IR2/IR3. At3 the following additional leading sign pins the otherwise ambiguous lambda-inverse octic phase, needed because the new Artin argument has nonzero valuation there.

Here t has valuation one and lambda~16t. The A4,A8,A16 points in the chosen toric frame have top parameters t^(1/2),t^(1/4),t^(1/8) respectively. The actual Legendre abscissae are asymptotic to -4 times these parameters by the same normalized Tate coordinate as A43 (X(t)=0, X(-1)=1). In A238's first translated isogeny on X=-x, the first-image abscissa at A8 has leading term 4t^(1/4), since r~ -4t^(1/2) is of strictly greater valuation. Thus u=X'_1(A8)/(2(1-r))~2t^(1/4), and the actual relation u=-i f0(A8) fixes f0(A8)~2i t^(1/4). The ratio of the two doubling numerators (x^2-2x+lambda)/(x^2-lambda) at A8 is asymptotic to (1/2)t^(-1/4), so f1(A8)~i. At A16 the first-image abscissa has leading 4t^(1/8); the difference a1-R2=-2X'_1(A8) has valuation1/4 and the term b1/X'_1(A16) valuation3/8. Consequently v of the second translated chain is asymptotic to 2t^(1/8). In A238's definitions w=v/(sqrt2 i f1(A8)) and Lambda8=zeta8^3/w, giving the actual leading term

$$
\xi=\Lambda_8^{-1}\ \sim\ -\sqrt2\,\zeta_8^{-3}t^{1/8}.
$$

This is a sign-sensitive computation on the same global isogeny chain, not a choice between indistinguishable character values. The denominators and comparisons are valid at3; all leading coefficients are nonzero. The script checks its eighth power, its two generator phases and the linked marked phase for mu. At this place the sign choices for M8 allowed by its actual octic ratios are both retained.

An important computational detail at every p: measure the lambda-inverse root offset against the *inverse of the chosen root of lambda*, equivalently the negative of its signed offset and log. Reducing the inverse residue logarithm separately to a positive representative before taking roots can change the higher root convention (in particular at43). The final code uses the signed inverse convention of A43/IR3, not such a separate reduction.

For rational norm signs evaluate the two conjugate leading terms, recovering any cancelled term from the exact norm and the noncancelling conjugate; impose the product root specified by the common rational basis. On each Artin word the target-indexed sign is g applied to the appropriate square root divided by the fixed target square root. The other binary evaluations and the summed row-span tests use the same local primitive. All 48 retained configurations yield:

| p | label 7 or 9 (opposite at split places) | label 15 or 1 |
|---|---:|---:|
|3|16|0|
|5|16|16|
|7|16|0|
|17|16|16|
|43|16|16|

Values modulo32. The counts at3 are eight per label, at the other places four per label. The actual common Weil exponent links labels 7 at3,5,43 to 9 at7,17, or labels15 to1, as in A255. Both total odd sums are16 modulo32.

For every retained configuration the checker also tests each of the six permitted omitted-root translation shifts (steps 2,8,8,1,1,1), recomputing the cochain, norm signs and local primitive. All 288 tests leave the total unchanged. These one-step tests suffice for arbitrary repeated and combined shifts: beta changes additively by its known translation coboundary, the divided Z bits change linearly (the relevant middle increments are divisible8), and the rational norm signs change linearly in the square-root phase signs; character products do not change. Local primitive changes are affine by the same translation vector and the summed row-span certificate handles any different solution. No independent selection of incompatible local Weil labels is used.

### The dyadic and real terms

For each odd row i=1,3 the character q_i has exponent dividing8 because

$$
4q_i=16 f_i-X_i\pmod{32},\qquad X_i=2\beta_i\in16\mathbb Z/32.
$$

The fourth-power argument -15 has a fourth root of local squareclass5 at two: it is 17 modulo32 in 1+16 Z_2, and the logarithm/exponential or fourth-power congruence gives a root in 5 mod8. Therefore (q1-q3)(rec_2(-15)) is read by the binary character 4(q1-q3) on rec_2(5). Its value on the second A146 generator is precisely 16(F_d-F_a)-2(beta1-beta3) modulo32; the third generator has binary value zero. The two other binary slots are read as before. More precisely use the actual Hilbert word ( (a,-1)_2,(a,2)_2,0,(a,5)_2 ) for each of the three arguments 714,3,215. The summed row-span check and all 128 retained dyadic frame/phase variants give zero; all 768 omitted-offset generator checks leave it unchanged. No dyadic higher radical field approximation is required in this calculation.

At infinity the three binary arguments 714,3,215 are positive. Use the actual marked conjugation diag(-1,1), with lambda-inverse eighth-root phase2 and mu phase0. For a norm identity with negative first argument a the two norm factors are complex conjugate; the target-indexed sign is the sign of the specified real product root z sqrt(b). With positive a, the target is real and fixed, and the sign is determined by the sign of x+y sqrt(a) (an exact squared comparison suffices). This gives the rational norm correction on the fixed conjugation; the remaining row product signs are the finite marked ones. Enumerate the actual-compatible real radical exponents for 2,lambda inverse,mu, use the linked signs of their square roots and solve the strict local primitive. All 256 cases give zero, and 768 additional shifts of the 3,5,7 offsets preserve this total.

Combining the linked odd totals and the dyadic/real totals gives

$$
\mathcal A_r=16\pmod{32},\qquad Z_7(r)=1.
$$

Hence both terminal residual readings are one, and by A256 and S-Alex.6's canonical height-socle character, epsilon=1+(d/4 mod2). If d/4 is even, the precision-boundary torsion has order4; if d/4 is odd, it has order2. IR18's normalized and original finite simultaneous image orders follow with the same epsilon. This does not determine the new d/4 bit by itself.

## A265. Exact limitation of a pure norm-transfer approach to Delta16

The actual stabilizer of the literal coefficient e3 in the twisted dual T^*/16 is

$$
J_0=\{g:c=0\bmod8,\ b=0\bmod4,\ a^2=1\bmod16\}
$$

in the actual marked mod16 image (d=1 mod4). Expand row3 of rho=det(g)Sym^4(g): its columns 1,2,4 are respectively chi*c^2(3ad+bc), chi*2cd(ad+bc), chi*4bd^3, and its diagonal becomes a^2 mod16 once the off-diagonal conditions hold. Hence the stabilizer has 128 of the 2048 matrices. Equivalently, using the actual quartic phase and j of IR2, its defining conditions are A=B=0, kappa4(lambda^-1)=2C, j=0. This gives the degree16 fixed field

$$
K_0=\mathbb Q(u,h_-,s),\qquad
 u=-i f_0(A_8),\quad u^4=\lambda,\quad
 h_-^2=1+u^2,\quad s^2=\mu .
$$

Write h_+=s/h_-, so h_+^2=1-u^2. At every place of K_0 above43, u has normalized valuation -1/4. The integral unit h_+/u has square u^{-2}-1, whose residue is -1. Thus its residue field contains a square root of -1 and has even residue degree over F43. Every norm from K_0, or a containing field, has even 43-adic valuation. Since the required residual of A255's y16# has e3 chi_mu with odd valuation at43, **a single corestriction of the invariant literal e3 times a scalar Kummer class from this field cannot realize it**, even modulo two. Adding only classes with zero residual cannot repair this. The same holds for sums of such literal-e3 transfers. This does not exclude other coefficient choices.

A concrete alternative worth testing is e3+4e4, with the same residual. Its stabilizer replaces b=0 mod4 by B=C, keeping c=0 mod8 and a^2=1 mod16. The same expansion gives fixed field

$$
K_1=\mathbb Q(u,h_-,i s)=\mathbb Q(u,\sqrt{1+u^2},\sqrt{u^2-1})
$$

of degree16. At43 the last two roots divided by u are principal square roots of 1+u^{-2} and 1-u^{-2}. Hensel at odd residue characteristic gives both in Q43(u); u^-1 has an Eisenstein fourth-power equation there, so all these completions have residue degree one. The elementary norm-valuation obstruction has disappeared. The exact checker invariant_fields.js verifies both stabilizer identifications on all 2048 matrices. A useful next test is a specified S-unit norm in K_1 and its actual mod16 weighted transfer, with its correction to the A255 reference retained. No such S-unit or Delta16 evaluation is established here. This is a new bounded arithmetic route and a negative control for the unmodified pure coefficient, not a repeated A47 ideal-only reconstruction.

## Reproduction and status

From branch root run node computations/CP-A50/terminal_correct_precision.js, node computations/CP-A50/terminal_artin.js and node computations/CP-A50/invariant_fields.js. Adjacent JSON records exact execution in the available ECMAScript tool. The first uses correct coefficient moduli128 and64, exact finite relation substitution, 35-bit affine elimination and 128 S-squareclass Hilbert tests. The second uses actual marked phases, A259's common scalar primitive, exact modular elimination, 48 odd configurations plus288 offset tests, 128 dyadic plus768 offset tests, 256 real plus768 offset tests. The third checks 4096 stabilizer cases. The preliminary odd-only JSON is retained as a subset output. No independent rederivation of all A210/CB93 structural inputs, full Lean verification or new external-foundation claim.

Next:
1. Highest A-041: evaluate A255's actual Delta16 strict-714 pairing to obtain d/4 and hence immediately the numerical epsilon. A265 excludes the literal-e3 norm transfer, but the modified degree16 invariant field is available. Keep the independent 119 pairing for full integral F11 lifting.
2. Prove the actual concentrated weighted residual above A257, with A241/IR9 and S-Alex.5's actual retained factors. No new asymptotic incidence proof in this arithmetic continuation.
3. Preserve the actual support and independent finite-real degree/metric comparisons; no promotion of conditional field estimates or central gates.
