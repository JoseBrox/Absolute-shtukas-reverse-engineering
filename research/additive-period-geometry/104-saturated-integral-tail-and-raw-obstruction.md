# AP170 — Integral finite-precision tail on the saturated weighted rows and the raw-tail obstruction

C33 / C-035. Use the actual AP166 finite gauge transfer on the saturated root atlas, the same monic row presentations and all three original half-nomes. This strengthens the finite-to-infinite step **in that constructed saturated diagram**. It does not identify it with the original raw supported gauge, or prove that its trace on the literal raw ring is the proposed trace.

Fix an original matching Tate chart with half-nome \(t=p^d u\), \(d>0\), \(u\) a unit, over the p-complete p-torsionfree AP160 deformation ring \(R=\mathbf Z_p[z]/(z^{a+1})\) (the same proof applies to its p-torsionfree flat base changes). For \(M=p^n\), \(n\ge1\), the saturated row from AP166 is
\[
 S=R[r,V]/(r^M-p,\ V^M-\varepsilon u^l),\qquad
 Z=r^{dl} V.
\]
It is finite free over \(R\) and p-complete, and \(V\) is a unit. The ordinary Kummer class of \(1-Z\) is the class actually used by the weighted row construction. Set \(c_p=1\) for odd \(p\) and \(c_2=2\). If
\[
 dl\ge M(n+c_p),
\]
then \(Z\in p^{n+c_p}S\). In the p-complete ring \(S\) the canonical power series
\[
 W=\exp\!\left(p^{-n}\log(1-Z)\right)
\]
defines a unit in \(1+p^{c_p}S\) with \(W^M=1-Z\). Indeed the termwise p-adic estimates on \(\log(1-Z)\) put its divided value in \(p^{c_p}S\); the exponential series converges integrally there because \(c_p>1/(p-1)\). These identities can first be checked in the characteristic-zero fraction algebra and then in \(S\) by p-torsionfreeness, or by the integral convergent formal power series identities. The logarithm is injective on the indicated principal-unit group by its inverse exponential, so this is the unique root in that group. The construction is natural in p-complete p-torsionfree base changes, and in the root-frame transformations keeping \(Z\) fixed. In particular it provides the actual nullhomotopy of the ordinary finite Kummer torsor of \(1-Z\), not merely its generic vanishing as a cohomology class. One can use the universal p-adically convergent root series and reduce/pull back its homotopy on further tests.

The weighted section and its cups in AP166 may be arbitrary actual sections of the finite perfect coefficient diagram pulled back to this row: multiplication by the Kummer class just shown null is null by the tensor cup operation, and the ordinary normalized monic trace transports that nullhomotopy. No bound on \(k\) is needed for this implication. For every fixed \(n\) and each of the three original half-nomes, only
\[
 l< \frac{p^n(n+c_p)}{d_i}
\]
can contribute a nonzero positive-order weighted row class. The same applies to the actual differences and products of finitely many such moment classes. Use the finite precision projection and distribution of AP166 to compare levels: beyond the larger cutoff both reductions have the specified principal-unit nulls, and between the two cutoffs the lower-level norm identity and its finite reduction kill the reduced tail. Thus the compatible saturated classes are defined by genuinely finite sums at each level, with the original three actual endpoint parameters and unit phases. Taking the inverse system gives the continuous compatible classes in this constructed saturated coefficient diagram whenever the stipulated integral logarithm coefficient tower is used. This step does not interchange arbitrary infinite totalizations with filtered colimits. It also does not by itself identify any higher raw filtered nullhomotopies of the original supported comparison; the norm and classifying-gauge homotopies used here are those of AP164–166.

## The corresponding raw row does not have this integral Kummer tail

The literal root row over the very same base-root atlas is
\[
 S_{\rm raw}=R[r,Z]/(r^M-p,\ Z^M-\varepsilon p^{dl}u^l).
\]
Its ordinary Kummer class of the unit \(1-Z\) at level \(M\) is nonzero for **every** \(l>0\), including those arbitrarily deep in the preceding saturated tail. To see it cannot be an \(M\)-th power of a unit, specialize \(z=0\) (or the base section in the undeformed case) and reduce modulo \(p\). The resulting ring is \(\mathbf F_p[r,Z]/(r^M,Z^M)\), since \(dl>0\). Its \(M\)-th power map sends every element to its constant \(M\)-th power in \(\mathbf F_p\): by iterated Frobenius all monomials with a positive exponent in \(r\) or \(Z\) vanish. The nonconstant unit \(1-Z\) is not in this image. Equivalently its fppf Kummer torsor cannot be trivial. Nonexistence of a root is preserved as an obstruction in the original ring by this specialization. The same argument applies before adjoining \(r\).

This is a rigorous distinction even at arbitrarily large contact. The injective raw-to-saturated ratio map of AP166, \(Z\mapsto r^{dl}V\), kills these ordinary Kummer classes at the displayed depths. A proof that the **trace of the weighted row** on the original raw diagram has a finite supported tail must use an additional transfer/comparison theorem. It is not enough to lift the generic convergence estimate AP34 to the raw row algebra. This test does not claim that a scalar norm or weighted trace of a raw class is nonzero (the scalar norm is the known deep unit \(1-\varepsilon t^l\)); the obstruction is at the row class itself.

The positive saturated tail and negative raw-row test concern the actual two rings and their ordinary unit torsors. They preserve the original source parameters, not a renormalized Frobenius endpoint. AP128's unlagged target-linear obstruction, the exact nonflat diagonal index of AP166, AP158–159's nonabelian potentially good dyadic inertia and the two independently specified original supported cup homotopies remain binding. No extra assertion of generic injectivity on a nonnormal ring or of an integral supported norm equality is used. No new external comparison theorem is invoked beyond AP166's pinned finite-gauge input; the new root and obstruction arguments are elementary.
