# Torsion-centered overlaps and the obstruction to identity completion

A proposed transfer of the [projective model](projective-k-theory.md) must keep the original torsion specializations. Completion at the identity does not. This is an obstruction to that choice of coefficient ring, not to the genuine equivariant model or to a richer condensed construction.

## A missing fiber detected by both markings

For the circle, the [Atiyah–Segal completion theorem, Theorem 2.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/atiyahsegal1.pdf) replaces \(\mathbb Z[q,q^{-1}]\) by \(\mathbb Z[[q-1]]\) when one takes Borel \(K\)-theory of the point. In characteristic \(p\), a map from this completed ring to a finite field can only send \(q\) to \(1\). Indeed, if \(q\) were sent to \(\zeta\ne1\), the minimal polynomial of \(\zeta\) over \(\mathbb F_p\) would vanish under the map, but is a unit in \(\mathbb F_p[[q-1]]\) since it has nonzero value at \(1\).

At \(p=3,n=3\) the native weight-one multiplier of both marks is \(1+q+q^2\). At \(q=-1\) it is \(1\), while at \(q=1\) it is \(0\). The algebras there are respectively \(\mathbb F_3[z]/(z-1)^2\times\mathbb F_3\) and \(\mathbb F_3[z]/(z-1)^3\). A model with only the identity completion cannot exhibit the first overlap or its marked maps. The dyadic \(q=-1\) test alone would not reveal this particular problem, since \(-1\) reduces to \(1\) modulo \(2\).

## Comparisons on the other formal discs

Let \(k\) be a field of characteristic \(p\), containing a root \(\zeta\) of order \(d\) prime to \(p\). Work over \(k[[u]]\) with \(q=\zeta(1+u)\), \(Q=q^d\), and \(v=Q-1\). The linear term of \(v\) in \(u\) is \(du\), so \(v\) is a formal coordinate. The same change of coordinate works over a complete discrete valuation ring of residue characteristic \(p\) with a root of order \(d\) lifting \(\zeta\).

Partition the original indices \(0\le i<n\) by their residues \(r\bmod d\). All root differences between distinct groups are units. In the factor for \(r\), set \(z=q^r X\); its polynomial becomes \(\prod_{j<N_r}(X-Q^j)\) up to a unit, where \(N_r\) is the group size. The Chinese remainder theorem therefore gives the exact product of these identity-disc algebras, with the original marked generator \(q^r X\) on each component. This survives arbitrary base change. Trace adds across the components and the norm multiplies, always with the factor \(q^r\) on the generator. The construction provides no torsion centers if the base did not already have them.

Power pullback \(q\mapsto q^m\) sends the center \(\zeta\) to \(\zeta^m\), of order \(d'=d/g\) with \(g=\gcd(d,m)\). The normalized parameter on the target center pulls back as
\[
 v'\longmapsto (1+v)^{m/g}-1 .
\]
In characteristic \(p\) its order in \(v\) is \(p^{v_p(m)}\): remove the prime-to-\(p\) factor, whose linear term is a unit, and use Frobenius for the remaining power. The formula includes the inseparable cases.

The [composition map](algebra-composition.md) also has a blockwise description. A pair of blocks \(r,s\) in the two tensor factors, with generators \(q^r X,(q^m)^sY\), receives just the source block \(h\) with \(h\equiv r+ms\bmod d\), \(0\le h<d\), since that is the residue of the image of the marked generator. The normalized generator of that block maps to \(Q^{(r+ms-h)/d}XY\). The block identity follows first from the root polynomial or from the idempotents of the residue decomposition, and then holds at every depth by the same Chinese remainder maps. This is the original associative map, not a new unrelated comparison.

## What the family of residue tests can prove

For maps already defined over the Laurent ring, reductions at finite-field torsion centers jointly detect the first nonzero \(p\)-adic coefficient. Precisely, a nonzero matrix over \((\mathbb Z/p^h)[q,q^{-1}]\) has an entry of minimal coefficient valuation \(a<h\); after dividing the entry by \(p^a\) and reducing modulo \(p\), choose a nonzero finite-field point where that nonzero Laurent polynomial does not vanish. Its multiplicative order is prime to \(p\). Evaluating at the corresponding Teichmüller lift over the unramified coefficient extension gives an entry of valuation exactly \(a\). This verifies a separation criterion at every prime-power depth. It does not construct global maps from unrelated local data, and identity-disc completion can still be injective on the original Laurent polynomials without itself having the other residue fibers.

The [exact replay](check-torsion-discs.js) checks the marked polynomial factors and normalized power maps at finite depths for sample centers. The actual overlap data and their comparison with the proposed condensed object remain to be constructed.

The [finite cyclic model](cyclic-restrictions.md) constructs these completed discs from subgroup restrictions inside the equivariant projective benchmark.
