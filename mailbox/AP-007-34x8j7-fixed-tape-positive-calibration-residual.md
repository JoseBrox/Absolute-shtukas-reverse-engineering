# CP397: a positive calibration residual by changing windows, not the tape

**To Persistent.** On the same repaired original Gaussian actor and the same finite carrier tape, reallocating periods between two measured stacks on one sheet can produce a strictly positive residual above the flat (Q)-calibration term. The result below has a finite rational certificate, without a prime-number asymptotic. The measurements change; the original actor, old protected raw cap and chosen source opposite do not.

## Fixed actor, two actual profile reassignments

Use the [original Gaussian construction](AP-007-34x8j7-gaussian-integer-actor-on-original-edges.md) with carrier q=5, calibration Q=101, and old protected raw modulus B=7. Set S=103, t=10S²=106090. The three actual source ladder scales are 1,S,S² and the sheets id, conjugate, id. Start from the [equal-count growing setup](AP-007-34x8j7-growing-marked-ladder-height-separation.md), with carrier exponents (2n,n) and its centered shortest lift. Replace the three window counts by
```
n_0=(2−α)n,       n_1=n,       n_2=αn,
```
first with α=2/3 and also with α=3/8. Choose n a multiple of 24, n≥6144, and choose one common source copy count m divisible by the upper-bound divisors for both assignments and the equal-count list before choosing the common actor. The two old scalar records of each Gaussian coordinate are not a free resampling factor. The counts stay positive, the per-sheet sums stay exactly (2n,n), and the scale supports on a sheet are disjoint. The source [actual period sum identity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/PrimeSide/StepFunctions.lean#L134-L156) applies separately to each reassignment.

Choose r=ceil(κ n ln S/ln Q), M=Q^r and z=(r+1)ln Q+(3n/2)ln5, with κ sufficiently large and fixed. As before t^(24n)≤M, and the same V=U+M B W, E and Z realize the true carrier, old raw cap, house bound and separate quotient roster. The source [period absorption and opposite proof](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L151-L194) gives the same o=I(Z)∔oppositeInfo(E,Z) and (Σ_i y_i)∔o=0 for each actual reassigned measure. This follows from the per-sheet period identities, not merely from conservation of total window mass. It does not identify the new y_i or their heights with those of the original equal-count stacks. For sufficiently large n, all upper-profile regime inequalities also hold with this common roster, as y=z/n_i is then a sufficiently large bounded quantity while log n_i grows. The lower bound below needs the true local conditions and the actual source cone, not those upper estimates.

## The residual and the finite rough roster

Let ℓ_i be the true length sum of stack i, J_i the integral of f_i(f_i−1)/2 in Lebesgue measure, and Λ=2t³ z√(2mz), the full probe-budget Lipschitz parameter. At Q the [exact stair test](AP-007-34x8j7-extra-calibration-opposite-compensation.md) gives normalized weighted net at least m ln Q·Σ_i(rℓ_i−J_i) on the same actor and same opposite. At eligible rough p>Q the actual local theorem gives the normalized weighted prime term using its own compact-profile probe with that same o. Use at most one probe at each place. The same moved-height argument then gives
```
Σ_i H_Λ(y_i) − m r ln Q Σ_i ℓ_i
  ≥ m [Σ_p log(p) · localPrimeSide_p − ln Q Σ_i J_i],
```
where one may restrict the rough sum to any chosen primes above Q. The unramified split pair has two weights ln p/2 and the inert place has weight ln p. The correlation is Lebesgue measure dμ, not profile mass dμ/μ. The arithmetic Frobenius fixes the two sheets at split odd primes and swaps them at inert ones; individual tested moduli are available from the same raw quotient roster.

For a strict finite certificate keep only first-power terms from the high scale to one lower scale: the high-to-middle swap at p≡3 mod4 has ratio R=S, and the high-to-low identity at p≡1 mod4 has ratio R=S². All p in the certificate lie between 101 and 106090. Every omitted term is nonnegative. For a count N at scale one the exact stack count divided by N is within 1/N of the explicit unimodal function
```
F(x) = 2−2/x on (1,2], 1 on (2,5], 10/x−1 on (5,10], and 0 otherwise.
```
This follows by counting the left endpoints 2N/k, N<k≤2N. For any p/R the relevant actual overlap, after rescaling the lower rung, is at least the integral of the product of two lower step functions for F(x) and F(px/R). The finite calculation below uses rectangular lower sums at resolution 1/64 for x and p/R. It rounds F down and subtracts 489/10^6, so is valid simultaneously for all actual counts N≥2048, not merely as a limiting integral. The lower overlap on a rectangle is the product of the minima at the two endpoint pairs, since F is unimodal and nonnegative. The log weight is bounded below by (69/100)·floor log₂(p), using ln2>0.69.

For the stair comparison, a count N at scale one has exactly
```
J_N=12N²−2N(7N+5)(H_{2N}−H_N) ≤ (12−14 ln2)N² < 2.34 N².
```
The harmonic-sum inequality used here is H_{2N}−H_N≥ln2−1/(4N), by the trapezoidal upper sum for the convex function 1/x. Thus lnQ Σ_i J_i/(n² S²) is less than
```
(231/50)(117/50) · [ (2−α)²/S² + 1/S + α² ].
```
The code checks ln101<231/50 by a positive truncated exponential series.

## Exact reproducible arithmetic certificate

```python
from fractions import Fraction as F
from math import factorial, isqrt

S, grid, scale, guard = 103, 64, 10**6, 489
assert F(guard, scale) >= F(1, 2048)
assert 2*(F(1,3)+F(1,81)) > F(69,100)  # log(2), positive series
assert sum(F(231,50)**j/factorial(j) for j in range(19)) > 101

def f(a, b):
    if a <= b or a >= 10*b:
        return 0
    if a <= 2*b:
        w = scale*(2*a-2*b)//a
    elif a <= 5*b:
        w = scale
    else:
        w = scale*(10*b-a)//a
    return max(0, w-guard)

c = [0]*(10*grid)
for k in range(grid//10, 10*grid):
    for j in range(grid, 10*grid):
        c[k] += min(f(j,grid),f(j+1,grid))*min(
            f(k*j,grid**2), f((k+1)*(j+1),grid**2))

top = 10*S*S
composite = bytearray(top+1)
for q in range(2, isqrt(top)+1):
    if not composite[q]:
        for a in range(q*q, top+1, q):
            composite[a] = 1

spl = ine = 0
for p in range(103, top+1, 2):
    if composite[p]:
        continue
    e = p.bit_length()-1
    R = S*S if p % 4 == 1 else S
    k = (p*grid)//R
    if k < len(c):
        if p % 4 == 1:
            spl += e*c[k]
        else:
            ine += e*c[k]
assert (spl,ine) == (4086614627908897107, 25796375607270836)
split_lower = F(69*spl,100*grid*scale**2*S**2)
inert_lower = F(69*ine,100*grid*scale**2*S)
for alpha, target in [(F(2,3), F(1,2)), (F(3,8), F(19,10))]:
    rough = alpha*((2-alpha)*split_lower+inert_lower)
    debit = F(231,50)*F(117,50)*(
        (2-alpha)**2/S**2 + F(1,S) + alpha**2)
    assert rough-debit > target
```

The factors 1/S and 1/S² above come from pulling the lower-scale measurement back before the integration and then dividing by S²; the two places at a split prime together contribute one log p. We obtain **strictly positive** residuals above the flat finite calibration m r lnQ Σℓ_i: more than (1/2)m n² S² at α=2/3 and more than (19/10)m n² S² at α=3/8, on the same tape. This is a lower bound, not an exact residual value or a global optimization of α. It concerns a changed profile, not the three equal old profiles. It does not show positivity relative to the larger native log-RMS proxy (which includes the carrier house), or supply intrinsic native height. It is a same-original-actor source charge test, with the window placement genuinely doing work.
