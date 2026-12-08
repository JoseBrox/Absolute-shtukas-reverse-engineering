# AP68 — Local log-syntomic cancellation by pullback from a smooth universal pair

**C-009 / CP-C16.** This addresses the original nonnormal comparison AP64, RA26 and A115–116. It establishes local ordinary-syntomic liftability of the complete weighted log class after a specified log-chart refinement. It does not assert global descent, nor that the unit-symbol complex of AP64 is ordinary syntomic on a singular scheme.

## Universal horizontal cancellation

Let \(p\) be any prime and \(M=p^h\). Consider the p-completion of the smooth affine scheme
\[
 X=\operatorname{Spec}\mathbb Z_p[Z,A,A^{-1},(1+ZA)^{-1}],
 \qquad D=(Z=0).
\]
Here D is a smooth horizontal Cartier divisor over \(\mathbb Z_p\); the chart \(1\mapsto Z\) gives the divisorial log structure. All syntomic complexes in this argument are the Nygaard-completed formal version, reduced modulo M. Use Binda–Lundemo–Merici–Park, *Logarithmic prismatic cohomology, motivic sheaves, and comparison theorems*, DOI 10.1515/crelle-2026-0048, Remark 2.17, Theorems 3.21–3.22. The first theorem represents this syntomic cohomology by an oriented ring spectrum; the second gives the smooth-center Gysin triangle. For a Cartier divisor its blow-up is the original scheme equipped with the divisor log structure. In particular there is the cofiber sequence
\[
 R\Gamma_{\rm syn}(D,\mathbb Z/M(n-1))[-2]
 \longrightarrow R\Gamma_{\rm syn}(X,\mathbb Z/M(n))
 \longrightarrow R\Gamma_{\rm logsyn}((X,D),\mathbb Z/M(n)).
\]
Reduction modulo M is exact on this triangle. The boundary has the ordinary module projection formula for multiplication by an ordinary cohomology class \(v\) on X: its product with a log class maps to the boundary of that class multiplied by \(v|_D\) (up to the usual cohomological sign). Here is why the formula applies to this triangle, rather than to an unproved purity assertion on a singular vertical divisor. In the motivic construction of Remark 2.17 the cofiber is identified by the log homotopy-purity equivalence and the orientation of the representing spectrum. External product with a smooth factor commutes with the purity cofiber: the blow-up, normal bundle and deformation to the normal cone are the products of the corresponding ones with that factor. Apply this to the product with X. Pulling back the resulting product diagram along the diagonal of X (the pullback of D times X is D, of unchanged codimension) gives the internal action. The multiplication of the oriented ring spectrum is the cup product by Theorem 3.21. Thus the boundary formula follows from this external-product construction and the functorial Gysin triangle; the action on the shifted D term is restriction of the ordinary class. No purity theorem for an arbitrary nonregular immersion is used.

The actual root-ratio log Kummer class \(\kappa_{\log,M}(Z)\) exists by the free-chart construction of RA26. Park–Østvær, arXiv:2512.02886v1, Prop. 3.5–3.6 and the definition immediately preceding 3.6, use the same Nygaard-completed Frobenius fiber (the filtration referenced there is that of logarithmic prismatic cohomology of Binda et al.). On this smooth pair and on the log quasi-syntomic affine rings used below, these are the indicated functorial log syntomic complexes, not an asserted comparison of all log TC with algebraic K-theory. The ordinary Kummer class of \(1+ZA\) restricts to zero on D, by the actual trivial unit there. The projection formula makes the boundary of
\[
                  \kappa_{\log,M}(Z)\cup\kappa_M(1+ZA)
\]
zero. Exactness therefore gives an ordinary integral syntomic lift of this log cup product on the universal X. Existence, not uniqueness or an identification of a particular integral Steinberg representative, is used. It costs no inverse p-power. Pullback along maps of the log quasi-syntomic affine rings is functorial, so the resulting statement is valid for any such local ring with \(z,a,1+za\) as indicated, equipped with the chart z. This is a pullback of a smooth **horizontal** purity calculation, not application of smoothness to the target of pullback.

## Application on the original nonnormal algebra

Use AP64/RA26's actual nonunit component, with \(\theta_h=z_h^{24}U_h\). Refine the original theta chart by the chart \(1\mapsto z_h\), mapping the old generator to \(24[z_h]\) plus the unit \(U_h\). On the pulled-back log class, the weight-one Kummer cocycle is \(24\kappa_{\log,M}(z_h)+\kappa_M(U_h)\). This follows by multiplication of the finite root ratios after passing to common root refinements; it uses the usual Kummer class for the unit factor. This is a genuine map of charts, not division by 24 or by the nonunit.

At a point on \(z_h=0\) the actual first Poincare coefficient trivializes locally as \(\kappa_M(1+z_h a)\), by the scheme-theoretic rigidification in RA26/AP64. If a is a unit the universal lemma applies. Otherwise factor it as
\[
 1+z_h a=(1+z_h)\left(1+z_h(a-1)/(1+z_h)\right)
\]
on a neighborhood where the two indicated coefficients are units, and apply the universal lemma to both factors. On the other components the theta Kummer factor is already ordinary. Multiply the ordinary degree-two lifts by the remaining actual ordinary Poincare classes. We obtain on each of these neighborhoods a degree \(k+1\), weight \(k+1\), ordinary **integral syntomic** class whose logification is the restriction of the actual weighted log input on the refined chart. All steps are at modulus \(2^h\) and introduce no denominator depending on h. No normalizing or splitting-field extension has been used in this local assertion.

## Exact limitation and remaining comparison

This is stronger locally than AP64's generic unit-symbol identity: the equality is in the indicated log syntomic cohomology on the chart refinement, by the universal cofiber argument. It does not prove that the local ordinary lifts glue to an ordinary global class. Their differences can carry supported classes; no stable-degree injectivity on the original nonnormal scheme is available to remove them. In addition the refinement from theta to z has multiplicity 24; one cannot infer injective or denominator-free descent to the original theta chart merely from the equality after refinement. In particular no comparison of the entire AP64 nearby-cycle complex with ordinary syntomic follows. The existing normalized-factor lift and transfer A115–116 and the equality on finite normalized nerves AP60 remain valid. A compatible global original-model higher filtered coefficient realization and its Frobenius-pullback comparison remain open.

The source of the universal lemma is the smooth horizontal case of motivic representability and Gysin, not a new residue triangle for the singular vertical fiber of A_h. The product compatibility here uses the actual product construction of the purity cofiber, whose proof should be included in independent review of this application. Source: https://doi.org/10.1515/crelle-2026-0048 (published HTML, Remark 2.17, Thm. 3.21–22 inspected); https://arxiv.org/pdf/2512.02886v1 (printed p.8, page image inspected). No general log-syntomic finite-flat transfer or independently lower-bounded target inferred.
