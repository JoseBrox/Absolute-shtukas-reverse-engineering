# CP-055 / CB47--48 — Isolate the exceptional inverse mass and control finite sets of cyclotomic orders

**Scope:** D/main, F0.5c, all three active channels. CB47 is an arithmetic deduction on the actual local parameter and inverse estimates AP63/AP65--66/AP69, with the modern rational comparison audited in C16--17 and A25 (see CP-055). CB48's primitive-root congruence is a finite cohomological identity independent of higher periods. Its nonvanishing/progression existence part uses the separate ordinary-point comparison AP43/AP49. None of these estimates establishes the independent global degree lower bound or the full original-model filtered comparison.

## CB47. All noncyclotomic exceptional allowances are summable

Retain the actual rank-two marked arithmetic diagram of CB38--39 and the mixed coefficient of AP70. At an active Tate prime p write d=d'_p=v_p(t)>0 (the corrected depth at 2). Use AP65's actual classes X,Z=C+A, with C the signed normalized cyclotomic bottom and A the even positive-order part. As in AP69 the marked kernel is H=X-r_p Z, with v_p(r_p)=d at odd p and d+4 at 2. Denote the actual integral-image zero-valuation lattice by L; put
\[
 s_p=\operatorname{ord}_L H,\qquad
 b_p=\operatorname{ord}_{L^{\rm quot}}\bar Z.
\]
We allow negative orders due to the actual rational normalization. The rank-two assertion of AP65 on the rational specialization inputs ensures that both orders are finite. The same marked relation is used throughout. The factor 1-r_p/2 is a unit, so Z represents the quotient direction of a p-unit homogeneous lift up to a unit, including at the active dyadic prime.

Let j_{p,k} be the order of the **unmodified** cyclotomic moment s_{k+1,p} of AP48 in its own free integral Tate cohomology image. Put j_{p,k}=infinity if that moment vanishes. At 2, j_{2,k}=0 by AP48a/CB24; at every p a finite j_{p,k} is nonnegative. Let c_k be the actual rational multiplier of this unmodified moment in C:
\[
 c_k=-\psi_0\,2^{k-2}/k!,\qquad C=c_k s_{k+1,p}
\]
with its actual bottom inclusion. (Signs of the marked orientation do not affect orders.) Use u, B_{p,k}, C^-_{p,k}, A'_{p,k}, a_p and L^*_{p,k} of AP69. The fixed-degree forward constants at p=2,3 occur only in L^*_{p,k}; they do not depend on k or d. Define
\[
 E=C^-_{p,k}+B_{p,k}+|v_p(u)|,\quad E_0=E+|v_p(c_k)|,
 \qquad
 F_{p,k}=5(E_0+A'_{p,k}+a_p+2+L^*_{p,k}).
\]

**Claim.** On the stated actual local arithmetic inputs, at every active Tate prime,
\[
 \max(0,b_p)\le F_{p,k}+2\min(j_{p,k},d).                 \tag{47.1}
\]
In particular a zero cyclotomic bottom is not treated as an infinite inverse cost here. The cost of this possible case remains proportional to depth.

Proof. From the absolute lattice lifting and coefficient bounds in AP69.3,
\(\operatorname{ord}_L X\ge d-E\) and \(\operatorname{ord}_L A\ge2d-E\).
If C is nonzero its order is at least v_p(c_k)+j_{p,k}, by the integral bottom inclusion; if it is zero omit it in the following minimum. Thus
\(\operatorname{ord}_L Z\ge\min(2d-E,-|v_p(c_k)|)\).
Using v_p(r_p)>=d gives \(s_p\ge d-E_0\) without any nonvanishing assumption on the bottom. The nonbottom minor bound in AP69b, before its depth split, gives
\(b_p\le3d+L^*_{p,k}-s_p\le2d+L^*_{p,k}+E_0\).
This bound is valid also when the bottom is zero: it uses the actual first two or, at the ternary shallow exception, three graded coordinates, not C. If C is nonzero put \(\nu_0=v_p(c_k)+j_{p,k}\) in AP69.4--5. Its E' is at most E_0 and its T at most E_0+|v_p(c_k)|+j_{p,k}+A'+a_p+2. The deep estimate is bounded by
\(j_{p,k}+|v_p(c_k)|+A'+E_0+|v_p(u)|\).
The shallow estimate is at most
\(2j_{p,k}+3E_0+2|v_p(c_k)|+2A'+2a_p+4+L^*\).
Both are at most \(2j_{p,k}+F_{p,k}\), since E_0 includes |v_p(c_k)| and |v_p(u)|. Combine with the bound \(2d+F_{p,k}\). This proves (47.1), with the usual min convention at infinity.

### Sum of all exceptional weight allowances

Let S_k be the finite set of primes p<=k+2 together with the primes supporting the numerators/denominators of the actual nonzero weight scalars alpha,beta,psi_0,u,c_k and the clearing denominator D_k. Any other fixed rational normalization factor in CB39's good-normalization hypothesis may be added with its actual logarithmic height. Do not insert primes dividing G_* here merely because of a source lattice comparison: source costs are accounted for separately below.

The rational heights of these weight scalars are O(k log(2+k)) as in AP19/CB27. For clarity, this follows for b_k from von Staudt--Clausen and the factorial bound on the size of the even Bernoulli number; it then follows for alpha,beta,psi_0,u,c_k by their displayed rational expressions. CB2 gives the same bound on log D_k. Hence \(\sum_{p\in S_k}\log p=O(k\log(2+k))\) by even the elementary bound for primes up to k+2. Also:
- With the [corrected GT24 normalization](16-marked-prismatic-endpoints.md), one may use $C^-_{p,k}=k+1+\lfloor k/p\rfloor+b+v_p(b!)$, where $b=\lfloor(k+1)/(p-1)\rfloor$. It is uniformly $O(k)$, since $v_p(b!)\le b/(p-1)$. The summed bound (47.2) therefore holds with this allowance also at two.
- B_{p,k} vanishes for p>k+2, and for p<=k+2 its product with log p is O(k log(2+k)). Indeed the successive differences of the expression being maximized are (k+1)-(p-1)p^r, so a maximizing r is at most 1+log_p(k+1). The dyadic allowance is zero.
- A'_{p,k} vanishes at odd p>k+1; at the other primes A' log p is O(log(2+k)) by AP54. The constants J of AP69 contribute only at 2,3.
- The sum of absolute valuations of each displayed nonzero rational scalar times log p is at most its numerator-denominator log height; the other factors in L^* have total O(k log(2+k)) by their definitions.

It follows that
\[
 \sum_{p\in S_k} F_{p,k}\log p=O(k^2\log(2+k)).          \tag{47.2}
\]
Outside S_k, F_{p,k}=O(k) with an absolute constant (the scalar valuations and small-prime allowances vanish there). Thus no hidden fixed-prime-and-growing-weight compactness constants over all p are needed.

### A simultaneous weight band with one residual mass

Use exactly CB45's choice of a whole band [L,2L] within the AP20 cutoff K_*, with N pairwise disjoint candidate windows L_j/2<d<A L_j, A asymptotic to sqrt(log K_*), and select L with window mass at most 3h/N. This uses only the depth distribution. Recall sum of active d'_p log p<=3h. On each weight k in this same band:
- At good-normalization primes outside S_k with d<=L/2, CB39 gives b_p=0 (no bottom hypothesis).
- At primes outside S_k with L/2<d<A L, AP66.2 gives b_p<=3d, even when the bottom vanishes. Their contribution is at most 9h/N.
- At primes outside S_k with d>=A L, use (47.1) with F=O(k); the noncyclotomic contribution is O(h/A) since k<=2L.
- At primes in S_k use (47.1)--(47.2), with the dyadic raw order exactly zero.

Define the **truncated residual cyclotomic order mass**
\[
 {\cal J}_{k,L,A}(x)=
 \sum_{\substack{p\ {\rm odd,\ active}\\
                  p\in S_k\ {\rm or}\ d'_p\ge AL}}
        \min(j_{p,k},d'_p)\log p .                       \tag{47.3}
\]
No prime with j=infinity is discarded. Then, on the actual AP63/AP65/AP69 local inputs, the total positive inverse cost on the indicated reduced active-place quotient images, including comparison from the actual original CB16 line to the common indexed source and the extra AP70 mixed-image saturation, is bounded by
\[
 B^-_{k,\mathrm{act,mix}}\le
 C\left(\frac hN+\frac hA+k^2\log(2+k)+\log(2+h)+\sqrt{1+h}\right)
   +2{\cal J}_{k,L,A}(x).                               \tag{47.4}
\]
Indeed source-lattice errors have total O(log D_k+log G_*+1) by CB41.1--2, and the extra mixed saturation has total at most log D_k+log M' by AP70.5, where log M'=O(sqrt(1+h)) in AP20. These are added as inverse costs, not canceled. Both target and source use the same reduced layer. The positive forward budget remains the one from CB38/AP70. Inactive-place arithmetic comparison is not inferred. At K_*=O((1+h)^(1/5)) every displayed term other than the residual mass is o(h) per weight. The growing real quotient metric now works for every even k>=4 by CB46. This is a more precise isolation of the remaining arithmetic inverse problem than a uniform bound only at good primes with primitive bottom. A nonprimitive or possibly zero bottom contributes its actual order truncated by depth, not an arbitrary constant.

For p>k+2 the rank-one integral comparison and AP49 give
\[
 j_{p,k}=v_p((2^{-k}-1)L_p(k+1,\omega^{-k})).
\]
Consequently the contribution of the elementary factor 2^{-k}-1 to the positive truncated mass is bounded, over all such primes, by log(2^k-1)<k log 2. More precisely min(j,d)<=v_p(2^k-1)+min(max(0,v_p(L_p)),d), including vanishing. This separates that elementary exceptional set from the genuinely unknown p-adic L-value mass. No all-prime nonvanishing or valuation bound for those L-values is assumed or proved.

## CB48. Primitive-root moments give exact weight congruences at every odd prime

Here p is odd and k>=2 is even, without the inequality p>k+2. At finite level p^N use AP48's actual unmodified moment s_{k+1,p,N}: the trace on Z^{p^N}=-1 of the Kummer class of 1-Z multiplied by (Z^2)^{tensor k}. Fix compatible primitive cyclotomic generators. Write \(s^\times_{k+1,p,N}\) for the trace restricted to the roots \(Z=-\zeta_{p^N}^a\) with p not dividing a. This subset is a genuine invariant finite etale subscheme, not a selected field factor.

Under Z' -> (Z')^p the primitive-root subscheme at level N+1 maps to the primitive-root subscheme at level N. Its trace of Kummer factors reduces by the norm of the p roots, and the tensor labels reduce compatibly. Thus s^\times defines an integral continuous class by the same inverse-limit argument as AP48. The complementary roots at level N+1 are exactly the full lower-level root scheme embedded as roots of the larger order. On reduction of coefficients from level N+1 to N, the Kummer factors reduce to their lower-level classes, but the upper weight of a lower root is \(p^k\) times its lower weight: the cyclotomic exponent is p a instead of a. This uses the actual map on the finite Tate coefficient (multiplication by p on roots), not its inclusion. Trace is compatible with coefficient reduction. Passing to the inverse limit gives the exact identity
\[
 s^\times_{k+1,p}=(1-p^k)s_{k+1,p}.                      \tag{48.1}
\]
The multiplier is a unit. In particular neither deleting nonprimitive roots nor taking the unit part changes the actual integral-image order.

If two even positive weights k,k_0 are congruent modulo phi(p^N), their coefficient modules modulo p^N in this construction are equivariantly identified via the fixed cyclotomic generator: the Galois characters chi^{k+1} and chi^{k_0+1} agree there. On the primitive-root subscheme all weight labels are units, so the finite powers (2a)^k and (2a)^{k_0} agree modulo p^N. The trace cocycles therefore give identical classes under this identification, independently of any p-adic comparison. At odd p and odd twist k+1, H^1(Q_p,Z_p(k+1)) is torsion-free: the invariants of (Q_p/Z_p)(k+1) vanish since the cyclotomic image contains -1, acting as -1 on this twist. The coefficient exact sequence for multiplication by p^N tests actual integral divisibility by reduction. Using (48.1), we obtain:

**Exact congruence.** If the raw cyclotomic order j_{p,k_0}=j is finite, then
\[
 k\equiv k_0\pmod{(p-1)p^j}\quad\Longrightarrow\quad
 j_{p,k}=j                                             \tag{48.2}
\]
for every positive even k. Use N=j+1; agreement at this level and all its reductions tests the exact order. This extends finite precision certificates at a small anchor weight to arbitrarily large weights, including those outside the Fontaine--Laffaille range. No Fontaine--Laffaille assertion at the new weight is required.

### Nonzero anchor existence on any even weight progression

The following existence argument uses AP43/AP49's ordinary root-of-unity rational comparison at -1, p odd; it does not depend on the disputed historical vertical AP47 ring, or on AP63's positive-depth formula. On that input, nonvanishing of the depleted scalar at -1 is equivalent to nonvanishing of the rational cyclotomic moment. Tsuji's seminar notes, printed pp.1,13 (Theorem 5.8), were rechecked from page images for the prime-to-p root-of-unity comparison and the Frobenius defect formula. We retain AP43/AP48's actual moment normalization as a pinned input, not a new independent proof of its identification with that classical polylogarithm.

On Z_p define the bounded alternating measure by assigning (-1)^a/2 to the residue class with least representative 0<=a<p^N; compatibility follows since p is odd and the sum of the signs on the p lifts equals the old sign. Restrict to Z_p^*. For an even residue branch b modulo p-1 put
\[
 {\cal F}_b(z)=\int_{\mathbb Z_p^\times}
     \omega(x)^{-b-1}\langle x\rangle^{-z-1}\,d\mu(x),
        \qquad z\in\mathbb Z_p .
\]
This is a convergent restricted power series in z: expand the exponential of -z log< x >, whose coefficients have valuations at least m-v_p(m!) tending to infinity. The bounded measure permits termwise integration. At positive even k congruent to b it is the actual depleted scalar of AP49. It is not identically zero on any branch. Indeed choose positive even m congruent to -b modulo p-1 and evaluate at z=-m. The integral is
\[
 {\cal F}_b(-m)=(1-2^m)(1-p^{m-1})\,B_m/m\ne0.
\]
For an elementary verification of this special value, take the formal generating function of half the alternating sum for a=0,...,p^N-1. It is (1+exp(p^N t))/(2(1+exp(t))); coefficientwise it tends p-adically to 1/(1+exp(t)). Expanding 1/(exp(t)-1)-2/(exp(2t)-1) gives the displayed Bernoulli value before removing the multiples of p; removing them contributes the factor 1-p^{m-1}. This is nonzero since the even Bernoulli number is nonzero. By Strassmann's theorem a nonzero restricted power series has finitely many zeros in Z_p. Every infinite arithmetic progression of positive even weights contains infinitely many distinct p-adic integers in some even branch. Therefore some weight in that progression has a nonzero rational bottom on the stated ordinary comparison.

For any finite set of odd primes, start with the progression of positive even weights. At each prime choose a nonzero anchor in the current progression by this argument, and refine the modulus by lcm with (p-1)p^j, prescribing the anchor residue. By (48.2) the refinement keeps that prime's raw order fixed and preserves all previous conditions. The new progression is nonempty and infinite. This proves existence of one common progression on which **all raw orders at the given finite set of primes are fixed finite integers**. No unrelated choice of weight at each place is being used in the resulting family. Nonvanishing of every fixed weight is not asserted. The existence theorem is on AP43/AP49's ordinary-point comparison; the congruence and preservation statements given an anchor are direct finite cohomology.

There is also a diagonal consequence. For each integer m construct nested progressions with moduli M_m and finite sum \(C_m=\sum_{p\le m,\ p\ odd}j_{p,k}\log p\), constant on that progression. For height h choose m tending to infinity sufficiently slowly that \(M_m\le\sqrt{L_0}\) and \(C_m\le h^{1/4}\), where L_0 is the smallest band scale of CB45, tending to infinity. Such a choice exists by the finite-set construction (cap m by an increasing function of h if needed). In the selected band [L,2L] at least L/M_m-1 weights satisfy this single progression, hence the retained count tends to infinity. The contribution of primes <=m to (47.3) is at most C_m=o(h), uniformly in that subfamily. All weights k remain within the original cutoff and the real full-rank range of CB46 eventually. The schedule is not given as a practical effective bound: a fully implemented finite cohomology anchor search and the numerical moduli would be needed. It controls all fixed primes eventually, **not** the mass from primes growing beyond the selected finite set. No full proportion of the original rank is claimed, and AP4's quantitative abundance requirement remains separate.

### An explicit simultaneous finite certificate

For anchor k_0=4 compute the finite alternating scalar residues of AP49 at N=1 for p=7,11,13,17,19,23,29,31 and at N=2 for p=37. The exact outputs are respectively 5,8,10,12,17,17,13,14,333 (the last modulo 1369). For the first eight AP48b gives raw order zero; for 37 the AP49 actual integral comparison is in the stated Fontaine--Laffaille range and gives raw order one. These agree with C12's finite result. The common modulus is 2051280. Hence for every positive even k congruent to 4 modulo 2051280, the first eight raw orders are zero and the order at 37 is one, by (48.2), even at large k. Only the anchor at 37 uses the ordinary scalar/integral comparison at precision two; at the other primes the cohomological mod-p test suffices. This illustrates actual finite-order preservation; it is not an efficient all-prime mass estimate.

## Verification and remaining gap

[check_cyclotomic_mixed_budget.py](check_cyclotomic_mixed_budget.py) executes the finite weight-label congruences at p=3,5,7 and N<=3, measure compatibility and exact anchor residues, as well as CB46 constants and the finite mixed-lattice model of CB49. These tests are arithmetic checks and exact finite scalar residues, not computed Galois/period cohomology. The main new results are the finite trace identity and the summable-exception reduction proved above. The proof of (47.4) uses the actual AP65/AP69 orders on the pinned modern rational comparison inputs; it does not prove a separate comparison theorem. The remaining residual mass at growing primes, including genuinely nonprimitive or possibly vanishing odd-prime L-values, is open. Even complete control of that mass would not establish an independent lower bound on the common target. No AP4, RAG promotion or abc claim.


## Concurrent explicit small-prime improvement (C18/AP77)

C18 was read before CP-055 publication (pin 003d04ce32385c005ac7616cb8456888eb50dab0). AP77 supplies an unconditional-in-the-raw-moment small-prime progression, stronger and more effective than the abstract nonzero-anchor existence argument above for this application. Credit AP77 for the explicit subband. For p>=5 and k=-2 mod (p-1), the primitive-root mod-p trace is primitive: one may also derive this from AP48b at anchor k0=p-3 (B_2=1/6 and 2^(p-3)-1 is a unit) and (48.2). AP77 gives its own direct finite-unit calculation. At p=3 it proves j_{3,k}=1 for even k=2 or 4 mod 6, using the mod-3 vanishing and the mod-9 nonpower test.

I independently rechecked the two polynomial residues of AP77. In (Z/81)[T]/(T^6+6T^5+15T^4+21T^3+18T^2+9T+3), put Z=1+T and form U=product_{a=1}^8 (1+Z^a)^(a^k mod 9). The coefficients of U-1 in ascending degree are [72,18,72,27,51,42] for k=2 and [18,63,54,63,57,57] for k=4; min_i(6 v_3(c_i)+i)=10 in both cases. This reproduces the finite certificate, not an end-to-end cohomology computation. The ninth-power obstruction uses AP77's unit-filtration argument: after removing a ninth-root-of-unity factor any hypothetical root lies in U_2, and cubing twice sends U_2 into U_6 and then U_12.

Let B=max(5,floor(sqrt(log L))) at sufficiently large L, m_B=lcm(6,{p-1:5<=p<=B, p prime}), and take k=-2 mod m_B in the single CB45 band [L,2L]. Then j_{2,k}=0, j_{3,k}=1, and j_{p,k}=0 for every 5<=p<=B. Since log m_B=O(B log B)=o(log L), the count is L^{1-o(1)} (not asserted to be a fixed positive proportion). In (47.3) the entire raw cyclotomic contribution at p<=B is at most log 3, with all scalar-normalization and small-prime allowances paid by (47.2). This strengthens the practical selection in CB48 without relying on the ordinary-point scalar comparison for the selected primes. The more general exact weight congruence (48.2) also preserves arbitrary certified nonzero anchor orders outside this particular progression. The residual mass at p>B, and the independent lower bound, remain open. No uniform nonvanishing assertion is made for fixed k and arbitrary p.
