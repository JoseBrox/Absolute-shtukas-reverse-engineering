# AHE55 — Exact small-quartic reduction and the fourth-coefficient ramification test

CP-H13 / H-011. H12 start 7fed37e986e30eb11aee791caeee8608ff78bc8f; Main CP-091 abbd96f757aee1642c4050acd9508500ab3764ea. Inputs the actual low-dyadic good charts AHE34, full norm/dispersion AHE35/38/49, native symmetric coefficients and metric AHE41/45/47, and AHE52–53. No independent conductor-growth theorem or conditional Vojta premise. New proofs, independent review pending.

## 1. Distinguish the two primewise exponents

Fix one of the ten actual stable reference fields K and its reference class at two, with depth kappa=1,2,3. Write R=rad_odd(abc), tau=A_raw/pi, alpha=alpha_raw. The actual original size obeys S comparable to tau R with fixed-field constants (AHE35). At odd bad v put c_(i,v)=ceil(i theta_v), for an arbitrary permitted jump. In addition to AHE52's rational coefficient modulus

\[
 J_i=\prod_{p|R}p^{\max_{v|p}\lceil c_{i,v}/e_v\rceil},
\]
define the nonrational dispersion modulus
\[
 Q_i=\prod_{\substack{p|R\\p\ {\rm unramified\ in}\ K}}
        p^{\min_{v|p}c_{i,v}} .
\]
Then Q_i divides J_i, and successive ratios for both lists divide R. The maxima in J_i are necessary for rational coefficients; the minima in Q_i are the divisibilities by p-power multiples of O_K that hold for arbitrary coefficients.

**Qualification to AHE53 §1:** the small-quartic assertion about the first three rational coefficients is proved for threshold a sufficiently small multiple of tau^3 Q_3. Replacing Q_3 by J_3 in that argument is justified up to a fixed factor if the exponents agree above each unramified rational prime (in particular for one common jump). With arbitrary independently chosen jumps above split primes, the difference between minimum and maximum is not confined to the finitely many ramified rational primes. We correct the relevant paragraph of AHE53. The triangular covering estimate (53.1) itself uses J_i correctly and is unchanged. No counterexample to its upper bound is asserted.

## 2. The exact exceptional regime

Assume tau R <= 1. Let F be the polynomial of total raw coefficients of an actual primitive native quartic tensor over K, and E its true RMS symmetric defect. There is a fixed positive c such that
\[
 E<c\,\tau^3Q_3
 \quad\Longrightarrow\quad F(X)=(X-\mu)^4+C,
 \qquad \mu\in\mathbf Z,\ C\in O_K\setminus\mathbf Q.
 \tag{55.1}
\]
Indeed, if the first nonrational elementary coefficient has index i<=3, (49.3) bounds E below by a constant times tau^i Q_i, which is at least tau^3 Q_3. Thus the first three are rational integers. Center by the rational mean mu=t/4, t the sum of the four roots. The second and third centered coefficients are rational, with denominators dividing 4^i. The actual odd node translations used in AHE52 show that their valuations at p|R are at least the exponent of J_i, even when the fourth coefficient is nonrational: translation of the first i coefficients uses only those first i coefficients. In true orthogonal Hodge units the centered coefficients of index two and three are fixed polynomials in the first three orthogonal coefficients, with no constant term. For E<=1 their absolute physical values are bounded by a fixed constant times E. A nonzero centered rational coefficient at either index therefore gives E>=c' tau^i J_i>=c' tau^3 Q_3. Both centered coefficients must vanish. The vanishing quadratic implies 4|t, hence mu integral, as in AHE52. If C were rational the centered polynomial would be forbidden by (52.1). This proves (55.1).

There is an exact CRT characterization of the actual binomial branch in (55.1). Let r,u be the actual reference coordinate change from AHE34, and lambda=(kappa+2)/3. The possible means are precisely the rational arithmetic progression
\[
 \mathcal M=\{\mu\in\mathbf Z:\
 \mu\equiv r_p\bmod p\ (p|R),\
 2^{\lceil\kappa/2\rceil}\mid\mu\},
 \tag{55.2}
\]
where r_p is the actual raw node residue. For each such mean the possible C form the nonempty affine lattice
\[
 \mathscr C_\mu=\{C\in O_K:\
 C\in\mathfrak p_v^{c_{4,v}}\ (v\mid R),\
 C+(r+\mu)^4\in u^8O_{K,v}\ (v\mid2)\}.
 \tag{55.3}
\]
At good odd places no other condition is needed. To verify these statements, at odd p use the first coefficient 4mu and then translate to the actual primitive local coefficient; since mu is in the rational node residue class, all binomial terms already have the required local divisibility (index i at least i, and ceil(i theta_v)<=i). The fourth coefficient condition is exactly the homogeneous condition on C. At two, translating X=Y-r, the first three coefficients are binom(4,i)(-r-mu)^i. They must have valuations at least i lambda. The square coefficient forces v_2(mu)>=ceil(kappa/2), since v_2(r)=kappa/2, and this condition suffices for all three: for kappa=1,2,3 use the lower valuation of r+mu respectively 1/2,1,3/2. The fourth condition is precisely (55.3) with v_2(u^8)=4 lambda. The actual good-model scale is retained. The congruences are solvable by CRT, because r is dyadically integral. This is a local coefficient test in actual good and multiplicative frames and hence gives actual integral primitive symmetric sections, not merely roots in an uncharged enlargement.

All C in (55.3) are nonrational. For the ten reference classes the checker computes the maximal possible rational cancellation depth of (r+mu)^4 by an integral rational constant: respectively 7/2,21/4,13/2 at depths 1,2,3, below 4 lambda. These values also follow from AHE52's fractional-valuation calculations: in odd kappa the difference from the rational leading term (ab)^2+mu^4 has valuation 2+3kappa/2, and for kappa=2 the translated polynomial gives the noninteger depth 21/4. The local test is therefore consistent with the previously proved centered obstruction, not a proof by sampling.

## 3. Exact norm and sharp remaining arithmetic

Define the real trace distance
\[
 D_0=\tau\min_{\mu\in\mathcal M}|\mu+\alpha|.
\]
For a given mu and C in (55.3) set d= tau(mu+alpha). In actual orthogonal units the monic polynomial is (Y-d)^4+tau^4 C. Since F's first three coefficients are rational, the true symmetric error is exactly
\[
 E^2=4d^2+6d^4+4d^6+
          \tau^8\|C+(\mu+\alpha)^4\|_{\rm RMS}^2. \tag{55.4}
\]
Here the final norm uses the normalized archimedean Minkowski metric of K; binomial factors of the symmetric quotient give the first three terms. No roots are extracted to compute it.

Let B_4 be the minimum over (55.2–3). Every C is divisible by Q_4 in O_K, and C/Q_4 is a nonrational algebraic integer. AHE30.2 with empty prime support gives distance at least 1/2 from every real scalar. The difference ideal in (55.3) contains 2^8 J_4 O_K. Use the short-house basis of AHE38, whose rounding radius is at most [K:Q] rd(K)/2, to choose a representative approximating the target real scalar. Choosing the nearest admissible mean gives the two-sided bound
\[
 \boxed{
 4D_0^2+\tfrac14\tau^8Q_4^2\le B_4^2\le
 4D_0^2+6D_0^4+4D_0^6+
       (2^7[K:\mathbf Q]\operatorname{rd}(K)\tau^4J_4)^2.}
 \tag{55.5}
\]
The actual primitive tensor minimum S_4 equals B_4 whenever S_4 is below the threshold of (55.1). Conversely if B_4 is below that threshold, so is S_4, and equality follows. In particular with common exponents over each unramified rational prime, J_i/Q_i is bounded on fixed K. Along any sequence with tau R tending to zero,
\[
 S_4=o(\tau^3Q_3)\quad\Longleftrightarrow\quad
 D_0=o(\tau^3Q_3).
\]
In this regime, \(S_4\asymp_K\max(D_0,\tau^4 Q_4)\). Indeed D_0 is at most a constant times tau R, and tau^4 Q_4/(tau^3 Q_3)<=tau R. This characterizes the entire ultra-small regime without assuming a rational minimizing quartic. It leaves the precise rational mean approximation open; no sequence attaining it infinitely often is claimed. In particular it is not a new strict-exponent estimate on S.

## 4. Conditional theorem about actual exact minimizers in this regime

On the fixed field/class, still suppose the exponents above each unramified rational prime agree and tau R tends to zero. Under the ultra-small condition just characterized, every minimizing quartic has the unique nearest mean mu in (55.2), for all sufficiently late members: its physical distance is at most S_4/2=o((tau R)^3), whereas the mean spacing is 2^ceil(kappa/2) tau R. Its fourth coefficient minimizes the last norm in (55.4) on the actual coset.

The normalized cosets \(\mathscr C_\mu/Q_4\subset O_K\) range over a finite list, depending only on the fixed reference field/class. At unramified odd primes all the conditions disappear after division by Q_4. At ramified odd primes only finitely many bounded valuations remain. At two the coset is specified by mu modulo 8 and Q_4 modulo 2^7 (an odd unit), since shifting an admissible mu by 8 changes (r+mu)^4 by an element of valuation at least 4 lambda, and ceil(4 lambda)<=7. These assertions are on the actual reference DVRs. Every nonempty normalized coset avoids Q, by (55.3) and (52.1). Consequently its minimum norm c_nu is positive, attained on a finite set. The gap to the next distinct norm is positive uniformly over this finite list.

If in addition
\[
 w=(\mu+\alpha)^4/Q_4\longrightarrow0,
\]
every exact minimizing C/Q_4 is among those finitely many shortest elements for all sufficiently late members. This follows by the strict gap and triangle inequality. In particular (55.4) equals \(4D_0^2+6D_0^4+4D_0^6+(\tau^4Q_4)^2(c_\nu^2+O_K(w))\). The extra condition holds if D_0=O(tau^4 Q_4); it also holds throughout the ultra-small regime for a uniform jump with 4ceil(3 theta)-ceil(4 theta)<=8, because then \(w=O(\tau^8 Q_3^4/Q_4)=O((\tau R)^8)\). This includes the half-weight. The possible normalized constants are a fixed finite set of nonzero algebraic integers.

It follows that, outside a fixed finite set of rational primes (including the ramified primes and the norm divisors of those shortest elements), v(C)=c_(4,v) at every conductor place. Every root of the actual minimizing polynomial over K has shift from mu with valuation c_(4,v)/4, by its single Newton segment. Thus local ramification is divisible by \(4/\gcd(4,c_{4,v})\). If c_(4,v) is odd at any such prime the polynomial is irreducible of degree four there and over K. At half-weight every such conductor prime has c_4=2, so no local factor there is unramified. For any extracted actual root field F/K the relative different gives
\[
 \log\operatorname{rd}(F)-\log\operatorname{rd}(K)
 \ge \tfrac12\bar n-O_K(1)
\]
in that half-weight regime. More generally the normalized sum of \((1-\gcd(4,c_{4,v})/4)\log Nv\) over the indicated places is a lower bound, by the local different exponent e-1. This is a conditional structural theorem about **every exact minimizer** in the stated regime, not the near-minimal perturbation of AHE50. We have not proved that the ultra-small regime is realized along an infinite sequence or that it must occur in a fixed-field critical deficit family.

The low-dyadic original size remains comparable to tau R. No new polynomial radical growth, Pell power-part bound or general quasi-period separation follows from the trace reduction. The original higher supported marks are not represented by these coefficients.
