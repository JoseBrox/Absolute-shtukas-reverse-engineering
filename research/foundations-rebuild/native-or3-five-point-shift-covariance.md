# An exact shift-pairing test for the five-point prefix

Keep the [literal five-point input and entropy-matched prefix \(q\)](native-or3-mixed-seed-primitive-digit-gate.md), with \(W=\log5\). At each actual generic spectral stage let \(v\) be its centered indicator family on the uniform finite ambient group. Use independent uniform \(B\) on this group and \(D\) on the literal five labels, and put \(S=B+D\) with the integer representative of \(D\) used as the shift. Both \(B\) and \(S\) are independent of \(D\). Write \(X=v(B),\ Y=v(S),\ P=\Pi_S X,\ Z=\Pi_D(X\dotplus Y)\). No additivity of the map from the five labels is asserted.

**Result.** With the actual ambient stage ultrafilter and \(c_k=\langle X,Y\rangle\), the intrinsic five-point profile is full norm if and only if \(\lim_{\mathcal U}c_k=0\). Every sufficiently advanced \(c_k\) is nonnegative. This does not evaluate that limit for \(q\).

## The arbitrary-shift decomposition

The source [arbitrary shift projection formula][extension] identifies \(Z\) with the join along the literal representative map, evaluated on \(D\). This is the actual representative of \(\operatorname{limitDigitFiltration}\), by the [uniform-label join formula][filtration]. Stage squared norms satisfy \(\|v\|^2=W\) eventually, since the indicator profile is in range and its log mass is \(W\). Let \(\nu_k=W-\|Z\|^2\) there. Because \(P\dotplus Y\) is centered and depends on \(S\), its projection onto the independent \(D\) is zero. Projection Pythagoras and the two nonexpansive maps give the exact nonnegative decomposition
\[
\nu_k=\|P\|^2
 +\big[d(X,P)^2-d(X\dotplus Y,P\dotplus Y)^2\big]
 +\big[d(X\dotplus Y,P\dotplus Y)^2-\|Z\|^2\big].
\]
This does not use a raw meet. The source [additive meet formula][lattice] assumes an additive map of groups, which the five integer representatives do not give on the cofinal stages of residue characteristic different from 5. Even the vanishing of the first term in this valid replacement does not by itself imply full norm.

## A bounded stage test that is both necessary and sufficient

Put \(A=\operatorname{Info}(D)\), whose squared norm is \(W\). At these stages \(v\le1\), so the source [information-absorption rule for arbitrary shifts][order] gives a common point \(F=X\dotplus A=Y\dotplus A\). By independent-label orthogonality and the cone identities,
\[
 \|F\|^2=2W,\quad \langle X,F\rangle=\langle Y,F\rangle=W,\quad
 \Pi_D F=A .
\]
Superadditivity and norm expansion then give
\[
 0\le d(X\dotplus Y,F)^2\le2c_k,
 \qquad d(Z,A)^2\le2c_k .
\]
In the other direction, the conditional-projection inequality on the \(S\)-dependent test \(Y\) gives \(c_k\le\langle P,Y\rangle\le\|P\|\sqrt W\). Thus
\[
 \tfrac12\big(\sqrt W-\sqrt{W-\nu_k}\big)^2\ \le\ c_k\ \le\sqrt{W\nu_k}.
\]
Taking ultralimits proves the equivalence, since \(\lim\nu_k=0\) is exactly the source full-norm criterion through the norm of the limit digit filtration. This is a bounded test on actual jointly realized stage points. A fixed positive unnormalized correlation against the ambient \(\operatorname{Info}(S)\) instead would not suffice, since its norm grows with ambient group size.

A different tempting shortcut fails even inside one numerical period. On the literal uniform four-point actor, take two ratio-2 windows both on \((s,2s]\), or one first-grade band \((s,4s]\) made of two adjacent ratio-2 windows. Both profiles are full norm by the source split criterion and both equal the same information point; both lie in \((s,5s]\). Their profile meet has only one ratio-2 window, of squared norm \(\log2\) rather than \(\log4\), also after fixed-place reduction. Thus an \(L\)-shaped profile overlap inside one period alone cannot give reduced meet preservation. It leaves the narrower five-atom source comparison open.

Two independent source checks; no computed positive or zero limiting covariance, no first-candidate verdict, and no charged-height conclusion.

[extension]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/NearlyUniform/Extension.lean#L97-L111
[filtration]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Lift/DigitPoint/DigitFiltration.lean
[order]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Order.lean#L153-L158
[lattice]: https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/ModuloPrime/Family/Lattice.lean#L177-L261

## Two calibration profiles on the same five labels

For one complete ratio-five first-grade window on the old representatives, the split norm criterion gives full norm. Its limiting shift pairing is therefore zero by the test above.

For the product of the two complete windows of the untruncated two-grade profile, the stage squared norm is instead \(W'=2H\), with \(H=\log5\) the unchanged squared norm of the five-label information point. The same indicator absorption gives a common \(F=X\dotplus A=Y\dotplus A\), now with squared norm \(W'+H\) and pairings \(\langle X,F\rangle=\langle Y,F\rangle=W'\). Hence \(0\le d(X\dotplus Y,F)^2\le H-W'+2c_k\), forcing \(c_k\ge H/2\) at every sufficiently advanced stage. This provides a strictly positive control for an evaluator of the actual source cone. It does not evaluate the entropy-matched prefix, whose squared stage norm is only \(H\).
