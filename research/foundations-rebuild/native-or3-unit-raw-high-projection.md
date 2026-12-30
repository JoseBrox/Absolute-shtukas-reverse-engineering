# The raw high digit carries no limiting conditional component of the unit profile

Keep the original two-grade, five-label test [q and its actual unit shift](./native-or3-five-point-shift-contrast.md). In the same finite source stages write B=L+pK mod p² with the literal low and high digits. Write X_q=v_q(B) and Π_K for the source conditional projection onto the actual raw high digit. Then
```
||Π_K X_q|| → 0.
```
This is a norm statement about an actual bounded conditional projection, not an inference from tests against the information point of a growing alphabet. It rules out a common raw-high-only component as a route to strict positivity of the original unit-shift covariance. It does not show that the full unit-shift covariance vanishes.

## A comparison envelope on the same stages

Use the nonnegative profile a=(2,1) on (s,3s], zero outside. The target q has unit weights where present and is supported through m=(3√10/4)s<3s; a−q is a valid antitone ordinal profile (on overlap both grades have their nonnegative respective differences, and on the first-only strip the difference is (1,1)). The envelope is bounded by twice the complete two-grade ratio-three window. On an independent auxiliary uniform integer label R∈{0,…,8}, that window has full norm by the [integer residue-window theorem](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L287-L325), since R is uniform modulo 9. Restriction and scaling give full norm for a; the same holds for −R. This is a test of the same source spectral family at each stage, not a resampling of the original five labels or a new charged witness.

Here B is the full uniform ambient word, and L+pK denotes its reduction, not a nonuniform full word. Put S=B+R in that full stage, uniform independent of R. Apply the [source conditional-projection estimate](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/NearlyUniform/Extension.lean#L97-L111) with base S and shift −R, conditioning on S−R=B. The auxiliary join norm tends to the full norm of v_a by the [full-norm criterion](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Main.lean#L286-L310), so
```
||Π_B v_a(S)|| → 0.
```
Because K factors through B, the same is true with Π_K instead of Π_B. The needed direction follows from the projection-gradient inequality and Cauchy: with P=Π_K Y, one has ||P||²=⟨Y,P⟩≤⟨Π_B Y,P⟩≤||Π_B Y||||P||. No equality of iterated projections is used.

For the carry comparison only, apply exact two-grade truncation before evaluating the two uniform reduced words. The literal carryless word S₀=(L+R mod p)+pK is uniform with the same joint law with K as B. The source family is equivariant; a local permutation sending B to S₀ can fix K because K is the same function of either word. Thus the Π_K norms for v_a(S₀) and v_a(B) are identical. The discrepancy S−S₀ has carry probability 4/p. The bounded entropy continuity estimate costs at most 4√h₂(4/p), since the profile is bounded by 2 times the information unit. Together with contractivity this proves ||Π_K v_a(B)||→0 on the actual stages.

## Transfer back to the original profile

By the [source profile addition law](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/SpectralMeasure/Laws.lean#L131-L143), v_a(B)=X_q∔v_{a−q}(B). Put Z=Π_K X_q, a centered K-dependent point. Its angle with v_{a−q}(B) is nonnegative by the [centered-family order/pairing inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Lattice.lean#L61-L65) applied on uniform B: the latter is selfabsorbing and Z is a nonnegative centered family in that source order. Combining superadditivity and projection domination gives
```
||Z||² = ⟨X_q,Z⟩ ≤ ⟨v_a(B),Z⟩ ≤ ||Π_K v_a(B)||·||Z||.
```
This proves the claim without estimating an angle against the divergent norm of Info(K).

## On the shifted point, neither old digit alone survives

On the original five labels D, use the carryless representative L′+pK with L′=L+D mod p. Its two-and-higher-stage discrepancy is handled by the same norm estimate with carry 2/p; neither label nor old digit is replaced in the conclusion. The projection of v_q(L′+pK) onto K vanishes by the preceding theorem, since the joint law of (L′+pK,K) is unchanged.

For the other projection, K is independent of the joint (L,L′). The [conditional-independence inequality](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/ConditionalProjection.lean#L207-L216), applied with E=L′ and Z=(L,L′), bounds the pairing of the carryless shifted point with any L-dependent point by its pairing with A(L′), the actual low projection. The first prefix A is full on the original five labels. The reversed-shift near-uniform estimate gives ||Π_L A(L′)||→0. Choosing the L-projection of the shifted point itself as the test and applying the projection-gradient inequality therefore gives
```
||Π_L v_q(B+D)|| → 0,    ||Π_K v_q(B+D)|| → 0.
```
These are the two **individual** old digit records. They do not bound the joint (L,K)-projection or pairings against cone sums of separately dependent points.

## Stronger raw-axis gap

The previous [independent carry obstruction](./native-or3-unit-raw-digit-product-obstruction.md) rules out actual raw axis products. The new norm calculation gives a stronger bound. In the unchanged exact low projection A=Π_L X_q, the squared norm is W₀ and d(X_q,A)²=β by the additive high-slot calculation. For any stage-represented centered product P(L)∔Q(K) with error ε, project onto K to get ||Q||≤ε+o(1); the error term is uniform because it is ||Π_K X_q||. Independence gives d(P,P∔Q)=||Q||. Since P is low-dependent its distance to X_q is at least √β by the nearest-point property. Thus √β≤2ε+o(1), so the asymptotic gap for every such product is at least √β/2. For the canonical high factor (the dropped profile, of norm √β), projecting on K gives the stronger gap √β. This does not exclude nonlinear relabeling or prove a direct price on the real/prime marked actor.

The proof above and the independent carry proof have different inputs, and neither replaces the original marked output by the auxiliary nine-label comparison. Both source passes checked the exact signs, projection direction and typed scope. No Lean compilation is claimed.
