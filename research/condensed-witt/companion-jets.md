# Finite Witt jets from determinant-one automorphisms

The [line-element construction](line-element-marks.md) requires enough curves on the proposed overlap. At each finite weight cutoff, one explicit family of retained automorphisms is enough to test fullness. There is also a finite flat test using only line automorphisms, but it does not automatically give a cover on the profinite test site.

## The companion family and its sharp rank

Let \(S\) be any commutative ring, fix \(D\ge1\), and write a prescribed jet as \(H=1+h_1t+\cdots+h_Dt^D\bmod t^{D+1}\). In this truncation let its reciprocal be \(1+c_1t+\cdots+c_Dt^D\). Put \(n=D+1\), and take the companion automorphism \(T\) of
\[
 P(z)=z^n+c_1z^{n-1}+\cdots+c_Dz+(-1)^n.
\]
It has determinant one, and \(\det(1-tT)^{-1}\) equals the prescribed jet. All constructions are integral and polynomial in the \(h_i\); they are functorial in \(S\). Thus the universal companion of rank \(D+1\) gives a section of the finite-jet comparison in the category of modules with retained automorphism. This rank is best possible uniformly over rings for one automorphism: over \(\mathbb Z\), prescribe the reciprocal \(1+2t^D\). Ranks below \(D\) cannot have that term, and rank \(D\) would force a nonunit determinant. This does not claim that every full formal series is the characteristic series of a single finite-rank object.

The retained operator matters. In rank one the characteristic series of scalar \(q\) is \((1-qt)^{-1}\). Forgetting the operator identifies the examples \(q=1\) and \(q=-1\) over \(\mathbb F_3\) as vector spaces, but not their curves. The characteristic-series construction belongs to endomorphism \(K\)-theory, not ordinary \(K\)-theory after forgetting the operator; see [Blumberg–Gepner–Tabuada](https://arxiv.org/abs/1302.1214).

## Diagonal lines and the actual covers

The map from ordered units \((a_1,\ldots,a_n)\) of product one to \(D\)-jets, defined by \(\prod_i(1-a_it)^{-1}\), is finite faithfully flat of rank \(n!\). Indeed its coordinate ring over the universal jet ring is the ordered splitting algebra of \(P\). Adjoin one root at a time; each successive monic quotient is free of degree \(n,n-1,\ldots,1\). Comparing coefficients identifies the ordered roots with the unit coordinates of the product-one torus; their product is \(1\), so no further localization is needed. This is the universal monic splitting construction of [Ekedahl–Laksov](https://arxiv.org/abs/math/0211125), with the constant term fixed. It works at collisions but is not necessarily étale.

This is a finite flat cover **in coefficient rings**, not automatically a cover **by profinite sets** with a fixed coefficient ring. At \(D=1\), the zero first coefficient over \(\mathbb Z_3\) would require a pair of units of product one and sum zero, hence a root of \(z^2+1\), which does not exist even modulo \(3\). On any nonempty profinite test space with continuous \(\mathbb Z_3\)-valued coefficients, a purported splitting would give such a root by evaluation at a point. Passing to a surjective profinite cover cannot help. In contrast the rank-two companion exists over the original coefficient ring. This tells a candidate exactly when the diagonal route must be replaced by a retained companion operator or a separately justified coefficient extension.

## Both markings on a retained automorphism

Suppose \(q\) comes from an actual scalar return automorphism on a line. Let \(U_n\) act on the \((n-1)\)-st symmetric power of the sum of that line and the trivial line, via the scalar and identity actions. On its one-dimensional summands it has multipliers \(q^i\), \(0\le i<n\). For any endomorphism \(T\), the characteristic series of \(T\otimes U_n\) is the original forward product on the characteristic series of \(T\), because the determinant splits over these summands. The characteristic series of \(\operatorname{Tr}(U_n)T\) is the original dilation. The latter operation must allow noninvertible output even if the universal test inputs are automorphisms; for example the trace is zero at \(n=2,\ q=-1\). Both identities are calculations before reduction and persist under base change.

The [exact replay](check-companion-jets.js) compares actual companion determinants and reciprocal jets over rings with zero divisors and verifies the rank-two nonsplitting control. The missing step is to find the required rank-one return automorphism and these companion families, or admissible coefficient covers, on the independently defined condensed overlap.

The [semilinear return test](semilinear-return.md) makes the rank-one input more precise: the unframed Frobenius-semilinear line and its closed return can lose the literal parameter.
