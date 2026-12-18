# Exact inherited self-tensor structure precludes bounded prime escape without site symmetry

This gives a quantitative tensor-only alternative to perfect inherited duality and transitive site symmetry. It addresses a stronger interpretation of inherited tensor structure than just the three products of **distinct** site factors. The rank-sixteen nonsymmetric escape keeps each of those three pair products exactly, but necessarily fails the self-tensor condition here.

Let \(W\) be an actual finite native graded free object with primitive homogeneous word lines, in one common marked ambient (or its finite direct copies). Compare actual refinement \(R_N\to R_{mN}\) with exact inherited word coordinates. Write \(R_b\) for the residual of word \(b\) and \(R'_b=m R_b+\epsilon_b\) with \(0\le\epsilon_b<m\). For clarity no assumption of affineness or any site action is needed. Fix \(q\ge2\). Assume that the natural multiplication
\[
  (\operatorname{Res} W')^{\otimes q}
               \longrightarrow \operatorname{Res}\big((W')^{\otimes q}\big)
\]
is an isomorphism of the actual graded \(R_N\)-lattices, where \(W'\) is the new object and \(\operatorname{Res}\) takes the inherited degrees divisible by \(m\). It would suffice to require this on each repeated word \(b^{\otimes q}\). An isomorphism of generic spaces or an equality of dimensions does not count.

A fine homogeneous basis element of word \(b\), of degree \(-R'_b\bmod mN\), needs a factor \(z'^{\epsilon_b}\) to become an inherited homogeneous generator. The repeated \(q\)-fold generator needs residual \((q\epsilon_b\bmod m)\). Therefore the natural comparison on this repeated homogeneous coordinate is precisely multiplication by \(z_N^{\lfloor q\epsilon_b/m\rfloor}\). More generally the mixed-word diagonal exponents replace \(q\epsilon_b\) by the sum of the corresponding \(q\) offsets. In particular the displayed self-tensor requirement is equivalent to
\[
                                  q\max_b\epsilon_b<m.                  \tag{1}
\]
This is the actual native tensor carry calculation on the relative root chart, with the same basis as the finite-root comparison of CP093-N.

An old gap \(\Delta=R_b-R_c>0\) then satisfies
\[
 \frac{R'_b-R'_c}{mN}
      \ge \frac{\Delta-(m-1)/(qm)}{N}
      \ge \left(1-\frac1q\right)\frac{\Delta}{N}.                        \tag{2}
\]
Condition (1) propagates to composite refinements. Numerically the total offset is an inherited digit sum, and \(\sum_j (m_j-1)\prod_{k>j}m_k=\prod_jm_j-1\); dividing by \(q\) gives the same bound on the total offset. Equivalently, the natural multiplication comparisons compose. Thus the loss in (2) is not compounded along the tower. If \(q\) is as large as the refinement multiplier at every step then all offsets vanish and this specializes to strict pullback, but fixed \(q=2\) is already enough for persistence.

Any old positive-width internal grade state of the marked single ambient persists with width at least \((1-1/q)\) times its old normalized width, because its width is the least gap between an expanded word and an unexpanded word. Its actual integer artifact is unchanged, with the same fixed maps and subspaces, and the two boundary states have no charge away from the finite ordinary support. The same finite-state and dominated-price argument as in the affine-gap note proves all-prime/depth tightness from a uniform bound on the summed price, simultaneously for any fixed finite list of such controls. Literal inheritance gives convergence of each normalized word residual fraction and hence of each finite-prime profile. It follows that bounded summed prices in this self-tensor chamber actually converge in weighted \(\ell^1\). This handles the primitive kernel-output and its relative sequence as well as raw bordered controls. We do not assume all comparisons of fine duals or claim Archimedean rank calibration.

**Sharpness on an actual six-edge control.** Take the otherwise ordinary rank-sixteen site tensor, with one active site's bit residuals \((1,0)\), and a sufficiently large initial \(N>q\). Use the genuine top-word relation among all six \(H_e\), with oriented output differences to the word missing the marked active site, as in the nonsymmetric counterexample. There is a native factor \(z_N\) and five first-depth charge entries at \(p\ge5\). For \(m\equiv1\bmod q\), scale the zero residual by \(m\), replace the one residual by \(m\alpha_1+(m-1)/q\), and leave the other sites ordinary. All pairing maps are preserved, (1) holds, and the designated gap becomes \(m-(m-1)/q\). Its exact normalized old-to-new price ratio tends to \(1-1/q\). The actual map remains an inherited generic word link, and the marked charged relation is not an auxiliary module added to the diagram. Thus a stronger uniform persistence factor cannot be deduced from this self-tensor condition alone.

**Checks.** The [exact checker](../../computations/native_self_tensor_tightness.py) verifies the grade-exact natural comparison, inheritance and sharp rank-five native relation at several root orders, distinct \(q\)'s and primes.

[Exact checker](../../computations/native_self_tensor_tightness.py).
