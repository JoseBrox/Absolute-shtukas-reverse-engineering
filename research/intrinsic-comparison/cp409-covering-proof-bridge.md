# BOL-GAP-001 — The finite CP409 box-covering bridge

**Scoped audit and numeric refinement.** Main base `d87240418783e88b9149fd205e5082bf3eb949d0`; CP409 arithmetic certificates `d263586184d9d8471f04ff5cb6cecc29b248c0d0`. Nothing here changes the selector, the local/real marks of CP409, or any general height theorem.

## Finite bridge

Let K be CP409's totally real cubic field with integral discriminant 49. For a nonzero integral ideal J of norm Q, the embedding of J has covolume 7Q: the embedding matrix of an integral basis of O_K has squared determinant 49, and J has index Q. For 0 ≠ α ∈ J,
```
|σ₁(α)σ₂(α)σ₃(α)| = [O_K : (α)] = Q · [J : (α)] ≥ Q.
```
This uses the actual ideal, not three unrelated approximate coordinates. The polynomial f(X)=X³+X²−2X−1 has no rational root and discriminant 49, so its root order can have index only 1 or 7. The translate f(X+2)=X³+7X²+14X+7 is Eisenstein at 7, making 7 ramified in K, so the field discriminant cannot be 1. This verifies the stated integral discriminant.

Let the positive side lengths of the open box be `l₀,l₁,l₂`, with volume V. First rescale by the positive diagonal with entries V^(1/3)/l_i, determinant one. Next divide every coordinate by Q^(1/3). The box is now a cube of side (V/Q)^(1/3), and the normalized lattice has covolume 7 and absolute coordinate-product at least 1 for every nonzero vector. These properties hold for every translate of the box and do not require J to be principal.

For the closed unit sup-norm cube, let a≤b≤d be the three successive minima. The norm condition gives a≥1, and Minkowski's second theorem gives abd≤7 (cube volume 8). Put s=2^(1/3). If b<s, there are two independent lattice vectors whose three absolute coordinates lie strictly between s^(−2) and s: the product lower bound and the upper bounds on the other two coordinates force the lower bound. Choose the sign of one vector so that in at least two coordinates the subtraction has same-sign operands. The absolute coordinate product of the resulting nonzero vector is then strictly less than 2s(s−s^(−2))²=1. At the closed endpoint b=s use the weak coordinate bounds [s^(−2),s]; the same argument gives a product at most 1; equality is the only remaining possibility. Equality forces the third gap to attain 2s. In that coordinate the two signed operands are opposite and have absolute value s. The *other* signed combination then has a zero embedding coordinate, impossible for a nonzero field element (it is nonzero by independence). Thus b>s for the actual ideal embedding. Equivalently, the zero coordinate violates the same product lower bound for the other nonzero lattice vector.

## Sharp for this real inequality chain; open endpoint remains strict

Since a,d≥1, a+d≤1+ad≤1+7/b. Also b≤√7, so b+7/b decreases on [s,√7]. Hence the best upper bound from these inequalities alone is
```
a+b+d ≤ 1 + s + 7/s,
C = (1 + s + 7/s)^3 ≈ 477.446194.
```
The tuple (1,s,7/s) attains it in the closed numerical relaxation; with b>s it still gives the supremum and not an attained value. Actual ideal embeddings have a+b+d strictly below 1+s+7/s. This is not a claim that some actual cubic ideal attains that tuple or that C is the optimal covering constant of the ideal family. An exact decimal enclosure on the upper side is C < 477.447: put r=1259921/1000000. Then r³<2 and (1+r+7/r)³<477447/1000 by integer cross multiplication. The first signed integer margin is `2·1000000³−1259921³=237609513039`; for the second take A=9847321926241 and B=1259921000000 and check `477447·B³−1000·A³>0`.

Choose a first shortest nonzero vector and then, at each successive radius, a vector outside the span of those already chosen. This is possible by discreteness and the definition of successive minima; the chosen independent vectors need not form a lattice basis. Every point in real three-space differs from an element of their integral span by a linear combination with all three coefficients in [−1/2,1/2] (round coordinates in that independent real basis). Its sup norm is at most (a+b+d)/2. Apply this to the center of the normalized cube after subtracting the translated coset representative. The strict inequality for the actual ideal minima puts the rounded coset point **inside** the open cube already when V≥CQ, including equality. Without the closed-endpoint sign argument, the relaxed numerical proof would only guarantee contact with the closed cube at V=CQ. In particular V≥477.447Q is a rational safe threshold. Being a proper sublattice does not matter, since the rounded point already belongs to the desired coset.

## What the Lean files certify

The pinned `CP409Covering.all_signs_cancel` gives the real sign-cancellation calculation with its vector premises; `CP409Covering.sum_cubed_lt_480` proves the original numerical inequality with the original premises and rational cutoff. The bridge above explicitly supplies the ideal norm, normalization, Minkowski and translate steps in ordinary mathematics. The closed-endpoint sign argument and the comparison with 477.447 are not asserted as existing Lean declarations. The numerical comparison uses exact integer arithmetic. `CP409.endpoint_height_budget` proves a separate conditional scalar endpoint inequality; it does not yield the marked generator, primes, width hypothesis or source gate. This is pinned source inspection and an exact arithmetic check, not a fresh Lean build, transitive axiom report or kernel replay. The existing selector's width assumption must still hold at the chosen prime; an arbitrary interval rule that is wide enough only on an unspecified subsequence supplies no such guarantee.
