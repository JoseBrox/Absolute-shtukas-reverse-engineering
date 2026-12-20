# What the adelic tensor theorem supplies to the rational abc degree calculation

The released rational abc proof uses a degree on an arithmetic system of filtered subobjects. OpenAI's adelic tensor theorem gives a comparison of local and global values of placed tensors. A direct identification with the **finished tensor of a column list** does not give the degree calculation: the latter can have different local costs for two orders of the same columns. On the other hand, the tensor values of the **individual transitions** do give the ordinary finite lattice indices. This identifies a precise step to transfer rather than an application theorem.

## The two source statements

In the released [arithmetic system, M32461](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M32461.lean#L23-L68), start with a row family of admissible subobjects, and add integral columns in order on the characteristic-zero system, producing \(S_0,\ldots,S_n\). The clause for this chain compares, at each prime, the specialization of \(S_{i+1}\) with the join of the specialization of \(S_i\) and the image of the local unit under column \(i\). It bounds the sum of those relative defects, weighted by \(\log p\), by a single cost for the ordered chain. The allocation in that cost uses the original row ranks and the successive rank increments.

The [degree interface, M33392](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33392.lean#L39-L66) asks for one function on subobjects. It includes equivariance, additivity under external direct sums, entropy bounds, and inequalities for injections and cuts on the actual subobjects. The [existence theorem, M55384](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M55384.lean#L14-L35) constructs this degree from the arithmetic system. The [rational abc construction, M35315](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-11/src/P/M35315.lean#L10-L35) obtains the degree and uses it in its quantitative auxiliary construction. See the [earlier source audit](../../checkpoints/CP-096-released-lean-proof-foundations-audit.md) for its role in the subsequent proof. The links to these Lean declarations use the source mirror pinned in that audit; the external verification is reported separately by [Sutherland](https://math.mit.edu/~drew/alpoge-anon-claude/).

[OpenAI's December 11 Theorem A.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L386-L413) concerns placed tensors, with local comparisons, product additivity and a height bound. [The December 14 Theorem 1.3](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L215-L238) even makes the local choice simultaneous over tensors and scales. The issue is not a lack of simultaneity in the tensor theorem. The input must first represent the marks and the ordered comparison maps whose costs occur in the degree construction.

## A finite matrix calculation

For a nonzero matrix \(T\) across two points at distance one, write \(r\) for its rank and \(p^{m_1},\ldots,p^{m_r}\) for the nonzero local Smith factors up to units. Normalize \(|p|_p=p^{-1}\). In the two-point tensor comparison, integral changes of basis and their inverses have norm at most one, so they preserve the local value. The scalar and direct-sum laws give
\[
  H(T)=\log r,\qquad P_{p,\lambda}(T)=\log\sum_{j=1}^r p^{-\lambda m_j}.
\]
Thus the right derivative of \(H-P_{p,\lambda}\) at \(\lambda=0\) is \((\log p)\sum_j m_j/r\). This is the **raw difference** \(H-P_{p,\lambda}\), before adding any norm term. Multiplying by \(r/b\) gives \(\log p\) times the ordinary \(p\)-length of the image in its saturation divided by the carrier size \(b\). At a fixed positive scale the difference divided by \(\lambda\) need not equal this derivative.

For a sequence of rational joins of integral columns, let \(L_i\) be the saturated lattice in the \(i\)-th rational join. The matrix with columns a primitive basis of \(L_i\) and the next prescribed column has image the lattice whose index in \(L_{i+1}\) is the local cost of that step. The derivative just computed reads this individual cost. This is an exact ordinary lattice calculation. It does not identify that lattice model with the released arithmetic specialization or the relative defect in M32461.

The [exact calculation in the released system](rational-abc-actual-two-step-column-loss.md) now exhibits this order dependence for two actual elementary steps of rank $1/2$, not just for ordinary lattices. A [positive transfer on ordinary rational subspaces](rational-abc-ordinary-coordinate-degree-transfer.md) identifies the actual local defects and gives a covolume degree on that subfamily, not on all filtration objects.

## Why the final tensor is not enough

Use the integral inner carrier on \(00,01,10,11\), with \(A\) spanned by \(00,01\) and \(B\) by \(00,10\). On two external rows start with
\[
 S_0=e_1\otimes A+e_2\otimes B.
\]
Let \(v=e_1+e_2\), \(w=e_2\), and add full-inner-carrier columns in either order \((p^a v,v,w)\) or \((v,p^a v,w)\), for a prime \(p\) and \(a>0\). Saturate after every rational join.

The initial space is full at \(00\), so there is no loss there. At \(01\) and \(10\) the initial coordinate line and the first scaled column span a lattice of index \(p^a\) in the plane; the first unit column has index one. At \(11\) the first scaled column has index \(p^a\) in the primitive diagonal line, whereas the first unit column generates that line. In either order the second column is redundant after saturation. Finally \(w\) completes the remaining plane at \(11\) with index one. The successive losses, summed and divided by the four inner symbols, are therefore \(3a/4\) and zero. The rational rank increments are \((3/4,0,1/4)\) in both cases.

The finished column tensor, even including the initial marked generators, changes only by a unit permutation of the columns at one point. All its tensor values, at every scale, are equal. The final raw lattice is also the same. Neither a final tensor value nor its infinitesimal limit recovers the ordered cost. The individual transition matrices do.

The exact next question is whether one can represent the **released** marked specializations and all their successive relative defects by such transition data, with a bound on the total finite and real costs using the *same* admissible allocation, rather than a separate height bound for every step. This would give a comparison at the matrix-column stage; the remaining degree axioms would still have to be checked. These finite controls do not disprove such a representation or decide whether the full sixteen-letter comparison is needed for it.
