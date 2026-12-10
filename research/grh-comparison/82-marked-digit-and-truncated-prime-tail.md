# CP-070 — A single-place test for the last marked digit and deeper prime-tail control (CB95–96)

Base CP-069 bfe1ce221cf81bbbf6f6f9b85a89849e10cdf73b. The arithmetic results are on the actual fixed CB72/A210–211 fiber, not a rank assertion on general elliptic curves. The analytic estimate is on the calibrated families of CB87/90/92/94. Neither is the independent arithmetic determinant lower bound.

## CB95a. The remaining digit is one actual local Frobenius bit of a primal globalization

Retain S={2,3,5,7,17,43,infinity}, E_(96/215), T=Sym^4 T_2 E(1), L=T^D, F_n=H^1(G_S,L/2^n). Use the actual A180/CB76 normalized integral local marks eta,H',Z'. Write w=H'-eta as an integral local primal class at 2; let c_i be the four A175 norm residual coordinates modulo global torsion, as in CB93. By CB80, w pairs to zero modulo eight with all F_5. The canonical bit theta(c_3) is the value of its pairing with any F_6 lift of the third residual, divided by eight modulo two. The lift exists by CB93; the value is independent of it by A211. We do not assume the value.

There exists a single global primal class
\[
 b\in H^1(G_S,T/64)
\]
with these prescribed actual localizations:
* at 2, the reduction of the integral class 4w;
* at 3,5,43, the included image 32 q_p of some local binary classes q_p in H^1(Q_p,T/2);
* at all other original places, zero (including the real place with the usual modified pairing).

In particular no new auxiliary prime is required for this finite problem. Then
\[
 \boxed{\quad\theta(c_3)=(q_3(F))_1\quad}
\]
where q_3 is written in the toric-first local primal monomial coordinates of A210 and F is the normalized tame Frobenius fixing compatible roots of the half-nome at 3. The index 1 counts the exponent of the top variable, with indices 0 through 4. Every such globalization gives the same bit. This is a more economical primal alternative to constructing a genuine primitive global F_6 dual cocycle. It reduces the missing marked evaluation to one local coordinate of an explicitly posed finite arithmetic problem.

Proof of existence. The known residual image I_6 has dimension eight, with basis in the odd dual pair squareclasses
\[
 (-1,1),(1,-1),(25585,1),(1,1290),(1290,25585),
 (-34,-1190),(1,-714),(-510,1).
\]
Its restriction to the three indicated odd places is injective. For a squareclass a at odd p write its two coordinates as v_p(a) modulo two and the quadratic character bit of its unit part. Encode the first squareclass's bits in positions 0,1 and the second's in positions 2,3, concatenating the three places 3,5,43 in that order. The eight column masks are
\[
 514,\ 2056,\ 304,\ 3268,\ 2033,\ 194,\ 12,\ 49 .
\]
Binary elimination gives rank eight; see the independent checker. This is the restriction on the actual I_6, not an unrestricted mod-two local dimension count.

Let A_6 be the image of global primal localization at modulus 64. By finite Poitou–Tate, its annihilator under the sum of perfect local Tate pairings is the image of global dual localization. Let C be the subgroup of the product of local primal groups consisting of included binary classes at 3,5,43 and zero elsewhere. Its annihilator on the local dual side is the kernel of mod-two reduction at those three places, by compatibility of inclusion with reduction and perfect binary duality. Thus the annihilator of A_6+C consists of global localized dual classes whose residual at those primes is zero. By the rank computation their global residual is zero. Every such dual class is included from F_5 by the coefficient exact sequence (no assertion of injectivity of inclusion on cohomology). Its pairing with the tuple supported only at 2 with value 4w is 8 times the pairing of the predecessor with w modulo eight, hence zero modulo 64. Finite duality implies that tuple belongs to A_6+C. This proves existence with the specified localization, absorbing the minus sign in the chosen binary corrections.

Now choose a global y_6 with residual c_3=(1,-714). Pair with b by reciprocity. At 2 the invariant is 4 times the w evaluation, or 32 theta(c_3) modulo 64. At the other selected primes it is 32 times the local binary pairing. The squareclass -714 is trivial at both 5 and 43 (unit residues 1 and 17, respectively, and valuation zero), so only 3 remains. At 3 it has valuation one and unit residue -238=2 mod3. The actual half-nome is t=6/215 times a principal unit, with t/3 of residue 1. Thus its normalized inertia and Frobenius bits are both one. The marked-to-toric-first basis change is the swap; e_3 becomes the local dual e_1. The Hilbert pairing in this coordinate is F(q)+I(q)+((3-1)/2)I(q)=F(q) modulo two, giving the formula. Inclusion ambiguities in the q_p cannot change the evaluated bit because the actual c_3 lifts to F_6. This argument uses the actual original marks and all local cup restrictions.

The explicit global b has **not** been constructed. Its existence from duality is not a computation of its Frobenius bit. A construction can impose these local conditions and carry the indicated correction data instead of reconstructing a basis of all primitive F_6 lifts. If the bit is one, the exact two-zero Z-ideal is zero by CB93; if zero, the higher evaluation tests are still required. No claim about the eventual exact equality of an unspecified 2-adic number to zero is inferred.

## CB95b. Two finite-quotient obstructions to computing the digit by rational radicals

First consider the elliptic division field enlarged by any collection of rational 2-power Kummer radicals (arbitrarily many and at arbitrarily high precision). On the actual fixed fiber, **no primitive mod-two residual outside the five torsion residuals can lift to L/64 through such an extension**. This explains why extending the finite elliptic/rational-Kummer overgroup of A210 to a larger modulus alone cannot produce the desired dual cocycle.

Indeed let G be the actual full elliptic image of CB77, and H the kernel of the elliptic representation in G_S. The radical translations over the full division field form a submodule of products of Z_2(1), or their finite quotients, with scalar cyclotomic conjugation. A cocycle factoring through that enlarged field restricts on H to a homomorphism, since H acts trivially on L/64. Every image value lies in (L/64(-1))^G by the scalar conjugation property. This invariant group has exponent at most four. To see it, check mod eight with the CB77 generators diag(-1,1), I+2E_12, I+2E_21, diag(5,1). The twisted-dual invariance equations are det(g) Sym^4(g)^t v=v. The first generator forces v_0,v_2,v_4 divisible by four; the two unipotents, in their degree-two monomial equations, force v_1,v_3 even. Conversely these conditions suffice mod eight, by the binomial expansion and the diagonal generator. Thus there is no primitive invariant at precision eight. Reduction/inclusion shows that an invariant of order at least eight at a higher modulus is impossible (its order-eight multiple would be a primitive invariant at modulus eight). The exact invariant counts mod 2,4,8 are 32,128,128; the numbers of primitive invariant vectors are 31,96,0, verified independently. Every restricted value at modulus 64 is consequently divisible by sixteen, so restriction modulo sixteen vanishes. CB77's division-field obstruction says that every mod-sixteen lift of a residual outside integral torsion has nonzero restriction to H. This proves the claimed exclusion. The argument applies to the actual radical field as a quotient, not just to one finite overgroup. It does not exclude adding non-rational radicals or more general nonabelian embedding data. The existing primal A210 construction is not contradicted: its coefficient action and translation invariance are different.

Second, an actual local signed moment cannot be lifted by the elementary affine radical quotient alone. At 2 use the actual half-nome t=1002 mod1024 and t/2=5^v with v=85 mod128 (A205), in the top-first monomial basis x^4,x^3y,...,y^4 with Tate twist. Use A113's normalized positive odd and negative odd sums, X^*=A_+^*-A_-^*. At modulus eight all pure fourth powers are unchanged by adding twice a vector. Hence the coefficient of an odd root label descends to x^4 or (x+y)^4, and the trace reduces by the actual norm/projection formula to the product of 1-minus-root units. Only odd indices 1 and 3 need be retained: for odd l>=5 the principal units 1±t^l are eighth powers over Q_2 by the unit logarithm. Thus in H^1(Q_2,T/8)
\[
 X^*=x^4\kappa_8(A)-(x+y)^4\kappa_8(B),\qquad
 A=(1-t)(1-t^3),\quad B=(1+t)(1+t^3).
\]
The two unit classes modulo eighth powers are -1 and -5^3, since t=10 mod32 gives A=31 and B=3 mod32. The formula is a reduction of the actual integral moment; it does not assert that the moment is an integral pure-line Kummer class at higher precision.

Use A146's actual affine radical image of (chi,c_2,c_5). In this quotient a=(-1,0,0) is an involution. Its action on the top-first T basis is diag((-1)^(j+1)). The displayed representative of X^* at a has vector (0,4,6,4,1) modulo eight. Any cochain lift modulo sixteen has odd-index coordinates 4 modulo eight; the equation for the involution a^2=1 would require twice those coordinates to vanish modulo sixteen, which is false. Changing the representative by a coboundary does not help, since the coboundary at a on these two fixed coordinates is identically zero; equivalently the mod-eight coboundary lifts to a mod-sixteen coboundary. This rules out a lift of the given moment class through the affine quotient at modulus sixteen. It also rules out a lift of X^*-R there, where R is the integral A140 reference cocycle with R(a)=0. The actual Galois group is not asserted to contain this involution; its higher radical data are essential. In particular do not turn this quotient obstruction into nonexistence of an actual local or global lift.

These two exclusions identify specific missing input to the CB95a computation. They do not evaluate theta(c_3) or either of b,d in the rank-two scalar formula of CB93. The seven-step image test remains available for higher precision once actual cochains are constructed.

## CB96. A truncated-layer sieve beyond the full-contact cutoff

We extend CB94 in a different direction: use the same calibrated exponent and simultaneously control **truncated** contact mass much farther out, rather than demanding absence of every prime form. This gives a new range at high depths/orders on the same weights, not a claimed unrestricted repeated-prime estimate.

Retain the actual precursor a_0<c_0 with h_0=log c_0<=8z^2, z=kappa H^(1/5)/(log H)^2, and CB82's s and odd residue class for w modulo Q=2^(A+3). Choose w prime in the calibrated interval ((1-1/log H)X,X], X=H/(2^s h_0), and set u=2^s w, h=u h_0. Use the same candidate count and uniform two-form Selberg upper bound proved in CB92: for N positions in the prescribed progression, N asymptotic to X/(Q log H), there are >=c N/log H candidate primes; the count with w and b w+1 prime is
\[
 \ll N\,\mathfrak S(b)/(\log N)^2 + N^{4/5},
 \qquad
 \sum_{t\le B}\mathfrak S(t)\ll B,\quad \mathfrak S(2^j t)=\mathfrak S(t).
\]
The constants are uniform in b; log N is comparable to log H. In CB94 choose its two allocation constants sufficiently small that at least half the lower-bound candidate count survives the exclusions. Keep that surviving set throughout. Both prescribed calibrations can still be chosen separately.

Fix any constant gamma with 3/5<=gamma<8/5, put rho=log log H, J=ceil(log_2 rho), Y=H^gamma. At a candidate w count all primes p<=Y of the form 1+2^j t w in the final J factors, max(0,s-J+1)<=j<=s (not just those that actually divide the powered difference). Since w>(1-1/log H)X, the possible t for factor j are at most Y/(2^j(1-1/log H)X). Their total number across factors is at most
\[
 T_{\rm sum}\ll Y\,2^J/(2^s X)=Y h_0\rho/H
\]
(the count is zero for a cutoff below one). Sum the preceding sieve bound over these t,j using the bounded mean of the singular correction. The total incidence over all candidate w is
\[
 \ll T_{\rm sum}(N/(\log N)^2+N^{4/5}).
\]
The same upper bound holds on the survivors of CB94. Dividing by their lower-bound count, some surviving w has at most O(T_sum/log H) such prime incidences. The error is absorbed since N^(-1/5)(log H)^2 tends to zero; uniformity in b was essential, and no new assertion of a prime-pair asymptotic is needed.

For this w set
\[
 D_0(H)=\left\lfloor H^{8/5-\gamma}(\log H)^4/(\log\log H)^2\right\rfloor .
\]
The mass from the last J factors at p<=Y, truncated at D_0, is at most D_0 log Y times their count, thus
\[
 \ll D_0 Y h_0\rho/H=O(H/\rho)
\]
by h_0<=8 kappa^2 H^(2/5)/log^4 H. All earlier dyadic factors have full mass O(H/2^J) by CB90. Orders not containing w have negligible full mass by A209; the entire LTE charge from v_p(u) is at most log u. All odd p>z dividing abc belong to the powered difference since the endpoints are z-smooth. On these primes the actual contact d'_p equals v_p(abc). The selected h is asymptotic to H from below, and the displayed power-log cutoffs are eventually increasing, so we obtain on the actual family
\[
 \boxed{\quad
 \sum_{z<p\le h^\gamma}\min(d'_p,D_0(h))\log p
     =O(h/\log\log h).
 \quad}
\]
The previous CB92 full-contact uniform range and CB94 factor-wise exclusions also hold on this same chosen family. The actual discounted surplus is still positive of size at least a constant times z/log z, by the unchanged precursor and residue calibration. No effective uniform onset is claimed (retain the original Siegel–Walfisz input).

For example gamma=1 controls the truncated mass up to p<=h through depth h^(3/5)(log h)^4/(log log h)^2; gamma=6/5 controls up to h^(6/5) through depth h^(2/5)(log h)^4/(log log h)^2. In particular the portion at these primes where **either** the actual depth or the unsmoothed cyclotomic order is <=D_0 is sublinear. Indeed min(d'_p,j^0_(p,k))<=min(d'_p,D_0) there, and in general the remaining correction is bounded by (d'_p-D_0)_+ 1_(j^0>D_0). This includes infinite orders without declaring nonvanishing. The estimate is independent of the retained weight k, so applies to the actual common-band mean (not automatically the sum over growing rank). Beyond the previous full-contact cutoff, the still uncontrolled part below h^gamma must therefore have simultaneously exceptionally deep contact and exceptionally high order; above h^gamma the previous concentrated-factor bound remains. These are substantial new range/depth restrictions, not a proof of the high-order repeated-factor mean. No change to AP4, GP or the independent lower-bound gate.

Verification: CP070's residual and affine checker independently verifies the eight restriction columns, the unit products and all 32 possible top binary choices in the local involution equation. Its earlier algebra checker includes the invariant counts and exact finite factor-allocation tests. The asymptotic estimate follows from the written uniform sieve argument and the pinned CB92/A209 inputs; no numeric asymptotic cutoff or actual construction of the globalization b is asserted.
