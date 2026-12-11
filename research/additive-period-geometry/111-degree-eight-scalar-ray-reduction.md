# AP178 — Reduce the actual A230 scalar ray-class base from degree sixteen to degree eight

C35/C-036. This is a genuine arithmetic restriction of the A230 central cocycle, with a different Shapiro formula. It does not construct its global scalar primitive or evaluate d. Credit A230–231 for the actual scalar pairing, quotient and original ray-class method.

Keep their actual g=(a,b;c,d) mod16 (d=1 mod4, b,c even), actual strict x=2 beta mod32 and the projected cocycle (Y,Z) in Z/8 + Z/2. Their cocycle is

    c8(g,h)=B(g)Y(h)+4 C(g)Z(h) mod8,
    B(g)=det(g)(b/2)d³ mod8,  C(g)=c/2 mod2.

In this formula g,h also denote the actual arithmetic affine data, not just independently assigned elliptic matrices. The A210 residual of beta has extreme coefficients chi_mu,chi_lambda; hence Y(h) mod2=chi_lambda(h)=C(h).

Let H_8 be the actual subgroup specified by b=0 mod8 and c=0 mod4. Its index is eight, by CB77's actual image (the conditions are subgroup conditions). If g,h in H_8, then B(g) is divisible by 4, C(g)=0 and Y(h) is even. Therefore

    c8|_(H_8 x H_8)=0

pointwise. This is stronger than its vanishing as a cohomology class. It does NOT imply c8|_(H_8 x G)=0, which was the reason for A231's smaller subgroup of index sixteen.

The actual fixed field of H_8 is

    F_8=Q(u,r),    u^4=mu=119/215,   r²=lambda=96/215.

Use the actual compatible fourth-root mu coordinate of A210. Since the elliptic d entry is 1 mod4, its mod-four Kummer coordinate e_mu is b/2 mod4; it fixes the chosen fourth root precisely when b=0 mod8. The square-root lambda character is c/2 mod2. Thus the fixed field is exactly that of the joint conditions; no independence of unrelated radicals is assumed. The actual matrix index proves degree eight. An integral primitive-element candidate is U+R, with U=215u, R=sqrt(1290)=(215/4)r, and polynomial

    P8(X)=Res_Y(Y²-1290,(X-Y)^4-119*215³).

The companion GP calculation checks degree/irreducibility before doing field arithmetic. This actual field is unramified outside S as before (it lies in the actual small elliptic division field).

## The corrected induction formula without left invariance

Let H=H_8, r_i representatives for H\G (r_0=1), and write

    r_i g = h_i(g) r_(ig),    h_i(g) in H.

For a solution df=-c8 on the actual group, psi=f|H is a genuine ordinary Z/8 character since c8|H×H=0. Set

    A(g)_i = c8(r_i,g) - c8(h_i(g),r_(ig)).

The second term is essential here. Let R=Map(H\G,Z/8), with action (g v)_i=v_(ig). The ordinary Shapiro cocycle of psi is z_psi(g)_i=psi(h_i(g)). The identity f(gh)=f(g)+f(h)+c8(g,h), applied to the two expressions for r_i g, gives

    z_psi(g)_i + (v_(ig)-v_i) - A(g)_i = f(g),   v_i=f(r_i).

Conversely if a character psi and a vector v make that expression constant in i for every g, the constant f solves df=-c8. Indeed the cocycle equation for z_psi follows from h_i(gh)=h_i(g)h_(ig)(h). Also dA=constant c8: expand the two associations of r_i gh by the scalar two-cocycle identity, using c8(h_i(g),h_(ig)(h))=0. This can equally be derived by the central extension law with a splitting on H. The resulting equation is the actual Shapiro system of A231, now in eight coordinates and with the extra correction term. No left H-invariance or restriction on the unknown global primitive is assumed.

The ordinary narrow ray modulus (32*3*5*7*17*43) and all real places suffices by A231's local eighth-power and principal-unit argument, over this degree-eight field too. The full exponent-eight ray quotient (including actual class-group contributions) therefore parametrizes every possible psi. Taking its normal closure with the actual c8 quotient and coset action again gives a complete finite algorithm: the induced cocycle and A factor through that compositum, and every actual scalar solution is obtained from the displayed constant-coordinate equations. The actual local decomposition/Artin maps for the resulting scalar pairing still have to be evaluated; the ray group alone is not the parity.

## Executed computation scope

C35 first attempted A231's degree-sixteen field on a bounded branch-scoped GitHub Actions job using PARI/GP 2.17.3. It obtained the reduced polynomial and field discriminant (recorded in the checkpoint) but timed out in bnfinit after 360 seconds, before any certified class or ray quotient. The new computation uses P8 above instead; the actual run result, if obtained, is recorded in CP-C35. Do not confuse an executed field-discriminant calculation with a certified class group or a solution of the scalar embedding problem.

The prescribed F7/F8 lift remains equivalent to d parity, and actual F9 stable-basis columns remain required for the next normalized b bit. AP173 is an independent binary route. No exact two-zero scalar, global cocycle or central gate is claimed.
