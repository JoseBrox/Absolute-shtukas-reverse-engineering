# Recognizing both Witt markings from index two

Once a candidate supplies an actual Laurent-parameter overlap and a graded series Hopf functor there, it does not have to construct a separate comparison matrix for every index. A check at index two, an augmentation check at prime indices, and the two exact composition laws suffice. This is a recognition theorem on a specified overlap, not a way to obtain that overlap from an independently defined condensed object.

## Recognition theorem

Let \(R=\mathbb Z[q,q^{-1}]\). On one labeled copy of the graded series functor suppose that each marking gives degree-preserving integral Hopf maps \(T_n(q)\) with parameter pullbacks \(q\mapsto q^n\) and the law \(T_m(q)T_n(q^m)=T_{mn}(q)\) in the coordinate-algebra convention. For each of the two markings require:

* At index two, its image of the distinguished series \(H_*(t)=(1-t)^{-1}\) agrees with the literal marking.
* At \(q=1\), its image of that series agrees with the literal normalization for each prime index: \(H_*(t)^\ell\) for the forward map and \(H_*(\ell t)\) for dilation at the prime \(\ell\).

Then all the marked maps agree with the original ones over \(R\) and after arbitrary base change. The same holds for finitely many labels, without assuming the candidate maps preserve the labeled copies: require the probe checks for each series tuple with \(H_*\) in one slot and \(1\) elsewhere, recording every output slot.

Indeed, over \(\mathbb Q(q)\), write \(\log H(t)=\sum_{j\ge1}P_jt^j/j\). The \(P_j\) freely generate the algebra, by the triangular coefficient change, and the coproduct makes them primitive. A primitive polynomial in these variables is linear: additivity gives \(F(2x)=2F(x)\), which eliminates every ordinary homogeneous polynomial degree other than one in characteristic zero. In a fixed weight the primitive space thus has one basis vector per label. Each named test reads the corresponding basis evaluation vector in that weight, as its nonconstant slot has all \(P_j=1\).

Write \(F_n(q)\) for the matrix of \(T_n\) on this primitive space in weight \(j\). For the literal map this matrix is \(g_n(q)I\), with \(g_n=[n]_{q^j}\) for the forward map or \(g_n=[n]_q^j\) for dilation. The index-two check gives \(F_2=g_2I\). Compare the two decompositions of \(2n\):
\[
 F_n(q)g_2(q^n)=g_2(q)F_n(q^2).
\]
The literal scalar multipliers satisfy the same relation. Division by them in \(\mathbb Q(q)\) shows each entry of \(F_n/g_n\) is invariant under \(q\mapsto q^2\). Each such entry is constant: a nonconstant rational map of the projective line has positive degree, and substitution of \(q^2\) doubles that degree. At a prime index, evaluation at \(q=1\) determines the constant matrix to be \(I\) since \(g_\ell(1)\ne0\). The composition law gives the result at all \(n>1\), and also forces \(F_1=I\) by composing with \(F_2\). Primitive generation gives equality of the rational maps. The integral coordinate ring is torsion-free, so equality holds before rationalization, and hence on arbitrary base changes, including at a collision.

In practice the index-two parameter can be read from the reciprocal probe polynomial \(Q(t)=1+bt+ct^2\): if \(Q(1)=0\) and \(c\) is a unit, then \(Q=(1-t)(1-ct)\). The comparison still needs an independently constructed Laurent overlap with parameter \(q=c\) and the actual pullbacks \(q\mapsto q^n\). If the candidate supplies big Witt multiplication, its unit gives the named series, since its ghost coordinates are all \(1\). This is a sufficient source of the probe, not a proof that the proposed condensed object carries that multiplication.

## Why normalization cannot be dropped

Let \(\chi(n)=(-1)^{v_3(n)}\). Replace each literal progression at index \(n\) by the progression multiplied by \(\chi(n)\). Trace and norm give both cocycles, by complete multiplicativity of \(\chi\). Both index-two tests and the rank-\(n\) monic probe algebras still hold, but the maps already disagree at \(n=3,q=1\).

Even the weight-one augmentation alone is not enough if one only requires Hopf maps. The integral automorphism \(J:H(t)\mapsto H(-t)^{-1}\) commutes with the literal operations and preserves weight one, but changes the sign of the even-weight primitives. Postcompose the literal map at index \(n\) by \(J^{v_3(n)\bmod 2}\). The composition laws, both index-two checks, and weight one at \(q=1\) survive; the full augmentation fails at index three. This second example does not assert that the modified probe always still has a monic reciprocal polynomial.

The [exact replay](check-recognition-twists.js) checks the finite-series manifestations of the two twists. The rigidity proof itself is algebraic. With a candidate that meets these hypotheses, one can then apply the [initial algebra construction](marked-probe-algebra.md) and check the split and nonsplit specializations. No independent absolute-shtuka overlap, real metric, or sixteen-letter comparison is constructed here.
