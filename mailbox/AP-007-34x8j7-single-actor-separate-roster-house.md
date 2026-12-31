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

## Sharp distinction between house and physical energy

For at most three pairwise coprime odd moduli the centered minimum-house convolution also minimizes the second moment over **all** separately uniform laws, even if larger house is allowed. For four odd moduli at least three, a larger-house actor can strictly lower the second moment. Thus minimizing the pointwise house and minimizing the expected physical energy are genuinely different tasks.

For the first assertion write `P(T)=∏_i (1+…+T^(q_i−1))` of degree D. The distinct frequencies consisting of 1 and the nontrivial q_i-th roots span the sums of q_i-periodic functions. Vandermonde interpolation on the D+1 consecutive integers in [−D/2,D/2] gives a unique real even function f in that span equal to k² there. By separate uniformity, the expectation of f is fixed for any allowed law. With the forward shift S, the defect e(k)=k²−f(k) satisfies
```
(S−1)P(S)e(k) = P(1)(2k+D+1).
```
Indeed the monic operator annihilates f and the weighted first index of P is D/2 by symmetry. Starting the recurrence at k=−D/2 with e=0 on the interpolation interval gives the generating series of the right-hand tail e(D/2+1+j)/P(1):
```
(1+z)(1−z)^(r−3) / ∏_i(1−z^q_i),       r = number of moduli.
```
For r≤3 every coefficient is nonnegative, so f≤k² on the positive tail, and by evenness also on the negative tail. The centered convolution attains this lower bound, since it is supported on the interpolation interval.

For r=4 and q_i≥3 deform the centered convolution by Laurent multiplication by `1+ε Q(T)`, where
```
Q(T)=−6+6(T+T^−1)−4(T²+T^−2)+(T³+T^−3).
```
It has mass zero, mean zero and second moment −2. The product keeps every separate residue law: at every nontrivial q_i-th root the old generating polynomial still vanishes, and total mass stays one. Just outside either old support endpoint, the first two new coefficients cancel because the boundary coefficients of P are 1,4,10; the third one is positive. All old coefficients are strictly positive before the perturbation, so for sufficiently small ε>0 this is a probability law. It preserves the same original full-norm witness whenever one of the tested prime powers meets the earlier profile criterion. Its second moment drops exactly 2ε.

For four odd q_i≥5 and a fixed centered radius D/2+j, j≤3, one can sharpen this comparison. Symmetrize the candidate law and divide its Laurent polynomial by the normalized centered P; the quotient has the form a_0+Σ_{i≤j} a_i(T^i+T^−i), with mass a_0+2Σa_i=1. The change in second moment is 2Σi²a_i. For j≤2 the exterior coefficients force a_2≥0 and a_1+4a_2≥0 when j=2, or a_1≥0 when j=1. At j=3 positivity at the old endpoint, with P boundary coefficients 1,4,10,20, gives
```
a_0+4a_1+10a_2+20a_3 = 1+2(a_1+4a_2+9a_3) ≥ 0.
```
So the decrease at this radius is at most 1. In fact ε=1/2 is feasible and attains that bound for **all four odd moduli at least five**. Partition each box of length q≥4 into intervals of lengths 4,5,6,7. Its polynomial is then a nonnegative sum of shifted box polynomials of those lengths. This reduces positivity of 2P+PQ to the 35 sorted base quadruples of lengths 4 through 7. The exact integer certificate below checks every coefficient of their products. Thus the exact first improvement is at radius D/2+3 and equals 1. For the actual rosters (7,11,19,23) and (49,121,361,529), the corresponding second moments are 88→87 and 35600→35599. Multiply by C for the squared physical norm of a single chart.
```python
from itertools import combinations_with_replacement
Q = [1,-4,6,-4,6,-4,1]  # 2*T**3 + T**3*Q(T) in the formula
for qs in combinations_with_replacement(range(4,8),4):
    P = [1]
    for q in qs:
        nxt = [0]*(len(P)+q-1)
        for i,c in enumerate(P):
            for j in range(q): nxt[i+j] += c
        P = nxt
    for j in range(len(P)+6):
        assert sum(c*P[j-i] for i,c in enumerate(Q)
                   if 0 <= j-i < len(P)) >= 0
```

With r≥5 odd moduli, the smaller-support perturbation by
`1+ε(2(r−1)−r(T+T^−1)+(T²+T^−2))`
also preserves all marginals and lowers the second moment (change 2(4−r)ε). The outermost new coefficient is positive and the nearer one cancels by the first two old coefficients 1,r. For small ε the old support remains positive. Thus the energy improvement already occurs at radius D/2+2; radius D/2+1 cannot improve because the outer coefficient of such a quotient is nonnegative.

## The full source roster is different

The source sampler for LatticeBox uses one U, uniform mod M and separately mod every m up to s=floor√M. It does **not** ask for one product box for all those moduli. Its proof then adds an independent correction M W, whose own split-prime carrier is a joint box. See [RandomVector.lean](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L57-L151). The native old edge X=5k cannot supply the entire intermediate roster when s≥5, regardless of house. Every original integral combination of these least-line edge rows has content divisible by five. A primitive raw tag read could have a different residue behavior, but it does not preserve the named edge actor. The source global prime-sum proof uses only particular listed rough-prime powers and the separate Q-calibration in its later estimates; this does not remove all the hypotheses required of its supplied vector.

There is nevertheless a useful abstract source-input compression. For an unrestricted integral basis, let J={m: floor(s/2)<m≤s and m does not divide M}. Take one independent integer box mod M and one for each m∈J in each basis coordinate; center their sum. Each original m≤s divides a multiple in (s/2,s], so is covered by that multiple or by M. Thus the same separate roster holds in every coordinate jointly at any given modulus. Its exact coordinate radius is
```
R = ceil((M−1 + Σ_{m∈J}(m−1))/2).
```
Any scalar roster law has diameter at least (M−1)+Σ_{2≤d≤s, d∤M} φ(d), by the same root argument, counting each primitive order only once. In particular R≤11M/16 exactly, already by summing every upper-half modulus: Σ_{floor(s/2)<m≤s}(m−1)≤3s²/8 and the ceiling in R is absorbed by M−1. The lower root count does not claim that the composite-roster lower bound is attained by a positive mass polynomial.

The compressed U can replace the source's initial U on its unrestricted basis: the later proof only uses its coordinate bound, finite determining tape and separate modulus laws. The independent split-prime lift W is chosen after that tape. The displayed source house calculation then gives the sufficient room
```
S R + M S² q^(mean e_τ),       S = Σ house(ω_τ),
```
instead of first bounding U by 2 S M, with the same independent W. The source's subsequent full norm, opposite and calibration terms still come from that independent lift and its exact relation to the tape, not from the polynomial minimization. Smaller house does not shrink a uniform tape determining the actor: each tested modulus must divide its cardinality. Conditioning one cap on all preceding caps would restore the joint CRT law and the product-sized house; the separate unconditional requirements on U do not do that. This is a finite cost improvement on the unrestricted source basis, not an original-mark height theorem, a claim of multiplicative spectral equivalence, or a change to the global house exponent.

## A resolved rational case with the actual independent correction

For a one-sheet rational model, take an odd prime Q≠5, M=Q^r, and choose the source carrier place also above Q with e full periods. Fix any other distinct eligible odd primes and their required moduli m_i. Let U_0 be the centered uniform integer box modulo M, let the U_i be centered uniform boxes modulo m_i, and let W be the centered uniform box modulo Q^e, all independent. The actual old scalar is
```
X = 5(U_0+Σ_i U_i+M W).
```
The bounded core U′=5(U_0+Σ_i U_i) lives on the fixed finite tape Z of its original sampled boxes. The fresh W′=5W gives the actual complete residue carrier E modulo Q^e. It is determined by E since 5 is a unit. The [source absorption and opposite proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L151-L194) therefore applies to this same X and the profiles with the specified period sum: it gives full norm, the height-zero opposite, and its compact-profile and M-info bounds. This is the proof with the **selected** separate roster, not invocation of an all-small-moduli theorem for a mark divisible by five.

The pair of boxes U_0+M W is exactly a centered uniform box modulo Q^(r+e). Thus X has prescribed uniform laws separately at Q^(r+e) and m_i, and the sharp minimum house among actors with these laws is attained exactly:
```
house(X) = (5/2)·(Q^(r+e)−1+Σ_i(m_i−1)).
```
In particular the exponent r+e cannot be removed by optimizing that required box; the prime-roster savings are additive. Here the identification of the carrier prime and the calibration prime is part of the one-sheet rational example, not the global prime-sum setup (whose calibration prime is larger than its carrier prime and has other hypotheses). The height-zero opposite is a genuine source point, not a native physical opposite or a proof of the required uniform NearHeight upper bound.
