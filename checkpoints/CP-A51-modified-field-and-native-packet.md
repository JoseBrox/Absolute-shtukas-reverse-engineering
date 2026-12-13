# CP-A51 — Modified-field scalar obstruction and native graded arithmetic packet

A-042 / F0.5c-A / F0.7b. Start A50 90b1031bc68bd6a997325c56457c421f8938c187, main CP086 a8c4c53b60641be7427f438bde2c82a71be6ca76 (issue #10 claim 7676140297). Read CURRENT, A-042, AGENTS, WORKFLOW, MASTER_PLAN, STATUS, CP086-G/B, F0.7b, S10.1–6, C41/AP197–199, E29/RA206–207 and H08 at their relevant interfaces. Pins C41 0145dc1ce106ac583f2cb8e4a5a3babeafd64039, E29 68fb1b2791dfb84db3963228457ea4ae011ff9a3, H08 4ec0a090953c76ad3f5e1b2ccc6c543ccd936b1c, S10 24b0f3fc83af6688506e3df806f66c3c6e222465, IR79 328e472550620b4750ca10b53ce7845e4556503f (frozen). No independent full audit of non-A results, no main edit, merge or promotion.

A50's three exact checkers independently reexecuted from their published source and their full JSON values compared: all agree (rank26, affine coset (3,3)+I5, w2=714, actual two Artin sums16 modulo32, both W6 and Z7 equal1 on the pinned inputs). The corrected precisions 128 and64 are the ones justified by the F7 coefficient sequence. This is a replay and precision-interface validation, not a fresh proof of A210/IR17.

**A266–267:** genuine new restrictions and a smaller explicit scalar formula for A265's modified coefficient. Its order-four contraction has nonzero actual local obstructions, and its modulus32 primitive cannot be constructed on the indicated small projected overgroup. Neither the needed arithmetic S-unit nor the final d/4 bit is obtained.

**A268–270 (separate [native packet proof](CP-A51-native-graded-packet.md)):** the actual finite Tate torsion group scheme, Weil phase, monic positive packet, unit-root coefficient and refinement/section maps have a genuinely equivariant realization on the root chart. Correct inverse divisor grades are forced by actual descent. At odd p the coarse index and both truncated quotient lengths preserve the exact normalized costs of the actual C41 packet with the full T_M coefficient root algebra retained. Pairwise flag-preserving native maps of the original three Tate extensions are classified exactly, with no nonzero such map at p=5. This is a native realization of a specified part of the arithmetic diagram; the full weight-four supported gauge, its two Frobenius maps and two marked homotopies remain open.

## A266. Explicit small tower order and exact obstruction to generic cusp-unit norms

Use A265's modified invariant row v=e3+4e4 in T^*/16 and H=G_(K1,S), with

$$
K_1=\mathbf Q(u,v_+,v_-),\quad u^4=96/215,\quad
v_+^2=1+u^2,\quad v_-^2=u^2-1 .
$$

Here u=-i f0(A8) is the actual marked first translated isogeny root (A238), v_+=h_- of A265, and choose v_-=-i s/v_+, s the actual marked sqrt(mu). This sign convention gives v_+ v_-=-i s. The subgroup of the actual G16 is

$$
J=\{c_g=0\bmod8,\ a_g^2=1\bmod16,\ b_g/2=\chi_{-1}(g)\bmod2\};
$$

there are 128 elements out of 2048, by A265. This is an actual degree16 field, not just a generic overfield. Retain the distinct literal-e3 field K0 and A265's even-residue-degree obstruction there.

There is a considerably smaller integral tower than scaling u by215. Put U=12/u, V=12v_+/u, W=12v_-/u. Then

$$
U^4=46440,\qquad V^2=144+U^2,\qquad W^2=144-U^2.
$$

All three are integral and generate K1. The tower order O=Z[U,V,W] has the indicated free monomial basis of rank16, because the total field degree is16. Its exact absolute discriminant is

$$
|\operatorname{disc} O|=(256\,46440^3)^4
  \left(256(144^2-46440)^2\right)^4
 =2^{124}3^{60}5^{12}7^8 17^8 43^{12}.
$$

Indeed the base quartic derivative gives the first quartic discriminant, and the relative trace pairing of the biquadratic tensor basis has determinant (4(144+U^2))^2(4(144-U^2))^2, which is the indicated rational constant. Transitivity of trace discriminants on free tower orders gives the formula. Thus O is maximal away from S and O[1/S] is exactly the actual ring of S-integers of K1. The coupled resultant for U+V+W gives the degree16 monic irreducible polynomial in computations/CP-A51/field16.py; verified by exact SymPy arithmetic. Its monogenic order has additional discriminant primes, which must not be confused with the ramification of K1. The monomial tower discriminant and the explicit S-localized basis avoid those extra primes. No maximal-order or class-group certification at S is inferred.

### A genuine negative result for generic modular-unit formulas

Before specializing u^4=96/215, take the biquadratic function field

$$
\mathbf Q(t,\sqrt{1+t^2},\sqrt{t^2-1})/\mathbf Q(t)
$$

on its smooth projective curve. It has degree4 over Q(t) by the odd valuations at the respective simple branch points. Call a nonzero rational function cusp-supported here if its divisor lies over t=0, ±1, ±i, infinity. For every such function its norm to Q(t) belongs to Q^times Q(t)^{times2}. In fact all residue degrees above each finite closed boundary point are even: at 0 the residual square root of -1 is required; at ±1 the nonramified other root has square2; at the degree-two closed point t^2+1=0 the other root has square -2 over Q(i), not a square there. These assertions follow from the corresponding simple branch or unit equations in characteristic zero (ramification does not remove the stated residue extension). Thus every finite valuation of the rational-function norm is even. All other finite valuations are zero. Factoring the rational function over Q[t] proves the square-times-constant assertion, without any condition on its poles at infinity.

Consequently any such function, specialized at the actual u where defined and nonzero, has **square absolute norm** from K1 to Q. Norm commutes with this specialization by its multiplication determinant on the finite degree-four algebra over the open t-line; the constant contributes its fourth power in the quartic base field. The desired residual e3 chi_mu has nonsquare norm class mu=119/215. Thus even the modified field cannot produce that residual by a sum of pure invariant-row transfers using generic cusp-supported units of this kind. This is a genuine limitation beyond A265's local residue-degree test; it does not exclude specialized arithmetic S-units whose horizontal divisors are not among those boundary points.

An elementary exact norm search on the actual field did not find the needed arithmetic element. For a+b u+c v_++d v_-, use the quartic norm polynomial obtained by first eliminating the two quadratic signs:
$$
P(u)=((a+bu)^2+c^2(1+u^2)-d^2(u^2-1))^2
       -4c^2(a+bu)^2(1+u^2).
$$
When b=c±d the quartic coefficient vanishes. For P=p0+p1 u+p2 u^2+p3 u^3,
$$
N(P)=
(p0^2+\lambda(p2^2-2p1p3))^2
 -\lambda(2p0p2-p1^2-\lambda p3^2)^2.
$$
This follows by pairing u with -u and then the two signs of u^2. The corresponding inverse-variable norm formula uses V^2=144+U^2,W^2=144-U^2 and U^4=46440. Both searches were compiled with exact Boost multiprecision integer arithmetic: 1,700,146 primitive tuples in the specified first box (1<=c,d<=80,1<=a<=160,b=c±d nonzero), and 5,158,546 primitive tuples in the second box (1<=b,c,d<=40, |a|<=480, b prime to43, odd number of zero residues a±12c±12d modulo43). Neither yielded a norm supported on S. The latter congruence selects possible odd valuations at43 on the four degree-one residue branches. These are bounded negative searches only; no norm-image or arithmetic nonexistence conclusion follows. A smaller preliminary relation collection also did not determine an S-unit group. The necessary next actual arithmetic calculation is the S-unit norm map of the explicitly given S-order, or a more effective explicit algebraic construction. PARI/GP is unavailable in this runtime; the alternative direct package retrieval failed and SymPy round_two on the primitive polynomial raised ClosureFailure. No class group or full S-unit calculation was executed.

## A267. Explicit order-four scalar defect on the modified invariant field

Use the actual case-3 strict x=2 beta modulo32 (A210/A43/A253), with rho(g)=det(g) Sym^4(g) on T and fixed marked monomials. For g in H define the integral row
$$
t_v(g)=\frac{(e_3+4e_4)^t\rho(g)-(e_3+4e_4)^t}{16}.
$$
The desired contracted scalar two-cocycle for any actual transfer cor_H^G(v kappa_16(a)) is c(g,h)=t_v(g)x(h) modulo32. It is the same compact-support boundary convention as A230/A249. No division of a cohomology class is made below.

By A260,
$$
\beta_4=2\kappa_{16}(-1)+12\kappa_{16}(2)
       +\kappa_{16}(\lambda^{-1})+8\kappa_{16}(5)\pmod {16}.
$$
On J we have kappa4(lambda^-1)=2C, C=chi_-1, so beta4 is divisible by4. In the actual compatible radical convention this divided coordinate is
$$
s_4=\beta_4/4=\kappa_4(200/u)\pmod4.
$$
To check the root, use the product of the indicated sixteenth roots with their exponents. Its fourth power is i*2^3*5^2*f0(A8)^(-1)=200/u, because f0(A8)=i u. Define z_2=beta2/8 and z_3=beta3/8 modulo2. These are ordinary quadratic characters on H: expand the rows of rho on the restricted mixed lattice
$$
P_J=\langle m_0,8m_1,8m_2,8m_3,4m_4\rangle
$$
mod32. The fourth coordinate divided by4 transforms cyclotomically modulo4, and the two indicated divided middle coordinates are invariant modulo2. This suffices for the actual cocycle, not an assertion that the whole primal representation is scalar. 

Put
$$
U_J(g)=c_g/8\bmod2,\quad V_J(g)=(a_g^2 d_g^4-1)/16\bmod2,\quad
D_J(g)=(\chi(g)d_g^3(b_g+d_g)-1)/4\bmod4 .
$$
The denominators are integral on J. The first two are ordinary quadratic characters (the checker verifies their law on a generating set and all matrix edges). The last satisfies the exact phase identity
$$
D_J=\chi\,\kappa_4(-is)+2\chi_2\pmod4 .
$$
Indeed c_g is divisible8, a_g^2=1 modulo16, so chi*d_g^3*(b_g+d_g) is chi+a_g b_g modulo16. IR16.7 gives a_g b_g/2=chi*m mod8 on J, with m=kappa16(mu). Let r=(chi-1)/2 mod8. Because m-r is even, (m-r)/2 modulo4 is the actual kappa4(-is), using the eighth power M16^8/zeta32^8=s/i. Then (chi*m+r)/2 equals chi*(m-r)/2+(chi^2-1)/4 modulo4; the latter correction is 2chi2.

Expansion of the two monomial rows gives the following exact reduction:
$$
\boxed{c(g,h)=8\,C_4(g,h)\pmod{32},\quad
C_4(g,h)=D_J(g)s_4(h)+2U_J(g)z_2(h)+2V_J(g)z_3(h)\pmod4.}
$$
For clarity, c=(row3(rho-1)+4row4(rho-1))beta/8. The m0,m1 contributions vanish modulo32; m2 contributes 16(c_g/8) z2(h); m3 contributes (rho33-1) z3(h), since the extra term 4 chi c_g d_g^3 is divisible32. On J, rho33=a_g^2 d_g^4 mod32 because b_g c_g is divisible16. The m4 coefficient is (chi d_g^3(b_g+d_g)-1)/2, times beta4=4s4 mod16. Its coefficient is even and uses no unknown higher beta4. This proves the identity and its independence from higher matrices beyond mod32. The normalized c4 is a genuine scalar two-cocycle by the coefficient inclusion; equivalently D_J has the right twisted cocycle law and the other bits are characters. The exact mixed_transfer.js tests 2048 J matrices at mod32 on all five generators of P_J, 10240 contractions and action cases, 14336 actual section/translation projections, and 10240 character edges. This makes the arithmetic target much smaller, but the next obstruction matters.

### Nonzero local scalar obstruction; rational correction is insufficient

The class of C4 in H^2(H,Z/4) is not zero. Use the actual local decomposition into the 16 cosets of J. At a place above odd p choose tame F',I' with F' I' F'^(-1)=I'^(p^f), residue degree f and inertia index e. In the central extension with law (g,a)(h,b)=(gh,a+b+C4(g,h)), the difference of the two relation words, evaluated on lifts with scalar zero, has well-defined residue modulo gcd(4,p^f-1). Changing the two scalar lifts changes this difference only by a multiple of 1-p^f. Thus a nonzero residue obstructs any scalar primitive on that actual local group. This uses the genuine pro-2 tame relation, not arbitrary Frobenius assignments.

The checker local_scalar.js enumerates the orbits of the actual marked mod16 cosets under the original F,I, computes e and f and a stabilizing F^f I^j, conjugates the actual strict-cochain restriction to H and evaluates the relation in the scalar central extension. Include the same linked root phases as A50; at3 a broader actual-containing octic enumeration is allowed. Coset representatives can be taken in the original quartic-compatible overgroup with the genuine octic phases, since changing such a representative within its H-coset changes the scalar class only by inner conjugation/coboundary on that overgroup. The full scalar cocycle there follows from the actual row identity and A210's cocycle relations, not surjectivity of the overgroup. All actual local phases are included and every variant gives the same unordered table (entries are e,f,obstruction residue):

| rational place | triples with multiplicity |
|---|---|
|3| (4,2,2) twice |
|5| (4,1,0) twice, (4,1,2) twice |
|7| (2,1,0) twice, (2,1,1) twice, (2,2,0) twice |
|17| (2,1,0) eight times |
|43| (4,1,0) twice, (4,1,1) twice |

The 240 computed local relation tests include 32 broad frame/phase variants at3 and eight at each other place. The sums of ef are 16 as required. In particular a primitive for c modulo32 cannot be obtained by merely dividing it by8 and lifting a primitive for C4. This does not claim that c itself is nontrivial in global H^2(H,Z/32); the coefficient inclusion can kill the local classes.

If a primitive for c modulo32 exists, its reduction modulo8 is an ordinary character psi on H. By the coefficient exact sequence for 0->Z/4 -> Z/32 -> Z/8 ->0 its connecting class must be [C4] up to sign. No psi obtained by restricting a rational ordinary Z/8 character can do this. Already at5 all four local fields have e=4,f=1; restriction of a rational character to their inertia has the same value 4 psi_Q(I), indeed zero since the rational tame inertia character has exponent dividing4. Their required residues are not all the same. Therefore a genuinely field-specific character (and its lift) is necessary. A rational squareclass correction or a split-character norm does not solve this.

### Finite projected quotient is also insufficient for a modulus32 primitive

Use the projection (g,s4,z2,z3), group law
$$
(g,s,z,w)(h,s',z',w')=(gh,s+\chi(g)s',z+z',w+w')
$$
in the indicated mod32, mod4, mod2 data. The actual restriction lies in the subgroup of order8192 generated by the five J matrix sections and six permitted radical translations (seven generators suffice). The scalar_embedding.js checks 57344 generator edges and finds inconsistent relations for a modulus32 primitive. A short exact certificate is more informative: in this projected overgroup the element
$$
x=((7,2,0,1),2,0,0)
$$
commutes with y=(identity,2,0,0), a permitted translation (lambda inverse octic step8). But D_J(x)=1 modulo4, so 8 C4(x,y)=16 while 8 C4(y,x)=0 modulo32. An additive coboundary on commuting elements is symmetric. Hence no such primitive exists on that projected quotient. This does NOT exclude a primitive on the actual Galois group, where lifts of commuting projected elements need not commute. The full elliptic/radical arithmetic quotient and field-specific embedding problem have not been exhausted. The exact remaining scalar task is a global compact-support primitive/evaluation retaining these nonzero mod4 local obstruction data, together with the actual S-unit and transfer matching to A255's y16#. No numeric d/4 inferred. The distinct 119 pairing for full F11 remains necessary.

## Verification and further work

Reproduce the exact JS computations in computations/CP-A51 with node: mixed_transfer.js, local_scalar.js, scalar_embedding.js, native_packet.js, actual_periods.js; adjacent JSON from actual isolated ECMAScript execution. The degree16 polynomial and monogenic discriminant computed in SymPy, tower-order discriminant verified exactly; two bounded C++ searches executed with g++/Boost multiprecision, commands g++ -O3 -std=c++17 ... and arguments80,40 as recorded. No certified S-unit/ray class group, no complete original support or Lean verification.

1. Highest A-042: actual Delta16 pairing, using the new scalar obstruction and genuine K1-specific arithmetic or an alternative explicit mod16 norm/transfer decomposition. The terminal bit follows via A50. Avoid repeated split projected quotients and generic cusp-unit search already excluded here.
2. Coordinate A268–270 with C/E/D; transfer the actual evaluated gauge and both original Frobenius/marked arrows on the native graded packet or state a precise obstruction. Keep true unit phases and derived source return charges.
3. Prove the unrestricted weighted residual beyond A257 on the actual A241/IR9 concentrated pool, with all retained fractions. No new asymptotic incidence theorem in this checkpoint.
4. Retain the independent degree and metric tasks, no central promotion. 

## Publication dependency refresh

Read the latest C42 (`5a48836b1c30a3d3b0001b1ffbb69abd35f29b59`), E30 (`b451b7b81582e9791f10f3729f857fc4219301ca`), H09 (`b0d882f9983c6e85de3d6c385201dbcea724b37f`) checkpoints and S11 handoff (`31e92007c186fffef129c61de10f6b0a98a05561`) before publication. AP200–201/RA208 and S11 independently obtain overlapping compensated native packet and invariant-cost formulas; credit these parallel developments. A268's explicit group-scheme Cartier phase and A270's actual pairwise Tate flag-map classification concern the finite coefficient itself. A269's full single-channel moving unit-root averaging is consistent with AP200 §5's full root/deck action; it does not identify fixed and moving restricted invariants after forgetting deck descent. Preserve AP201's positive invariant Tor even at coinciding ordinary invariant orders, AP202's nonfaithfulness of coherent evaluation, RA209's exact raw inverse-graph conormal obstruction and RA210's full-phase balanced costs. S11's diagram repair is conditional on the actual maps and marks. H09 supplies pure Hodge contractions and a sharp cost for its selected retractions, not the original higher marked maps. None supplies the missing numerical bit or a cost-free identification of the original supported coefficient. This is a scoped checkpoint/hand-off refresh, not an independent replay of their new checkers.
