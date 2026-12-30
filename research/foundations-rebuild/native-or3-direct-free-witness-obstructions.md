# Two free-witness routes fail on the original charged actor

Keep the original widened CP397 actor, its fixed per-sheet targets y_i, the actual boundary line charge B_Q, and all existing rough probes B_R, so B=B_Q+B_R. The [direct moved-height reduction](./native-or3-direct-charged-correction-reduction.md) applies on exactly this actor. The following two obstructions use its actual lower-bound probes and free source geometry. They do **not** preclude a positive-ordinary-cost witness with a useful **net** charge, an unrestricted directly moved-height bound, or a construction preserving the full marked Gram.

## The original boundary probe forces positive ordinary price near each target

Let t_Q=r·2²⁴ Info(V mod Q^r) with both actual coordinates. It is the same right probe at both boundary places, their normalized weights sum to log Q, and t_Q has zero ordinary price. Applying the [source divisor-excess theorem](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/WittVanishing/DigitHeight/DivisorPairing.lean#L109-L136) to the rational integer Q, with this zero-price right argument, gives every closed ordinary defining pair (z,c)
```
c ≥ B_Q(z) − (log Q)⟨z,t_Q⟩ .
```
Indeed the auxiliary height of t_Q is zero, the left auxiliary height is at most c on a closed defining pair, and the divisor pairing gives exactly the two Q terms, not any rough term. Lipschitz continuity extends the inequality to the closed pairs. The zero integrand of the generic cross is exact for each original y_i: the right probe factors through the old Z, while the independent old E is full for the corresponding profile. Hence ⟨y_i,t_Q⟩=0 by the actual [independent full-norm rules](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FullNorm/Rules.lean#L146-L156), with equality from centered information acuteness.

Writing G_Q=(log Q)||t_Q|| and using the Lipschitz bounds for the two terms, every radius-r₀ closed pair about y_i must then obey
```
c ≥ B_Q(y_i)−2G_Q r₀ .
```
The literal [boundary lower on each sheet](./native-or3-same-actor-rough-prime.md) is B_Q(y_i)≥(log Q)(r−2)(17s_i/2), for s₀=1 and s₁=p/4. Since ||t_Q||=r·2²⁴√(2r log Q), a zero-ordinary-price pair must have distance at least
```
(r−2)(17s_i/2)/(2r·2²⁴√(2r log Q)) > 2^−31 s_i.
```
The strict inequality uses (r−2)/r>99/100 and √(2r log Q)<384. In particular no free ordinary pair is close at the requested ρ<2^−93, even after closure.

There is also a net lower bound. Subtract the **actual** B from the divisor inequality and add M times the radius. Since −(log Q)⟨z,t_Q⟩−B_R(z) is (G_Q+G_R)-Lipschitz and the generic term vanishes at y_i, this yields H^B_M(y_i)≥−B_R(y_i) for every M≥G_Q+G_R. Any proposed uniform upper D+Mρ must be compatible with that lower bound. Here B_R(y_i) is nonnegative by full-norm acuteness at the rough probes and the local sandwich, so this lower bound alone does not violate a proposed nonnegative net budget.

## Projecting a calibrated free endpoint onto a uniform retained record cannot repair the sheet

Use the original full uniform seed record S₀=(A,J_raw) and let S=Info(S₀). Take any **uniform** subrecord U of S₀ determining literal V (or the two actual residues, which reconstruct V). All actual h=a∔u, a=Ny_i and u here are therefore U-dependent; write I=Info(U). Consider the proposed correction obtained by conditioning the calibrated free endpoint onto U, adjusting its nonnegative scale t, and adding an arbitrary signed shift along the genuine full-record information line:
```
w = tI ∔ (−λ S),    t≥0, λ∈R,
```
where negative source directions use the corresponding authenticated opposite, not a formal negative for an arbitrary cone point. These are valid free ordinary directions and preserve all required original target reads.

If λ≥0, translate along the [actual split S-line](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/OppositeInformationPoint.lean#L46-L80). This gives d(h∔w,a)=d(h∔tI,a∔λS). The left point is U-dependent. By the [uniform information projection](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/InformationPoint.lean#L119-L133), Π_U S=I. The ordinary [conditional sum rule](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/ConditionalProjection.lean#L99-L113) applies with the U-dependent a, because its actual full-norm mass pairing against S and I is the same. Therefore applying Π_U to both sides bounds the distance below by d(h∔tI,a∔λI). This is not a distributivity assertion for arbitrary cone sums. If λ<0, add −λS on the left before projecting. The same projection rule applies since h∔tI has the same pairing against S and I: each splits the relevant free information line and the I–S pairing equals H(U). This yields the same signed difference t−λ in the I-line.

The exact distance in the split I-line has square
```
||u||² + (t−λ)² H(U) + 2(t−λ) Mass(u).
```
One way to check the cross term is to use the exact free-line translation and the [cone inner rotation](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/ForMathlib/CatZeroCone/Associativity.lean#L56-L74) for the common a, with full-norm info pairing of u equal to Mass(u). It applies in either sign of t−λ by first moving the signed term to the other side. Optimize the displayed quadratic over the real difference. The record U determines V mod Q^r, uniformly distributed on its two Gaussian coordinates, so H(U)≥2r log Q. The full-norm profile for u is supported on the two original log-width log 5 windows; Cauchy in log measure gives Mass(u)²≤2 log 5·||u||². Thus
```
d(h∔w,a) ≥ ||u||√(1−(log 5)/(r log Q)).
```
Even arbitrary t,λ cannot correct the geometry in this class. In the proved small-N range (both sheets), N≤s_i and ||u||²≥(435/16)s_i², so the normalized lower distance exceeds 5, while the desired normalized ρ is below 2^−93. This is a geometric obstruction to this admissible uniform-single-record wrapper, **not** to arbitrary nonuniform, nonnested, or genuinely priced corrections. Neither this class nor the boundary test supplies the original directly charged upper.

The same distance bound extends to a finite nested chain of uniform retained subrecords U₀⊆⋯⊆U_m on the same seed, each determining the literal V, with a nonnegative linear sum of their information points and one signed full-line shift. Each uniform quotient has constant fibre cardinality. A choice of coordinates within its fibres gives conditional independent uniform successive fibre labels, without replacing the subrecords themselves. The [source entropy-cone addition and projection laws](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/InformationPoint.lean#L80-L97) express their information points as I(U₀) plus the appropriate independent suffix. After moving the signed full shift to one side as above, projection onto U₀ leaves the sum of the coefficients multiplying I(U₀). The same quadratic lower bound follows. This argument needs a common nested uniform refactorization; it does not apply to arbitrary overlapping records.
