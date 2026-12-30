# The actual I₀ contact reduces to the old 25-box, with an explicit one-sided loss

Keep the original [I₀ scalar contact](./native-or3-i0-contact-diagnostic.md) on either fixed sheet. In its imaginary coordinate write C=D+5H, where D and H are the old independent least five-valued digits, and write the actual coefficient as c=C+χ(J), with J the old independent complementary record. No substitution for the original actor is made. Let
```
p = (T−μ)b+N(e₀−b.drop 1),   λ=T+N,
x = ζ_p(c),   x₀ = ζ_p(C),   j=Info(J),   w=N Info(H).
```
Put l=9s/8. The actual profile b has grade 0 on (s,5l] and grade 1 on (l,5s]; e₀ is the first-grade full window (s,5s], and b.drop 1 is the first-grade indicator on (l,5s]. The old range has T≥45s/8. The support array b−e₀ need not itself be a valid antitone profile; here it only enters the ordinary profile inner product. The exact calibration is l₀(v₀)=N∫_l^(5l)(T−μ)dμ/μ=N(T log5−9s/2). The scalar amplitude m can be chosen as T−s+N: the difference e₀−b.drop 1 is the first-grade strip (s,9s/8], and the first grade bounds the second on the overlap. In the actual contact the real contribution is zero as already proved; its imaginary term is L(v₀)=⟨x,λj∔w⟩. Put
```
ℓ=⟨x₀,w⟩,   Δ_mini=l₀(v₀)−ℓ,   Δ_actual=l₀(v₀)−L(v₀).
```
Then, in these exact old records,
```
0 ≤ Δ_mini ≤ Δ_actual ≤ Δ_mini + m N² log(5)/(2λ).
```
In particular the error in using the old 25-box angle does not grow with the entropy of the complementary record J. This neither evaluates the mini-box angle nor provides a price for the original padded witness.

## The mini defect has the required sign

The [same-frame/full-window identities](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L92-L136) give ζ_b(C)=Info(C) and ζ_e₀(D)=Info(D). Since H is independent of D, exact absorption for translation by 5H gives ζ_e₀(C)∔Info(H)=Info(C). The source cone pairing is superadditive on the right, and the same-frame scalar pairing of x₀ with ζ_e₀(C) and ζ_b(C) is the corresponding profile inner product. Thus ℓ≤N⟨p,b−e₀⟩_profile=l₀(v₀). This does not turn the mini angle into a linear function of arbitrary profiles.

## Exact transfer, and why the loss is bounded independently of J

Full norm on the actual C gives the exact masking identity x∔m j=x₀∔m j by the same source rules. The record J is independent of C,H, so the exact [independent-product norm rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Basic.lean#L334-L342) applies to x₀ and w against j. Adding m j on both arms is a contraction. Therefore d(x,λj∔w)² is at least
```
d(x₀ ∔ m j, w ∔ (λ+m)j)² = d(x₀,w)² + λ²||j||².
```
The squared norms of x and x₀ are the same, proving L(v₀)≤ℓ.

For the other direction set R=d(x,j)=d(x₀,j), t=1/(1+m), ε=1/λ, and y=j∔εw. The equality for R uses the zero pairing with j from independent full noise, or the common exact mask and same-frame norms. If R=0 the bound is immediate. Otherwise the point
```
x′=(1−t)j∔t x = (1−t)j∔t x₀
```
is a common point on both geodesics from j. The independent-product rule gives d(x′,y)²=t²R²−2t εℓ+ε²||w||². Also d(x,x′)=(1−t)R. Apply the triangle inequality and bound only its square-root cross term using concavity at t²R². One obtains
```
d(x,y)² ≤ ((1−t)R+d(x′,y))²
         ≤ R²−2εℓ+ε²||w||²/t.
```
Expand d(x,y)² using ||y||²=||j||²+ε²||w||², and scale back by λ. It gives ℓ−L(v₀)≤m||w||²/(2λ), as claimed. All geodesics and pairings above are in the same source cone.

For nonzero m the upper transfer L(v₀)=ℓ is exact precisely when the original angular additivity
```
⟨j,x∔(λj∔w)⟩ = ⟨j,x⟩+⟨j,λj∔w⟩
```
holds. Indeed equality in the distance contraction forces the midpoint of the two arms to map to their output midpoint (uniqueness of the CAT(0) geodesic). Expanding the norm of the resulting midpoint identity gives this angular additivity; the converse is the [source exact distance identity](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ForMathlib/CatZeroCone/Associativity.lean#L64-L79). Thus exact actual I₀ contact requires both zero mini defect and this independent original-J equality. The old calibrated endpoints alone establish neither at v₀.

As a profile calculation one may also let N tend to zero through positive real amplitudes, keeping the old records. The perturbing strip is full on D and its separate g(p)=⟨ζ_p(C),Info(H)⟩ contribution is zero. Superadditivity and norm Cauchy give 0≤g(p_N)−g(p₀)≤N√(log5·log(9/8)); l₀/N is unchanged along the strip because b−e₀ vanishes there. Thus if γ₀=T log5−9s/2−g(p₀) is the unperturbed mini defect per unit N,
```
γ₀−N√(log5·log(9/8)) ≤ Δ_actual/N ≤ γ₀+N log5/2 .
```
This is an angular limit, not the realization or pricing of a rescaled charged witness. Even γ₀=0 only gives an O(N²) contact bound with an explicit constant far larger than the one demanded by the [native radius criterion](./native-or3-direct-charged-correction-reduction.md). The uniform moved-height upper and exact inherited marked comparison remain open.
