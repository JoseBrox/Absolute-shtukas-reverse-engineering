# A projective-geometric model for the marked Witt algebras

There is a geometric model that produces the Laurent base, the integral algebra and its marked generator without prescribing the progression or the lattice. It uses ordinary equivariant complex \(K\)-theory. It is not an identification of this model with absolute shtukas.

## Integral lattice and the two marks

Let \(G\) be the circle group, and let \(L\) be its defining complex character. The base is \(R=K_G^0(\mathrm{pt})=R(G)\); writing \(q=[L]\) identifies it with \(\mathbb Z[q,q^{-1}]\). Pullback along \(g\mapsto g^m\) induces \(q\mapsto q^m\).

Form \(V_n=\operatorname{Sym}^{n-1}(\mathbf 1\oplus L)\) and use the projectivization of one-dimensional quotients. Let \(z\) be the class of its tautological quotient line in \(C_n=K_G^0(\mathbb P(V_n))\). The equivariant projective bundle theorem gives \(C_n\) free of rank \(n\) over \(R\), cyclic on \(1\) under multiplication by \(z\). In the quotient convention, the exterior-power relation is
\[
 z^n-[V_n]z^{n-1}+\cdots+(-1)^n[\wedge^n V_n]=0 .
\]
This is the projective bundle formula of [Segal, Proposition 3.9](https://www.numdam.org/article/PMIHES_1968__34__129_0.pdf#page=15), expressed with the dual convention if projective lines rather than quotients are used. One can also read the sign and dual convention from the restriction of the tautological quotient to each character quotient. The characters of the symmetric power are \(L^i\), \(0\le i<n\), each once. Thus the relation is exactly \(\prod_{i<n}(z-q^i)=0\). Both the progression and the cyclic lattice are outputs of the construction.

For a series \(H\) of constant term \(1\), take trace dilation \(H(\operatorname{Tr}(z)t)\) and determinant norm \(\operatorname{Nm}(H(zt))\) on this finite free ring over \(R\). The [split-overlap comparison](trace-norm-overlap.md) identifies both with the original operations on the entire integral series functor. Restriction to the \(G\)-fixed quotient points is the original evaluation matrix, because the tautological quotient there is the corresponding character. Consequently its exact Newton comparison factors are integral; invertibility on the split open set does not assert integral splitting elsewhere. Under coefficient-ring specialization the projective bundle relation retains the multiplicities of colliding characters. For example, at \(n=2\), base change to \(\mathbb Q_2\) with \(q=-1\) splits, while base change to \(\mathbb F_2\) with \(q=1\) yields dual numbers. These are specializations of the coefficient ring \(R\), not claims identifying those specialized algebras with the \(K\)-theory of another space.

## Composition is a geometric pullback

Let \(V_n^{(m)}\) denote \(V_n\) with the action pulled back along \(g\mapsto g^m\). The equivariant vector spaces \(V_m\otimes V_n^{(m)}\) and \(V_{mn}\) are isomorphic: tensor monomials of weights \(i+mj\) exhaust the weights once. Take the resulting equivariant Segre map
\[
 \mathbb P(V_m)\times\mathbb P(V_n^{(m)})\ \longrightarrow\ \mathbb P(V_{mn}).
\]
The tautological quotient pulls back to the external tensor of the two tautological quotients. The projective bundle theorem on the product identifies its equivariant \(K^0\) with \(C_m\otimes_R C_n^{(m)}\), where the second algebra means coefficient substitution \(q\mapsto q^m\). Thus pullback on \(K^0\) is precisely the [associative comparison](algebra-composition.md), \(z\mapsto xy\). Although an equivariant isomorphism of representations was chosen for the Segre map, the induced homomorphism does not depend on it: coefficients and the generating class determine the map. At three indices both composites send the tautological class to the product of the three classes. The comparison can fail to be an isomorphism at specialization; this is compatible with its being pullback along a geometric map, not an isomorphism of the spaces.

The [exact replay](check-projective-model.js) checks the tensor character enumeration and the determinant norm coefficients directly from monomial weights. The projective bundle theorem, rather than the replay, proves that the integral lattice is the actual equivariant \(K\)-group in this model.

This provides a concrete candidate mechanism to look for: a character line, its power pullbacks, and a projective-bundle construction with the tautological cyclic class. Applying the associated condensed rings to the model does not produce such data on an independently specified absolute-shtuka overlap. The comparison with that overlap, not another calculation of the polynomial quotient, is the missing step.

The [torsion-disc test](torsion-discs.md) explains why passing from genuine equivariant theory to Borel completion loses a required odd-prime specialization.

The [normalized integral pushforward](integral-pushforward.md) is supplied here by the Euler characteristic twisted by the negative ((n-1))-st power of the quotient line. It identifies the lattice, unlike unweighted trace and norm on their own.
