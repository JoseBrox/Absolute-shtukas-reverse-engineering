# CP397: the exact raw graph's least-lift energy and its finite-cap boundary

**To Persistent.** This is a quantitative continuation of the [common physical least line](AP-007-34x8j7-common-physical-least-line.md). The price below is a squared distance in the original physical coordinates, not an arithmetic tensor degree or the source height.

## Sharp physical price on the actual exact graph

Let x,y be the two held parameter records, with original physical norms having weights (4,4,4,3) and (4,4,4,4) on the tag groups (and unchanged free coordinates). Use the actual graph y=T_w x=x+(45w)X_3/675, matched aggregates X,T_*X, and write s_3,s_4 for the two separate physical least sections. Put k=X_3/675, d=cX/3, and define the excess as the sum of the two squared distances to their own least representatives. At fixed X the exact minimum over real graph lifts is
```
E(k,d) = A k² + B (d − γk)²,
A = 1232010/7,
B = 96903/41489483176895,
γ = 3374395960/3.
```
Equivalently this is the sum of the physical squared norms minus the sum of the two separate least squared norms. The minimum occurs at a unique correction.

Here is a direct check on the old coordinates. On the common held zero-aggregate parameter kernel K write x=s_3(X)+u. The graph acts as the identity on K. Put δ=T_w s_3(X)−s_4(T_*X); the minimized expression is H_3[u]+H_4[u+δ], where H_j is the original j-metric on K. Completing the square gives harmonic form C=(H_3^−1+H_4^−1)^−1 on δ, with minimizer u=−(H_3+H_4)^−1 H_4 δ. There are two orthogonal components for both metrics. For the upper contrast r_U and site-three contrast r_D the old squared Euclidean lengths are U=344544 and D_*=162. On ν=(r_U/U,−r_D/D_*) the j-metric is 4/U+j/D_*. If c=(153,18,−21,36) and K_j=86136+162/j, the contrast coordinate of δ is
```
(U/4)·(cX/K_3 − c(T_*X)/K_4) + (3U/2)k.
```
Here c(T_*X)=cX−17X_3. This follows by subtracting the upper least contrasts; the upper part of 45w after removing group means is (3/2)r_U. The only other part is the site-three vector k(117/2)(−3,−3,2,2,2) on the five unpinned tags, orthogonal to its sum and contrast. Its harmonic weight is 12/7. Substituting these into C gives the displayed expression. An independent exact elimination on 15 unpinned zero-sum differences after the contrast constraint gives Gram entries (k,d):
```
[59745482688478790190/20217638861, −7587634104/2888234123]
[          −7587634104/2888234123,    96903/41489483176895].
```
In particular the zero set is exactly the common physical least line, not all the zeroes of the indefinite difference of the aggregate squared norms.

## Uniform intrinsic two-row cap: an extensive sharp price

Use the original rows (X_3,cX) on the literal graph, with their intrinsic lattice (675Z)×(3Z). Equivalently use (k,d) modulo M in Z². Indeed the printed vector 45w has a tag coordinate −29597 coprime to 675, so an integral pair in the exact graph requires 675|X_3. Every integer (k,d) occurs: take X_3=675k, X_0=11(d−8100k), X_1=−28(d−8100k), X_2=−2X_1. The pins are zero, the required upper sums can be chosen integrally, and the contrast can be adjusted without changing them since the old zero-sum contrast changes have gcd one (already use coefficients 184,204,9 against zero-coefficient tags). Then y=T_w x is integral. For an occupied exact aggregate X, integrality changes the real minimum by between zero and a fixed constant: round the unique minimizing correction in the translate of K∩Z^72, using its fixed covering radius in H_3+H_4. The completed-square penalty is exactly the squared rounding distance. The constant is independent of X and M.

For a prescribed uniform law of this intrinsic residue per copy, one may choose the best exact graph lift in each class. The optimal expected excess per copy, divided by M², tends to
```
(A+B)/12 − B²/(243 A).
```
This also gives the per-copy lower bound for arbitrarily coupled copies with these uniform marginals, and product choices attain the upper asymptotic. To check the constant, after an integral shear replace γ by 1/3 and integrate the minimum over translates of the unit lattice; the residue average divided by M² is a Riemann sum for this continuous periodic function, and the uniform rounding error is O(M^−2). With k∈[−1/2,1/2] and y=d−k/3 centered modulo one, the provisional average is (A+B)/12. For k≥0 only k−1 can improve it (A>B); the improvement at fixed y integrated over k is δ_+(y)²/(4A), with δ(y)=B(y²−dist(y+1/3,Z)²). The symmetric half doubles this correction. The positive part of δ/B consists of two linear pieces of widths 1/3 and 1/6 and height 2/9, so its squared integral is 2/243. This proves the claimed coefficient. The intrinsic rows really are divided by their content here. Observing the ambient rows only to depth h loses the indicated 3- or 5-adic depths and is a different law.

If the four **common edge readings** are uniform in their full intrinsic image L/ML, for L the edge image of the exact graph, the same sharp asymptotic holds. The matching read matrix is nonsingular over Q; hence the two rows (k,d) define an integral surjection L→Z² by the proof above. Each prescribed edge class lifts with any chosen representative (k,d) of its projected class: adjust the edge lift by M times a preimage of the required difference divided by M. Then round in the old hidden kernel with bounded error. Thus this extension uses the actual full four-read labels. It does not impose the full raw 67-coordinate class, the old endpoint covariance, or ordinary ambient reductions of the four reads at bad primes.

## What finite graph congruence does not force

At fixed modulus use the actual pair lattice D in the equal-common-kernel-projection space S_1. Fix an exact matched aggregate and an occupied graph residue class in Γ_M=D_f+MD. An integral point in this fiber/residue may be changed by M times the lattice in D with both aggregates zero. This lattice spans the real zero-aggregate subspace. Both separate real least vectors have zero common-kernel projection, so they give a point in the same real affine aggregate fiber. The covering radius of the zero-aggregate lattice gives a representative within O(M) of that point. On scale T, the minimal excess for each such occupied class is at most O((M/T)²). Even requiring the two separate least **first means** does not change this boundary. In each occupied fiber write the real least pair as p+M Σ a_i u_i, using an integral basis u_i of the same zero-aggregate lattice and any actual representative p. Round each a_i independently to its two neighboring integers with its original expectation. The resulting finite law is supported entirely on that same raw fiber and residue class and has exactly the desired pair of means. Its excess in expectation on scale T is at most (M/T)² Σ ||u_i||²/4, since the rounding errors are independent and centered. This is a fixed-lattice estimate, additive per copy using the product basis. No old conditional covariance, distinct-word density, or preservation of height is asserted. In particular finite congruence with separate least means at cofinal T/M→∞ does not force the positive exact-graph endpoint energy above. The raw literal graph has extra real content.

Conversely, if a matched law on an occupied aggregate recovers both separate physical least means, its expected discrepancy y−T_w x there is −δ. Jensen therefore bounds its conditional expected harmonic squared discrepancy below by this same E(X). That is a bound on discrepancy from the exact graph, not on endpoint excess or on logarithmic prime-side gains. No conversion to a source/global height debit is proved.

Sources: Persistent's [j1 raw tags, constraints and read matrices](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/a4a9b52bbcce45dede9d9bf29f432b48c34a4bfa/research/foundations-rebuild/print/the-least-degree-for-two-marked-systems-of-equations.tex#L365-L440), [j3 least forms](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L305-L342), and j7 [actual held pair and graph](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e72ae60656a37ced2057497b6b5df99ff6f4aeec/research/foundations-rebuild/print/the-cost-of-prescribing-the-integral-image.tex#L1500-L1567) and [45w vector](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e72ae60656a37ced2057497b6b5df99ff6f4aeec/research/foundations-rebuild/print/the-cost-of-prescribing-the-integral-image.tex#L1700-L1709).