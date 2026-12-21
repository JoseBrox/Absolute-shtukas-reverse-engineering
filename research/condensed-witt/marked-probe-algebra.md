# Recovering the initial algebra from the forward marking

There is a conditional construction of an overlap lattice that does not take a geometric progression or an order as input. It starts from a **marked** series object, with its distinguished test \(H_*(t)=(1-t)^{-1}\), its index-\(n\) forward map \(B_n\), and its dilation map. The hypothesis is that these are already supplied by the proposed condensed object, rather than imported from the original polynomial model. The construction below applies once that hypothesis is met.

## One test determines a canonical finite free presentation

Let \(S\) be a base ring and fix the index \(n\). Read
\[
 Q(t)=B_n(H_*)(t)^{-1}.
\]
Suppose \(Q\) is a polynomial of degree at most \(n\) (not necessarily exactly \(n\)) with constant term \(1\). Define
\[
 P(z)=z^nQ(1/z),\qquad C=S[z]/(P(z)).
\]
This gives a monic polynomial of degree \(n\) and a finite free algebra with its marked generator. The formula is intrinsic to the named test and marking: there is no choice of roots, lattice basis from a geometric presentation, or reduced generic quotient. Only the coefficients through weight \(n\) enter the definition; vanishing of the higher coefficients of \(Q\) is a hypothesis to check when reconstructing the full tower.

More precisely, \(C\) is **initial** among finite locally free unital \(S\)-algebras of rank \(n\) with an element \(x\) for which the characteristic polynomial of multiplication by \(x\) is \(P\), with morphisms required to preserve the element. Multiplication by \(z\) on \(C\) has companion characteristic polynomial \(P\). In any other such algebra, Cayley–Hamilton applied to the unit gives \(P(x)=0\); hence there is a unique homomorphism \(z\mapsto x\). It is an isomorphism exactly when the powers of \(x\) on the unit form a basis locally. The construction and its initial property hold after arbitrary base change. In particular it picks the monogenic presentation by a universal property, not because all presentations with the same marks are isomorphic. The [quadratic nonuniqueness test](intrinsic-overlap-test.md) is an example where they are not.

The same formulas work on local sections of a sheaf of base rings on the profinite site: the coefficients commute with restriction, the monic quotient is locally free on the powers of \(z\), and the unique marked comparison maps agree on overlaps. If local coordinates on the same candidate give the same named test and its image on an overlap, the resulting lattices and generators glue there. This is a criterion for a candidate, not a proof that an independently constructed absolute-shtuka object supplies the test.

## Checking both markings and the specialization

The remaining identities on the series functor are
\[
 B_n(H)=\operatorname{Nm}_{C/S}(H(zt)),\qquad
 D_n(H)=H(\operatorname{Tr}_{C/S}(z)t).
\]
The initial algebra determines what the right-hand sides must be, including on nilpotent thickenings. When the candidate markings are graded group homomorphisms, [integral probe detection](integral-probe-detection.md) reduces both identities to their values on the named series. The first probe identity is automatic from the construction; the dilation probe must still be checked.

On the original Witt model the test reads \(Q(t)=\prod_{i<n}(1-q^it)\). Thus the algorithm returns the previously computed [trace-and-norm algebra](trace-norm-overlap.md), even though the algorithm was not given \(q\) or its progression as input. The two identities hold there on the entire polynomial lattice by the trace-and-norm comparison. When \(P\) splits with distinct roots over a specialization field, the algebra is a product of copies of the field. If the roots are in that field with multiplicities \(d_i\), the factors instead have the form \(\kappa[\epsilon]/(\epsilon^{d_i})\). For \(n=2,q=-1\) this gives a split product over \(\mathbb Q_2\) and dual numbers over \(\mathbb F_2\), without reducing or discarding multiplicities. More generally, over an arbitrary field the quotient is a product indexed by the distinct monic irreducible factors of \(P\), each raised to its actual multiplicity.

The [exact replay](check-marked-probe.js) assembles the forward image of the test series by truncated multiplication, reconstructs the monic polynomial by reciprocal inversion, and checks the characteristic polynomial of its multiplication matrix by determinants. It includes repeated roots and coefficient rings with nilpotents.

The outstanding foundational step is to obtain the named test and both operations on an actual overlap of a condensed object defined independently of the original Witt presentation, and prove the two checks there. The construction removes the need to prescribe a progression or a lattice **after** the marked input is available; it does not itself supply that input.

The [recognition theorem](recognizing-witt-markings.md) reduces verification of both full families on a supplied Laurent overlap to the index-two probes, prime-index augmentation and composition laws.
