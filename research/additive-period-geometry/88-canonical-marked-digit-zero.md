# AP148 — The canonical marked digit is zero: a modulus-64 certificate

**Result on pinned arithmetic inputs.** On the actual CB72/A210 weight-four fiber E_(96/215), theta(c_3)=0. Equivalently A211/A214's scalar b belongs to 2 Z_2. This computes the first digit, not the exact vanishing of b. The two-zero ideal is still 0 if b is nonzero and 16d Z_2 if b=0. The value of d is not computed. No hypothetical global lift or rational-radical factorization is used.

Inputs: [A210](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1ef51766cc79dfb790588313a9d36aaabe83b3aa/checkpoints/CP-A36-strict-714-stable-rank.md) (actual image, local frames and existence of a lift at modulus 64), [A214](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/1ef51766cc79dfb790588313a9d36aaabe83b3aa/checkpoints/CP-A37-four-frobenii-relative-shifted-determinants.md) (actual marked evaluation and torsion shift), CB72, CB76, CB77, CB79, CB93, CB95. These are dependencies, not new independent verifications of the earlier arithmetic identifications.

## 1. The actual adjusted cocycle and the norm-torsor phase

Write lambda=96/215, mu=1-lambda. Let Y be the A214 torsion-shifted representative of an actual F6 lift of c3; existence follows from A210. The coefficient is L/64 with action D(g)=Sym^4(g_E^(-1))^t in the marked dual monomial basis e_0,...,e_4. A214 proves pointwise
    Y mod 2 = e_3 chi_mu,
    Y_0 = 0 mod 8, Y_4 = 4 chi_mu mod 8,
    P(Y) = 0 mod 8, P=(1,4,6,4,1).
Let a=Y_0/8, b_*=(Y_4-4 chi_mu)/8, delta=Y_1/2, r=P(Y)/8, all modulo two. The first three are global quadratic characters. The defect of r is chi_(-lambda mu)(g) chi_mu(h). In all divisions use pointwise representatives and reduce only after dividing. No global division of Y by 2 is asserted.

We can realize A214's exact norm-torsor correction directly in the eight-division field, eliminating all unspecified sign choices. Use A210's functions f_0 and f_1, with squares x(2Q) and x(2Q)-1. Their product f=f_0 f_1 is negated by translation by either A_2 or B_2. Put s=x(B_4)-1, s^2=mu. Take u=f(B_8), v=f(B_8+A_4). Then u^2=s(1+s), v^2=(-s)(1-s) by the marked four-division formula x(B_4+A_2)-1=-s. These are exactly the two norm-torsor roots in A214. In the actual mod-eight image g=(a_e,b_e;c_e,d_e), b_e even and d_e=1 mod 4, chi_mu(g)=b_e/2 mod 2. Write b_e=2 chi_mu(g)+4q, d_e=1+4q'. Hence
    g(B_8)=B_8+chi_mu(g) A_4+q A_2+q' B_2,
    g(u)=(-1)^(q+q') u_(chi_mu(g)), u_0=u, u_1=v.
The exact norm-torsor sign is therefore
    r_0(g)=floor(b_e/4)+(d_e-1)/4 mod 2.
In particular R=r-r_0 is a genuine global quadratic character, not the uncorrected third projection. The checker independently verifies the defect identity for every pair in the 128-element mod-eight matrix image. Changing signs of the two roots changes the character at most by chi_mu, which is trivial at 2; changing s to -s changes its local squareclass by -lambda mu, whose pairing with -5 at 2 is zero (A214). The same A214 local calculation yields
    theta(c_3) = 1+(A,-10)_2+(D,10)_2+(R,-5)_2.
Here A,B,D,R denote the global squareclasses of a,b_*,delta,r-r_0; they belong to U=<-1,2,3,5,7,17,43>. Additive Hilbert symbols are used. The constant 1 is essential.

## 2. Necessary local congruences, with all possible marked frames

At each of the five original odd bad primes use A210's actual toric-first matrices F=diag(p,1), tau=(1,2;0,1), with arithmetic F fixing compatible roots of the half-nome t, and tau normalized by its valuation. Set B_0 to the swap at 3, (0,1;1,-1) at 5 and 43, and I at 7 and 17. A210/CB77 cover the actual local embedding up to conjugation by a global lift by the two frames B=B_0 diag(1,s'), s'=1 or 3. Use B^(-1)FB and B^(-1)tau B, normalizing each scalar sign to lower right entry 1 mod 4. The even symmetric-power action is unaffected. Conjugation of the local embedding is allowed: the four global quantities A,B,D,R are characters and hence unchanged on conjugate elements. The sign r_0 is recomputed in the conjugated actual elliptic matrix, not ignored. The real eigensplit frame is diag(-1,1) as in A210 (the two diagonal coset representatives commute with it). No simultaneous realization of separately chosen local frames is assumed.

Write X=Y(F), Z=Y(tau), with coordinates in the actual marked global basis after that allowed conjugation, and put D_F=D(g_F), D_tau=D(g_tau). The actual local Galois relation F tau=tau^p F gives
    (I-D_tau^p) X + (D_F - sum_(i=0)^(p-1) D_tau^i) Z = 0 mod 64.
One can pass to the pro-two tame inertia quotient because wild and prime-to-two inertia act trivially on the 2-primary coefficient at these potentially multiplicative places and their additive cocycle restrictions are zero. Equivalently use the full tame relation before passing to the two-primary component. At infinity (I+D_F)X=0. Add the three mod-eight pure projection identities and all five mod-two residual-coordinate identities for each of the two cochain values. This is a necessary affine system satisfied by the actual Y at every indicated place. Sufficiency is not used.

For a squareclass u in U, the local evaluation on tau is v_p(u) mod 2, and on F it is the quadratic character bit of u/t^v_p(u). In evaluating this unit mod p use t/p congruent to z/(16p), with z=lambda at 3, 1/lambda at 5,43, and mu at 7,17 (A210). These unit residues are respectively 1,3,1,4,39. At infinity evaluation is the sign bit. The checker verifies the compatibility of the actual chi_mu with the two matrices at every odd place.

## 3. Direct certificate, not a local-to-global existence guess

Encode a local linear combination by an eight-bit mask (low nibble F, high nibble tau), each nibble in the order A,B,D,R, least significant bit first. For the real place use only the low nibble. The following six consequences of the affine systems hold for BOTH possible odd local frames:
    p       mask    value
    3       0x76    0
    5       0x8c    1
    7       0x8a    0
    17      0x0a    0
    43      0x77    0
    infinity 0x02   0

For reproducibility check_c30_marked.js contains literal sparse multipliers for each of the eleven mod-64 row identities. Row order is five tame relation rows (or five involution rows), then for each of F,tau five residual rows scaled by 32, three pure projection rows scaled by 8. In these last rows the coefficient of P is (1,4,6,4,1). A mask selects the linear rows Y_0, Y_4, 4Y_1, P(Y). The affine terms subtracted before dividing by 8 are respectively 0,4 chi_mu,0,8r_0. Multiply the proposed congruence by 4, so it is a linear identity modulo 64. Each sparse multiplier certifies its full row and right-hand side exactly, including the affine phase. No search, rank heuristic, floating point or unproved solver completeness is needed to verify the result. The initial discovery used a modular elimination at precision 64 (also checked at 256 and 65536), followed by extraction of these much smaller certificates.

Now add the six certified equations as global equations on the four unknown squareclasses in U. Compute local evaluations on the seven generators of U exactly as in section 2. The resulting linear functional is precisely
    (A,-10)_2+(D,10)_2+(R,-5)_2=1.
In particular the entire B-functional cancels. For independent reproduction the checker calculates the Hilbert functional using the elementary dyadic formula: if a=2^i u, b=2^j v with odd u,v, the bit is (u-1)(v-1)/4+i(v^2-1)/8+j(u^2-1)/8 modulo two. It checks equality of all 28 coefficients and the constant. Substitution in A214 proves theta(c_3)=1+1=0.

This is a universal necessary-condition proof for an existing actual lift, not a construction of a global cocycle from local data. In particular it avoids the previously excluded rational-radical quotient. The finite certificates do not determine individual good-prime Frobenius values, only the required combination. By CB95's reciprocity identity the actual primal q_3(F)_1 is zero as well, whenever that globalization is used. A211's higher-precision lag seven remains necessary for subsequent digits; neither d mod 2 nor exact b=0 follows.

Executed exact verification: independent Python modular elimination plus direct JavaScript row-certificate replay, 16,384 mod-eight defect identities, 11 affine row identities and all 28 global coefficients. From the repository root run node research/additive-period-geometry/check_c30_marked.js. This checks only the finite algebraic proof steps; the cited actual arithmetic inputs and A214 local cup identity retain their stated status. No Lean certificate or independent specialist review yet. No promotion of AP4 or a determinant gate.
