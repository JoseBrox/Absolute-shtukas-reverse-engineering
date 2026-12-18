# Basis-free finite-depth correction for a fold followed by restriction

The [outside-row Smith formula](frozen-m-local-walsh-fold-finite-depth.md) has a canonical derived-module form that does not require choices of Smith pivots, and applies to any integer fold matrix. Write \(C=\binom AB\) with \(A\) the retained output rows and \(B\) the discarded output rows, and let \(R\) be any commutative coefficient ring. Distinguish the integral kernel reduced after the fact, \(K_B^0=\operatorname{im}((\ker_{\mathbb Z} B)\otimes R\to R^{\mathrm{columns}})\), from \(K_B(R)=\ker B_R\). The extra image attainable by restricting after base change rather than reducing the integer restriction is
\[
  \Delta_R = A_R K_B(R) / A_R K_B^0 .
\]
Then there is a canonical isomorphism
\[
 \Delta_R\ \simeq\
 \operatorname{coker}
 \left[\operatorname{Tor}^{\mathbb Z}_1(\operatorname{coker} C,R)
                  \longrightarrow
       \operatorname{Tor}^{\mathbb Z}_1(\operatorname{coker} B,R)\right] .
\]
The arrow comes from the actual projection from all folded rows to the discarded rows.

Indeed the image lattice \(I_B\subset\mathbb Z^{\mathrm{discarded}}\) is free, so \(K_B(R)/K_B^0\) identifies naturally with
\(\ker(I_B\otimes R\to R^{\mathrm{discarded}})\), which is the indicated Tor group. The same holds for \(C\). In the map from \(K_B(R)/K_B^0\) to \(\Delta_R\), a class \(x\) vanishes precisely when \(A_R x=A_R y\) for some \(y\in K_B^0\). This is equivalent to finding a representer \(x-y\in\ker C_R\). Consequently the kernel is exactly the image from \(\ker C_R\), which is the canonical Tor image by the natural maps of the two short exact sequences \(0\to I\to\mathbb Z^{\mathrm{rows}}\to\operatorname{coker}\to0\).

For \(R=\mathbb Z/p^N\) this becomes the cokernel of the map on \(p^N\)-annihilated subgroups of the two cokernels. In particular if the full integral pushed image is \(p\)-primitive, every outside-row \(p\)-torsion class survives as an actual restriction correction at the corresponding depth. This proves directly why the primitive \(K_4\) examples with count vectors \((3,1)\), or rows \((2,0),(1,0),(0,1)\), carry a nonzero dyadic or triadic restriction class despite having no full-image Smith charge. In the converse direction, full-image torsion can absorb outside torsion; it is the actual projection on torsion that matters, not subtracting two lists of invariant factors. This result is solely about finite free arithmetic pushforward and restriction, not a real-graded covariance transfer.
