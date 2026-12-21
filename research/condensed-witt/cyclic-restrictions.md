# Recovering torsion discs from finite cyclic restrictions

The [torsion-disc test](torsion-discs.md) shows why completing only at \(q=1\) loses a required fiber. There is a geometric alternative within the [equivariant projective model](projective-k-theory.md): restrict the character to the finite cyclic subgroups of orders \(dp^r\), where \(p\nmid d\), and keep the entire restriction system. After prime-power reduction, this system recovers the full formal neighborhood of \(q^d=1\), not just its closed points, with both markings.

## The coefficient rings

Let \(R=\mathbb Z[q,q^{-1}]\). For the cyclic subgroup \(C_{dp^r}\) of the circle, the restricted character generates its representation ring \(R/(q^{dp^r}-1)\). Restriction along \(C_{dp^r}\subset C_{dp^{r+1}}\) sends the named character to the named character, hence gives the quotient transition. For every \(h\ge1\) there is an isomorphism
\[
 \varprojlim_r R/(p^h,q^{dp^r}-1)
 \ \cong\ \bigl(R/p^h\bigr)^{\wedge}_{(q^d-1)} .
\]
Here is a proof of cofinality. Set \(t=q^d-1\). The cyclic relation is \(f_r(t)=(1+t)^{p^r}-1\), and its low-degree coefficients vanish modulo \(p^h\) for large \(r\). In fact \(\binom{p^r}{j}=(p^r/j)\binom{p^r-1}{j-1}\), so for fixed \(j>0\) the valuation is at least \(r-v_p(j)\). Thus for any fixed depth \(k\), \(f_r(t)\) belongs to \((t^k)\) modulo \(p^h\) for all sufficiently large \(r\). Conversely \(f_r(t)\equiv t^{p^r}\pmod p\). In the quotient by \(p^h,f_r(t)\) one has \(t^{p^r}\in p\) and therefore \(t^{hp^r}=0\). These inclusions prove equality of the completed rings, not an identification at a single finite stage.

After extending coefficients to an unramified \(p\)-adic ring \(O\) containing the \(d\)-th roots of unity, the completion at fixed \(h\) is the product of \((O/p^h)[[u]]\) over those roots. Indeed their differences are units, and \(q=\zeta(1+u)\) at each factor. Taking the limit in \(h\) gives the corresponding \(O[[u]]\) factors. In characteristic \(p\), the relation at stage \(r\) is already \(t^{p^r}\); in mixed characteristic the cyclic relations and the powers of \(t\) are cofinal, not equal.

## Markings and pullbacks survive the restriction system

For each \(n\), restrict the actual projective bundle and its tautological class from the projective model to \(C_{dp^r}\). The projective bundle presentation over the cyclic representation ring is the coefficient base change of the circle presentation, since the exterior-power relation and the free basis restrict. Its trace dilation and norm commute with that finite free base change. At each fixed series weight the operations are polynomial, so they also commute with the compatible inverse limits. This recovers the actual marked completions, not just their reduced traces.

The endomorphism of each cyclic group given by the \(m\)-th power induces \(q\mapsto q^m\) on the restricted character. These pullbacks commute with restriction, even when the power map is not invertible. On the completed coefficient rings they give the center and parameter formulas of the [torsion-disc comparison](torsion-discs.md). The projective composition comparisons restrict and pass to the same limits.

For example, \(p=3,d=2\) recovers both centers \(q=1\) and \(q=-1\), with all their depths, already using genuine equivariance for finite cyclic groups. The index-three marks give different weight-one values at the two centers. Thus a candidate need not start with circle equivariance to reproduce these local models: a compatible genuine finite cyclic restriction system with the named character would suffice. A Borel identity completion alone does not supply that system. Nor does the existence of these completed models prove their occurrence or their gluing on the independently defined absolute-shtuka overlap.

The [exact replay](check-cyclic-completions.js) tests both cofinality inclusions for sample prime powers, including mixed characteristic.

The [global descent test](cyclic-descent.md) explains why all finite restrictions together still require an additional condition to recover Laurent algebraicity.
