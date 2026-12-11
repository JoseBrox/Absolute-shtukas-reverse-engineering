# CP-A42 — Explicit Massey primitive and quadratic ray reduction of the prescribed scalar

Cornerstone A, F0.5c-A/F0.7a. Parent CP-A41 at e93e89a650b0df483140b80337602a7ab36eef81 was successfully published during the interrupted delivery; this is its continuation, not a reconstruction of that checkpoint. Pinned main CP079 034aad07367f2936482a58effb79f72dffaf60cb, A-036 acknowledged, issue #10 claim 7619036820. C33 73df2e55bd94434ccc7ae684966b1aaf08eb5099 and E24 9ca19bb320bdeadd6cd3a02fefa009ab6db552da read at the checkpoint interfaces (AP164–170, RA182–186); latest C/E/H heads checked before publication, not a full audit of their intervening results. The independent H route and all previous gates are retained. No main edits, self-merge or promotion.

## A234 — An explicit scalar reduction from exponent eight to quadratic class-field arithmetic

Keep precisely the A230/231 actual fixed-fiber inputs: E_(96/215), lambda=96/215, mu=119/215, S={2,3,5,7,17,43,infty}, actual strict primal x=2 beta modulo32 from A210, actual primitive v_l at each place, and the prescribed dual class y_low=e3 kappa_4(mu). CB97 first b bit zero; CB101 prescribed F7 obstruction is d parity, F9 stable-basis calculation gives the next b bit. We do not compute either bit in this checkpoint.

A230 gives the actual scalar cocycle c8 in Z/8 and local primitives f_l^0=t(g)v_l/4 mod8. Its global primitive f has df=-c8. The projected strict cochain pi(x(g))=(Y(g),Z(g)) lies in P=Z/8+Z/2 with action (Y,Z)->(chi(g)Y,Z+chi_mu(g)(Y mod2)). Write the three binary characters

    A=chi_lambda, B=chi_mu, S0=chi_-1,

and C0=A+B+S0. In this section lower-case matrix entries a,b,c,d refer to the marked elliptic matrix, and are not the marked scalar b or d.

### 1. Explicit mod-four nullhomotopy on the elliptic matrices

For g=(a,b;c,d) put R(g)=b/(2a) mod8, L(g)=c/(2a) mod8, using the odd inverse of a. Let F0(g) in Z/8 be the discrete logarithm of the signed a modulo32 in base5, choosing its sign to lie in 1+4Z/32. The primary witness arrays of A210 have Y=L modulo4 on the five section generators and the six radical translation generators (checked for the two actual sign cases of A218). Both are twisted cocycles mod4: the Gauss calculation below proves it for L. Thus Y=L mod4 as actual cochains. Write

    K=(Y-L)/4 mod2,
    R1=floor(R/2) mod2, L1=floor(L/2) mod2.

Gauss multiplication gives exactly, modulo8,

$$
\begin{aligned}
 L(gh)&=L(g)+\chi(g)L(h)+4 B(g)A(h),\\
 R(gh)&=R(h)+\chi(h)R(g)+4 B(g)A(h).
\end{aligned}
$$

For example the upper-left entry of gh is a_g a_h(1+4R(g)L(h)), and the lower-left quotient is (L(g)+(d_g/a_g)L(h))/(1+4R(g)L(h)); use d_g/a_g=chi(g)/a_g^2+4R(g)L(g) and a_g^2=1 mod8. The other quotient is identical with the order reversed. Also A230's row B(g) there (not our binary B) is chi(g)(b_g/2)d_g^3 = R(g)+4 B(g)A(g) mod8. Finally

$$
F_0(gh)-F_0(g)-F_0(h)
 = R(g)L(h)-4\binom{R(g)L(h)}2\pmod8.
$$

This follows by expanding 5^n=1+4n+16 binom(n,2) mod32; the sign of a does not introduce a carry since the factor 1+4R(g)L(h) is in 1+4Z/32.

It follows that dF0=-c8 mod4. This is the actual explicit mod-four primitive, not a necessary-relation solution on an overgroup. Define the residual binary cocycle

$$
c_2=(c_8+dF_0)/4\pmod2.
$$

Its two-cochain numerator is pointwise divisible by4. It is a cocycle by the coefficient inclusion F2 -> Z/8 by 4, not by an arbitrary pointwise division of a cohomology class. The Gauss formulas and A230's action give, as binary cochain identities,

$$
dK=dZ=B\cup A,\qquad dL_1=(A+S_0)\cup A,\qquad
dR_1=B\cup(B+S_0).
$$

Set U=K+L1 and V=R1+Z. Thus dU=C0 cup A and dV=B cup C0. The exact remaining scalar expression is

$$
\boxed{c_2=B\cup U+V\cup A+d\big((A+1)Z\big).}
\tag{234.1}
$$

Indeed the two-cocycle c8 is (R+4BA)Y(h)+4A(g)Z(h). Divide its difference from the F0 increment by4, use Y=L+4K and the second bit of R(g)L(h), equal to B(g)L1(h)+R1(g)A(h). The leftover BA(g)A(h)+A(g)Z(h)+Z(g)A(h) is exactly d((A+1)Z). This gives a specified triple Massey defining system for (B,C0,A), not a claim that vanishing of the Massey *set* trivializes this specified system. The general norm splitting-variety interpretation is due to Hopkins–Wickelgren, *Splitting varieties for triple Massey products*, [arXiv:1210.4964](https://arxiv.org/abs/1210.4964), J. Pure Appl. Algebra 219 (2015), 1304–1319. The following explicit cochain proof does not use a general Massey vanishing theorem or require that such a theorem preserve S-ramification.

### 2. A genuine S-unit orbit giving a primitive for a reference defining system

Choose the actual marked E[8] frame of A218 at split good reduction 2857, with quartic signs (-,+), and either of the two allowed A210 primary witnesses (cases 2,3 in its zero-based indexing). Choose lifts to the higher elliptic module. Let r=x(A4) and s=x(B4)-1; r^2=lambda, s^2=mu. For i,j in F2 put

$$
\delta_{ij}=1+(-1)^i s+(-1)^j r.
$$

All are nonzero and S-units over Q(r,s), because they are integral outside S and their product is

$$
\prod_{i,j}\delta_{ij}=-4\lambda\mu.
$$

This follows by first multiplying at fixed i or at fixed j and using lambda+mu=1. In particular the row norms are 2s_i(1+s_i), and the column norms 2r_j(1+r_j), where s_i=(-1)^i s, r_j=(-1)^j r. These are exact rational-algebra identities, not approximate local roots.

Choose square roots w_ij of the four delta_ij with prescribed row and column products u_i,v_j as follows. Use the actual A210 functions f0,f1 and compatible sqrt2 and i. Define

$$
u_i=\sqrt2\, f_0(B_8+i A_4) f_1(B_8+i A_4),\qquad
v_j=\epsilon_j\sqrt2\,f_0(A_8+jB_4)\,\sqrt{-1}\, f_1(A_8+(1-j)B_4),
$$

where the i in the argument B8+i A4 is the binary index, not the imaginary unit. The signs eps_j are chosen so the product of the two u's equals the product of the two v's. Their squares are the stated row/column norms by the doubling identities. The required consistency is possible since both products square to -4lambda mu. With w00 chosen arbitrarily, set w01=u0/w00, w10=v0/w00, w11=u1/w10; the other column relation then follows. In the actual split good frame, with sqrt2 reducing to the least positive square root of 2 modulo2857, the chosen row roots reduce to (954,1087), column roots (1026,309), product 2764 (the latter equals -2 i r s in this orientation). These checks fix the compatible sign; good reduction distinguishes the two signs since the prime is odd. The ordinary square roots w_ij themselves need not lie in the division field; they generate the explicit additional extension, unramified outside S.

Define target-indexed signs h_ij(g) by

$$
 g(w_{i+B(g),j+A(g)})=(-1)^{h_{ij}(g)}w_{ij}.
$$

Their multiplication law is h_ij(gh)=h_ij(g)+h_{i+B(g),j+A(g)}(h). Their total sum is C0(g), since the total product of the roots is a chosen square root of -4lambda mu. Put

    Trow=h00+h01, Tcol=h00+h10,
    U0=Tcol+A C0, V0=Trow.

Thus dU0=C0 cup A, dV0=B cup C0, and, by the same sign multiplication law,

$$
H_M=h_{00}+A T_{\rm row},\qquad dH_M=B\cup U_0+V_0\cup A.
$$

For clarity, d h00=B(g)Tcol(h)+A(g)Trow(h)+A(g)B(g)C0(h); add d(A Trow) and use dTrow=B cup C0. This verifies the actual defining-system primitive explicitly. It uses no unspecified existence of a Massey primitive.

The row and column products u_i,v_j are in the actual E[8] field. The checker evaluates their target-indexed sign on every allowed mod8 matrix by the actual f0,f1 formulas, including the sqrt2 sign from det modulo8, the sign of i and the chosen relative signs of the products. The 16384 ordered pair identities for row/column defects are checked. Hence U0,V0 can be compared on the same local Galois elements as A210. The differences

$$
\chi_\alpha=U+U_0,\qquad \chi_\beta=V+V_0
$$

are genuine global quadratic characters unramified outside S; this is a deduction from their equal actual defects. They need not be characters of the seven-rational-unit parametrization of an artificial overgroup. In fact trying to express them by its rational quadratic generator values fails there. This is not a failure of the actual character identity.

Let Theta=H_M+(A+1)Z. Equation (234.1) becomes the actual cochain identity

$$
c_2=d\Theta+B\cup\chi_\alpha+\chi_\beta\cup A.
\tag{234.2}
$$

### 3. Exact reduction of the two remaining global characters

Every actual quadratic S-character is represented by a squarefree product of -1,2,3,5,7,17,43. Evaluate the two characters just constructed on A210's actual tame, dyadic and real generators. In the odd places use both marked elliptic frame cosets and all permitted root orientations/offsets of A210, including its parity constraint at 5. At two use the four A146 generators, and at infinity the real involution. This is a conservative enumeration of allowed local data; no assertion that independently feasible frames are jointly realizable is needed. The starting marked good frame fixes the (-,+) quartic sign pair, so cases 2 and3 cover the actual ambiguity. The two character evaluations use Y,Z from that particular primary x, not an arbitrary global cochain with the same residual.

In each case there are initially 128^2 rational squareclass pairs. The constraints at the seven places, in order (2,3,5,7,17,43,infty), leave respectively 2048,1024,128,64,16,8,8 pairs. The exact resulting necessary sets are:

- case 2: (|alpha|,|beta|)=(51170,17) or (357,42), with both signs independently allowed;
- case 3: (|alpha|,|beta|)=(51170,42) or (357,17), with both signs independently allowed.

The signs in these squarefree representatives correspond to the actual characters, not the signs of arbitrarily chosen roots. The computation does not determine the actual one of the eight pairs. In particular an arbitrary candidate may not be substituted into the scalar formula and reported as the actual parity.

For each of these sixteen frame/pair cases, let gamma be the product of those p in {3,7,43} at which the local Hilbert sum (mu,alpha)+(beta,lambda) is nonzero. The full seven local Hilbert sums are exactly (gamma,-1) in every case. The possible gamma are 1,21,129,301. Here is the full table of gamma in the sign order (--),(-+),(+-),(++):

| case | absolute pair | gamma values |
|---:|---|---|
|2|(51170,17)|1,129,301,21|
|2|(357,42)|129,1,21,301|
|3|(51170,42)|129,1,21,301|
|3|(357,17)|1,129,301,21|

Since H²(G_Q,S,F2) injects into the local sum by the CB72 duality/squareclass argument (including modified real cochains), the binary cocycle

$$
J=B\cup\chi_\alpha+\chi_\beta\cup A+\chi_\gamma\cup\chi_\gamma
$$

has zero **actual** global class for the actual pair. Thus there exists a binary scalar cochain xi with d xi=J. This last assertion also holds separately for each candidate pair as a statement about that pair's rational cups. It does not show that the candidate is the actual difference pair. The use of (gamma,gamma)=(gamma,-1) is the standard Hilbert-symbol identity. No choice of independently local primitives is used to infer global solvability.

Take the ordinary integer-valued binary lift \(\widetilde\chi_\gamma\) of chi_gamma in {0,1}. Its differential is 2 chi_gamma cup chi_gamma modulo4, so (234.2) yields the following actual formula for an A230 scalar primitive:

$$
\boxed{f=F_0+4(\Theta+\xi)+2\widetilde\chi_\gamma\pmod8.}
\tag{234.3}
$$

Indeed c8+dF0=4c2; the differential of the last three terms is 4c2, equal also to -4c2 modulo8. This retains the higher carry of the mod-four nullhomotopy; setting it to zero would change the parity test. The actual global class xi still needs a representative, not merely its existence.

### 4. Complete quadratic class-field algorithm over multiquadratic fields of degree 4 or 8

For each candidate let K0=Q(sqrt(mu),sqrt(beta),sqrt(gamma)), with the rational squareclass representatives above. Its degree is four when gamma=1, eight otherwise (for the indicated choice of left factors). This is a Galois multiquadratic extension, unlike A231's degree16 field. It is unramified outside S. The script field_plan.py computes and verifies irreducibility of all sixteen specified primitive-element polynomials by exact resultants; the two cases have the same eight fields in different order. This calculation is not a class-group computation.

On H0=G_(K0,S), J(g,h)=0 whenever g lies in H0, and hence xi restricted to H0 is an ordinary **binary** character. As in A231, take the maximal exponent-two abelian extension of K0 unramified outside its primes above S, and compose with the multiquadratic field carrying all five characters in J. This extension of Q is already Galois: K0 is Galois, and the full ramification-restricted Kummer subgroup is invariant. Every actual xi factors through this finite compositum, because its restriction kills the defining kernel of that extension and J descends in both arguments. Conversely any solution of dxi=J on the actual finite group inflates. Equivalently use the Shapiro coinduction system of A231, now with at most eight cosets and F2 coefficients: a(g)_i=J(r_i,g), da equals the constant J; every candidate difference from that cochain is induced by a quadratic character of H0 and a zero-cochain on the cosets. This is a complete finite algorithm for this specific scalar primitive, including all S-class-group torsion. It is not a claim that chosen rational or norm-pair radicals contain every solution.

The ordinary narrow ray modulus with ideal (8*3*5*7*17*43) and all real places suffices. At odd residue places principal units have no quadratic characters. At a place above two with e=v(2), log/exp on 1+p_w^(e+1) give squares on 1+p_w^(2e+1), which contains the prescribed depth-3e subgroup in the sense required for the ray modulus (3e>=2e+1). The quadratic ray quotient therefore gives the entire required elementary abelian extension. One may use the PARI/GP bnfinit, bnfcertify, bnrinit(bnf,[modulus,real_sign_vector],1,2), and bnrclassfield functions on the explicit small fields, followed by the actual finite group or Shapiro equations and local Artin maps. See the [PARI general number field functions](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html). This is smaller than the prior degree16 exponent8 class-field problem. No ray group or local decomposition map of this last extension was computed: the available runtime still lacks PARI/GP, cypari2 and Sage. Do not equate the computed defining polynomials with certified class groups.

The field of the explicit w_ij in step 2 is a separate, known radical extension over Q(r,s), with its actual root-product constraints. Its local signs, and those of the binary correction, must be matched to the actual elliptic and strict cochains in order to evaluate (234.3). The remaining operations are thus a finite set of actual quadratic class-field or quaternion-norm calculations and local sign tests. They have not been performed. A general vanishing theorem for triple Massey products is not a substitute for these actual values.

## A235 — Four-place Artin formula for the same prescribed bit

In the A230 notation q_l=f-f_l^0 is an ordinary local Z/8 character. The dyadic, 3-adic and real terms in its Artin evaluation at mu vanish exactly, independently of f. Indeed mu=119/215 belongs to 1+32Z2, hence is an eighth power by the dyadic principal-unit log isomorphism; at 3 it is a unit with square residue (1), hence a square in the 2-primary unit group, which has order two; at infinity it is positive.

At odd p use the actual A210 normalized tame pair F,I, with F fixing compatible roots of the half-nome t, and I acting on those roots by the primitive root of unity compatible with the primitive residue generator G. For a character q of exponent dividing8 its unramified value on t is normalized by F, but its tame ramified component must include the self-pair of the uniformizer. Write v=v_p(mu), u=mu/t^v, and L=log_G(bar u). Arithmetic Artin convention gives

$$
q(\operatorname{rec}_p(\mu))=v q(F)+\big(v(p-1)/2-L\big)q(I)\pmod8.
$$

For proof evaluate the unramified character and, for the inertia-order component of order dividing gcd(8,p-1), the ordinary tame symbol for kappa(t). The arithmetic Frobenius convention on unit roots gives the inverse unit in the symbol with t in the second argument. Reversing the overall Artin convention only changes the final sign. The self-pair term may not be dropped when p=3 mod4.

The actual small-cusp residues of t/p from A210 give the following exact numbers, in order p=3,5,7,17,43:

    (v,L)=(0,0),(-1,2),(1,2),(1,8),(-1,39).

These are obtained by the primitive-generator enumeration of kodd in the pinned checker; at 43 the inertia coefficient is -60, hence even. Since (p-1)q(I)=0, the inertia coefficient is zero on all q except at 7, where it is odd. Therefore the exact A230 test is now

$$
\boxed{
d\bmod2=\frac{-q_5(F)+q_7(F)+q_7(I)+q_{17}(F)-q_{43}(F)}4\bmod2.
}
$$

The numerator is read modulo8, and is 0 or4 by A223/A230. This removes the dyadic Artin evaluation altogether, not the dyadic arithmetic constraints used to find the global primitive. It still requires the actual local values of (234.3) and A230's local primitives, including the actual root-product signs. No value of d or of a subsequent b digit follows merely from the formula.

## A236 — Coherent conductor carrying for arbitrary source ideals and semilinear maps

Use exactly the actual nonunit ratio-row map i:C -> D of A232/AKS33, with C=A[z]/(z^M-z0^M u), D=A[v]/(v^M-u), i(z)=z0 v, u a unit, z0 a nonzero divisor, M=p^n, on the given p-flat monic charts. Let c=z0^(M-1) and tau=i^!:D -> C be the coherent dualizing adjoint of A232. It is C-linear, with tau i=c and i tau=c. The old support may be non-strict: let J be **any actual ideal of C**, not necessarily pulled back from A. Write JD for its ordinary extended ideal.

C-linearity gives tau(JD) contained in J, since tau(j d)=j tau(d). Thus the maps of pairs (C,J)->(D,JD) and their reverse by tau give strictly commuting triangles of ideal modules and quotient modules

$$
[J\longrightarrow C]\ \rightleftarrows\ [JD\longrightarrow D].
$$

Both composites are multiplication by c. In particular the coherent comparison cone has a specified chain nullhomotopy of multiplication by c. More generally on C-linear complexes take derived base change using a K-flat resolution: i and tau are genuine strict maps of C-modules, so the two composites remain c on that complex and its derived pullback. For a chain map f and reverse g with gf=fg=c, the cone convention with terms Q^n plus P^(n+1) has homotopy (q,p)->(0,g q) of degree -1, giving d h+h d=c. This supplies a conductor-bounded comparison on arbitrary coherent source-ideal diagrams *once their actual coefficient modules and maps are identified*. It does not prove that the underived extended ideal is the derived pullback; retain the possible extra Tor terms and the actual support kernels. It does not identify any unproved raw FW–Nygaard gauge.

There is an exact ideal-dependent cost:

$$
I_J=\{a\in C:a JD\subset J\}
       =\operatorname{Ann}_C(JD/i(J)).
$$

This ideal contains cC. For a principal Cartier ideal J=fC with f a nonzero divisor, f is also a nonzero divisor in D: invert z0 and use the identical rings after inversion, then use z0-torsion-freeness. Dividing by f on these ideal modules identifies the condition with aD contained in C. By A232 the conductor is exactly cD inside C. Therefore a reverse C-linear map JD->J that composes with the inclusion as multiplication by a scalar a exists precisely for a in this conductor. To see necessity for any such reverse, localize at z0: its value there must be multiplication by a, and the original modules embed in that localization. Sufficiency is multiplication by a. In particular no integral normalized C-linear inverse at a=1 is available on these positive-contact Cartier ideals; saturation of the support by itself cannot erase the ordinary coherent index. This is not a no-go for every derived/log correction.

The reverse maps retain a precise product defect:
    
$$
\tau(d_1)\cdots\tau(d_j)=c^{j-1}\tau(d_1\cdots d_j).
$$

Apply i, use i tau=c, and injectivity. Thus one may carry already given compatible products with the indicated scalar powers, not pretend that tau is an unscaled monoidal inverse. If a pair of genuine semilinear endpoint maps phi_i fits a commuting square of these ratio charts, with conductor c_s at the source and c_t at the target, the exact cross-scaled identity is

$$
c_t\,\varphi_i\tau_s=\varphi_i(c_s)\,\tau_t\varphi_i.
$$

This is checked after the target inclusion and uses the actual endpoint's action on c_s. It applies separately to the two endpoints, not an identification of their conductor factors. On normalized DVR factors the ordinary scalar price for this reverse remains ld(1-1/M) in p-valuation and the full determinant index is ld(M-1)/2 (A232). This gives precise conductor-controlled coherent carrying of non-strict ideals and a test for endpoint and cup compatibilities. AP164–166/170 and RA182–183's strict-support gauge transfer inputs are not silently extended to arbitrary higher gauge source ideals. The original higher supported coefficient, actual endpoint maps and both integral cup homotopies still require their identification. No independent degree sign on CB100/CB98 follows from this coherent calculation; a putative normalized reverse on the Cartier model cannot be used at zero cost. Retain the distinct AKS34 graded determinant, RA185 exact global relative groups, and the independent H/AHE route.

## A237 — Pairwise determinant energy and a squared high-order layer envelope

Continue A229/CB103/A233 on the separate calibrated abundant reduced-precursor family. Use the same common prime-exponent pool of size M and good precursor subsets of sizes N_w>=N/2, with heights h0<=Hbar and attained heights <=H, positive discounted surplus, and previously paid full-contact/truncation/LTE/w-free-factor costs. Both dyadic calibrations are treated separately. We obtain a new **sufficient** weighted criterion using the full layer distribution, not an unconditional scarcity theorem.

Fix one w, u=2^s w, and denote its distinct good reduced ratios by a_i/c_i, i=1,...,n=N_w. Write b_i=c_i^u-a_i^u. Work only at p>Y, the A229 construction-height full-contact cutoff, and orders m=2^j w, so p does not divide u. For each p, r>=1 and eligible m, let A_(p,r,m) count the precursors with v_p(b_i)>=r and multiplicative order m modulo p, and put f_(p,r,m)=A_(p,r,m)/n. Such ratios lie among phi(m) roots modulo p^r if m|p-1 (none otherwise), since p is odd and p does not divide m. For the actual numerator and denominator p-units, two ratios equal mod p^r exactly when their cross determinant is divisible by p^r.

Partition these A_(p,r,m) ratios by their roots modulo p^r, with counts n_alpha. Cauchy-Schwarz gives A_(p,r,m)^2/phi(m)<=sum n_alpha². The diagonal counts summed over all p,r,m, weighted by log p, are at most nH, since each b_i has total prime log contact <=H. For two distinct precursors a_i/c_i,a_j/c_j, the number of counted common root layers at p is at most v_p(a_i c_j-a_j c_i). Sum over p: the cross determinant is nonzero and of absolute value <=exp(2Hbar). This yields the actual energy inequality

$$
\boxed{
\sum_{p,r,m}\frac{f_{p,r,m}^2}{\varphi(m)}\log p
\ \le\ 2\bar H(1-1/n)+H/n.
}
\tag{237.1}
$$

The p,r,m sum includes only the indicated remaining factors, so the bound is also valid on any subset. This uses all ordered pairs, not an independence model. No collision with the same ratio counted twice is allowed; the A229 pool consists of distinct reduced ratios.

Let 0<=omega_(w,p,r,m)<=1 be an upper bound on the fraction of retained weights with actual intrinsic order at least r at p, valid for every precursor in this w's subset. For already-paid layers set it to zero in the remaining tail expression. Such an envelope can be constructed conditionally from a common ambient band and uniform positive retained proportion as in A233. Establishing these hypotheses on the actual chosen bands remains required. Define

$$
S_w=\sum_{p,r,m}\varphi(m)\,\omega_{w,p,r,m}^2\log p.
$$

The range of the sum can be restricted to r log p<=phi(m)(Hbar+log2) by the cyclotomic factor bound; for p<=P of A229 it also has the proved individual contact cap r log p<=2H0. Empty ranges contribute zero. By the exact layer identity min(d,j)=sum 1_(d>=r)1_(j>=r), the mean remaining contribution for this w is bounded by sum omega f log p. Apply Cauchy-Schwarz with (237.1) and then average over w:

$$
\boxed{
\mathbb E(\mathrm{tail})
\le
\sqrt{(2\bar H+2H/N)\frac1M\sum_w S_w}.
}
\tag{237.2}
$$

Hence a sufficient condition for sublinear tail is M^-1 sum_w S_w=o(H²/Hbar). This complements, not uniformly dominates, A233's first-moment estimate: use the smaller of the two on different ranges. It uses a squared incidence weight and the actual individual layer probabilities, instead of an upper envelope for the entire depth at a prime. In particular a broad sparse distribution of high-order layers may satisfy the squared criterion even when the previous first-moment sufficient sum is too large; a uniform dense high-order obstruction still requires a genuine arithmetic estimate. For polynomial primes D(p) is bounded as in A233, and phi(m) can be retained factorwise, not replaced by an asserted constant. Above the cap range retain the cyclotomic bound or use A233's large-contact term. We have not proved the needed squared incidence sum on the actual band. There is no new unconditional full-contact cutoff beyond A229, no extrapolation of finite Bernoulli data, and no implication for the distinct AP129 logistic witnesses.

## Verification and next gate

Executed:

    python3 computations/CP-A42/check_scalar_massey.py
    python3 computations/CP-A42/field_plan.py

The checker imports the pinned CP-A41 routines, uses NumPy exact small integer operations, verifies all 16384 norm-pair sign defect identities, 4194304 Gauss matrix pairs, 33554432 residual binary decomposition identities (arbitrary compatible projected bits), all 1552 local frame cases for the two relevant (-,+) witnesses, the p5 necessary scalar character parity, all surviving squareclass pairs and all seven local Hilbert bits for each. The field-plan script uses exact SymPy resultants and irreducibility for sixteen candidate field equations. The Git blob hashes of both sources match the executed files. The explicit product and cochain proofs identify the actual norm orbit; no quadratic ray class computation, local w_ij Artin evaluation, F7/F9 marked value, general raw supported gauge theorem or independent degree proof was executed. No Lean certificate or independent specialist review.

1. Highest A-036: determine the actual alpha,beta pair (or evaluate every allowed actual configuration with its matched signs) and solve the remaining **binary** cup nullhomotopy J on its true degree-4/8 quadratic ray extension, or by explicit norm equations. Evaluate the four-place Artin formula A235 using (234.3) and actual A210 local primitives. This decides the prescribed F7 obstruction; compute the actual F9 stable-basis next b digit separately. Do not treat the existence of xi as its evaluation.
2. Connect A236's precise conductor and cross-scaled coherent transfer to the original higher supported weighted gauges and both genuine cup homotopies/endpoint maps, accounting for derived Tor terms and all omitted relation layers. Retain AP170/RA183's raw obstructions and all RA185/AKS34 costs.
3. Prove the squared layer-incidence estimate of A237 or A233's weighted estimate on the actual common calibrated band; combine them on the moderate/ultralarge ranges without changing precursor or weight abundance. The full remaining tail is open.
4. Establish a genuinely independent lower bound on CB100/CB98's actual degree, with the original relation and all conductor/free quotient/finite correction and infinity costs. AHE0 is an independent route; no identification or lower estimate is asserted here. Preserve all gates, AT-0–16 and Carbon inactivity.
