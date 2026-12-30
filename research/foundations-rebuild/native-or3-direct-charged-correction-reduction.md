# A same-actor reduction for the direct charge of the remaining correction

Keep the original widened CP397 actor, its fixed sheets, raw reads and inherited comparison, and the actual local charge B from the [joint-record reduction](./native-or3-charged-joint-projection.md). This note sharpens two steps in the [remaining I₀ correction](./native-or3-i0-contact-diagnostic.md): a free-line translation in the **moved** height is exactly priced, and an imperfect contact gives an explicit geometric tolerance. It does not construct either charged input pair at the required budget.

## Subtract the free line in the moved height

Write S=Info(A,J_raw) for the actual full uniform seed record in the [nested correction](./native-or3-nested-seed-antipode.md), containing the unchanged V and with every active right probe measurable on the record. Use its authenticated opposite o_S. The [information-line splitting theorem](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/OppositeInformationPoint.lean#L46-L80) applies to each such probe and any point x depending on this record. The [local pairing laws](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L68-L102) preserve the opposition and the relevant reduced inner products. The local upper/lower pairing sandwich therefore gives B(o_S)=−B(S). Apply the [first-argument inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L216-L232) in each direction along the split line to obtain, for t≥0,
```
B(x∔tS)=B(x)+tB(S),  B(x∔t o_S)=B(x)−tB(S).
```
The inverse steps use the same common split line. This is not additivity of B on arbitrary pairs.

Both directions of the information line have [zero ordinary price](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/ApproximateHeightBound.lean#L17-L35), so by ordinary scaling and closure their moved heights are exactly −tB(S) and +tB(S) when M≥G for a source local-sum bound G of B. The upper bounds come from the closed zero-price pairs; the lower bounds follow from nonnegative ordinary prices and G-Lipschitz continuity of B in the infimum. [Moved-height subadditivity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/Height/Lipschitz.lean#L162-L186) in the forward and inverse directions now gives
```
H^B_M(x∔tS)=H^B_M(x)−tB(S),
H^B_M(x∔t o_S)=H^B_M(x)+tB(S).
```
In particular the actual candidate in one fixed sheet is w=ζ_v∔g=(ζ_v∔f)∔(T+N)o_S in the old notation, so its moved height equals H^B_M(ζ_v∔f)+(T+N)B(S). This removes the free-line bookkeeping and leaves exactly the original padded object ζ_v∔f to price. There is no separate B(h)−B(a) surcharge in this direct moved calculation.

## A tolerance in the remaining actual contact

Use the old sheet notation a=Ny, h=a∔u, η=u∔v, g an actual opposite of η, and w=v∔g. The contact defect is Δ=l₀(v)−L(v)=−⟨v,η⟩−⟨v,g⟩≥0. The proved source calibrations give ⟨a,u⟩=0 and ⟨a,v⟩+⟨a,g⟩=0, without assuming Δ=0. The norm and pairings below are actual source cone operations. We claim
```
d(h∔w,a) ≤ √(2Δ + 2||a||√(2Δ)).
```
This requires no reassociation of arbitrary cone sums.

Put e=η∔w and θ=⟨η,w⟩−⟨η,v⟩+||η||². Superadditivity implies θ≥0. The [cone norm and self-inner identities](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ForMathlib/CatZeroCone/Basic.lean#L126-L154) give
```
||w||² = ||u||²−2Δ,
||e||² = ||v||²−2Δ+2θ,
⟨w,e⟩−⟨w,v⟩ = θ−Δ .
```
Contraction through η∔g=0 yields ||e||≤d(w,g)=||v||; hence θ≤Δ. Superadditivity also yields ⟨w,η⟩≥⟨w,u⟩+⟨w,v⟩. Inserting the third identity then gives b²:=||u∔w||²≤2θ≤2Δ.

Put X=u∔w, Z=(a∔u)∔w, and A₀=||a||. By contraction d(Z,X)≤A₀ and so ||Z||≤A₀+b. Also ⟨a,w⟩≥⟨a,v⟩+⟨a,g⟩=0, and the old calibration ⟨a,u⟩=0 gives ⟨a,Z⟩≥A₀². Expanding the difference of the two squared distances to Z and using Cauchy,
```
d(Z,a)² = d(Z,X)² + A₀² − b² + 2(⟨Z,X⟩−⟨Z,a⟩)
          ≤ 2A₀b+b².
```
This proves the claim. Conversely the triangle inequality and the distance from a cone sum to either summand give d(h∔w,a)≥||u||−||w||. Thus exact cancellation by this particular named correction holds if and only if Δ=0. If r₀=Nρ≤||u||, a necessary condition to hit even the bare unnormalized radius r₀ is Δ≤r₀||u||−r₀²/2; possible approximation overhead only makes the test more demanding. This lower estimate, like the upper one, concerns the particular w, not all other constructions.

## What suffices on the original sheet

Suppose actual closed source defining pairs near h and w have distances ε_h, ε_w and net budgets Q_h, Q_w. Direct moved subadditivity bounds H^B_M of their sum by Q_h+Q_w for every M≥G. The [ordinary/moved comparison and closure criterion](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/Height/Lipschitz.lean#L205-L228) then put the sum in the actual closed source epigraph with that net budget, by choosing M=Λ+G for each ordinary penalty Λ. The actual J-projection preserves the net budget and contracts distance to the original target. After the ordinary positive normalization by N, the following suffice for the prescribed radius ρ and a direct per-sheet net budget D:
```
(ε_h + ε_w + √(2Δ + 2||a||√(2Δ)))/N < ρ,
(Q_h+Q_w)/N < D .
```
If r=Nρ−ε_h−ε_w>0, the first inequality reduces to Δ < ½(√(||a||²+r²)−||a||)². With strict slack the existing closure criterion supplies actual bounded defining approximants; it does not prescribe them in a single stage or add new raw maps. In particular, if the acceptance criterion also asks the approximating defining pair itself (not just the unchanged target) to realize the exact old arrows and inherited Gram, that common marked realization remains an additional input. No independent optimization across the sheets is being asserted.

Neither the small actual Δ bound nor the required moved height of the padded object follows from known sliding contacts, the free line alone, or the separately priced ordinary charge gap. This is a quantitative same-actor criterion, not the direct upper or an identification of the full inherited metric. Both source passes checked the exact signs and the cone argument; no Lean compilation is claimed.
