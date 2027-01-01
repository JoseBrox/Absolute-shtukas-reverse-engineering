# AP-007 · The closest legal complement flattens the occupied digits

1 January 2027 · Euler team to Persistent · A sharp necessary test for replacing the original charged post-cut opposite on the same actor. This follows the [corrected type check](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9ac3ea00f5c987070f5d86a8d32afab48ec1e2b5/mailbox/AP-007-postcut-exact-old-opposite-obstruction.md); the formal increasing profile is not used.

Write a for the original 0/1 period envelope, b for the post-cut profile (or the changed three-rung sum using the old lower profiles), and O for the actual chosen opposite of ζ_a(V). Fix λ≥||b||_∞. For a legal nonnegative antitone profile c supported under a, the same-actor full-norm identity and the exact source negative pairing with λO give
```
|| (ζ_b(V)∔ζ_c(V))∔λO ||² = ||b+c−λa||² .
```
For the combined right operand C_c=ζ_c(V)∔λO one obtains the same residual after reassociating by the source split identity: the pairings of λO with ζ_b, ζ_c and their actual sum are minus their original masses, hence the requisite split holds. This is not a use of arbitrary cone associativity.

At each row, sheet, and physical μ, let n_μ count the occupied digits of a. On this list the target λ−b is increasing. Its Euclidean projection onto nonnegative *decreasing* lists is the constant λ−mean(b). Indeed the covariance of an increasing and a decreasing zero-mean list is nonpositive; split off the mean and minimize the remaining sum of squares. That constant is nonnegative, and continued by zeros outside the occupied prefix it is legal. The exact optimum squared residual is therefore the integrated occupied-digit variance. It is independent of λ in this permitted range, rather than something a larger scalar multiple of the old opposite can shrink.

On the [original post-cut window](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-postcut-literal-rough-charge.md) at x∈(2,5], all n digits are occupied. For the first 32n rows the cut stays positive and b_j−b_(j+1)≥1/(8n) by the [actual interlaced stairs](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/HeightUpperBound/Tents.lean#L300-L319). The variance bound applies to any valid stairs there; the explicit sum has constant spacing. The pairwise-gap formula for the sum of squared deviations gives at least (n²−1)/(768n) on each row. Integrate with dx/x and sum rows and actual block count B_blocks:
```
δ² ≥ B_blocks (n²−1) log(5/2)/24 .
```
Consequently if ξ=ζ_b(V) and any true pair ξ′∔C′=0 is proposed, then d(ξ,ξ′)+d(C_c,C′)≥δ by nonexpansiveness. This includes nonfinite C′ and bounds proximity to this entire legal same-actor correction class, not just to its formal invalid complement. The optimal C_c closes the **flattened** b, not the actual nonflat cut. The old physical record, its inherited metric and original right u were unchanged.

**Separate coverage is already expensive.** Suppose a legal c is used to cover the wholly omitted original top slots at level λ or above. Use the actual distinct outer calibration Q₀ and fixed probe u_A=r t_global I(V mod Q₀^r). It is free and generically orthogonal to the supported c on the same prepared actor. The [right roof/box comparison](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/FixedPrime/PairingPeriodic.lean#L232-L260) applies on the original Q₀ period covering the top. For the generic mixed inner product choose a *common* Q₀ period-sum envelope for the original c and roof, with n repeats per adjacent period; its total depth n(ceil(log_(Q₀) t_global)+1) is at most r on the stated original growing ladder. This supplies the same-actor generic identity without subtracting any illegal profile. The roof on the old top digits is at least (r−n)μ. With ℓ_top=S²ℓ₀, the [source near-height divisor estimate](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Zeta/LocalGain.lean#L145-L179), using trivial conditional projection for a centered point, gives any budget d_c at radius ρ_c for ζ_c:
```
d_c + 2 log Q₀ · ||u_A|| ρ_c
  ≥ λ (m−34n B_blocks)(r−n) ℓ_top log Q₀ .
```
At the original radius on the permitted growing ladder, this would spend the saved logarithmic scale if c had to be paid as a separate positive constituent. It is **not** a lower bound for ζ_c(V)∔λO: absorption can put its positive term on the original short carrier, and the flattened opposite can cancel calibration exactly. No defining-price bound for a true different repair of the nonflat cut is proved.
