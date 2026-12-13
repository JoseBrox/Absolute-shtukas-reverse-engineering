# CP-A49 — Both odd-coordinate scalar primitives and a dyadic terminal-socle readout

Cornerstone A, F0.5c-A; parent A48 1f777d80ccf8636f25ef046a02a8b0325d388bf1. A-041 acknowledged at main CP085 c62783876819e311faf8730f06d6e0cf69c45078 (issue #10 comment 7665922378). Publication refresh main cd1c45abf911ba8152cf60968f4cd7852f888962; A-041 remains operative. Independent IR79 frozen at 328e472550620b4750ca10b53ce7845e4556503f. C41 0145dc1ce106ac583f2cb8e4a5a3babeafd64039, E29 68fb1b2791dfb84db3963228457ea4ae011ff9a3, H08 4ec0a090953c76ad3f5e1b2ccc6c543ccd936b1c, S08 052ec17e72e0bf67f0d9a36c23cf3a1867b56133 refreshed at checkpoint interface, not full mathematical audits. Keep S-Alex.5–6 at cddcb9bc282d7e141296f5f846d0efb9b2abfa6f and S07. No main edit, merge or promotion.

A253/IR17's accepted fixed AT-1 zero ideal, v2(b)=2 and Smith factors (4,32), are retained. The next d/4 bit of A255 and epsilon of IR18 are separate unresolved tasks. This checkpoint constructs the actual **first** odd-coordinate scalar primitive for strict 714, completes the common normalization of both primitives, and obtains a new actual dyadic formula for the terminal residual (15,-1190). It does not evaluate Delta16 or epsilon. The first attempt at global affine phase matching for the terminal residual is inconsistent; that attempt is explicitly diagnostic, not a proof of nonliftability.

## A259. Swapped Massey primitive on the actual strict 714 cocycle

Use precisely A210, A230, A234 and A43/A48's marked octic model. Write G=G_Q,S, S={2,3,5,7,17,43,infty}, lambda=96/215, mu=119/215, chi=det(g), rho=chi Sym^4(g) on the primal T. The strict cocycle is x=2 beta modulo32, with beta the case-3 actual cocycle modulo32 in A43's normalization. Its components lie in

$$
P=\langle m_0,8m_1,8m_2,8m_3,m_4\rangle\subset T/32.
$$

Put A=chi_lambda, B=chi_mu, C=chi_{-1}, C0=A+B+C (binary characters). In the marked elliptic basis A=c/2 mod2 and B=b/2 mod2 for g=(a,b;c,d), d=1 mod4. For this section only define

$$
R=b/(2d),\quad L_0=c/(2d),\quad Y=\beta_0\pmod8,\qquad
Z=\beta_2/8+\beta_3/8+\beta_4\pmod2.
$$

Both R,L_0 are read modulo8. A234 treated the e3 contraction; now use the e1 contraction

$$
t_1(g)=(e_1^t\rho(g)-e_1^t)/4,\qquad
c^{(1)}_8(g,h)=t_1(g)x(h)/4\pmod8.
$$

The first quotient is integral, since e1 is invariant modulo4 under the twisted dual (CB73). The second is legitimate pointwise by the following row identity, not a division of a cohomology class. For p in P define y=p_0 mod8, z=p_2/8+p_3/8+p_4 mod2. The action on (y,z) is (chi(g)y,z+A(g)y), the last component read mod2. Moreover

$$
t_1(g)\,2p=4(L_0(g)+4A(g)B(g))y+16B(g)z\pmod {32}.
$$

Indeed the row 1 of rho is chi times

$$
(4a^3c,\ a^3d+3a^2bc,\ 2a^2bd+2ab^2c,\ 3ab^2d+b^3c,\ 4b^3d).
$$

For the row contraction divide the polynomial row minus e1 by 8 on p; the first coefficient is chi a^3(c/2)=L_0+4AB mod8, the middle three terms give 4B(p_2/8+p_3/8), and the last gives 4Bp_4. The row action on P follows by binomial expansion; in the two middle divided coordinates the B p_4 contributions cancel. All resulting formulas depend only on g mod16, as follows also by replacing each matrix entry by itself plus 16 times an integer before the indicated division. The new checker verifies 10,240 row/action cases (all 2,048 marked matrices mod16 on the five generators).

The case-3 arrays give Y=R mod4 (see exact verification below). Gauss multiplication and the lower-right entry give

$$
\begin{aligned}
 R(gh)&=R(g)+\chi(g)R(h)+4 A(g)B(h),\\
 L_0(gh)&=L_0(h)+\chi(h)L_0(g)+4 A(g)B(h)\pmod8,\\
 F_d(gh)-F_d(g)-F_d(h)
 &=L_0(g)R(h)-4\binom{L_0(g)R(h)}2\pmod8,
\end{aligned}
$$

where F_d(g)=log_5(d mod32) in Z/8. For example d_gh=d_g d_h(1+4 L_0(g)R(h)); use d_g^2=1 mod8 and 5^j=1+4j+16 binom(j,2) mod32. Set K=(Y-R)/4 mod2, R_1=floor(R/2) mod2, L_1=floor(L_0/2) mod2, U=K+R_1, V=L_1+Z. The identities imply

$$
dK=dZ=A\cup B,\quad dR_1=(B+C)\cup B,\quad dL_1=A\cup(A+C).
$$

Consequently dU=C0 cup B and dV=A cup C0. With the ordinary scalar differential dF(g,h)=F(h)-F(gh)+F(g), the binary cocycle c2=(c8^(1)+dF_d)/4 satisfies

$$
c_2=A\cup U+V\cup B+d((B+1)Z).
$$

This follows by expanding the second bit of L_0(g)R(h), which is A(g)R_1(h)+L_1(g)B(h), and using dZ=A cup B. Thus the defining system is the swapped triple (A,C0,B).

### Actual norm orbit and character determination

Keep A234's *same* norm orbit, not an independently signed replacement:

$$
\delta_{ij}=1+(-1)^i s+(-1)^j r,\quad
r=x(A_4),\ s=x(B_4)-1,\quad r^2=\lambda,\ s^2=\mu .
$$

Choose w_ij square roots with row products u_i and column products v_j fixed by the doubling formulas of A234. In the actual good frame mod2857 their row/column product values are (954,1087) and (1026,309); their total product is 2764, with both column signs + in the stated formulas. Write h_ij for the target-indexed signs, with permutation (B,A). Put Trow=h00+h01 and Tcol=h00+h10. Then dTrow=B cup C0, dTcol=A cup C0. Directly from the sign multiplication law,

$$
U_0'=Trow+B C0,\quad V_0'=Tcol,\quad H_1=h00+B Tcol,\qquad
dH_1=A\cup U_0'+V_0'\cup B.
$$

Set Theta1=H1+(B+1)Z. Thus the actual discrepancy cochains U+U0' and V+V0' are quadratic characters. In the normalization of A48 the exact identities are

$$
U+U_0'=\chi_{17},\qquad V+V_0'=\chi_{-21930}.
$$

Here is a finite verification on the actual quotient, stronger than trying independent local root signs. Reuse A48's exact marked E[16] phase table from ir3_audit.js, with signed octic Kummer roots Lambda8 for lambda^-1 and M8 for mu. Expand beta using the A210 case-3 section/translation arrays. For every one of the 32768 mod32 marked matrices use the section with its actual octic phases, plus the six identity-matrix translation generators of steps (2,8,8,1,1,1) for (2,lambda^-1,mu,3,5,7). Compute Trow,Tcol by the actual E[8] point formulas (128 matrices). The unique binary character masks in basis (-1,2,lambda^-1,mu,3,5,7) are 94 and 91, which are squareclasses 17 and -21930. The dependence on translations is affine linear: their beta_0 increments are multiples of 4 and their middle increments are multiples of 8, so the quotients K,Z have additive changes on the allowed translation cosets. Checking generators therefore verifies all possible higher Kummer phases above each section. The same test for A234's e3 defining system gives exactly masks 11 and 82, i.e. alpha3=-51170 and beta3=42, in this very same root convention. This is a check on a superset of the actual arithmetic image, not a claim that every tuple in the superset occurs.

### Explicit binary correction and global scalar primitive

Put gamma=129. The following three *rational norm identities* suffice:

$$
10^2-10=10\cdot3^2,\qquad
17^2+17\cdot5^2=714,\qquad 24^2+714=1290.
$$

For a norm identity x^2-a y^2=b z^2 use the target-indexed root sign n_(a,b) with square roots of x +/- y sqrt(a) having product z sqrt(b). Its binary differential is chi_a cup chi_b, with exactly the sign/target convention of A238. The norm elements are integral and S-units (their norm is an S-unit), so these actual radical fields are unramified outside S. The eight swaps are

    (2,3), (2,5), (2,7), (3,7), (3,43), (5,7), (5,43), (7,43).

In the ordered rational squareclass basis (-1,2,3,5,7,17,43) the tensor

$$
1290\otimes17+(-21930)\otimes25585+129\otimes129
$$

equals the sum of the three norm tensors and the eight symmetric swap tensors over F2; all 49 ordered entries are checked exactly. Hence the sum xi1 of these three norm signs and eight pointwise binary character products satisfies

$$
d\xi_1=A\cup\chi_{17}+\chi_{-21930}\cup B+
                 \chi_{129}\cup\chi_{129}.
$$

No class-field solver is needed for this binary correction. It is an actual cochain, not just a vanishing cup class. Since d of the integer lift 2 chi_129 is 4 chi_129 cup chi_129 mod8, we obtain the explicit global scalar primitive

$$
\boxed{f_1=F_d+4(\Theta_1+\xi_1)+2\widetilde\chi_{129}\pmod8,
\qquad d f_1=-c^{(1)}_8.}
$$

For i=3 keep the actual A234/A238 f3, now with alpha3=-51170, beta3=42 and gamma3=1 in the *same* octic normalization. All of these choices are global. A259 solves the first-coordinate central embedding problem explicitly; it is not itself an evaluation of a local Artin sum for Delta16.

## A260. Joint low-coordinate readout without dividing local nullhomotopies

As an additional exact consequence of the same A259 section/translation verification, both extreme coordinates of beta modulo16 are rational Kummer cocycles. Take the vector

$$
k=(\kappa_{16}(-1),\kappa_{16}(2),\kappa_{16}(\lambda^{-1}),
   \kappa_{16}(\mu),\kappa_{16}(3),\kappa_{16}(5),\kappa_{16}(7)),
$$

with the same compatible roots and kappa16(-1)=(chi-1)/2 mod16. Then

$$
\begin{aligned}
 \beta_0&=(8,4,4,5,4,8,4)\cdot k\pmod{16},\\
 \beta_4&=(2,12,1,0,0,8,0)\cdot k\pmod{16}.
\end{aligned}
$$

Both rows transform by chi on P modulo16. Verify on all 32774 section/translation rows, for 65548 comparisons, and use additive translation dependence. In particular these are actual Kummer characters, not just existential scalar lifts.

Let v_l be the same actual strict local primitive for x at each place of S. Write F_i=4f_i mod32 for i=1,3, and define the full characters

$$
q_{i,l}=F_i|_{G_l}-t_i v_l\pmod{32},\qquad
s_j=(e_j^t\rho-e_j^t)/2,\quad
p_{j,l}=\beta_j|_{G_l}-s_j v_l\pmod{32}\quad(0\le j\le4).
$$

They are ordinary local characters, by the right row law and the local strictness equation. In the second case the values have order dividing two since 2p_(j,l)=0. Unlike A230's special e3 calculation, no assertion about divisibility of t1 v_l by4 is necessary or used.

For any actual mod4 dual cocycle of the form

$$
y=e_1\kappa_4(u)+e_3\kappa_4(v)+2\sum_{j=0}^4 e_j\chi_{a_j},
$$

where u,v,a_j are rational S-units, the compact-support pairing with strict 714 is now given, up to the common cup sign, by

$$
\sum_{l\in S}\left(q_{1,l}(\mathrm{rec}_l u)+
q_{3,l}(\mathrm{rec}_l v)+\sum_j p_{j,l}(\mathrm{rec}_l a_j)\right)\pmod {32}.
$$

Precisely this formula evaluates the pairing of the integral coefficient boundary delta4(y) with the fixed compact-support representative (x,(v_l)); if the boundary is fine, it gives the fine pairing, and if the boundary has order two its normalized bit is the sum divided by16. Individual summands need not be fine. This is A230's cone calculation termwise: for the quartic terms the integral cocycle is ((rho^-t e_i-e_i)/4) cup kappa(u_i); for the binary terms coefficient naturality gives delta2(e_j chi_a) with denominator2. The global scalar primitive for the latter is beta_j because d beta_j=-s_j x. After subtracting the global scalar primitives the remaining terms are the indicated local characters. Ordinary reciprocity handles changes of global scalar primitives, and changes of local v_l are immaterial for the combined fine boundary. Keep the same roots and local v_l throughout.

Every mod4 class whose residual has just the two odd slots admits the displayed form: subtract the two actual quartic Kummer cocycles (CB73) and divide the pointwise even difference by2 in the trivial residual coefficient. Thus the formula extends A230 to both odd-coordinate norm classes and all their binary corrections, without separate central embedding problems for every radicand. The boundary Delta16 of A255 is **not** yet expressed as such a mod4 boundary with known radicands. Its evaluation still requires the next global lift/filtration or an additional compact-support contraction; A260 is a tool for that work, not its completion.

## A261. Shifted terminal residual and its exact dyadic readout

Use A256's terminal residual r=(15,-1190). Subtract the integral torsion cocycle (D(g)-1)(e1+e4)/2, with D=Sym^4(g^-1)^t. This shifts its odd residual by (-1,lambda), so we can use r0=(-15,-15351). It does not change any marked pairings. Both radicands are local squares at 2; their product is 9*25585. CB79/CB80 select the pure fourth-power triple of r as (1,1,-714): multiply the selected triples of c1,c2,c4. The torsion shift changes it to (lambda,1,1); the checker verifies this torsion cochain's residual and three projection changes on all 2048 marked mod16 matrices.

Take any genuine F7 lift with this shifted residual, writing its actual cocycle as Y. Put

$$
P_0=e_0^t,\quad P_4=e_4^t,\quad P_\Sigma=(1,4,6,4,1),
\quad P_1=4e_1^t,\quad P_3=4e_3^t .
$$

The five scalar values f_i=P_iY/4 mod4 are pointwise well-defined (the order here and below is 0,4,Sigma,1,3). With theta=A+B+C, the rows P_i(D-1) are divisible by8 and their divided entries in the odd slots modulo2 are respectively

$$
(A,0),\quad(0,B),\quad(\theta,\theta),\quad(C,0),\quad(0,C).
$$

This is a matrix identity, independently checked on the same 2048 matrices. The resulting additive defects of f_i modulo4 are twice the binary ordered cups

$$
(A\cup\chi_{-15},\ B\cup\chi_{-15351},\
 \theta\cup B,\ C\cup\chi_{-15},\ C\cup\chi_{-15351}).
$$

In particular the following **global scalar reference**, not a separately local assignment, has the same defects and mod2 values:

$$
(f_0^*,f_4^*,f_\Sigma^*,f_1^*,f_3^*)
=(\kappa_4(\lambda)+2(h_0+AC),\ 2h_4,\ 2h_\Sigma,\
                 \kappa_4(-15),\ \kappa_4(-15351)).
$$

Here the three target-indexed signs are from the norm identities

$$
45^2-1290=15\cdot7^2,\qquad
5117^2-25585\cdot32^2=-15351,\qquad
119^2+714\cdot4^2=25585.
$$

Choose linked square roots sqrt(1290)=(215/4)r, sqrt(25585)=215s, sqrt(-714)=(215/4)i r s (r,s as in A259), sqrt(-15)=i sqrt(15), sqrt(-15351)=3 sqrt(25585)/sqrt(-15). For the first norm use product 7 sqrt15; for the second sqrt(-15351); for the third sqrt25585. All are actual S-unramified norm-pair cochains. For f0*, the twist defect of kappa4(lambda) contributes 2C cup A, and d(AC) cancels that term while adding A cup C. The other defects follow immediately. Hence the discrepancies

$$
f-f^*=2(\alpha_0,\alpha_4,\alpha_\Sigma,\delta_1,\delta_3)
$$

are actual global quadratic characters. The notation refers to this *terminal residual*, not to A255's different characters of the mod16 reference. Nothing below chooses them independently at the separate places.

### Exact dyadic formulas

Use the native Tate basis at two, with t=1002 mod1024 and class10. Since r0 is zero locally, choose an integral local cocycle lifting Y modulo16 (CB72 local stabilization, one-step reductions suffice) and matching it pointwise by a lifted coboundary. It is locally even and may be divided pointwise by2, denoted V. Modulo8 its pure contractions are P0V=2f0, P4V=4(h4+alpha4), PSigma V=4(hSigma+alphaSigma), and V1 mod2 equals kappa4(-15)/2+delta1. The mod8 pure powers are invariant under the basis changes by identity mod2 (including the odd bottom scaling of the two allowed frames), and V1 mod2 is unchanged by those frames. Here f0 is an ordinary local Z/4 character: chi_{-15}=0 locally.

Apply the actual signed-root moment transfer of A113 with the CB76 normalization, not an unproved absolute shtuka comparison. On each odd positive root moment, contraction with V modulo8 is 2f0 and transfer pairs it with 1-t^l; on each odd negative root moment it is 4(hSigma+alphaSigma) paired with 1+t^l. Pure fourth powers agree for all labels modulo8. The projection formula for the finite norm gives the rational argument 1 +/- t^l. For positive odd l>=5 the unit is a fourth power at two (1+16 Z2 suffices); for l=3 the quartic contribution need not vanish. The negative l>=3 units are squares, so the order-two contractions vanish. The H' correction is a multiple of8 of Z' by A136. In eta the reference coefficients mod8 are 1,4,0,0,0 (CB76/AP42a/A140); the coefficient 4 c_t^2 pairs with V1 mod2 and chi_t. The cyclotomic correction has even coefficient and P4V is divisible4, and the remaining coefficients on normalized pure moments are divisible4 while their contractions are even. Thus the actual marked evaluation is

$$
W_6(r)=\frac{f_0(\mathrm{rec}_2(a_t))}{2}
 +(h_\Sigma+\alpha_\Sigma,-5)_2
 +(\kappa_4(-15)/2+\delta_1,10)_2,\qquad
 a_t=\frac{(1-t)(1-t^3)}{t}.
$$

The numerator is even: a_t has fourth-power class 3/2, squareclass -10, and (lambda,-10)_2=0. The sign of H' or the common Artin convention does not affect the bit. All the indicated divisions are on even values, not independent divisions of cohomology classes.

For Z', its pure toric cyclotomic component contributes 4(h4+alpha4,2)_2 on V. Every positive normalized moment has an even coefficient in Z' (CB24/A136); for the odd positive moments that leaves at most the mod2 character f0 mod2=chi_lambda. Its pairing with 1-t is (10,-1)_2=0, and with 1-t^l for l>=3 it vanishes by the square test. Negative odd and even pure contractions of V are already multiples of4. Therefore

$$
Z_7(r)=(h_4+\alpha_4,2)_2.
$$

These arguments use only the reductions of the actual integral local classes and the stated signed moment norm formula. The local integral torsion subtraction does not alter the marked evaluations; the same V is used for both W6 and Z7.

### Evaluate the dyadic reference constants exactly

The reference f0* term is zero after division by2 and Artin evaluation on a_t. Indeed a_t equals the fourth-power class of the norm of a=8+2 sqrt1290 from K=Q(sqrt1290): Norm a=-5096, and the ratio to 3/2 has valuation 4 and odd unit 1 mod16. Over K the even character f0*/2 is the Kummer character of b=(4/215)sqrt1290 (45+sqrt1290). Thus by compatibility of local reciprocity with norm, the reference value is (b,a) at K_2. This symbol is zero by ordinary global Hilbert reciprocity with the following explicit checks:
- Norm b=-14112/43=-2^5*3^2*7^2/43. Norm a=-8*7^2*13. At ramified 3 and 5 the valuation of b is even and a is a unit.
- At 7 both valuations are even, by the two distinct split roots +/-3 and the norm valuations. At 13, a has its simple zero at sqrt1290=-4, and b has residue 1 there.
- At ramified 43 the valuation of b is -1 and a has nonsquare residue 8, giving bit1.
- At the real embedding with negative sqrt1290 both b and a are negative, giving bit1. At the positive embedding both are positive. All other odd primes give bit0 (both are units).
The unique dyadic prime therefore gives bit0. Reversing the selected sqrt1290 does not change this norm argument.

For hSigma, restrict to K_theta=Q2(sqrt(-714)); its radicand is n=119+4 sqrt(-714), with norm 25585, a square at two. For a local norm root s0=sqrt25585, (n+s0)^2=2(119+s0)n. Thus its descended squareclass may be taken as 2(119+s0), with possible difference by theta. Choose s0=7 mod16. This squareclass is -1 (the odd unit after dividing by 4 is 7 mod8); the other choice differs by theta, whose symbol with -5 is zero. Consequently (hSigma,-5)_2=1. The root sqrt(-15) is +/-1 mod8, so its symbol with 10 is zero. Finally h4 is the local character of 5117+32 sqrt25585 (the first norm-field character is trivial at two); its class is 5, so (h4,2)_2=1. This proves

$$
\boxed{\begin{aligned}
W_6(r)&=1+(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2,\\
Z_7(r)&=1+(\alpha_4,2)_2.
\end{aligned}}
$$

Combining with A256, write tau=d/4 mod2. The terminal precision bit is now

$$
\boxed{\epsilon=1+(\alpha_4,2)_2+
\tau\big(1+(\alpha_0,-10)_2+(\alpha_\Sigma,-5)_2+(\delta_1,10)_2\big).}
$$

These are identities for **actual** global characters attached to a genuine lift, not sufficient conditions for a lift. They reduce the local moment and local norm constants of the terminal readout to explicit bits. They do not determine the global character discrepancies or tau. They preserve S-Alex.6's terminal socle test and both possible boundary torsion orders.

### Unresolved global phase diagnostic

The first narrow affine implementation of the terminal-residual character system is inconsistent. In residual_r.js its 96 retained odd-place leading-phase cases give quotient coset representatives (74,25,10,24,28,1) in place order (3,5,7,17,43,real), with the same rank26 homogeneous system as A255. There is no global solution in that restricted ansatz. Since a genuine F7 class exists by CB93, this cannot be used as evidence of nonexistence of such a class. A phase-coverage/normalization defect (or a premise needing audit) must be located. The computations are retained explicitly as diagnostics, not a claimed arithmetic result.

A deliberately enlarged local phase search (residual_r_enlarged.js) allows all compatible local quartic/square root phases, a larger real set, and drops the cross-place orientation linkage. It has 2560 tested odd cases and 1024 compatible affine-coset systems, with both W6 bits and both offsets for the Z7 functional. This removes the contradiction but does not select the actual global choices. No one of these systems is asserted to be actual. The next step is a truly compatible global lift or a correctly linked phase calculation, aided by A259–260. In particular do not report the raw narrow mask sum as W6.

## Reproduction and status

Executed exact JS checkers in computations/CP-A49 (run with node from repo root). swapped_massey.js uses the pinned A48 finite-field and witness routines, all 32774 section/translation rows, 128 E[8] sign matrices, 10240 action/row checks, 65548 extreme Kummer comparisons and the ordered 49-entry norm tensor identity. terminal_dyadic.js checks all 2048 mod16 projection/shift identities, the norm calculations and the dyadic reference Hilbert bits, with the local-global Hilbert proof given above. The two residual_r scripts are diagnostics, including the failed narrow system. Outputs are adjacent JSON. No claim to rerun unrelated original Python scripts, certify new external foundations or kernel-check Lean.

A259–260 are genuine scalar cochain constructions on the previously pinned actual arithmetic inputs; A261 computes the dyadic reference part, not the global Artin readout. Both d/4 and epsilon remain open. No unrestricted concentrated weighted tail estimate above A257, no replacement of the actual retained fractions by an envelope conjecture, and no new positivity or supported-comparison theorem. The fixed-S conditional field budget of A258/CP085-T is unchanged.

Next: (1) use A259–260 on actual lower filtration representatives for A255, accounting for the difference between modulus4 and modulus16; complete the genuinely global Delta16 pairing; (2) resolve A261 phase coverage or construct an actual sufficient terminal residual representative, evaluate its two global character functionals, and recover epsilon via the boxed identity; (3) establish actual A241/IR9 weighted incidence beyond A257 with the S-Alex.5 depth envelope on the true prime-exponent pool. Retain the separate 119 pairing for full integral F11 lifting and all original cup/metric costs.
