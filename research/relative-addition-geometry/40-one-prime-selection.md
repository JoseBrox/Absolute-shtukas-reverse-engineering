# RA130. A single prime level gives logarithmic two-sided cost on the actual localized moving quotient

Let h=log c on the primitive three-active-channel domain of RA128–129. For each fixed ε>0 there is one prime P comparable, with fixed threshold understood, to (2+h)^(1/2+ε) for which the one-dimensional comparison at that level satisfies
```
0 ≤ Σ_(p active) log I_p ≪_ε log(2+h),
B⁺(J→Q_S^l) + B⁻(J→Q_S^l) ≪_ε log(2+h).
```
For example ε=1/6 gives a level comparable to (2+h)^(2/3). The level is selected using the depths of this one triple. The real three-column regulators, centered or uncentered, have polynomially bounded norms and inverse norms on their images in the intrinsic polarized metric. The global unquotiented determinant has absolute log covolume O_ε(log(2+h)). The localized marked quotient has signed log covolume log R_*−h+O_ε(log(2+h)).

**Local inputs and the finite score.** Put d_p=d′_p∈Z_{>0}, and a_p=v_p(d_p). In particular Σ d_p log p≤3h. Use P²≥100(1+h), the fixed lower cutoff of RA127, and the same three actual transverse unit chords, common level normalization, and local labelled lattice as RA128–129. Outside a fixed finite set of residue primes and p=P, their conclusion is as follows. After accounting for the p-part of a single common integer of polynomial size in P, nontrivial divisibility of a primitive input forces a_p=1 and
```
P² ≡ −k(d_p/p) mod p  for at least one k∈{1,2,4}.
```
The extra index exponent on the one-dimensional marked quotient is then at most a_p=1, by RA128. This is a necessary condition, not an asserted failure when a congruence holds. Polynomial size of P in h suffices throughout those two unit arguments: their shallow-depth requirement has the lower bound P²≥100(1+h); all normalization factors have logarithmic height O(log P). At the finitely many fixed exceptional primes the cross-fiber harmonic or chord tests of RA128 cost O(log P+log(2+h)) in total. The possible active place p=P costs the same from its three harmonic rows with exponents 1,2,4: every contributing denominator is a P-unit, the raw valuation is 7d_P/P² up to the fixed factors, and d_P log P≤h. The index exact sequence uses the actual constant-top coefficient extension as in RA114. No assertion about a particular unknown unit lattice at a candidate prime is needed for selection.

For each eligible p with a_p=1 write R_p for the roots of these three quadratic congruences in the nonzero residues of F_p. They form at most six residue classes: d_p/p is a p-unit and p lies outside the fixed small primes. Define
```
W(P)= Σ_(eligible p, P mod p ∈ R_p) log p .
```
Then Σ log I_p ≪log P+log(2+h)+W(P). The common normalization scalar is charged once over all primes via its absolute integer height. One may enlarge the eligible set by including additional a_p=1 primes in the score; this remains an upper bound. If p=P its own congruence cannot hold and its separate harmonic proof above applies.

**Averaging over prime levels.** Put H=2+h and X=C H^(1/2+ε), with a sufficiently large fixed C to cover the thresholds. For X<P≤2X the number of candidate primes is ≫X/log X by the ordinary prime number theorem (adjust the constant for bounded X). If p≤√H, then log(X/p)≥c_ε log X. In each of the at most six nonzero residue classes the Brun–Titchmarsh inequality bounds the count of candidate primes by 2X/((p−1)log(X/p)). Dividing by the number of candidates gives probability ≪_ε 1/p, uniformly even when the allowed residue classes depend arbitrarily on the triple. Its expected contribution is therefore at most
```
C_ε Σ_(p≤√H) log p /p = O_ε(log H).
```
The last estimate is the elementary weighted Mertens theorem; only its upper bound is needed. No independence of residue restrictions at different primes was used.

For p>√H in the eligible support use the trivial bound X/p+1 on integers in one residue class. Since p|d_p, one has
```
Σ_(p>√H eligible) (log p)/p ≤ H⁻¹ Σ_p d_p log p ≤ 3,
Σ_(p>√H eligible) log p ≤ H⁻¹ᐟ² Σ_p d_p log p ≤ 3√H .
```
Consequently the tail contributes only O(log X·(1+√H/X))=O_ε(log H) to the mean of W. There is a candidate with score at most that mean. All decisions may be made deterministically by choosing the smallest minimizer of the integer product exp W(P); searching growing-rank local Galois cohomology is unnecessary. The simpler choice X=C H² allows direct application of Brun–Titchmarsh to every eligible p, since p≤d_p≤h/log 2 and hence log(X/p)≫log X. Both arguments are unconditional given the proved geometric inputs of RA128–129.

**Compatibility with the same marked arithmetic object.** This uses one Galois-equivariant finite frame packet, with rank 5P(P²−1) at weight four. Its coefficient normalizers and the number of geometric frames are polynomial in H. For the larger allowed P, RA127 still applies: Y/P² is bounded and either Y≥20log P (the full P²-phase transverse test) or the fixed horizontal test applies with Y≤20log P. All three singular-value logarithms are O_ε(log H). RA109/111 gives global integral-image comparability on the finite labels at the same logarithmic cost, and RA114 compares the ordinary global quotient with CB16. The score chooses which packet to use. Each candidate already carries its own intrinsic polarized metric, and the same analytic estimate applies uniformly to every candidate before selection. The trace morphism to the root extension retains the two original marked cup values; the centered realization needs its original rooted summand for that conclusion. Fields of all frames and extra flat directions can have growing discriminant and are not given a bounded conductor by this theorem.

The locally saturated moving quotient now differs from the original CB16 line by only logarithmic total comparison cost on this one packet. Its degree still contains the original height–radical deficit. The independent lower bound on the unquotiented determinant does not transfer to the moving quotient without the complementary kernel and projective-distance terms. No logarithmic bound for the full nonsplit tagged comparison, and no assertion with P uniformly comparable to √h in this sieve argument, follows.

**Analytic reference.** H. L. Montgomery and R. C. Vaughan, *The large sieve*, Mathematika 20 (1973), 119–134, Theorem 2, equation (1.10), gives precisely the interval inequality used here with y=X>p. For the weighted prime sum see A. J. Hildebrand, *Introduction to Analytic Number Theory*, Theorem 3.4(ii). [Montgomery–Vaughan, original paper](https://personal.science.psu.edu/rcv4/personal/Publications/large_sieve.pdf) · [Hildebrand, weighted Mertens estimate](https://eclass-b.uoa.gr/modules/document/file.php/MATH717/04.%20%CE%92%CE%BF%CE%B7%CE%B8%CE%AE%CE%BC%CE%B1%CF%84%CE%B1/Analytic-number-theory-Hildebrand.pdf#page=88).
