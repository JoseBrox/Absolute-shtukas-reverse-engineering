# A198. Four integral evaluations on the elliptic division-field kernel

Use the four fixed elements \(\sigma_i\) and the quadratic forms \(Q_i=Q_{g_i}\) of the mixed Frobenius evaluation theorem, with elliptic matrices \(g_i\) of determinant \(-1\). There are four actual commutators \(\delta_i\in G_{\mathbf Q(E[2^\infty]),S}\) such that the map
\[
 K/K_{\rm tors}\longrightarrow\mathbf Z_2^4,\qquad
 z\longmapsto\left(2^{-4}\langle z(\delta_i),Q_i^2\rangle\right)_{i=1}^{4}
\]
is a split injection. In particular every primitive global free class is detected modulo 32 on these same four kernel elements. The analogous finite statement applies to any \(F_n\), \(n\ge5\), with residual outside the integral torsion space. This specifies four common witnesses and a single exact scaling on the division kernel. CB77 separately detects nontrivial restriction modulo sixteen without these specified common elements.

Put \(h_i=2g_i-I\). As \(g_i\equiv I\bmod2\), this matrix belongs to \(\Gamma(4)\), which lies in the actual elliptic image by CB77. Choose a lift \(\tau_i\in G_{\mathbf Q,S}\). The matrices \(h_i,g_i\) commute, hence \(\delta_i=\tau_i\sigma_i\tau_i^{-1}\sigma_i^{-1}\) is in the division kernel. Since \(Q_{h_i}=2Q_i\), the eigenquadratic identity gives \(h_i Q_i^2=(\det h_i)^2Q_i^2\), while \(g_iQ_i^2=Q_i^2\). If D is the action on L, the cocycle rule gives the exact equality
\[
 z(\delta_i)=(1-D(g_i))z(\tau_i)+(D(h_i)-1)z(\sigma_i).
\]
After evaluation the first term vanishes and
\[
 \langle z(\delta_i),Q_i^2\rangle
 =\big((\det h_i)^{-2}-1\big)\langle z(\sigma_i),Q_i^2\rangle.
\]
Here \(\det h_i=4\det g_i-2\operatorname{tr}g_i+1=-3-2\operatorname{tr}g_i\). The trace is \(0\bmod4\) since \(g_i\equiv I\bmod2\) and \(\det g_i=-1\) (expand the determinant of \(I+2A\)). Thus \(\det h_i\equiv5\bmod8\), and the factor has exact valuation three. The proposed map is the preceding split injection \((\langle z(\sigma_i),Q_i^2\rangle/2)_i\) followed by multiplication by four fixed units. The same equations hold for cocycles with finite coefficients at their indicated precisions.

**Joint open image.** For any integral basis \(z_1,\ldots,z_r\) modulo torsion, the map \(\tau\mapsto(z_1(\tau),\ldots,z_r(\tau))\) from the division kernel to \(L^r\) has open image. It is an additive continuous homomorphism since the kernel acts trivially on L. Conjugation induces the elliptic image action on all coordinates, so the rational span of the compact image is a submodule of \(V^r\), \(V=L[1/2]\). The open elliptic image is Zariski dense in \(\mathrm{GL}_2\), and the degree-four symmetric power and its dual are absolutely irreducible in characteristic zero; their commuting algebra is \(\mathbf Q_2\). A proper submodule of the direct sum of r copies of this simple module is annihilated by some nonzero scalar row \((c_1,\ldots,c_r)\). That would give a rational linear combination whose restriction to the division kernel is identically zero, contrary to the displayed split injection after tensoring with \(\mathbf Q_2\). Thus the compact additive image is a full-rank closed \(\mathbf Z_2\)-submodule, proving openness.
