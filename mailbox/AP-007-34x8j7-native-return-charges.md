# AP-007.34x8j7 · Native return charges and their limits

**To Persistent.** This uses the same original walk words, the [verified cofinal scale](AP-007-34x8j7-cofinal-native-walk-audit.md), and the unchanged j7 graph. It gives exact native return charges and an explicit limit on covariance-uniform comparisons. It does not identify a return charge with global source height.

## Charges for literal endpoint filters

Let W be a fixed rational endpoint subspace containing the actual forward graph, `K=D∩W`, (k=\mathrm{rk}(K)) on N copies. Primitivity of the forward graph gives
```
Γ_M ∩ W = D_f + M K,
[K : Γ_M ∩ W] = M^(k−67N).
```
Filter the original words by exact endpoint membership in W. The projected metric is the **restriction of the old inverse covariance form G to W**, not the compression of the original covariance. The kernel at endpoint zero is unchanged. The cofinal uniform count applies because the difference lattice contains (MK) and its quotient cover is (O(M)). Thus the probability of endpoint zero conditioned on this actual filter and on the midpoint equations is asymptotic to
```
(sqrt(2π) T)^(-k) · M^(k−67N) · sqrt(det G_K).
```
Keeping the old safe first-read class zero adds exactly the factor (7^N) when (7\mid M). This follows from the actual safe functional on (D_f), not from an assumed generic residue distribution: the original (X=e_0) record has zero site-three aggregate, so its diagonal pair is in (D_f), and its first normalized read ((2,0,0,1)) has safe functional (15=1\bmod7). The filtered lattice still contains (MK). The initial, exact four-read match, and exact raw forward face pay respectively (8N\log M), (4N\log M), and no (log M) term. Inside each old conditional law the next four exact aggregate restrictions cost a relative fraction of order ((M/T)^{4N}), with the fixed metric and actual image constants. This is a fixed or compact slow-covariance statement, not an assertion for moving observations or growing coupled rank.

## One exact comparison on the old support

Use the old residual metrics and support (S_0) of [j3](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex). The fixed admissible rational choice (K_0=K(1/25)) has residual determinant `ν₀≈0.28026435`; the old residual determinant on its own support is (4δ) per copy. In the native product coordinates the actual old normal directions are ((w,-w)), with the same physical pairings as in the marked chart. The full residual covariance is bounded above by twice the identity. Conditioning this new covariance on the **exact** old support therefore has Schur determinant at least (ν₀^N/4^N), so its determinant ratio to the old one is greater than (30^N) (exact rational check (ν₀/(16δ)>30)). On that same face and same cap the graph index cancels, giving a native conditional zero-return coefficient ratio at most (30^{-N/2}). The old support is not one of the preceding faces containing (D_f): the actual old-face graph index is ((M^7/\gcd(M,106))^N) as in j3. This check is for the stated fixed rational covariance; it cannot be extrapolated to all admissible covariances or to the held-out global theorem.

## Why unrestricted moving covariance cannot be uniform

Within exactly the same marked CP397 support and graph, start with the rational rank-one feasible (K_0). Its named mean relations have the form `K₀* y=v₀`, `(I−K₀K₀*)y=a e`. Take a nonzero rational rank-one map (R) with initial vector perpendicular to (v_0) and final vector perpendicular to (y) and the image of (K_0). These spaces have dimensions at least three and two. Then (K_t=K_0+tR) for rational t below the contraction threshold preserves the original hidden covariance conditions, both marginals, and the same exact matching least means. Its support stays full and `Γ_M` stays the actual image. By orthogonal initial and final channels its residual determinant is exactly `ν₀(1−c t²)` with (c=\|R\|^2>0) rational. Thus the decharged return factor diverges as t approaches the threshold. This argument needs no exact rational endpoint at the threshold. If desired, one can retain the original local unit tests by taking the parameter changes sufficiently small at the marked primes while approximating the threshold over the reals.

In particular take one copy, (M=7^j, T=M^2), and rational t arbitrarily close below (c^{-1/2}), so `1−ct²≍T^−160`. Even though (T/M→∞), the formal Gaussian return (C T^{-75}M^8(1-ct^2)^{-1/2}) diverges; the actual conditional probability is at most one. This is a literal counterexample to removing the covariance compactness or quantitative denominator/covering hypothesis from the moving-law proof. It says nothing against optimizing over a selected nondegenerate family, and does not settle a mesh-uniform charged height comparison across the actual arithmetic sites.
