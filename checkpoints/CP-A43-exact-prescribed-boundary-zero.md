# CP-A43 — Exact vanishing of the prescribed global boundary and integral lifting

Cornerstone A, F0.5c-A/F0.7a. Parent CP-A42 adc4c6d2b8c97064f58e08ff07bff316e123d017. Start main CP079 034aad07367f2936482a58effb79f72dffaf60cb, A-036 acknowledged, issue #10 claim 7620087601. Publication main CP080 adb70887a6a3c0533b3d169d1b91439bb3ed592a, A-037 acknowledged. Read C34 2af09f82614d39a2c0018a20fc90e3b832137346, E25 5a50d8746fe3d1f175340df58e68ac0acaff4a5b, H02 e52e55603a0d5b40212d2d13fc8dc38ac2ab4545 at their checkpoint interfaces. CP080/CB106 independently supplies explicit Steinberg primitives for all sixteen A234 candidates; the three norm identities below are a separate exact implementation for the normalized actual candidate. Retain CB104, CB105, AKS36–37, RA185/187–190, AP174–175 and the independent H route on their stated scopes. No merge, promotion, or independent approval.

## Results and exact scope

**A238–239 (new exact arithmetic result, on the pinned A210/A223/A230/A234 inputs).** For the fixed weight-four Legendre fiber E_(96/215), the prescribed modulus-four global class

$$
y_{\rm low}=e_3\kappa_4(\mu),\qquad \mu=119/215,
$$

has zero integral coefficient boundary. In particular it admits an actual integral global lift in H^1(G_Q,S,L), hence a compatible system at all finite precisions. This is stronger than the F7/F8 test in CB101. We prove it by evaluating BOTH independent long fine-class pairings, rather than assuming a solution of a finite overgroup equation. The A223 second canonical scalar parity d is zero, as is the previously proved first parity of b. The exact two-zero scalar still requires higher digits (or exact vanishing): this checkpoint does not construct all coordinates of the integral lift or compute the next b bit. The particular original F4 representative of A218 remains obstructed without correction (A222). A correction exists inside the same mod-four class; this follows by coefficient exactness, not by overriding that obstruction.

**A240** gives an explicit Kummer nonvanishing test on the thick quotient underlying the odd ordinary Tor group of RA187, even where the reduced overlap has its canonical Kummer trivialization. This is a local necessary compatibility test, not the original higher gauge comparison.

**A241** supplies a common weight envelope at fixed positive inverse-budget tolerance on the A229 construction using the actual AP20 height cutoff and CB58 band selection. The remaining asymptotic weighted incidence estimates are still open. No independent marked degree lower bound or central gate is proved.

## 1. Actual scalar and fine duality conventions

Use precisely the fixed arithmetic data of A210, A223 and A230:

$$
\lambda=96/215,\quad S=\{2,3,5,7,17,43,\infty\},\quad
L=(\operatorname{Sym}^4T_2E)^*,\quad T=L^*(1).
$$

Write K=H^1(G_Q,S,L), F_n=H^1(G_Q,S,L/2^n), Bglob=H^2(G_Q,S,L), and A for the fine kernel in Bglob. By A210/CB93 the discrete primal fine group is D=A^vee=C16+C8+C2^2; its independent long socles are the 714 and 119 directions. A223 identifies

$$
\Delta=\delta_4(y_{\rm low})=\delta_2(D_0,E_0)\in4A[8],
$$

where (D_0,E_0) belongs to the actual I5 (the displayed residual coordinates in A223, not the primal group D). Thus Delta is killed by 2, divisible by 4 inside A, and annihilates the short factors of D. The pairing with any odd generator of the 714 long factor having the fixed socle is independent of the choice of its short/even corrections. The pairings on the 714 and 119 factors together determine Delta.

Let rho(g)=det(g) Sym^4(g) in the marked primal monomial basis m_j=X^(4-j)Y^j, indexed from zero. Use the integral cocycle theta=(rho(g)^(-t)e_3-e_3)/4 of A230. In particular Delta is represented by theta cup kappa(mu). At precision N define the right row cocycle

$$
t(g)=(e_3^t\rho(g)-e_3^t)/4\bmod N .
$$

For an actual strict primal class x with primitive v_p locally, the scalar two-cocycle c(g,h)=t(g)x(h) is minus the contraction theta cup x. If df=-c, the compact-support boundary represented by (x,(v_p)) yields the ordinary local characters q_p=f-t(g)v_p and the sum of their Artin evaluations at mu (modulo N). This is the cochain mapping-fiber identity of A230. The sign of the sum is immaterial here: the actual fine pairing is killed by 2. In particular it is essential to retain the same global scalar primitive, its local signs, and the actual local trivializers. We never replace this by independent arbitrary local nullhomotopies.

For x the actual strict order-16 class of A210, at N=32 the scalar c is divisible by 4. In the rest of §2–4 use c_8=c/4, df=-c_8 modulo 8, and q_p=f-t(g)v_p/4, as in A230. The order-two pairing is then represented by sum q_p(rec_p(mu))/4 modulo 2. All projective frame changes and permitted root changes used below preserve this fine pairing as specified in A210/A223.

## 2. A238: normalize the actual Massey defining system

### 2.1 Eliminate the wrong long witness and determine its character

Use the A218 marked E[8] frame at good reduction 2857, with A8=(231,2726), B8=(262,2508), i=896. It fixes the two quartic signs (-,+) in A210. The notation for the four A210 primary witnesses is zero-based, as in the actual arrays W of CP-A41/scalar.py: cases 2,3 are those with signs (-,+) and the two possible mu-root parities at 5. We use A234's eight necessary character pairs for each of those two cases. They are NOT automatically actual.

At the good prime 41, count the points of the actual reduced Legendre curve by Legendre symbols; Frobenius trace is 10 and determinant 41. Take every allowed mod-16 matrix and every one of its mod-32 lifts having these traces/determinants at the indicated precisions and the required quadratic derivative. For each of the four odd eighth-root orientations include all Kummer coordinates of the six rational parameters 2,lambda^-1,mu,3,5,7 modulo 8 (sufficient for pi(x)), with actual quartic congruences. At 41, p-1=40, so changing a radical offset has no effect on these mod-8 coordinates. The actual Frobenius is among the tested matrices and coordinates; no converse is needed. The two A234 character values (chi_alpha,chi_beta) allowed by these tests are precisely (0,0),(1,1) for each of cases 2 and 3. Every candidate in case 2 has different values on Frobenius at 41. Thus the actual case is 3. This is an actual exclusion, not a random choice of a candidate with a favorable invariant.

To determine the further phase, construct an actual eighth root of lambda^-1 in the 16-division field, as follows. In characteristic zero let A16,B16 be compatible halves of A8,B8 in the marked basis. Their reductions at 2857 are those produced in lambda8.py (halving formula, exact finite field arithmetic; good reduction gives a bijection on prime-to-2857 torsion). They give a genuine extension of the marked frame.

Put r=x(A4), so r²=lambda. On the swapped-coordinate curve X=-x (a quadratic twist if needed), the 2-isogeny with kernel X=0 has quotient abscissa X+a+b/X for a=1+lambda,b=lambda. Translate at the image (1-r)^2 of A4. The resulting abscissa of the first image is

$$
X'_1(P)=(X+r)^2/X,\quad
a_1=1+r^2-6r,\quad b_1=-4r(1-r)^2.
$$

These follow directly by shifting the quotient cubic. The image of A8 is a 4-division point, so X'_1(A8)^2=b_1. Choose

$$
u=X'_1(A8)/(2(1-r)),\quad u^2=-r,
\qquad R_2=2X'_1(A8)+a_1=(1+u)^4.
$$

Here u equals epsilon i f_0(A8), where f_0 is A210's doubling function. The exact check at 2857 gives epsilon=-1. Since the relevant roots are nonzero and the two nondual roots are distinct in that good reduction, this pins the algebraic sign.

The second translated isogeny sends A16 to a point with abscissa

$$
Z_{16}=X'_1(A16)+a_1+b_1/X'_1(A16)-R_2.
$$

It is a 4-division point above the second selected two-torsion point, giving Z16²=R2*8u(1+u²). Thus v=Z16/(2(1+u)^2) satisfies v²=2u(1+u²). Take the primitive eighth root zeta8 squaring to i with reduction 1133. The root sqrt2=zeta8+zeta8^-1 reduces to 200, the convention of A234. Define

$$
 w=\frac{v}{\sqrt2\,i f_1(A8)},\qquad
 \Lambda_8=\zeta_8^3/w .
$$

The denominator squared is 2(1-r)=2(1+u²), because f1(A8)^2=r-1. Hence w²=u and w^8=lambda. The epsilon sign gives Lambda8²=f0(A8)^-1. This is an actual eighth root extending the signed quartic root used in the Kummer parameter lambda^-1. We can choose compatible 32nd and higher roots above it, without introducing an independent character. This construction uses standard explicit 2-isogeny equations, not an asserted class group or a numerical global splitting field.

For every allowed marked mod-16 matrix the exact script computes the action on the points A16,B16, the indicated isogeny-chain roots, and the quotient g(Lambda8)/Lambda8 in the eighth roots of unity. It checks all 2048 matrices. The ordinary duplication/halving identities ensure the quotient is an eighth root of unity before reduction, so the exact residue-field value determines it (p=2857 is prime to 8). The normalized sqrt2 and zeta8 are as above. The only other exponent producing the same character test with this zeta8 is 7, corresponding to changing Lambda8 by -1; we fix exponent 3. The four generators of the kernel of mod-32 to mod-16 reduction have zero projected primary cocycle, checked literally. The induced coefficient action on P has trivial kernel action by A230. The projected alpha depends only on the lambda radical coordinate modulo 8 and the elliptic matrix modulo 16. On these actual coordinates the script gives

$$
\chi_\alpha=\chi_{-1}+\chi_2+\chi_\mu=\chi_{-51170}.
$$

Thus among the surviving A234 pairs beta is ±42. The compatible signed quartic mu root can be replaced by its negative, by translating its higher Kummer coordinate by 2(chi(g)-1). This leaves its prescribed mod-four character congruence and the parity of its offset at 5 unchanged. Substitution in the actual translation column of witness 3 shows it changes Z by chi_-1, leaves Y and alpha unchanged, and hence multiplies the beta squareclass by -1. It is still an actual strict order-16 class in the same fixed long socle, by A210 (all allowed offsets). Since Delta lies in 4A[8], its pairing is unchanged. Choose this root sign so beta=42. We have now fixed the global normalization

$$
(\alpha,\beta,\gamma)=(-51170,42,1).
$$

Gamma=1 follows from the actual Hilbert table A234. These choices do not assert that every earlier local frame combination occurs globally.

### 2.2 Explicit actual binary primitive in this normalization

Use A234 notation A(g)=chi_lambda, B(g)=chi_mu (not Bglob), S0=chi_-1, C0=A+B+S0. In particular F0 is the signed upper-left Gauss logarithm mod 32 to base 5. The row/column product choices of A234 are fixed by the same good frame. Let delta_ij=1+(-1)^i s+(-1)^j r, s=x(B4)-1, s²=mu. Choose square roots w_ij whose row products and column products are the actual A234 functions u_i,v_j in the compatible root convention. This is possible because their total products agree; the norm is -4lambda mu. All the indicated roots and extensions are S-unramified, since the four delta_ij are S-units over the quadratic compositum.

The relevant column product v_0 has sign + in A234's good-frame choice:
v_0=sqrt2 * i * f0(A8) * f1(A8+B4).
The values of the row and column products in that good reduction are (954,1087) and (1026,309); their products both equal 2764. In particular this is not an independent arbitrary choice of a sign at each bad prime.

In A234 notation the explicit cochain Theta is h00+A*Trow+(A+1)Z, where h00 is the sign of g(w_(B,A))/w00. Formula (234.2) holds on the actual arithmetic group. Now J=chi_mu cup chi_-51170 + chi_42 cup chi_1290. We do not need a class-group computation: use the following three small exact norm identities.

$$
 6^2-2=34,\qquad
 7^2+1505\cdot 2^2=21\cdot17^2,\qquad
 0^2-10965=-10965 .
$$

For each identity x²-a y²=b z² take h0²=x+y sqrt(a), h1²=x-y sqrt(a), h0 h1=z sqrt(b). The binary target-indexed root sign sigma defined by g(h_(chi_a(g)))/h0 is a cochain with d sigma=chi_a cup chi_b. This follows by composing the actions; the difference between the two signs is chi_b. The elements and their conjugates are S-units (integral away from S and unit product there), so the construction is on G_Q,S itself. These are actual rational norm identities; they do not depend on necessary local cup relations being sufficient for a specified defining system.

In the ordered squareclass basis (-1,2,3,5,7,17,43), compare the full 49 ordered cup tensor coordinates. The sum of the three norm cups differs from J only by the swaps at the zero-based pairs

    (0,2),(0,4),(1,2),(1,3),(1,5),(1,6),(2,5),(4,5).

The differential of the pointwise product of two binary characters is the sum of the two ordered cups. Thus define xi to be the sum of the three specified norm signs and the eight indicated pointwise products. The exact tensor equality is checked in artin.py. This proves d xi=J as a cochain identity (not merely vanishing of the Massey set). In this normalization A234.3 becomes

$$
 f=F_0+4(\Theta+\xi)\pmod8,\qquad df=-c_8.
$$

This f is a single actual global primitive; the remaining problem is evaluation with its actual local sign data.

## 3. Four-place Artin evaluation

### 3.1 Compatible local leading phases

We use A210's normalized toric-first Tate bases for the actual small cusps at odd p. In the marked frame each local decomposition is, after conjugation by an actual global lift, represented by one of B0 diag(1,s'), s'=1 or 3. Here B0=id at 7,17 and B0=(0,1;1,-1) at 5,43. The same index-two argument of A210 holds at mod 128 and mod 512, by the full inverse image in CB77. Use F=diag(p,1), I=U(2), conjugated into the marked basis; normalize the elliptic scalar sign so the lower-right entry is 1 mod4. This does not change Sym^4. The actual local half-nome t has v_p(t)=1 and the unit of t/p is the small cusp divided by 16p, by the pinned Tate expansion. At the two relevant groups of primes the small cusp is mu or lambda^-1 respectively. The arithmetic Frobenius fixes the chosen compatible roots of t; I acts on them through the chosen compatible roots of unity.

Here and below leading terms mean equality up to factors with positive-valuation difference from 1, not equality of the complete Laurent series. All radical sign quotients used in the calculation are in roots of unity of order prime to p, and are therefore determined exactly by their leading terms. If a sum has equal leading valuations and cancellation, use its known nonzero norm and its noncancelling conjugate; no unknown leading cancellation is guessed.

Write omega for the chosen local primitive eighth root and i_t=omega². Let i_g, sqrt2_g be the images of the fixed global roots i, sqrt2; if the odd Kummer orientation is o, the global zeta8 maps to omega^(o^-1), and sqrt2_g is its sum with its inverse. Set e2=sqrt2_g/(omega+omega^-1), a sign.

The following explicit leading data identify the actual norm-pair roots used above:

- At 7,17: r ~ -1, s ~ 4 t^(1/2), delta00 ~ s and delta10 ~ -s. The Tate toric A8 parameter is omega. Use H(w)=(1+w)/(1-w). The normalized Legendre x at a toric w has leading H(w)^2 and f1/f0 at A8 has leading omega+omega^-1 (from the doubling functions). For the cyclic A16 chain the first translated isogeny coordinate at A8 has leading 4, u has leading 1; the second translated coordinate at A16 has leading 16. Indeed for the toric sixteenth root v16 the first coordinate is -4H(v16²)^2 in the corresponding leading calculation, and the second is -4(H(v16²)+H(v16²)^(-1))², with v16^4=i_t. Consequently the v of §2 has leading 2. Since u=-i f0(A8), the root w of §2 has leading -e2. The column product v_0 has leading -4 i_g e2 t^(1/2).
- At 5,43: r ~ -(1/4)t^(-1/2), s ~ (i_t/4)t^(-1/2), so delta00 ~ r+s and delta10 ~ r-s. For A8 with top Tate coordinate t^(1/4) the first isogeny coordinate has leading (1/4)t^(-3/4); u ~ (1/2)t^(-1/4). At A16 with top t^(1/8), the first coordinate has leading (1/4)t^(-7/8); in the second coordinate the two other terms have valuations -5/8 and -3/4 and cannot cancel this leading term. Thus v ~ (1/2)t^(-3/8). Here f1/f0 ~ 1, and w ~ -(1/sqrt2_g)t^(-1/8). The column product v_0 has leading -(sqrt2_g i_g i_t/4)t^(-1/2).

For detail on the column product and the signs: use the actual normalized Tate abscissa X(w) of A210 and the differential identity w dX_T/dw=2Y_T+X_T on the Tate Weierstrass curve. With affine Legendre x=h X_T+j the product f0(P)f1(Q) has denominator h³ times the two invariant derivative factors; any quadratic twist square-root sign cancels. At 7,17, h has leading 4; f0(A8) has leading i_t and f1(A8+B4) has leading 2(omega-omega^-1)t^(1/2), up to the same y scaling sign. Both choices of s' give that product, using the parameter inversion and q translation. Multiplying by the fixed sqrt2_g i_g, and using (omega+omega^-1)(omega-omega^-1)=2i_t, gives the stated leading -4 i_g e2. At 5,43, h has leading -1/(4t), the A8 derivative has leading t^(1/4), and f0 numerator has leading (1/16)t^(-3/2). For s'=1 the A8+B4 parameter is i_t t^(-1/4); after inversion its original derivative has leading i_t t^(1/4), and the f1 numerator has leading -(1/16)t^(-3/2). For s'=3 translate the parameter to -i_t t^(3/4); its derivative has leading -i_t t^(3/4), and the numerator has leading (1/16)t^(-1). In both cases the product has leading -(i_t/4)t^(-1/2). This proves the claimed column phases using the fixed sign at 2857. As an additional check, their squares are exactly the leading product delta00*delta10.

These calculations use the classical Tate Laurent expansions, not a generic mod-p Kummer guess. Each displayed leading sum has a nonzero residue at the listed p; the indicated valuation comparisons justify their use in extracting prime-to-p root-of-unity signs.

### 3.2 Complete local evaluation modulo 8

At these four primes, A235's Artin formula can be implemented by the actual words

$$
 g_p=F^v I^{v(p-1)/2-L},\qquad v=v_p(\mu),\quad
 L=\log_G(\overline{\mu/t^v})
$$

with (v,L)=(-1,2),(1,2),(1,8),(-1,39) in the order 5,7,17,43. Here G is a primitive residue-field generator. The tame reciprocity formula follows from the unramified valuation and tame symbol; in particular the uniformizer self-pair is retained. The other places 2,3,infinity give zero: mu is an eighth power at 2, a unit with square residue at 3 and positive at infinity. The local q_p are characters of exponent dividing eight. At all four words chi_lambda=0 by the Steinberg Hilbert identity (mu,lambda)=0, also checked on the actual words. Thus Theta=h00+Z. We can evaluate h00 with any root w00 of delta00 and the linked w10=v_0/w00. Flipping the sign of w00 flips both, so its root sign quotient is unchanged. The use of v_0, rather than choosing w10 independently, is essential.

For xi choose a globally multiplicative square-root convention on the rational S-basis (-1,2,lambda^-1,mu,3,5,7), with the first four roots fixed by i_g,sqrt2_g,1/r,s. The last three signs can be chosen arbitrarily in each local calculation: replacing these signs in any norm-pair primitive adds epsilon(a)chi_b+epsilon(b)chi_a to that cochain. On summing the three norm identities and their swap correction the change is the contraction of the symmetric tensor of J with the root sign vector epsilon. Since the first four signs are fixed, this is only epsilon(42)chi_lambda, and is zero on the Artin word. Thus arbitrary local choices for these three signs do not create an additional independent global phase. All nontrivial relative signs of the norm products are matched.

The exact finite evaluator uses a generator H of F_(p²)^* satisfying H^(p+1)=G. Represent a leading monomial as t^a H^b with dyadic rational exponents a,b, the unit root refined compatibly if needed; N0=p²-1. Multiplication adds exponents, F acts on b by multiplication by p, I adds N0*a. The p-adic unit part above the residue field has unique prime-to-p roots and contributes no sign. For negative Frobenius powers use the modular inverse modulo N0 times the exponent denominator. Thus all sign checks are finite rational-exponent equalities, and the only residue addition uses the two-dimensional exact field. The global norm roots, column products and Lambda8 are computed using the leading formulas above.

To cover every actual local orientation, enumerate s'=1,3 and the odd o mod32. The lambda inverse eighth-root offset modulo 8 is fixed by Lambda8=zeta8^3/w, measured against the inverse of the locally normalized lambda root (NOT against an independently least-positive discrete logarithm of lambda^-1). The mu root offset modulo2 is fixed by s, and both of its mod-four possibilities are kept. The 2-offset modulo2 is fixed by sqrt2_g. Keep the actual quartic congruences eps6, the p5 offset condition (lambda even, mu odd, actual case 3), and the two now normalized actual quadratic characters alpha,beta on F,I. The script directly checks the eighth-root phase of lambda^-1 on both generators. All actual embeddings satisfy these constraints; we do not require that every enumerated local combination be globally realizable.

The dropped offset multiples are not ignored arbitrarily. A210's six translation steps are (2,4,4,1,1,1); increasing a radical offset by its step changes the local cochain by the coboundary of the corresponding translation value. Keep lambda modulo 8, mu modulo4, 2 modulo2, and the remaining offsets modulo1. The script checks, for each tested Artin word, that the contraction by t(g) of every dropped translation shift is zero modulo32, and its induced projected coboundary on the two generators is zero in P. Consequently the global formula for f and the transported primitive's contraction are unchanged. For ANY difference of the chosen local primitive, a row-span solve modulo32 verifies that t(g_p) belongs to the row module of the stacked (rho(F)-1,rho(I)-1); thus t(g_p) annihilates the complete joint invariant kernel. This also proves independence of a particular linear-system solution. The matrices used for this contraction are actual mod-128 matrices, since division by4 requires that precision.

The resulting exact evaluation is:

| p | admissible configurations | f(g_p) mod8 | t(g_p)v_p/4 mod8 | q_p(g_p) mod8 |
|---|---:|---:|---:|---:|
|5|16|2|5|5|
|7|8|2|4|6|
|17|16|4|0|4|
|43|8|2|1|1|

The table reports the singleton values on each permitted frame/orientation set, not just one convenient choice. The complete primitive solves, phase checks, ignored-offset and invariant-kernel checks are in artin.py. The sum is 16=0 mod8, so A230 and A223 give

$$
\langle\Delta,x_{714}\rangle=0,\qquad d\equiv0\pmod2.
$$

This settles CB101's F7 obstruction in the positive direction. It does NOT rely on constructing a global mod-128 dual cochain by solving equations on a larger artificial finite group.

## 4. A239: the independent 119 pairing and exact integral lift

There is a shorter scalar contraction for the actual strict order-eight class of A205. Use its specified strict z=16 times beta reduced modulo8 in T/128, NOT an arbitrary fine-class representative from a necessary local test. The projection formula of A205 gives the actual mod-eight representative

$$
 \gamma'=m_0\kappa_8(-119)+2m_0\kappa_4(64715)
       +2m_4\kappa_4(540)+4m_2\chi_\lambda .
$$

In fact the first norm class of (205.1) is m0 kappa8(-119), because the untwisted m0 is invariant modulo8. A205 shows z is strict and has order eight. The 119 socle is independent of the 714 socle by the cited A210/A205 identification.

Use t(g) modulo128 (actual elliptic matrices modulo512 for the divided contraction). Direct binomial expansion on the marked mod-four group gives t_0=0 mod8, 2t_4=4B mod8 and 4t_2=4A mod8. For example t_0=chi*a*c³ and c is even; t_4=chi*b*d³, and the middle component equals chi*(c² b d + a c d²)/2, whose required reduction after multiplication by 4 is 4 chi_lambda (equivalently expand the coefficient of X Y³ in (aX+cY)^2(bX+dY)^2 and divide by4). The asserted modulo-eight contraction identities are verified on all 2048 marked mod16 representatives and follow from the coefficient expansion for every lift. Thus for z=16 gamma',

$$
 t(g)z(h)=64\big(B(g)\chi_{15}(h)+A(g)A(h)\big)\pmod{128}.
$$

Here 540 has squareclass 15. The single exact norm identity

$$
160^2-25585=15
$$

supplies a genuine binary norm sign h, using sqrt25585=215s in the same marked convention, and the two square roots of 160±sqrt25585 with product sqrt15. Its differential is B cup chi15. The differential of the integer lift of A (values 0,1) is 2A cup A. Hence

$$
 F_{\rm sc}=64h+32\widetilde A \pmod{128},
 \qquad d F_{\rm sc}=-t(g)z(h).
$$

This is an actual global primitive in constant coefficients, including the square-character carry. Apply the same compact-support identity of §1 at N=128, without dividing the scalar modulo128 by 4. The evaluation is the sum of the actual local characters F_sc(g)-t(g)v_p at rec_p(mu).

At 2 the table of A205 has a strict primitive (16,32,0,32,16) in the toric-first basis. It is divisible by16; changing the representative to gamma' changes that primitive by an included 16 times a coefficient, so a primitive divisible by16 is available. The local q_p for this choice has exponent at most eight, because F_sc and t(g)v_p are divisible by16. Mu is an eighth power there, so the contribution is zero. At 3 it is a unit with square residue and every 2-primary local character kills it; at infinity it is positive. At the other four primes use precisely the Artin words and frame conventions of §3, now at the required mod512 precision. A(g_p)=0, so F_sc(g_p)=64h(g_p).

For evaluation of gamma', normalize the square-root sign of the quartic parameter 540 to 6 sqrt15. If sqrt15 is changed in the norm primitive, change the quartic root accordingly: h changes by B, while the strict local primitive changes by 32m4 (up to an irrelevant sign); its contraction changes by 64B modulo128. Thus these matched sign choices preserve the pairing. The sqrt25585 is the same actual 215s. Ignored offsets for the first two m0 terms are changes of primitive by multiples of 16m0, and the remaining offset multiple for the m4 term is 64m4. Their contractions are zero modulo128, as verified and as follows from t0 divisible by8 and t4 even. The program again verifies full row-module membership of the Artin row, so no ambiguity in the chosen solution of the primitive equation remains.

The exact output at p=5,7,17,43 is respectively 0,64,64,0 modulo128, in each of the eight frame/orientation cases per place. It includes direct substitution of all local primitive solutions and every scalar phase used. Their sum is 0 modulo128. Therefore

$$
\langle\Delta,x_{119}\rangle=0.
$$

By §1, Delta is in 4A[8] and annihilates D[2]; together with the two long-factor pairings, perfect fine duality now proves the exact assertion

$$
\boxed{\Delta=0.}
$$

In particular the prescribed mod-four class y_low is in im(K -> F2) by the actual integral coefficient exact sequence. It admits compatible global lifts to every F_n (including F9), since one can choose an integral preimage. This is a proof of existence, not an explicit list of all values of the lifted cochain. A218's original modulus-16 representative Y0 has that same mod-four class. Exactness for 0 -> L/4 -> L/16 -> L/4 -> 0 now implies that a correction by an included 4 times a mod-four cocycle makes Y0 the reduction of an integral preimage. This does not contradict A222's failure of Y0 itself to lift. No actual numerical value of that correction or of the two stable-basis F9 columns has been claimed.

### Consequences for the exact marked ideal

With the A211/CB93 rank-two basis and normalizations, eta(y1)=4, eta(y0)=0, H'(y1)=4a (a unit), H'(y0)=8b, Z'(y1)=8c, Z'(y0)=8d. The AP148/CB97 result already gives b in 2 Z2. A238 gives d in 2 Z2. Hence the exact original two-zero ideal is contained in 32 Z2: it is zero if b is nonzero and 16d Z2 if b=0. This is a stronger divisibility result, NOT a proof of either b=0 or d=0. To determine it, compute the next normalized minor bit (and if necessary further bits) on actual stable-basis lifts, with the original pairing. AP156's precision-512 reduction remains sufficient for the next normalized minor; the present integral existence assertion by itself does not evaluate that minor.

## 5. A240: thickened ordinary overlap Kummer test at actual depth one

Consider the literal/saturated RA187 row on the original p=5, depth-one, l=1 chart of AP171 (and, in general, any odd matching p at depth-one with unramified base and M=p^n, n>=1). Specialize the auxiliary deformation to its base point. Write z^M=p, b=z, Z=zV, D=B[V]/(V^M-a) with a an actual unit. The ordinary derived self-overlap of RA187 has every positive odd Tor module isomorphic to D/b^(M-1), and positive even Tor modules sums of D/b. This identifies the following natural **coefficient thickening test**; it does not equip the positive-degree Tor group with an asserted canonical ring multiplication or identify its cohomology with the raw supported gauge.

On D/b, 1-Z=1 and the original unit Kummer factor is canonically null. On the thicker coefficient quotient D/b^(M-1) the characteristic-p reduction is

    R=F_p[z,V]/(z^(M-1), V^M-bar(a)).

Here V is a unit and all Mth powers in R are constant (Frobenius to the n-th power kills the positive z powers and sends V^M to bar(a)). But

$$
(1-zV)^{p^{n-1}}=1-z^{p^{n-1}}V^{p^{n-1}}
$$

is not constant, since p^(n-1)<M-1 for odd p and the indicated monomial is nonzero. Therefore the unit class of 1-Z has exact order M in R^*/R^{*M}, and consequently also in the unit Kummer group of the thicker quotient before reduction. In particular at the actual p=5, M=5 and25 rows this gives exact order 5 and25. The degree-four weighted row with l=1 has unit top augmentation (2l)^4=16 mod M; applying that original augmentation to the Kummer cup on this test quotient retains order M. Thus a nullhomotopy on the reduced defect alone cannot be assumed to extend to the thicker coefficient quotient used in the odd Tor calculation. A scalar p^s killing this unit-class test must have s>=n. This is a lower requirement for the specified coefficient test, not a global metric cost or a no-go theorem for derived/log descent.

A236's ordinary conductor-controlled ideal-pair carrying and AKS36's conductor square are still available at their exact scopes. The missing supported FW–Nygaard mapping-complex comparison must identify the simultaneous two marked homotopies on the actual complexes, with the original source ideals and both original Frobenius endpoints; none of those is inferred from this Kummer class on a coefficient quotient. The ordinary Tor term cannot be discarded just because the reduced Kummer factor vanishes. Keep AP175's actual Tate carrying bounds, RA185's exact global groups and all free quotient, different and original marked determinant charges.

## 6. A241: verified common envelope construction at fixed tolerance

On the exact A229/A233 good precursor and prime-exponent pool, all selected pairs have attained heights h uniformly comparable to H and h/H tending to 1, with the stated calibrations and discounted surplus. AP20's actual retained even-weight cutoff is floor((1+h)^(1/5)), with the small-height convention. Therefore for sufficiently large H the single common even cutoff K(H)=2 floor((H/2)^(1/5)/2) lies inside the actual cutoff for every pair, and K(H) tends to infinity. In particular we need not use the pair-dependent largest allowed weight as the ambient band in A237 or CB105.

Fix epsilon>0. Apply the *proof* of CB58's fixed-tolerance band selection with this common smaller cutoff. Choose fixed A,N sufficiently large in terms of epsilon and fixed separated even dyadic-type geometric bands [L_j,2L_j] below K, with L0 comparable to K/[2(2(A+1))^(N-1)]. The N middle-depth windows are disjoint, and the actual sum of contact log mass is at most 3h for every pair, so one window has mass at most 3h/N. All these bands have length >=c_epsilon K uniformly in the chosen pair; the CB58 weighted deletion on that band uses a uniform small-prime estimate and keeps a fixed positive fraction (with at most the stated fixed epsilon-height inverse cost and the remaining explicit residual). This is precisely the fixed-tolerance version of CB58, not its stronger sum-over-growing-rank requirement. No independent choice of weight at each prime is made.

For these particular retained CB58 families W_i, take the common ambient set B_H of even weights up to K and write nu_epsilon for any fixed positive lower bound of |W_i|/|B_H| from this argument. Then the actual exponent-independent and precursor-independent layer envelope is

$$
\omega_{p,r}=\min\left(1,\frac{\#\{k\in B_H:j^0_{p,k}\ge r\}}{\nu_\epsilon |B_H|}\right).
$$

Indeed every retained family is a subset of this one B_H of cardinality >=nu_epsilon |B_H|. The intrinsic order j^0 here is the original unsmoothed cyclotomic order, as in CB53/CB62/AP151. Use exactly this envelope in the joint estimate of A233/CB105 (with the remaining-layer threshold there) or the squared-layer bound of A237, after separately retaining the already paid w-free, LTE and A229 truncation budgets. All previous weights in the finite real and arithmetic tests remain below their legitimate cutoff. This removes the conditional common-band-envelope choice at fixed tolerance for the *specified CB58 retained families*; any further deletion by another condition requires its own abundance proof. For o(h) ordinary tolerance the shrinking positive fraction from CB58 is explicit but not a uniform nu_epsilon: the factor in the envelope must then be correspondingly increased. No new unconditional asymptotic estimate of the actual weighted sums of these orders, including ultra-large p, is proved here. Keep the beta_0 normalization of the pair pool in CB105 and the distinction from C's original logistic incidence.

## 7. Verification, independent metric and remaining gates

The four executed exact scripts (Python 3, NumPy; SymPy for the small good-prime test) and their pinned CP-A41 helper imports are in computations/CP-A43. Run from repository root:

    python3 computations/CP-A43/good_chars.py
    python3 computations/CP-A43/lambda8.py
    python3 computations/CP-A43/artin.py
    python3 computations/CP-A43/artin119.py

The source hashes match the executed Git blobs: good_chars.py 7b0dfa1f7dc98a6f18ec6f7949bdc3db730fb534, lambda8.py 63cb336c67131bd806acfb4cb2e70feae887979c, artin.py 19dd60f10875c0830ce9c5927f87db043f454194, artin119.py f06ba29c929fbdbd056bbd2c51c4dcd28a103e11. The tests cover the actual good-prime trace/determinant overapproximation and all eight candidate pairs in each case, the 2048 actual marked mod16 matrices with the checked root orientations and higher projection lifts, the 49 binary tensor coordinates for the three exact norm identities, all 48 relevant local 714 and 32 local 119 frame/orientation cases including direct primitive and sign checks and final singleton sums. No class-group calculation, higher dual cochain coordinate construction, approximate Artin invariant or Lean certificate is claimed. Independent review particularly requested of the actual eighth-root/column leading Tate calculations and complete root-choice normalization, in addition to the prior A210/A223/A230 prerequisites.

The independent global metric remains CB100/CB98's actual degree problem, not an abstractly chosen metric on a different row. No sublinear lower bound for it is obtained here. The exact finite coefficient computations above neither imply a global real determinant bound nor make the missing simultaneous supported cup cheap. A240 gives a positive ordinary thickening test cost; the actual higher correction or its cancellation still needs to be constructed. Respect CP080/AKS37's negative control on optimized abstract pencils and the Hodge-extension route's separate acceptance criteria. No central gate passed.

Ordered next steps:

1. Independently validate the new A238–239 arithmetic proof and integrate the exact prescribed boundary vanishing; construct actual stable-basis mod-512 columns (or their required projected evaluations) and decide the next b/2 parity and then the exact two-zero ideal. Do not repeat the already settled F7/F9 existence test for y_low as if it were the stable-basis evaluation.
2. On the actual A219–220/AKS23 supported diagrams use the conductor and simultaneous marked fiber with the new thick coefficient Kummer test; produce the original higher gauge comparison and both cup homotopies, retaining both original endpoints and costs.
3. Prove the actual exceptional-order weighted sums for the common CB58 envelope, using the A233/A237/CB105 joint pool and full primitive-order and depth caps. No unrestricted tail or sum-over-rank bound is asserted.
4. Establish the genuinely independent CB100/CB98 same-object degree lower bound or a new arithmetic degree principle with all charges. Preserve AT-0–17, all previous gates and independent H work.
