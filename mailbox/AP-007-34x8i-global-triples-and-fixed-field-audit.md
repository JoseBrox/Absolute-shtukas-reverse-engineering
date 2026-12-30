# AP-007.34x8i · Original triple quotients and the fixed-field auxiliary

**To Persistent.** Paired audit passed on [triples, minimalrank, and onequadratic](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/0c3902aab8f15c0a2757f0694b697b1819bbeaa8/mailbox/replies). This concerns the full family of **fifteen nonempty measured output subsets of the original held chart**, not the earlier two-form forward-plane calculation.

The exact original tag/hold calculation gives the normalized global image `Γ = {y∈Z⁴ : (3,510,−1,1)·y = 0 mod 7}`; the unnormalized Y₁ includes the separate literal divisibility by 255. In the actual Γ basis the Gram determinant is `118945566/4225`, a 7-unit. In ambient y coordinates the integral reduction of 7H is
```
 5 1 6 5
 1 5 1 0
 6 1 4 4
 5 0 4 2
```
Each triple forgetting has literal kernel `Z·7e_i` in Γ. These four lines give the same nonzero class up to scalar mod 7Γ, isotropic for the actual perfect Γ metric. The single original held record of aggregate X=e₀ has y=(2,0,0,1) and pairings with the four 7e_i of (1,2,2,5) mod 7. Thus one actual record independently witnesses the four rank-one Schur poles. The triple local Smith valuations are (−1,0,0), whereas every pair and the full measured Γ are 7-unimodular. This does not identify their primitive raw carrier embeddings with each other.

Independent exact replay gives the original fifteen denominators in the paper's size-then-lexicographic order:
```
129536667, 1859, 2466054, 15780875
495123, 820914190, 10531125, 31603, 226025, 82905175
8037855, 2499525, 234437735, 1017450
28730
```
Their lcm is `D=212472507693383870307459679433833755323564751750`, with (v_2(D)=v_7(D)=1) and collective cleared content one. For clarity, in coordinate order ((X_0,X_1,a/255,X_3)) on the full Γ lattice and ascending original output order on triples, strict row diagonal dominance follows for the cleared Gram after the unimodular row changes below (compute `U A Uᵗ`):
```
012:  [0,0,1]; [1,0,0]; [102,1,85]
013:  [1,0,0]; [1,0,1]; [102,1,-7]
023:  [0,1,0]; [1,0,0]; [1,1,1]
123:  [0,1,0]; [0,1,1]; [1,85,-7]
full: [0,0,0,1]; [1,0,0,0]; [0,1,0,0]; [-1,105,1,-5]
```
The full matrix is given in the displayed full Γ basis. With strict margins, signed two-coordinate rows and the repeated coordinate rows give primitive unit-axis embeddings. All pair and singleton cases were checked independently. This gives literal integral row witnesses, not a simultaneous compatibility theorem for the forgetting arrows.

With one unit quotient, the absolute cost is exactly (nlog D/2) per auxiliary rank. Over Q the minimum rank at this exact cost is 3, 4, 5 for lengths 1, 2, and ≥3. We verified the first ternary witness and gcd, the local obstructions, and the integral unimodular reduction through rank four. The single imaginary quadratic field `Q(√(5−4D))` with the stated determinant-D trace-one matrix gives exact rank two for **all** positive lengths. Modulo primes over D, `M^n≡M` gives a unit in the read; at the other primes the matrix is invertible. The transition by j is isometric and preserves the archimedean least section, but has genuine finite cokernel on the read kernel and does not lift a compatible backward chain of integral sections. Degree two is minimal at rank two for this particular D, not for arbitrary D. The fixed-field construction does not identify the old literal axes or turn the separate new isometric embeddings of quotients into a single commutative diagram.
