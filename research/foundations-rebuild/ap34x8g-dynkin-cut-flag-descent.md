# Fixed-cut coefficient descent for finite Dynkin flag shapes

The [three-cut theorem](./ap34x8g-three-fixed-cuts-descent.md) has a finite flag extension on the unchanged carrier. Fix a labelled finite roster of unary cuts that is the union of three actual ascending chains. Let (h₁,h₂,h₃) count their proper nonzero levels after removing duplicate physical leaves (assigning any duplicate occurrence to one of the eligible chains). Allow top and bottom as separate harmless inputs. If the three arms attached to a central vertex form a finite Dynkin diagram, then every finite positive-primitive rank on this roster is invariant under coefficient conjugation fixing the literal cuts. In particular:
- One chain of arbitrary finite length and two singleton cuts (type D). Hence four fixed cuts are safe whenever two are comparable.
- Arm lengths (2,2,1), (3,2,1), or (4,2,1) and their subshapes (types E₆, E₇, E₈).
- With an empty arm the graph is type A; in particular this is compatible with the earlier [two-chain theorem](./ap34x8g-two-chain-generated-ranks.md).

This counts levels, not dimensions of the physical cuts. It does not assert invariance for three arbitrary multistep chains or for relocation of a physical cut.

## Proof on the finite ordinary coefficient space

Start with the exact rank difference for a single PP witness B(D∩ker A):
```
r(B(D∩ker A)) = r((A,B)D) − r(AD).
```
For either matrix L, group its ordinary column spans by literal input cut, including F₀ for full-carrier slots and ignoring zero slots. Quotient the target coefficient space by F₀ as in the three-cut theorem: the kernel on LD is exactly F₀·M, and its known rank splits off. Work with the remaining ordinary coefficient spans F_i in this quotient.

On one actual ascending chain U₁⊆⋯⊆U_h replace its spans F_i by G_i=Σ_{j≥i}F_j. This enlarges any individual term only by summands already present: for j≥i, F_j·U_i⊆F_j·U_j. Consequently the whole image sum is unchanged. The G_i form a decreasing coefficient flag, with inclusion arrows toward the common ordinary ambient coefficient space, giving a representation of the indicated tree. The label of a distinct actual cut stays fixed in this construction. Inclusions between different physical chains do not need to be recorded as extra coefficient arrows.

Use [Gabriel's theorem as proved by Bernstein, Gel'fand and Ponomarev, Theorem 3.1(2)](https://www.math.tau.ac.il/~bernstei/Publication_list/publication_texts/BGG-CoxeterF-Usp.pdf#page=12): over the algebraic closure, a finite-type indecomposable is determined up to isomorphism by its dimension vector. Extend the coefficient automorphism to the closure. It preserves indecomposability and vector dimensions, so decomposing the representation shows that the two full flag representations are isomorphic. Because all arrows are inclusions, their central isomorphism is one ambient invertible map taking every displayed coefficient flag piece to its conjugate.

Descend that map without extending the actual rank module. Inside the space of coefficient matrices over K, impose the linear conditions S(G_i)⊆g(G_i) on every arm. Their solution over the closure contains the invertible map just obtained, so the determinant restricted to this linear space is not the zero polynomial. The original coefficient number field K is infinite; it has a point where the determinant is nonzero. Since the spaces have the same dimensions, every required inclusion is an equality. Lift the ordinary identification of coefficient quotients to the comparison of the two image ranks. The relevant invertible maps are actual scalar-matrix operations in the pinned source rank module; no geometric complements or physical movement are used. Subtract the ranks for the two witness matrices. As before, applying this to joins and meets proves invariance of inclusions and equalities in that fixed-cut generated family.

For three positive lengths, the finite-type condition is Σ_i 1/(h_i+1)>1, obtained by eliminating the path blocks in the symmetric Cartan matrix. It gives the above list. The minimal lengths where that strict inequality fails, up to permuting the arms, are (2,2,2), (3,3,1), and (5,2,1).

In particular, one may add another actual threshold to one of the three parity cuts and still exclude a rank flip. Their positive overlap does not contradict this conclusion.

## Exact ordinary controls at all three minimal affine shapes

**Affine E₆, (2,2,2).**

In the ordinary rank module over K=Q(√2), write α=√2 and take M=K³ with L_i=K e_i. Fix the three flags L_i⊂P_i, where
```
P₁=span(e₁,e₂+e₃),
P₂=span(e₂,e₁+e₃),
P₃=span(e₃,e₁+αe₂).
```
For x_i∈L_i impose x₂+x₃∈P₁, x₁+x₃∈P₂, x₁+λ x₂∈P₃; output x₁. The first two constraints equate the three scalar coordinates, and the last tests (λ−α) times this common scalar. At λ=α the output has dimension one. Conjugate only λ to −α, keeping all six literal marks fixed; the output is zero. This is the symmetric affine shape (2,2,2); all its proper chain subshapes lie on the finite side.

**Affine E₇, (3,3,1).** Fix the standard and reverse full flags in K⁴ with their three proper steps. They recover L_i=K e_i by intersection of the first i and the last 5−i coordinate spans, allowing the whole carrier. Fix the additional two-plane P=span(e₁+e₃+e₄,e₂+e₃+αe₄). With x_i∈L_i and y₄∈L₄, require x₂+x₃+x₄∈P, x₁+x₃+y₄∈P, and x₄=λy₄; output x₂. The first face of P forces x₄=a₄e₄ with a₄=α times the x₂ coefficient and equates the x₂,x₃ coefficients. The second equates x₁,x₃,y₄ coefficients. Thus the output dimension is one at λ=α and zero at λ=−α.

**Affine E₈, (5,2,1).** In K⁶ fix the standard full flag and the reverse partial flag consisting of the tail spans of dimensions two and four. Their meets recover W_j=span(e_{2j−1},e_{2j}) and N_j=K e_{2j−1}; for example W₂ is the meet of the first four and last four coordinate spans, and N₂ the meet of the first three and last four. The other W_j,N_j follow by the same bounds, using the whole carrier if needed. Fix the third proper cut P as the image of the injection
```
T(x₁,x₂,x₃)=(x₂, x₂−x₃, x₁, x₁−x₃, x₁, x₂−αx₁).
```
For indices {i,j,k}={1,2,3}, the pair of subspaces P∩(W_j+W_k) ⊂ P∩(N_i+W_j+W_k) identifies under T with L_i⊂P_i of the affine E₆ example. In the first subspace the i-th pair of coordinates vanishes, and in the second only its even coordinate vanishes. Substitute these definitions into the earlier PP witness. Its only changing coefficient remains λ, and its output dimension again changes from one to zero.

Every non-Dynkin shape with exactly three arms contains one of those three minimal shapes. In an ordinary vector space one may add unused higher levels on each arm in a larger carrier while keeping the original marks unchanged, so finite type is the sharp universal shape condition for this abstract fixed-cut statement. None of the three countermodels produces a Gaussian-source flip. The matrices are over the coefficient field, with fixed literal subspaces; normalizing ordinary rank by the ambient dimension does not change any flip.

The classification enters only for finite ordinary flags over the coefficient field. The proof used here works over the infinite coefficient number fields; no assertion here about finite-field descent, completion, original real/prime identifications or Lean compilation is made here.
