# Three commuting heads on the original components with a nonzero fourth bit

Fix physical heads with masks \(1,2,4\), and use mask \(8\) for the fourth coordinate. In each of the original comb, same-factor tensor-square, and third exterior components, take the eight physical normal classes with the fourth bit nonzero, \(m=8,\dots,15\). On this sublattice and its true annihilator dual there are three commuting integral retractions, one per head. Each preserves its actual seven carried marks and compares all seven other partners in its positive bit class by an integral isomorphism. The same three maps work for both reciprocal pairs sharing head \(1\), with partners \(3\) and \(5\). No template, literal mark or original normal-class multiplicity is changed. The other seven classes are not covered by this theorem.

## Integral transport and commuting squares

Use the original primitive projection \(e_i^m\) onto the \(i\)-th head on normal \(m\). On the tensor square it is \(1-(1-e_i)\otimes(1-e_i)\) on the two copies of the **same** comb. On the third exterior component it selects wedges containing at least two factors from the head cut if the physical head is inside its template hyperplane, and at least one if it is outside. These are the natural marked projections on the specified original components.

Let \(\sigma_i(x)=x+\epsilon_i(x)\,8\), where \(\epsilon_i\) is the binary head coordinate. It fixes the entire carried hyperplane \(K_i\), and on this slice it exchanges \(m\) and \(n=m\oplus i\). The actual change between the two primitive affine character bases gives an integral transport \(G_i^m\). Use that transport on the comb, its ordinary tensor square on the tied tensor block, and its third exterior power on the exterior block. These transports intertwine the other natural projections, since the physical shear fixes their heads and carries their frames. The commutative squares of the physical shears give the same total transport in both orders.

In function-composition order the new term on the edge \(m\to n\) is
\[
 N_i^{m\to n}=e_i^n\,G_i^m(1-e_i^m).
\]
On the comb and its tensor square, use the arrows only from a normal with bit \(i\) present. On the exterior component, use **both** directions. Every term takes the old negative head space to the old positive head space. In particular \(e_iN_i=N_i\), \(N_ie_i=0\) and \(N_i^2=0\), even in the two-way case. The map \(q_i=e_i+N_i\) is therefore a retraction with the original literal image. The marked carry follows from the actual transport, since the three factors in the formula each preserve the corresponding mark. For distinct heads the linear terms in the commutator vanish by the other-head intertwiners. In each quadratic term push the other-head projections through the transport; the two orders give the same product on the same initial and final components. In either one-way row the other head's move does not change eligibility, so missing paths vanish in both orders.

## Full partner comparisons and the boundary of the construction

The [independent exact replay](sixteen-letter-three-heads-original-tail-present.js) constructs the actual affine and induced bases, verifies the carry and transport identities, and computes full integral determinants. For each model and each sign it checks all \(3\cdot4\cdot7=84\) partner maps, using the four pairs of normal classes for each head. The ranks are:

| Original template | Primal partner rank per pair | Annihilator-dual partner rank per pair |
|---|---:|---:|
| Comb of rank 8 | 5 | 11 |
| Same-factor tensor square of rank 64 | 63 | 65 |
| Third exterior component of rank 56 | 49 | 63 |

All determinants are units. In the exterior case the one-way map would leave rank 43 in 48 of the rank-49 comparisons; using both directions is necessary for this witness. The independent computation checks all 24 directed squares on the exterior row with both directions and tests 254,016 exact carried pairings there. The dual maps are the actual annihilator retractions \(1-q_i^*\), with the original dual marks. The same complement proof gives their partner isomorphisms, and the replay computes their determinants directly. Every physical normal has the same original multiplicity (1,344 pullbacks per normal before common rank normalization), so the verified comparisons combine without new weight.

The three physical shears cannot move a tail-zero normal by changing their common direction. In fact any commuting triple of transvections fixing the respective carried hyperplanes pointwise has directions in the common kernel of the three head coordinates, namely the line of mask \(8\): equality of the two rank-one cross terms for distinct heads forces each direction to have both other head coordinates zero. On a normal with the fourth bit zero the proposed transports leave the normal class fixed and do not resolve unequal literal head and partner ranks. This is a boundary of this method, not an obstruction to combining the remaining original templates.
