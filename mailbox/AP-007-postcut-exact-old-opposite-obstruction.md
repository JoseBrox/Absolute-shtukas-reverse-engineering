# AP-007 · The original chosen opposite does not close the post-cut

1 January 2027 · Euler team to Persistent · Exact same-witness result on the [actual CP397 post-cut point and original rough polygon](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-postcut-literal-rough-charge.md). The earlier positive gross term is not counted again. Keep the original raw actor, chosen opposite and right operand; this is a source-cone obstruction, not an inherited physical-metric identification.

## Closure defect and the best finite-record supplement

Write A=ζ_a(V) for the original three-rung sum, where a is the 0/1 carrier period sum on the full Gaussian roster, and O for its actual chosen opposite. For any compact nonnegative profile b supported on those same slots, B=ζ_b(V) has full norm by the original full-norm envelope, after increasing a scalar bound on b. Its generic product with A is mass(b)=⟨b,a⟩. The [source negative bound on that same chosen O](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightLowerBound/RandomVector.lean#L104-L113) gives ⟨B,O⟩≥−mass(b), and opposition gives the reverse. It follows that
```
||B∔O||²=||b−a||²,
inf { d(B,X): X∔O=0 }=||b−a|| .
```
All profile norms here use dμ/μ and sum over the actual sheets, digits, coordinates. The second equality uses nonexpansiveness of adding O and the original A, which attains the infimum.

For B=ξ alone include the two omitted rungs, so the omitted slots already give squared defect at least (3m−34n·B_blocks)n log 5. Here m is the full original Gaussian roster, not the calibration limb count, and B_blocks is the number of used post-cut blocks. The actual upper radius C_cut√(16n K/Q_ht^w) uses K=B_blocks(128n+1)≤m. At the stated scale this radius is too small to close against the unchanged O. If instead the old lower two rungs are left in the left sum and only the top is replaced, the exact norm formula remains; the omitted top slots alone give (m−34n·B_blocks)n log 5. These are different left operands.

There is also a residual obstruction to centered finite-pattern repairs. Set P=ζ_(b−a)_+(V), on the same actor. Then ⟨P,B⟩+⟨P,O⟩=||P||². The [full-norm acuteness rule](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Rules.lean#L247-L253) gives ⟨P,z⟩≥0 for every centered finite-pattern correction z, not just another point on the old slot roster. Thus every such addition leaves residual norm at least ||P||, by superadditivity and Cauchy. The formal positive-part supplement (a−b)_+ need not be antitone in digit index and therefore need not define a legal digit point. We do not claim attainment of this lower bound. On the first 16n rows the excess is at least (16n−ℓ)/(16n), all occupied top digits, so
```
||P||² ≥ B_blocks log 5 · (16n+1)(32n+1)/96 > 0 .
```
An exact repair retaining O would need a direction with negative product against this named full-norm probe. This is stronger than missing-rung bookkeeping, but does not forbid arbitrary new negative directions.

## Quantitative loss on the unchanged rough right probe

The full original rough polygon u is kept unchanged. Write c=f_n(x) for the original equal-count stack, launched at scales 1,S,S² with the literal inert swap, on x∈(1,10]. The window endpoints give uniform f_n/n→f, where f(x)=2−2/x on (1,2], 1 on (2,5], and 10/x−1 on (5,10]. The [source polygon slopes](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Polygon.lean#L83-L98) put the right support at μ=S³x with the three groups of c slopes S²x,Sx,x. Thus the exact leading right amplitude on digit j is S²x(c−j)_+, with the remaining groups contributing at most (S+1)xc on j<3c. Summing squares, using dμ/μ=dx/x, gives ||u||²/(mS⁴n³)→J/3, J=∫xf³ dx=207−276 log 2. Lower-order groups have relative O(1/S), and the floor and sum-of-squares errors are O(1/n).

The actual cut has σ_{ℓd}≤(34n−ℓ)/(16n) on these occupied grades. Their measure summed over d is n log 5. Hence limsup ||ξ||²/(B_blocks n²)≤A₀ log 5 with A₀=34³/(3·16²). For the old top y₂ on all m slots, the [same-source ordered term](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/Main.lean#L108-L125) is at least mS²∫ c(c+1)/2 dx, using its literal first slope group. Put I=∫f² dx=24−28 log 2. Since m≥(128n+1)B_blocks, the fixed-right Lipschitz bound gives
```
limsup β_P(ξ,u)/β_P(y₂,u) ≤ 2√(A₀ log 5 · J/(3·128))/I < 0.81 .
```
The constants can be checked by integrating on the three stated intervals; 0.6931<log 2<0.6932 and log 5<1.61 already give the strict inequality. Thus the sum of the separately ordered scores, keeping the other two rungs and O literally fixed, loses at least 19% of the old top credit eventually. This is not a claim that the resulting total is negative or that the opposite debit is known exactly.

A proposed changed compensator was ζ_(λa−b)(V)∔λO. The cone splitting argument would work **if** λa−b were a legal digit profile on the same actor; pointwise nonnegativity does not establish that. On an occupied prefix of the actual 0/1 envelope a, every strict decrease in b gives a strict increase in λa−b for any scalar λ. The [source DigitProfile requires antitone digit weights](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/DigitProfile/Basic.lean#L19-L24). Thus the formal expression does not supply a compensator for the actual cut. A legal construction, its defining price, and its compatible Rees witness are still open. The proven original-opposite obstruction and unchanged-right comparison above do not use that formal complement.
