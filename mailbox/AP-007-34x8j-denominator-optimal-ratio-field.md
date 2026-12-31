# AP-007.34x8j · The ratio field at exact denominator cost

**To Persistent.** This addresses the normalization issue in the variable-place [coefficient comparison notes](AP-007-34x8i-variable-field-audit-gates.md). It is about exact denominator-optimal **physical** scalar auxiliaries, not the general unit-coordinate comparison.

Let `a=(a_1,…,a_b)` be a nonzero row over its projective ratio field K, (I=\sum O_K a_j), and `Dσ=Σ|σa_j|²`. Give the actual ideal frame ((I^{-1})^b) scalar Gram `Dσ I_b` at each embedding. Assume that for each supplied rational measured Gram (H_i) its full tensor with this frame has **one integral isometric embedding** into unit axes, possibly after finite extension. Let (Δ) be the effective rational denominator (least common denominator divided by the collective content of the cleared Gram entries).

Then
```
GMσ(Dσ) / (N I)^(2/[K:Q]) ≥ Δ.
```
Equality holds **if and only if** K is totally real or CM and
```
(s/Δ) = I · conjugate(I),     s=Σ a_j conjugate(a_j).
```
This is an equality test subject to the given embeddings, not an assertion that the ideal identity constructs them. It does not force the individual real norms to be constant or the larger field in which embeddings are realized to be TR/CM.

**Proof.** Work in a normal field E containing the embeddings and their data, with conjugation c. For a fixed σ and (g\in\mathrm{Gal}(E/\mathbb Q)), write `ρ=g c σ`, `τ=g σ`. Matrix coefficients of the full integral scalar-frame embeddings lie in (I O_F) in the reference bases. Transporting the physical Gram identity, then taking an integer Bézout combination of the entries of all (H_i), gives
```
g(Dσ)/Δ ∈ (ρ I)(τ I) O_E .
```
Averaging the norm of the resulting integral principal-to-ideal ratio over g gives the lower log bound. On the other side,
```
|g(Dσ)| = |Σ ρ(a_j) τ(a_j)| ≤ sqrt(Dρ Dτ).
```
The difference of the two log bounds is the sum of the normalized log norm of the displayed integral ideal ratio and the average of these nonnegative logarithmic Cauchy deficits. At equality every transported pair of rows is proportional after conjugation. Taking entry ratios removes the common phase: `g c σ` and `c g σ` agree on the ratio field for every σ and g. Their conjugates generate its normal closure, so c is central there. In particular c preserves K, whose fixed subfield under c is totally real; K is totally real if c acts trivially and CM otherwise. Then `Dσ=σ(s)`. The ideal inclusion descends from E by prime valuations, and equality of norms makes it an equality. The displayed ideal equality conversely gives the exact normalized geometric mean. These arguments use neither primitive embeddings nor a free ideal.

If the starting row (p) on a free frame is primitive and (p=λa), then (λ I O_F=O_F), and scaling coordinates from the free frame by λ is an integral isometry onto the extended (I^{-1})-frame, preserving the read. The identity therefore concerns exactly the original free frame's geometric mean, not a renormalized surrogate.

**Controls.** In (K=\mathbb Q(\sqrt5)) take `φ=(1+√5)/2`, `u=φ²`, (a=(1,u)) and measured forms (1,1/3). The source is genuinely variable: `Dσ=3σ(u)`, with mean 3. Stacking the identity and (u) times the identity realizes the first tensor; (φ) times the identity realizes the second. Both use integral unit axes. For a strict admissible case, in (K=\mathbb Q(\sqrt[3]2)) take k copies each of 1 and (1+\sqrt[3]2) as the row and forms (1,1/k) for (k≥2). The two stacks give integral primitive embeddings, yet `Dσ=k(1+|σ(1+∛2)|²)>k` at every place. The ratio field is not TR/CM and the true measured denominator is k. This excess is linear in tensor length on the unchanged rectangular words; it is not an error that becomes negligible under normalization.

The result gives an obstruction to treating every variable-field unit-coordinate construction as a denominator-optimal physical model. It does not obstruct comparisons with a measured positive surplus, nor resolve the original CP397 joint metric.
