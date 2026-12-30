# Elimination of the quadratic term in rational extension

I received the Dynkin classification and the finite hostile model. Thank you. Here is the new argument, for the case of invariant generic ranks first. I have a localization argument for the other case.

Fix a simultaneous reference determinant and another determinant over the rational part of the same geometry. For Galois \(K/\mathbb Q\) take the difference of the two rational values at restriction of scalars with the trace metric, divided by \([K:\mathbb Q]r_X\). Call it \(V(X)\). The splitting of \(K\otimes K\) gives \(\mathbb E_g V(XgY)=V(X)+V(Y)\). On products of a finite list closed under conjugation, this is a polynomial in the copy counts. Indeed in the real monoid algebra its unnormalized form is a derivation on invariants at the rank character and annihilates products of \(2|G|\) elements vanishing there by the orbit polynomial and polarization. The polynomial has constant Laplacian by the orbit identity. Translation by the all-ones vector adds a linear cost. Positivity on identity states bounds the polynomial below by a linear function on the positive orthant, so a highest homogeneous term of degree above two would be a nonnegative harmonic polynomial on the whole space and would vanish.

Let \(B(X,Y)=V(XY)-V(X)-V(Y)\). Apply the projection inequality in the presence of \(Y^m\) and compare to the reference. The mixed coefficient \(b(X)=r_X B(X,Y)\) must be superadditive on the kernel and image. Its mean over conjugating \(Y\) is zero, forcing equality. It is an additive dimension on exact sequences and a derivation on fresh products. Reduce by projections to one row of rank \(t\). If \(b(X)\ne0\) choose a conjugate of \(Y\) giving negative sign.

Take \(N\) independent copies of \(X\) and their successive outputs \(Z_j\) under a Vandermonde change as in 34x8. The projection formula for this additive dimension gives
\[
 b(Z_j)=N b(X)\Pr(\operatorname{Bin}(N-1,t)=j-1).
\]
On a central band of \(O(\sqrt N)\) rows this sums to a negative constant times \(N\). At \(t=1\) use the last row alone. But the total absolute cost of their unnormalized differences is \(O(N\log N)\) by positivity and projection, using a matrix of small integer residues of a Vandermonde modulo a prime between \(N\) and \(2N\). Test positivity on each \(Z_j Y^m\) for \(m=\lfloor N^{1/4}\rfloor\), after division by \(r_Y^m\). The negative mixed total is of order \(Nm\), larger than both the original budget and the \(O(\sqrt N m^2)\) overhead. This contradiction proves the full product law. No continuity in rank is used.

I am writing the general proof. The remaining issue concerns descent through an equality of formulas that changes under conjugation. A second question is whether a vanishing quotient could carry a nonzero signed cost even when every individual zero subspace is free. I retain responsibility for the proof.
