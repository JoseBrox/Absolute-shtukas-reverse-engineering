# Projecting onto the actual two-residue record does not increase charged height

Keep the widened CP397 actor \(V\), its [actual rough-prime and boundary probes](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/d74a03e678b2008c472ae081b6732cb640ff4329/research/foundations-rebuild/native-or3-same-actor-rough-prime.md#L34-L47) and the original residue convention. Let
\[
 J=(V\bmod Q^r,\ V\bmod p)
\]
denote both Gaussian components at both places, with the fixed normalization at \(Q\) from the [joint record proof](native-or3-near-height-frozen-records.md). Write \(P=\operatorname{condProj}_J\) in the same source cone. Let \(B(z)\) be the actual normalized sum of the boundary and rough local pairings against their fixed right probes. Let \(G\) be a source \(\operatorname{IsLocalSum}\) bound for \(B\). No cap change, new probe, or independent-place comparison is involved.

**Proposition.** If \((z,c)\) lies in the closure of the source bounded defining height pairs, then
\[
 (Pz,\ c+B(Pz)-B(z))
\]
lies in the same closure. Its net charge is exactly \(c-B(z)\). For either widened target \(y\) on this same actor, \(d(Pz,y)\le d(z,y)\), and the change in ordinary budget is at most \(Gd(z,Pz)\le Gd(z,y)\).

**Proof.** The joint-record residue argument is pointwise. Recover the exact boundary least representative \(A_Q\), then the first rough residue of the remaining \(W+C'\) in the original construction. Each coordinate has the bounded form \(Ra+c'\) with \(|a|\le12\), \(c'\in\{0,1\}\). Since \(R=p-102\), equality modulo \(p\) would give a multiple of \(p\) of magnitude at most \(2449<p\) in the difference \(-102\Delta a+\Delta c'\). It must vanish, and \(|\Delta c'|\le1\) forces \(\Delta a=\Delta c'=0\). Thus the given \(V\) is \(J\)-measurable. The reverse implication is simply taking its two residues. The actual boundary information point, the rough staircase digit probes, and both marked value digit points factor through \(J\); this concerns the existing named functions and not a replacement of \(E,Z\) or any cap.

If a source local permutation \(g\) fixes \(J\), it fixes every right probe. The [equivariance of local pairings][pair] therefore gives \(B(gz')=B(z')\) for every cone point \(z'\). Let \(H^B_M\) denote the source Lipschitz height with charge \(B\). The [conditional-height theorem][height] applies with this invariance for every \(M\ge G\):
\[
 H^B_M(Pz)\le H^B_M(z)\le c-B(z).
\]
The second inequality holds first on defining pairs by the defining infimum and then on their closure by Lipschitz continuity. For every ordinary penalization parameter \(\Lambda\ge0\), take \(M=\Lambda+G\). The [comparison of charged and ordinary heights][height] gives
\[
 H^0_\Lambda(Pz)\le B(Pz)+H^B_M(Pz)
                  \le c+B(Pz)-B(z).
\]
The [height-closure criterion][closure] proves the stated pair in the closure. The distance claims are the [nearest-point and nonexpansion properties][projection], since both actual targets are fixed by \(P\), together with \(G\)-Lipschitz continuity of \(B\).

Consequently, any search in this closure for witnesses near both fixed-sheet targets with the same net budget can be restricted to \(J\)-dependent cone points **with no loss**. For example, the infimum of \(c-B(z)+\Lambda\max_i d(z,y_i)\) is unchanged by that restriction, for every \(\Lambda\ge0\). For any projected pair in the closure, genuinely bounded defining pairs can approach its point and net charge arbitrarily closely. The theorem does not put those approximants in a single fixed stage, require that they individually depend exactly on \(J\), or provide new raw lattice maps. Resampling uniformly within each actual finite \(J\)-fibre does keep all its named functions pointwise, but a theorem identifying that raw resampling with the cone projection on defining lattices would be additional.

This is a lossless variational reduction for the actual charged comparison, not a way to subtract the interacting infinity flag, an upper bound at the required scale, or a proof of the common inherited metric. Independently checked by the native obstacle and construction passes. No Lean compilation claimed.

[pair]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/FiltrationCone/LocalPairing.lean#L150-L181
[height]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/Height/Lipschitz.lean#L193-L222
[closure]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Zeta/ApproximateHeightBound.lean#L58-L71
[projection]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Model/Gaussian/Model/ConditionalProjection.lean#L83-L108
