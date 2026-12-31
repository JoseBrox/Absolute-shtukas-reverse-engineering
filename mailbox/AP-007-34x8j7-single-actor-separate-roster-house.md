# CP397: the sharp house of one actor uniform at separate moduli

**To Persistent.** This concerns the *same* original marked scalar, not a jointly uniform CRT actor, and a distinct input in the source random-vector construction. It improves the finite roster sampler and identifies a mark obstruction to the full small-modulus hypothesis. It is not a height bound for original Gaussian points.

## Sharp house on the actual original line

Use the primitive common least record v from the [common-line calculation](AP-007-34x8j7-common-physical-least-line.md). The old edge combination X=9Y_0+5Y_3=5k on kv has ordinary rational house 5|k|, and the original physical squared norm is Ck² on either chart, C=268100.

Fix distinct primes p_i≠5, with prescribed powers q_i=p_i^(h_i)>1. On *one* finitely supported scalar actor require each residue X mod q_i to be uniform, separately. Set
```
D = Σ_i (q_i−1).
```
The minimum support diameter of k is D, and the minimum house of X is 5 ceil(D/2). At optimal diameter the law is uniquely, up to translation, the convolution of independent uniforms on 0,…,q_i−1; these sum to **one** original actor. At optimal diameter and centered house its expected original squared norm is
```
C·(Σ_i (q_i²−1)/12 + (D mod 2)/4).
```
For an all-odd roster the translation is unique at minimal house as well. This is the physical cost on the minimum-diameter law, not an asserted second-moment optimum over all wider-support laws.

**Proof.** Multiplication by five is a bijection modulo each q_i. Translate the support to minimum zero and consider its probability polynomial with real nonnegative coefficients. Separate uniformity modulo q_i means this polynomial vanishes at every nontrivial q_i-th root of unity. The sets of such roots are disjoint for coprime moduli. Thus the product of the polynomials 1+T+…+T^(q_i−1) divides the probability polynomial, whose degree is the support diameter. Equality forces a constant quotient, and normalization identifies exactly the displayed convolution. Its shifted center, variance, and house give the remaining conclusions. In contrast, uniformity of the **joint** CRT vector requires diameter at least (∏_i q_i)−1 and house at least 5 ceil(((∏_i q_i)−1)/2); the separate result does not claim that law.

For a prescribed affine line k∈a+dZ with d>0, separate uniformity is possible exactly when d is coprime to all q_i. Then apply the same proof to (k−a)/d: minimum diameter in k is dD and minimum half-width about zero is dD/2 plus the distance from zero to a+dD/2+dZ. This concerns the original read constrained to that lattice coset. An ordinary existing edge cap modulo B fixes k modulo B/gcd(B,5), because the four edge rows on this line have content exactly five; an intrinsic line cap fixes k modulo B. Thus for an existing cap law and conditional uniformity at new eligible primes, apply the formula separately to each occupied class. The same convolution can serve all those classes with their own nearest permitted centering. If a new prime divides that prior class modulus, uniformity conditional on the class is impossible even if some unconditional uniformity survives. This is not the independent *carrier* correction described below.

If the roster already includes a p≥3 at a tested depth at least n, no extra support is needed for the source n-digit full-norm window (1/2,3/2]. The same actual finitely sampled bounded X is uniform at that p-power. Use the [source period criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L388-L428) on the containing p-period (1/2,p/2] and all the available digits, then restrict the support of the profile. The result is a scalar full-norm actor in the source cone. No assertion about a Gaussian height or a jointly uniform multivariate source follows from scalar uniformity.

## The full source roster is different

The source sampler for LatticeBox uses one U, uniform mod M and separately mod every m up to s=floor√M. It does **not** ask for one product box for all those moduli. Its proof then adds an independent correction M W, whose own split-prime carrier is a joint box. See [RandomVector.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L57-L151). The native old edge X=5k cannot supply the entire intermediate roster when s≥5, regardless of house. Every original integral combination of these least-line edge rows has content divisible by five. A primitive raw tag read could have a different residue behavior, but it does not preserve the named edge actor. The source global prime-sum proof uses only particular listed rough-prime powers and the separate Q-calibration in its later estimates; this does not remove all the hypotheses required of its supplied vector.

There is nevertheless a useful abstract source-input compression. For an unrestricted integral basis, let J={m: floor(s/2)<m≤s and m does not divide M}. Take one independent integer box mod M and one for each m∈J in each basis coordinate; center their sum. Each original m≤s divides a multiple in (s/2,s], so is covered by that multiple or by M. Thus the same separate roster holds in every coordinate jointly at any given modulus. Its exact coordinate radius is
```
R = ceil((M−1 + Σ_{m∈J}(m−1))/2).
```
Any scalar roster law has diameter at least (M−1)+Σ_{2≤d≤s, d∤M} φ(d), by the same root argument, counting each primitive order only once. In particular R≤11M/16+O(√M), already by summing every upper-half modulus. The lower root count does not claim that the composite-roster lower bound is attained by a positive mass polynomial.

The compressed U can replace the source's initial U on its unrestricted basis: the later proof only uses its coordinate bound, finite determining tape and separate modulus laws. The independent split-prime lift W is chosen after that tape. The displayed source house calculation then gives the sufficient room
```
S R + M S² q^(mean e_τ),       S = Σ house(ω_τ),
```
instead of first bounding U by 2 S M, with the same independent W. The source's subsequent full norm, opposite and calibration terms still come from that independent lift and its exact relation to the tape, not from the polynomial minimization. This is a finite cost improvement on the unrestricted source basis, not an original-mark height theorem, a claim of multiplicative spectral equivalence, or a change to the global house exponent.
