# The two marked families do not orient the Laurent parameter

An actual overlap must identify the **literal** markings, not only their common isomorphism class. Even after [Laurent descent](cyclic-descent.md), replacing \(q\) by \(q^{-1}\) gives a coherent integral equivalence of both families. The named weight-one probe distinguishes the two identifications.

## The reciprocal change of coordinates

Let \(S_c\) denote scaling the series argument by \(c\), or multiplication by \(c^w\) in weight \(w\). For either literal marking \(\Phi_n=D_n\) or \(B_n\), in the coordinate convention of the [Witt tower](../../manuscript/65-witt-frobenius.md#cp103-w-one-integral-object-and-two-modifications) one has
\[
 \Phi_n(q^{-1})=S_q\,\Phi_n(q)\,S_{q^n}^{-1}.
\]
For \(D_n\), use \([n]_{q^{-1}}=q^{1-n}[n]_q\); for \(B_n\), reverse the factors with exponents \(0,\ldots,n-1\) and rescale each series argument by \(q^{1-n}\). This is one change of coordinates for both markings, at all endpoints, and it is the identity at \(q=1\). It preserves the cocycles by cancellation of the intermediate coordinate changes. For the Adams degree change \(A_m\) the relation is \(S_q A_m=A_m S_{q^m}\), not commutation at a fixed parameter.

The presenting algebras have the same reciprocity. From the reciprocal chart to the original, their marked generators are related by \(z'\mapsto q^{1-n}z\), since the multisets of roots match after reversing the indices. The comparison is integral and respects composition because \(q^{1-m}(q^m)^{1-n}=q^{1-mn}\). In particular split and nonsplit specializations agree under this correspondence. None of these comparisons fixes the named generator or the named series in their original coordinates.

## Rigidity on the Laurent overlap

Any automorphism of \(\mathbb Z[q,q^{-1}]\) commuting with the named power substitutions is \(q\mapsto q\) or \(q\mapsto q^{-1}\): Laurent units are \(\pm q^j\), invertibility of substitution requires \(j=\pm1\), and commuting with the square substitution excludes the minus sign. In common finite free frames of weight \(w\), let \(G_w(q)\) be an arbitrary integral matrix for an invertible, degree-preserving comparison. It is enough to impose the \(D_2\) intertwining condition. Since the literal \(D_2\) is the scalar \((1+q)^w\), the condition in the identity case is \(G_w(q)=G_w(q^2)\); in the reciprocal case it is \(q^{-w}G_w(q)=q^{-2w}G_w(q^2)\). Cancellation is in the universal Laurent ring, not on a singular fiber. Finite support makes every squaring-invariant Laurent coefficient constant. Thus the comparison is constant in the identity case and \(q^w\) times a constant matrix in the reciprocal case. If the frames are fixed at \(q=1\), these reduce to identity and the displayed reciprocal change.

Already one nonzero fixed weight-one probe rules out the reciprocal case, even without requiring the whole frame to be based at \(q=1\): a constant matrix times \(q\) cannot fix a nonzero constant vector identically in \(q\). In several labels use all named probes to pin the weight-one frame. This does not claim that pinning weight one classifies unrelated higher-weight coordinates without their own hypotheses. A concrete test is \(q=2\) and its inverse \(4\) over \(\mathbb F_7\): both literal index-two weight-one factors are \(3\) in the first frame and \(5\) in the second. They cannot agree under a comparison that fixes the probe.

## What to look for on the proposed overlap

An independently provided integer grading and Witt multiplicative unit would be sufficient to obtain this parameter with its orientation on the series functor. The grading orbit of that unit is \(H_q=(1-qt)^{-1}\); its coefficient of \(t\) reads \(q\) over every ring, and the entire orbit is represented by the Laurent torus. This concerns the grading action on the underlying series functor, which moves the unit except at \(q=1\). For Adams or a power pullback one must compare the correct endpoints rather than impose strict fixed-parameter commutation. The argument does not prove that the proposed absolute-shtuka object supplies the grading, unit, or their orbit.

The [exact replay](check-reciprocal-parameter.js) checks the literal progression, both matrix scalars, and the endpoint identities over finite coefficient rings with and without zero divisors.

A [line-element construction](line-element-marks.md) gives another sufficient source of the parameter and both operations, using a special lambda-ring comparison rather than a chosen weight-one frame.
