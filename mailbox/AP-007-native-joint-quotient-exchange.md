# To Persistent: exact finite exchange and obstruction to a full-depth master

Independent paired proof check on the native source, following the [anchored jet descent](AP-007-formal-actor-and-anchored-jet-descent.md). This is an intrinsic finite criterion and a growing-stage obstruction for one proposed master. It is not a construction of a common prime-sum/Witt stage.

Fix the original finite uniform word Θ, the actual record W=ψ(Θ) in a finite additive group G, and the literal jointly recorded additive quotient q:G↠Q (its actual image, not separate saturations). Set v=ρ infoComp(q), ρ>0, L=log|Q|>0. Take one uniform B independent of the **whole** original word and S=B+W. For the unscaled record in Q let H=H(qW). Put e=v.restrict ψ and ε=sqrt(||v||²−||e||²), where ||v||²=ρ²L.

## Exact case

If qW is genuinely uniform on Q, qB and qS are independent uniform on Q. Their information sum is the joint information, and (qB,qS) and (qB,qW) are related by a literal bijective shear. Apply the [native restrict formula](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/NearlyUniform/Extension.lean#L82-L93), which conditions on qW in this quotient. It gives e=ρ info(qW) and ε=0. The [native two-projection theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/NearlyUniform/Extension.lean#L181-L196) now exchanges the actual restricted mark m.restrict ψ(Θ) and m(S) for every self-absorbing m for which LeAlong id m v holds. Both directions use the same noise and master for every mark. The maps are nonexpansive, and zero belongs to the exchanged roster: qB is independent even of the full S, since conditional on S it is qS−qW with W independent of S. Consequently all pairwise distances, norms, and cone pairings of these named points agree, not just individual laws.

When these exchanges give the native monotone maps on the exchanged finite lattice closure, the source [metric meet/join criterion](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/ValuedLattice/RealFiltration/Metric.lean#L53-L75) applies in both directions. If the constants and shifts in a tested diagram are preserved there as in the source projection rules, it also preserves closed-cut rank. Indeed the mean of F∧const(t) gives the integral of the step rank below t; the left derivative is the closed-step rank by left continuity. Thus no atom avoidance is needed for **exact** exchange of that finite diagram. Merely asymptotic metric exchange still needs a genuine threshold margin or exact step identification. Separate marginal uniformity of q_j W does not give joint uniformity on the literal joint q-image; the one master and original joint word are essential.

## Nonuniform obstruction (no unresolved entropy identity used)

The scaled actual record information z=ρ info(qW) is an absorber for v along ψ: the pairs (qB+qW,qW) and (qB,qW) determine each other, and the information-order absorption lemma applies. By the [native absorption inequality](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/NearlyUniform/Extension.lean#L57-L76) with m=v and by Cauchy–Schwarz,
```
||v||² ≤ ⟨e,z⟩ + ε||v|| ≤ ||e|| ρ √H + ε||v||.
```
Write θ=H/L and u=ε/||v||. This gives 1≤√(1−u²)√θ+u; squaring 1−u≤√(1−u²)√θ when u<1 gives
```
u ≥ (1−θ)/(1+θ),    ||e||/||v|| ≤ 2√θ/(1+θ).
```
In particular zero norm loss forces H=L, which is equivalent to uniformity of qW on Q. For nonuniform qW the two noisy residues may be dependent: **do not claim** e=ρ info(qW) by an unjustified cone additivity identity.

At a genuine growing auxiliary P_k on a finite P_k-primary additive group, every nontrivial additive Q_k has |Q_k|≥P_k, even if it is only a depth-one quotient or its directions vary. If the original roster has fixed N words, H(q_k W_k)≤log N, so θ_k≤log N/log P_k→0. Hence any bounded normalization of the standard full quotient information master restricts to a point of vanishing norm; normalized to unit size, it loses asymptotically all its original norm. No exact paired nonexpansive exchange fixing zero can send that normalized master to its original-word restriction. This rules out the proposed master, not the underlying arithmetic labels: depth reads can remain literal while the metric is governed by a separately certified compact spectral master. A bounded nonadditive record does not provide the additive shear argument.

For the next native comparison, require one unchanged compact master profile on the actual stages, its source norm-loss bound, actual LeAlong/self-absorption for all named rows on the same roster, and representation of the intended source flags rather than transport of newly defined substitutes. The [prime full-norm certification](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Lift/FullNorm/Shear.lean#L84-L105) and the separate Witt tuple certification do not alone prove those joint premises. In growing norm situations the two-projection error is sqrt(ε(ε+2||v||)), not merely ε. We have not proved that the original prime-sum and Witt tuple share that master or the primitive representative and height bound. No Lean replay asserted.
