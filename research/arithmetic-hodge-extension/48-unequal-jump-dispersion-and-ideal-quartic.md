# AHE65 — Unequal-jump dispersion and the actual ideal-norm quartic branch

CP-H16 / H-013. H15 start 04d322a9050a29242a42fa4ef811bb0b4ca52664; main CP-093 9603129d23deab9d32995ed745fe58d7094222dd. On the actual fixed-field low-dyadic charts AHE34–35, AHE47/49/52–55/59 and CP092-R's fixed-field ideal rounding. This advances the variable-jump part of H-013 without assuming polynomial radical growth. It does not replace the original Hodge size by a free rational approximant or assert that the exceptional quartic branch occurs infinitely often.

## 1. Subfield-aware dispersion rather than a minimum prime exponent

Keep one actual stable reference field K, d=[K:Q], odd radical R, depth kappa=1,2,3, raw metric factor tau=A_raw/pi, Hodge center -alpha, and permitted jumps theta_v at the odd multiplicative places. Set c_{i,v}=ceil(i theta_v). Use the actual AHE55 moduli
\[
 J_i=\prod_{p|R}p^{\max_{v|p}\lceil c_{i,v}/e_v\rceil},\qquad
 Q_i=\prod_{\substack{p|R\\p\ {\rm unramified\ in}\ K}}p^{\min_{v|p}c_{i,v}},
\]
and the actual coefficient ideal and its normalized norm
\[
 \mathfrak a_i=\prod_{v|R}\mathfrak p_v^{c_{i,v}},
 \qquad A_i=(N\mathfrak a_i)^{1/d}.
\]
In particular Q_i<=A_i<=J_i, and successive ratios for all three quantities are between 1 and R. The variable-jump distinction between minimum and maximum is binding.

Suppose the first nonrational raw elementary coefficient of an actual primitive symmetric section is at index i, and denote it by a. It is an algebraic integer. For each unramified rational p|R, translation to the rational nodal residue subtracts a rational integer from a, up to sign, and gives at each v|p valuation at least c_{i,v}. This is exactly the lower-coefficient translation calculation of AHE49.3; its lower coefficients are rational integers and the actual ceiling increments are at most one.

Let L=Q(a), d_L=[L:Q]>=2. Fix embeddings into the p-adic algebraic closure. For an embedding eta of L set
\[
 b_{p,\eta}(L)=\max_{\sigma:K\to\overline{\mathbf Q}_p,\ \sigma|_L=\eta}c_{i,v(\sigma)}.
\]
Every such extension exists and the value of eta(a) is unchanged by the extension. Therefore its valuation relative to the common rational residue is at least this **maximum**. For 1<=l<=i let n_{p,l}(L) count eta with b_{p,eta}>=l. The nonzero discriminant of the actual minimal polynomial of a satisfies
\[
 {v_p(\operatorname{disc}F_a)\over d_L(d_L-1)}
 \ge g_{p,i}(L):=\sum_{l=1}^i
        {n_{p,l}(L)(n_{p,l}(L)-1)\over d_L(d_L-1)} .
\]
Indeed each pair of distinct conjugates has difference valuation at least the minimum of its two effective bounds; sum the indicators that both bounds are >=l. At other primes the integral polynomial discriminant has nonnegative valuation. The AM--GM argument on squared conjugate differences from AHE30 gives normalized RMS distance of a from *any real scalar* at least half the product of these prime powers.

There are finitely many intermediate number fields L in a fixed K (embed in its finite normal closure). Define the intrinsic dispersion bound
\[
 \mathcal Q_i=\min_{\mathbf Q\subsetneq L\subseteq K}
       \prod_{\substack{p|R\\p\ {\rm unramified\ in}\ K}}p^{g_{p,i}(L)} .
\]
No selection of a different subfield at every prime is used in this definition. The proof gives the actual first-nonrational-coefficient estimate
\[
 E_k\ge {\tau^i\mathcal Q_i\over2\sqrt{\binom{k}{i}}}.
 \tag{65.1}
\]
The remaining terms in the i-th orthogonal coefficient are a single real scalar, since all earlier raw coefficients are rational. This explains the direct application of the dispersion estimate to the true symmetric quotient metric. We have Q_i<=mathcal Q_i<=J_i; successive ratios of mathcal Q_i are at most R, because each embedding bound increases by 0 or 1 when i increases. This follows for the minima by choosing a minimizing subfield, and monotonicity follows for every subfield separately. Thus when tau R<=1, the actual small-quartic threshold of AHE55 can be enlarged to a fixed sufficiently small multiple of tau^3 mathcal Q_3. The rational centered lower-coefficient estimates still apply since mathcal Q_i<=J_i. This is not a substitution of J_3 for the old Q_3.

The improvement can be strict on actual curves. Use AHE62's depth-three reference field K, defined by P(rho)=0, U^6=C(rho). At the prime p=21481, P has four distinct roots 10595,7974,2652,288 modulo p. The C-values at these roots are respectively 6502,21101,3694,8737, with respective sixth roots 775,4720,6,2446. The exact certificates are in the checker; p=1 mod6 and p does not divide the reference discriminants. Hensel lifting gives all solutions of the two monic equations in Q_p, so p splits completely in K (whether or not the defining polynomials are globally irreducible). Take signed a=-1,b=-8p,c=a+b, an actual primitive depth-three Frey curve in the same class. At this multiplicative prime prescribe jump 1/5 at just one place and 4/5 at all others. For i=3, the exponents are 1 and 3. If L is proper, every L-embedding has at least two extensions, so its effective bound is 3. If L=K, the normalized pair bound is \(1+2(d-2)/d\). Since d>=4 by the actual reference flex's dyadic valuation of denominator four, this is strictly larger than the minimum exponent 1. Consequently this genuine mixed profile is detected by mathcal Q_i rather than Q_i. No critical-deficit assertion is made for this one illustrative curve.

## 2. Actual ideal-norm rounding and the whole exceptional branch

The actual relative raw coefficient lattice of index i in a primitive section frame has odd ideal a_i and dyadic factor b_2^i, where b_2 is the fixed ideal with local exponent e_v(kappa+2)/3 at v|2. This is the actual good-coordinate scale, not a freely chosen power of 2. Its normalized norm is \(2^{i\lambda}A_i\), lambda=(kappa+2)/3.

We use the following elementary fixed-field fact from CP092-R: an arbitrary nonzero fractional ideal J has a Minkowski lattice basis of house O_K((NJ)^{1/d}), and hence a covering radius of that order. Indeed choose finitely many ideal-class representatives with fixed bases; write J=gamma times a representative; balance all absolute values of gamma by a unit using the full unit logarithm lattice in the zero-sum hyperplane. This is a fixed-field constant, not a uniform-in-field estimate. Applying this to the actual coefficient ideals in the triangular rounding proof of AHE53 gives the stronger variable-jump bound
\[
 0\le S_k^2-k(S^{[k]})^2
 \le C_K^2\sum_{i=2}^k
     {(2^\lambda\tau)^{2i}A_i^2\over \binom{k}{i}}.       \tag{65.2}
\]
Choose the actual best first coefficient and successively round each higher coefficient in its actual lattice in the compatible Minkowski real space. The previous coefficients and the true Hodge shear only change the center, not the covering radius. The physical coefficient metric is precisely the binomial quotient metric. This uses the genuine degree-zero symmetric lattice; it does not drop the separate coherent specialization torsion. For a common jump on a fixed field the scales recover the earlier bounds up to fixed constants in each fixed degree. For arbitrary varying jumps, the geometric-mean norm A_i can be much smaller than the rational maximum J_i.

For quartic degree, retain the exact binomial branch of AHE55:
\[
 F(X)=(X-\mu)^4+C,\quad
 \mu\in\mathcal M,\qquad
 C\in\mathfrak a_4,\quad C+(r+\mu)^4\in u^8 O_{K,v}\ (v|2).
\]
Here M is AHE55's odd-node and dyadic integer progression; the constant coset is nonempty and avoids rational constants by the actual dyadic obstruction. In particular C is nonzero. Put \(D_0=\tau\min_{\mu\in\mathcal M}|\mu+\alpha|\) and let B_4 be the true minimum restricted to this branch. The exact norm at any such coefficient, with delta=tau(mu+alpha), is
\[
 E^2=4\delta^2+6\delta^4+4\delta^6+
       \tau^8\|C+(\mu+\alpha)^4\|_{\rm RMS}^2.
\]
Since C is a nonzero element of a_4, the scalar norm product formula and AM--GM give \(\|C\|_{\rm RMS}\ge A_4\). Hence \(E\ge2|\delta|\) and \(E\ge\tau^4 A_4-|\delta|^4\). If E<=1 then \(E+E^4/16\ge\tau^4 A_4\), so \(E\ge(16/17)\tau^4 A_4\). For E>1 the same weaker bound follows from tau R<=1. For the upper bound choose the actual nearest mean (spacing \(2^{\lceil\kappa/2\rceil}R\)) and round its constant to the real center \(-(\mu+\alpha)^4\) in the actual affine ideal coset with difference ideal a_4 b_2^4. The fixed-field covering bound and \(D_0\le2\tau R\) now prove
\[
 \boxed{B_4\asymp_K\max(D_0,\tau^4 A_4).}                 \tag{65.3}
\]
This holds for **all** permitted unequal jumps, without compatibility above the same rational prime. It uses no lower estimate for real approximation of the mean and does not assume the true quartic minimum lies in this branch.

Let \(L_3=\tau^3\mathcal Q_3\) and fix the small threshold constant in the strengthened AHE55 assertion. We have S_4<=B_4, and equality if either minimum is below that threshold. In particular
\[
 S_4\gg_K\min\{L_3,\max(D_0,\tau^4 A_4)\}.
\]
Along a sequence with tau R tending to zero, \(S_4=o(L_3)\) if and only if both \(D_0=o(L_3)\) and \(\tau^4 A_4=o(L_3)\); there the exact branch (65.3) applies. This is an independent scale description of the entire ultra-small regime with the actual ideal norm, even when J_4/Q_4 grows without bound. No infinite occurrence is claimed.

## 3. Conditional exact field cost for genuinely unequal jumps

Suppose the actual ultra-small regime just described holds along a sequence, and
\[
 |\,\mu+\alpha\,|^4/A_4\le B
 \tag{65.4}
\]
for the nearest mean and one fixed B. The minimizing mean is unique for all sufficiently late members: its physical distance is o(L_3)<=o((tau R)^3) whereas its grid spacing is at least tau R. For that mean every exact minimizing C minimizes the last RMS norm on its actual constant coset. By the covering bound its norm is O_{K,B}(A_4).

Write \(\mathfrak a_4=\gamma\mathfrak b\) using one of finitely many fixed integral ideal-class representatives b and a balanced generator gamma. Then \(|\sigma\gamma|\asymp_K A_4\) for every embedding. Thus \(\nu=C/\gamma\) belongs to b and has bounded house, so ranges over a finite set of nonzero elements (including all minimizers, even ties). This does **not** assert the same normalized shortest-element list as AHE55: the balanced embedding weights can vary. It gives the needed finite set without compatible rational exponents.

Exclude the fixed dyadic primes, the primes in the class representatives and the divisors of the finitely many nu's. At every remaining place v, \(v(C)=c_{4,v}\) at odd bad places and zero at good places. For any extracted root xi^4=-C, its tame local ramification index at an odd bad place is exactly \(4/\gcd(4,c_{4,v})\): the valuation forces divisibility by that number, and an unramified extension contains a fourth root of the unit part (Hensel); the remaining uniformizer power needs only this tame ramification. At unexcluded good places it is unramified. At every fixed excluded prime the valuation of C is bounded because the ideal exponents of a_4 are bounded by four, the class representatives are fixed, and nu lies in the finite set. The actual field different there is bounded using the nonzero quartic polynomial discriminant (an integral minimal factor's discriminant divides it), including at two.

Consequently for every actual extracted root field F/K in this exact-minimizer regime the relative discriminant cost is
\[
 \boxed{\log\operatorname{rd}(F)-\log\operatorname{rd}(K)
 =\frac1d\sum_{v|R}
        \left(1-\frac{\gcd(4,c_{4,v})}{4}\right)\log Nv
        +O_{K,B}(1).}                                     \tag{65.5}
\]
The sum is over actual places, not rational prime groups. All local completions of the extracted field over a given unexcluded place have the same ramification index, and their local degrees sum to the relative degree, so the normalized formula holds whether or not the global quartic is irreducible. An odd c_4 at any unexcluded place forces degree four. Condition (65.4) holds if D_0=O(tau^4 A_4), since A_4<=R^4 and tau R tends to zero. It also holds with target tending to zero in the ultra-small regime when mathcal Q_3<=R^2, since \(|\mu+\alpha|^4/A_4=o(\tau^8\mathcal Q_3^4/A_4)=o((\tau R)^8)\). This includes profiles with all c_{3,v}<=2, not just common half-weight. At all c_{4,v}=2 it recovers the exact charge nbar/2+O_K(1). The actual root section after extension still uses the recomputed reduced conductor and actual good-coordinate scale of AHE47.

All results concern the actual tensor minima with original metrics and arithmetic ideal costs. They sharpen AHE55/59 and AHE53 without claiming cheap fields from optimality alone. The independent lower exponent for the original S still requires polynomial radical growth (AHE35/38) or a different genuine mechanism; this note supplies no such uniform theorem. The exact checker verifies the split-prime certificate, rational/profile inequalities on finite embedding partitions, and elementary coefficient norm/valuation identities. The infinite ideal and discriminant statements are proved above, not inferred from the diagnostics.
