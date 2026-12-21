# Composition of the finite algebras for the Witt maps

The [trace-and-norm presentation](trace-norm-overlap.md) compares both marked operations with their original formulas. Here the finite algebras themselves have an associative comparison. It is an isomorphism on a specified open set, but not generally on collision fibers.

## The marked homomorphism

Over \(R=\mathbb Z[q,q^{-1}]\) there is a unique marked homomorphism
\[
 A_{mn}(q)\longrightarrow A_m(q)\otimes_R A_n(q^m),\qquad z\longmapsto xy,
\]
where \(x,y,z\) are the distinguished generators. Indeed, after inverting the differences between the \(q^i\), \(0\le i<mn\), the two algebras split and the map permutes the factors by \(i+mj\). In particular \(xy\) satisfies the monic relation of \(z\). The target is free over \(R\), so the relation holds before localization. With three indices both parenthesizations have the same endpoints and send the distinguished generator to the product of the three generators. This gives literal associativity, and the index-one algebra provides a unit. The identities survive arbitrary base change.

The two finite free algebras have the same rank \(mn\). For any polynomial expression in \(z\), the trace and norm agree with those of its image: this holds on the split open set, and then globally as a polynomial identity by adjoining universal coefficients. It holds for a series by applying this reasoning in each truncation. Thus the comparison is compatible with both Witt operations even on a fiber where it is not an isomorphism.

## Determinant of the comparison

Up to a Laurent monomial unit \(\pm q^b\), the determinant is
\[
 \prod_{\substack{1\le d<mn\\m\nmid d}}(q^d-1)^{\gamma_d},
 \qquad
 \gamma_d=
 \begin{cases}
 (n-1)d,&d<m,\\
 mn-d,&d>m .
 \end{cases}
\]
To see this, compose the comparison with the tensor product of the two evaluation maps. The composite is the evaluation map for \(mn\) up to permutation, whose determinant uses \(q^d-1\) with multiplicity \(mn-d\). The tensor evaluation contributes \(n(m-d)\) for \(d<m\) and \(m(n-j)\) for \(d=mj\), \(1\le j<n\). The latter multiplicities cancel. This calculation in the fraction field gives the indicated identity over \(R\) and after base change. It gives the exact isomorphism locus, not the general Smith list at its complement.

## Full fiber calculation at \(q=1\)

Put \(u=x-1,\ v=y-1,\ w=z-1\). On this fiber \(w\) maps to \(u+v+uv\) in \(\mathbb Z[u,v]/(u^m,v^n)\). Substituting \(v\mapsto(1+u)v\) is an integral automorphism, so use \(u+v\) instead. In degree \(s\) the only source column is \(w^s\). Its nonzero entries are precisely \(\binom{s}{i}\) for \(0\le i<m,\ 0\le s-i<n\). Different degrees occupy disjoint target rows. For \(0\le s\le m+n-2\) let \(g_s\) be the gcd of these entries. Integer row operations in degree \(s\) give the cokernel directly:
\[
 \mathbb Z^{(m-1)(n-1)}\;\oplus\;
 \bigoplus_{s=0}^{m+n-2}\mathbb Z/g_s\mathbb Z .
\]
This need not list the invariant factors in divisibility order. At a fixed prime, sorting the valuations of the \(g_s\) gives the finite exponents, with \((m-1)(n-1)\) zero matrix factors. In characteristic \(p\) the degree-\(s\) column vanishes exactly when every allowed split \(s=i+(s-i)\) carries in base \(p\): expand \((1+T)^s\) modulo \(p\) as the product of \((1+T^{p^j})\) to the digit powers of \(s\). The nonzero degrees form an initial segment (once a power vanishes, all higher powers vanish). The rank is therefore one more than the largest carry-free sum \(i+j\) with \(i<m,\ j<n\). In characteristic zero it is \(m+n-1\).

For \(m=n=2\) the nonzero factors over \(\mathbb Z\) are \(1,1,2\), with one zero matrix factor. In particular the rank drops from \(3\) in characteristic zero to \(2\) in characteristic two without changing the trace or norm identities. Requiring integral isomorphisms for all compositions would therefore exclude this explicit model, even though its marked operations compose.

The [exact replay](check-algebra-composition.js) builds the comparison from powers in the original monomial bases, checks the generic determinant formula at integral parameters, and verifies the fiber gcd formula in the original, inhomogeneous coordinates. These are properties of the explicit finite algebras. They do not derive their generators or geometric progressions from absolute shtukas.

The [integral adjoint](composition-adjoint.md) is a return map under the normalized multiplication pairings. At the smallest dyadic collision its residue is nonzero even though the forward-back composite vanishes.
