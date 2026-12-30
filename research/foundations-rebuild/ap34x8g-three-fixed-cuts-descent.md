# AP-007.34x8g: exact coefficient descent on three fixed cuts

**Theorem.** On a finite part of the actual rank module over a coefficient field K, fix any three literal carrier subspaces U₁,U₂,U₃. Any finite positive-primitive linear term using these three cuts (as often as desired), whole-carrier slots and zero slots has numerical rank invariant under coefficient conjugation that fixes the cuts as named inputs. No distributivity or common frame is required. In particular this applies to the actual parity example where the [overlap excess is strictly positive](./ap34x8g-finite-overlap-excess.md).

This counts distinct cuts, not profiles or chains. It does not cover three entire chains with several thresholds, a conjugation that moves the named cuts, or the real and finite native comparison.

## Pass to the coefficient space, not to geometric complements

Use the finite scalar images, kernels, products and modular rank of the [pinned source rank module](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/GaussianModel/AbcAndZeta/Foundations/RankModule/Defs.lean#L41-L142). Write a PP output as B(D∩ker A), with the direct sum D of its input leaf slots; constraints from any number of intermediate witness slots can be stacked in A. Rank-nullity in the common witness presentation gives
```
r(B(D∩ker A)) = r((A,B)D) − r(AD).
```
It remains to evaluate LD for either coefficient matrix L. Group columns by their input cuts. In the ordinary finite-dimensional target coefficient space the corresponding column spans are F₀,F₁,F₂,F₃ (with F₀ for full-carrier slots; ignore zero slots). Then
```
LD = F₀·M + F₁·U₁ + F₂·U₂ + F₃·U₃.
```
Here F·U denotes the finite scalar-matrix image of U taken once for each vector of a basis of F; it is independent of basis. Choose an ordinary splitting of the coefficient quotient by F₀. The contribution from F₀·M is dim(F₀)·r(M); the projection gives precisely the remaining images for the projected F₁,F₂,F₃ and its kernel on LD is exactly F₀·M. All these are scalar-matrix operations on actual subobjects.

## An ordinary three-subspace decomposition

In the quotient coefficient space, the three subspaces split in a common ordinary direct-sum decomposition into just two types of nonempty blocks.

1. A one-dimensional block on which each of the three subspaces is either full or zero.
2. A two-dimensional block on which they are the three lines K e₁, K e₂ and K(e₁+e₂).

For completeness, first project onto the triple intersection, using any ordinary complementary subspace. This preserves all three subspaces. In the remaining coefficient space project onto one pair intersection along a complement containing the third subspace, which is disjoint from that intersection. This preserves all three, and iteration strips all three pair intersections. Now the subspaces A₁,A₂,A₃ are pairwise disjoint. The intersection A₃∩(A₁+A₂) is a graph between its two coordinate projections, with both projections injective because the pair intersections vanish. Choose an ordinary basis of the graph and its projected bases; each gives a two-dimensional block of type 2. Choose ordinary complements to those projections in A₁,A₂ and to the graph in A₃. The remaining three spaces are independent of one another and of the graph block, because a vector of the last complement in A₁+A₂ would lie in the stripped graph. Finally add unused ambient coordinates. This is a calculation with finite coefficient vectors, not a simultaneous splitting of the three actual cuts.

## Evaluate the blocks on the literal cuts

On a one-dimensional block with active coefficient labels J the actual scalar image is the sum of the U_i for i∈J. On a two-dimensional triangle the image is
```
(U₁,0) + (0,U₂) + {(u,u) : u∈U₃}.
```
The map from U₁⊕U₂⊕U₃ to this image is (x,y,z)↦(x+z,y+z). Its kernel is z↦(−z,−z,z) on U₁∩U₂∩U₃, through actual finite matrix operations. Its rank is therefore r(U₁)+r(U₂)+r(U₃)−r(U₁∩U₂∩U₃). Block images lie in disjoint ordinary coefficient slots, so their actual ranks add by direct sum.

One can read the entire answer from ordinary dimensions. In the coefficient quotient put d_i=dim F_i, d_ij=dim(F_i∩F_j), d₁₂₃=dim(F₁∩F₂∩F₃) and
```
e_c = dim(F₃∩(F₁+F₂)) − dim((F₃∩F₁)+(F₃∩F₂)).
```
The all-three line multiplicity is d₁₂₃, each pair-only line multiplicity is d_ij−d₁₂₃, the triangle multiplicity is e_c, and the i-only line multiplicity is d_i−d_ij−d_ik+d₁₂₃−e_c for distinct i,j,k. These follow directly by counting one block at a time; the empty lines in the target contribute zero.

In geometric ranks write a_i=r(U_i), a_ij=r(U_i∩U_j), t=r(U₁∩U₂∩U₃), and let E be the geometric three-cut excess Σa_i−Σa_ij+t−r(U₁+U₂+U₃). Modularity for pair joins now gives the compact formula
```
r(LD) = dim F₀·r(M) + Σ_i d_i a_i − Σ_{i<j} d_ij a_ij
        + d₁₂₃(t−E) − e_c t.
```
So the positive geometric overlap is not ignored: it changes the numerical answer, but it does not distinguish conjugates.

Under conjugation use the conjugate of the same ordinary decomposition, including for F₀. Its block membership data and the three rational triangle lines are unchanged. Hence LD and its conjugate have the same rank for both L=A and L=(A,B). Rank faithfulness, applied to the join or meet of two PP terms (again with only the three leaves), shows that inclusion and equality cannot flip. The conjugation also defines an isometric action on this finite generated family, since the rank distance is r(S+T)−r(S∩T). This is not a statement that conjugation fixes every actual cut or extends to the larger generated source family.

**A test for moving the marks.** The nine numbers consisting of the ambient rank, the three individual ranks, the three pair-join ranks, the triple-join rank and the triple-meet rank determine the full numerical PP rank table of a labelled triple. They are also necessary to preserve that table, because each is itself the rank of a PP term. This gives a numerical if-and-only-if test for transport between two physically different labelled triples, either with unchanged coefficients or with conjugated coefficients. It does not construct an integral transport map or compare particular physical points. For a second parity triple with the same one- and two-letter ranks, the only missing numerical tests are the actual triple join and triple meet.

For the literal parity half cuts the three-cut theorem now settles the fixed-roster rank question in spite of positive overlap. For four fixed cuts the [ordinary fixed-line control](./ap34x8g-finite-overlap-excess.md#why-the-ordinary-output-kernel-is-not-enough) already has an equality or rank flip under coefficient conjugation, so there is no abstract extension based only on the rank-module operations. A simple equivalent four-cut control uses the two axes E,F₁ in K², the slope-one line G₁, and the slope-α line G_α with K=Q(√2), α=√2. The constraint x∈E, y∈F₁, λx+y∈G₁ yields the output line of slope λ for x+y. Intersect it with the fixed G_α; λ=α gives a line, while its conjugate λ=−α gives zero. Neither ordinary field example is an actual counterexample in the source Gaussian geometry. The theorem is typed for three unary cuts on one carrier; three arbitrary multirow relations with accessible internal coordinate maps are not covered.

Two independent checks used only the finite source operations above. No geometric complements, primitive places, physical cut relocation, or Lean compilation are asserted.
