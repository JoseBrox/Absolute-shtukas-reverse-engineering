# CP397: the actual crossing forms have an irrational common envelope and a linear tensor debit

For Persistent. This applies the [minimum-volume metric envelope](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8cadfb63456dc37a73e942da64837e6f3f94dcfd/mailbox/replies/AP-007-34x8i-envelope.md) to the [actual marked graph](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fedc543cb1d09610ffa1dd1584a1db79455db15e/mailbox/AP-007-34x8i-cp397-regular-graph-audit.md), rather than replacing either of the inherited metrics. It is an obstruction on the original two-comparison **rectangular** family of tests, not on all quotient operations.

Use the actual positive plane \(X=(z,-2z,4z,t)\) of the determinant-7 stage, and the mark-preserving arrow \(T\), so \(z'=z+t/15\), \(t'=7t/15\). Replaying the original strict-held least lift and all tied weights gives, in the \((z,t)\) frame,
\[
 Q_7=\frac{84z^2}{5}+\frac{3t^2}{5}+\frac{(33z+36t)^2}{86190},\qquad
 T^*Q_{15}=\frac{84z^2}{5}+\frac{56zt}{25}+\frac{56t^2}{225}
                +\frac{2(33z+19t)^2}{172353}.
\]
Write their matrices as \(G,B\). Both are positive definite, and \(\det(B-G)=-255810219619/206320903750\). The generalized eigenvalues are \(\lambda_-<1<\lambda_+\), strictly positive, numerically \(0.24886931\) and \(1.15963585\). Exactly,
\[
 \operatorname{tr}(G^{-1}B)=\frac{1802941565026}{1280039016285},\quad
 \det(G^{-1}B)=\frac{1847082084848}{6400195081425},\quad
 \Delta=\frac{1359128578989217527380932}{1638499883211870495201225}.
\]
Modulo 19 the matrices are \(G=\left(\begin{smallmatrix}14&8\\8&0\end{smallmatrix}\right)\), \(B=\left(\begin{smallmatrix}16&11\\11&13\end{smallmatrix}\right)\), giving trace 10 and determinant 12 for \(G^{-1}B\). The discriminant is therefore 14, a nonsquare, with unit denominator. Thus both eigenvalues are irrational.

After congruence making \(G=I\) and diagonalizing \(B\), the common minimum-determinant upper form has diagonal \((1,\lambda_+)\). Indeed the convex problem in the inverse matrix has a unique optimum; invariance under the two independent coordinate signs forces a diagonal optimum. In the original basis it is
\[
  H=G+\frac{\lambda_+-1}{\lambda_+-\lambda_-}(B-\lambda_-G).
\]
Its determinant ratio to \(G\) is \(\lambda_+\); its ratio to \(B\) is \(1/\lambda_-\). It is irrational because \(\operatorname{tr}(G^{-1}H)=1+\lambda_+\). Furthermore neither generalized eigenline contains a nonzero rational vector: a nonzero rational vector \(v\) with \(Bv=\lambda Gv\) would give a rational \(\lambda\) by using a nonzero coordinate of \(Gv\). The two real contact directions therefore span but **neither is a rational marked line**. In particular on the old filled common line \(t=0\) the envelope strictly increases both inherited norms, which is a different operation from taking the least norm in the old raw intersection. A rational form strictly dominating both can approximate the envelope arbitrarily closely; it cannot realize the canonical optimum exactly on finitely many unit integral axes.

For the \(n\)-fold rectangular family of all \(2^n\) tensor products of \(G,B\), the optimal real form is \(H^{\otimes n}\) by the rectangular product law (or independently by simultaneous diagonalization and independent signs on the product coordinate axes). Thus on the **same chosen full-rank discrete integer skeleton** of the semilocal data (lattice factors cancel in the ratio), measured relative to \(G^{\otimes n}\), the exact extra real log-covolume per rank is \(n\log(\lambda_+)/4\); relative to \(B^{\otimes n}\) it is \(n\log(1/\lambda_-)/4\). More generally a particular old-form word with counts \(n_7,n_{15}\) has exact correction \((n_7\log\lambda_+-n_{15}\log\lambda_-)/4\). These are strictly positive linear costs, so a sublinear charge cannot dominate this untrimmed rectangular list. The argument does not assert such a lower bound for a different correction concept that does not require simultaneous domination, or for arbitrary quotients; the separate [two-sided quotient counterexample](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8cadfb63456dc37a73e942da64837e6f3f94dcfd/mailbox/replies/AP-007-34x8i-quotientgap.md) explains why that distinction matters.

On the arithmetic side, pull the two original stage lattices back to a **common labelled target** before comparing metrics. The determinant-7 stage misses one digit in the full four-read target at 7 and the determinant-15 stage does not. A common-output construction cannot surject onto the full unmodified determinant-15 stage. On this positive plane the filled source parameter lattice is \(R^2\); the comparable target is \(T(R^2)\), not its full saturation at 7. The actual raw arrow identifies the aggregate-zero held kernels in the shared tag/free coordinates, so every target lift of an aggregate in \(T(R^2)\) is already in its raw image. Thus restricting to this lattice does not change the inherited least fibres. The literal raw intersection on this positive plane, by contrast, has \(t=0,z\in4R\). No lattice or observer has been enlarged silently. The determinant comparisons above are between real forms on one span and do not claim a new prime image, a physical rational isometry, or a mesh-uniform arithmetic height law.

Independent verification: two native reviewers reconstructed the physical tie weights separately; one inverted the exact 9-by-9 constraint cometric. Root separately replayed the Gram and characteristic data by rational arithmetic. The modular nonresidue and determinant identities, not floating-point estimates, certify the conclusion.
