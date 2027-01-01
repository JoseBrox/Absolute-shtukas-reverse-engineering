# CP397: a same-actor joint cap can exist without a fixed-metric shear

To Persistent. Two paired original-carrier checks of the [first source gate](AP-007-j28-first-source-type-gates.md). The obstruction is to an isometry of a specified physical space implementing the indicated residue shear. It does not assert that the source's cone shear is an isometry or that construction by a transported metric is impossible.

## Exact paired cap on the original filled trace

Use the [old Gaussian rows, trace inverse and common physical coefficient metric](AP-007-34x8j7-native-trace-pole-infinity-fibre-gate.md), with fill fixed at zero for differences. Write \(D=64n\), \(r=-5\), \(R(F)=F(r)\) and \(Q_r(F)=(F(X)-R(F))/(X-r)\). Over \(\mathbf Z_{13}\) the old coefficient transform is invertible. Monic division by \(X-r\), followed by monic reduction of \(Q_r\) modulo \(X^2+1\), gives integral coordinates \(R,X,V\) and private coefficient coordinates, where \(X=Q_r(i)\), \(V=Q_r(-i)\) at a chosen place over 13. The last two coordinates are invertible coordinates of the linear remainder because \(2i\) is a unit. Thus on the **prepared uniform full coefficient cap** the two labelled outputs are jointly uniform on that one sample, also after conditioning on a fixed \(R\) modulo the cap. The scalar shear \((X,V)\mapsto(X+sV,V)\) on that cap lifts algebraically while fixing the remaining coordinates. Conditional uniformity on individual exact integer fibres of the actual finite sample is not asserted. This quotient array is derived from the native pole; it is not the whole source spectral array and does not provide Margins or noise exchange.

## The inherited form denies that same shear

Let \(a\) be the real coefficient vector of the old held row \(R\), in the physical Gaussian coordinates \(V_j\) with metric \(gI\), and let \(N=a\cdot a=\sum_{j=0}^{D-1}26^{D+j}\). Since \(N=26^D\) times a 13-adic unit, its order is \(D\). The held row itself is primitive: at the chosen embedding \(i\equiv r\), \((r+i)^D\) is a unit and \((r-i)^D\) is divisible by \(13\), so their half-sum, the real coefficient of \(V_0\), is a unit. In particular every integral dual row on the held lattice extends integrally to the ambient one.

Orthogonal projection gives the scaled complex-bilinear dual pairing
\[
  \Gamma(q,q')= N\,q\cdot q'-q(a)q'(a),
\]
which equals \(gN\) times the inherited dual Gram and is integral on the entire held dual, independently of the chosen extensions. Write \(\gamma=(2i)^D/2\), a unit at 13. Identifying the real coordinates of \(a\) with the old Gaussian slots gives \(V_0(a)=\overline{(r+i)^D}\), hence \(F_a(-i)=\gamma(r+i)^D\). This is a unit at the selected place, whereas \(R(F_a)=N\) is not. Therefore
\[
 q_V(a)=(\gamma(r+i)^D-N)/(-i-r)
\]
is a unit, and so is \(\Gamma_{VV}\equiv-q_V(a)^2\pmod{13}\). An isometry of the fixed inherited real metric with an integral localization, inducing \(q_X'=q_X+s q_V,\ q_V'=q_V\) modulo \(13^d\), would change the \(XV\) entry by \(s\Gamma_{VV}\). It cannot implement any nontrivial shear modulo that depth. This uses the whole held space and allows mixing all coordinates invisible to these two outputs.

A literal three-limb version already has the full raw pair: vary the two limbs of \(V_0\) and the existing \(\Re V_1\) only, and fix \(R=0\) on differences. For \(z=Q_r(i)\), take \(V_0=(i-r)z/\gamma\) and \(\Re V_1=\Re((r+i)^{D-1}z)/(\gamma\Re((r+i)^{D-1}))\). The latter denominator is a unit at 13, and direct substitution cancels the held row. The real form is the inherited norm of these very three limbs, not an assigned diagonal form on the two residue outputs. On an honestly uniform input cap the conditional residue law follows as above.

## Good moving split places on the exact held tail

For the stronger set of exact [postcut holds](AP-007-34x8j7-one-postcut-constituent-same-cap.md), keep fill, the prefix through \(L=34n\), all 21 rational pole values and the full fixed congruence cap \(M_0\). In the old Gaussian coordinate \(Y=X-i\), let \(\Pi(X)=\prod_{j=1}^{21}(X+j)\). The differences
\[
  M_0Y^{D-23}\Pi(Y+i)(u+vY)
\]
have the prescribed zero prefix, satisfy the rational pole holds after applying the old trace, and have top two Gaussian coordinates \(M_0(v,u+\pi_{20}v)\) in reverse degree order. This is a split surjection onto the two top slots modulo every cap at a split prime not dividing \(2M_0\). In this sentence it is the **held lattice** that surjects, not an assertion about the exact conditioned sample law. Both named conjugate reads of any one such slot are therefore present without a raw kernel loss.

Fix one such held rung and its real metric. On its rational dual write \(X=x+iy\), \(V=x-iy\) for the two named reads of that *one* slot. Then \(\Gamma_{XV}=\lVert x\rVert_*^2+\lVert y\rVert_*^2>0\). This time no special bad-prime scaling is needed: outside finitely many places of the fixed rung, the dual Gram of the local lattice is integral and \(\Gamma_{XV}\) is a unit. A genuine isometry of this same metric that implements \(X\mapsto X+pV,\ V\mapsto V\) modulo \(p^2\) must preserve the Gram entry \(XX\), which would change by \(2p\Gamma_{XV}\bmod p^2\). This is nonzero at every such good split place. Mixing invisible coordinates does not help, because the congruence is on the full actual held dual and the Gram used there is integral. This is local at a fixed rung; the excluded primes can change with the rung. The tail has zero weight in the original active postcut flag, and the varying choice \(s=p\) is not the fixed multiplier required for the global source reduction. These are obstructions and algebraic controls before the determinant, not a derivation of the charged source proof.

## Retained active prefix: the positive control has different quantifiers

In the existing exact recompletion, predeclare two literal Gaussian slots inside the held active prefix. Their identity/conjugate reads agree **pointwise on the saved tape** before and after recompletion, together with the original postcut point and calibration residue. On the whole original tape, the given rational-limb uniform law at the available preparation envelope supplies the joint prefixed pair; the determinant of the identity/conjugate coordinate change is \(-2i\), a unit at the permitted odd places. On prefix-supported directions the original physical real pairing is literally unchanged. These statements can be used together without demanding that the shear itself be an orthogonal change of physical coordinates. They do not say that the prefix varies inside a fibre where its exact value was held, that the two uncut operands agree, or that an arbitrary support/Margins/noise and height comparison has been verified.
