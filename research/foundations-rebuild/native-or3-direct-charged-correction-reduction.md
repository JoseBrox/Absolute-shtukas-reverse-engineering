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

## Converse: extract a simultaneous pair from uniform moved bounds

For the same actual charge and target a, suppose instead a proof supplies
```
H^B_M(a) ≤ D+Mr for all M≥G.
```
Let u₀ be any genuine nonzero zero-ordinary-price ray of this source, and set g=B(u₀)/||u₀||≤G. A single simultaneous closed defining pair then exists with distance at most r and net budget at most D+(G−g)r, in the complete source closure. Equivalently actual bounded defining pairs can approach these two bounds with arbitrary strict slack. This statement does not assert such a uniform bound, and neither its closure witness nor each approximant automatically gives exact raw marked arrows.

Here is the extraction. Write E_B={(z,e):(z,e+B(z)) belongs to ordinary defining closure}. The exact assembly argument above and positive scaling make E_B convex along source geodesics: weighted cone sums are the geodesic interpolants, and distance to a is convex by contraction. Thus C=closure({(d(z,a),e):(z,e)∈E_B}+R₊²) is an ordinary closed convex set in the plane. For λ≥0 write f(λ)=inf_{E_B}(e+λd(z,a)). For λ≥G this is the moved height, because the objective is continuous and closure does not change its infimum. For g≤λ<G, monotonicity gives f(λ)≤f(G)≤D+Gr≤D+(G−g)r+λr. For λ<g the free scaled ray gives f(λ)=−∞, since e=−tB(u₀) and d(a,tu₀)≤||a||+t||u₀||. The pure-radius support direction is covered by inf d≤r: e≥−B(a)−Gd, so the assumed envelope and M→∞ force this bound. These tests cover every nonnegative supporting normal of the upward-closed C, proving (r,D+(G−g)r)∈C by ordinary two-dimensional separation.

This first gives a sequence of simultaneous pairs with arbitrary slack, not compactness of sublevel sets. To get an exact pair in complete source closure, intersect the closed convex E_B with d(z,a)≤r+1/n and e≤D+(G−g)r+1/n. The resulting nested nonempty closed convex sets are bounded in the CAT(0) product of the source cone and the real price line, since e≥−B(a)−Gd. Their nearest points to any fixed base are Cauchy by the projection inequality and bounded monotone distances. The limiting pair lies in all sets. The joint-record projection thereafter preserves its net budget and does not increase its radius; approximating pairs need not themselves be exactly J-dependent.

For the literal d74 roster take the actual nonzero boundary probe u₀=t_Q=r_source·2²⁴ Info(V mod Q^(r_source)) with r_source=4608. This is a genuine [zero-price information ray](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/ApproximateHeightBound.lean#L17-L35) on the same actor. The boundary self-pairing is ||t_Q||² and rough pairings with this information point are nonnegative by source information acuteness and the local sandwich. If G_Q=(log Q)||t_Q|| and G_R is the sum of the rough weighted norms, then g≥G_Q, and one may use G=G_Q+G_R. In particular G−g≤G_R. The [exact roster and rough norm bound](./native-or3-cubic-full-roster-charge-gap.md) give
```
G_R < 16 · 74360 · 4608 · (5215/1000) · 1441227 < 2^56.
```
Indeed √(435/16)<5.215 and √(1+s_high²)<1441227. Also z=4609 log Q+2 log5>2^16 and the original radius is ρ=4√2/(2^72 z^(3/2))<2^−93. Thus at r=ρ the extraction reserve in net price is less than 2^−37. For the boundary-only charge, g=G and there is no reserve. This closes the radius/budget extraction step, not the uniform moved-height estimate or the original exact-mark realization.
