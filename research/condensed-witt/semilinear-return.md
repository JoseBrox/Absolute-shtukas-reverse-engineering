# A semilinear return does not by itself retain the Witt parameter

The [finite-jet test](companion-jets.md) needs a rank-one **linear** return automorphism whose scalar is read by the comparison. A rank-one Frobenius-semilinear isomorphism is different: its scalar depends on the frame. Over a finite unramified orbit, even retaining its full linear return retains only the norm of the one-step scalar. This gives a concrete test for a proposed source of the line element; it is not an obstruction to every form of native overlap.

## What is visible without a frame

Let \(O\) be the integers in the degree-\(f\) unramified extension of \(\mathbb Q_p\), with Frobenius \(\sigma\), and use \(S=O/p^h\) for \(h\ge1\). On a free line with basis \(e\), a \(\sigma\)-semilinear isomorphism has the form \(T(e)=a e\) with \(a\in S^\times\). Replacing \(e\) by \(be\) replaces \(a\) by \(a\,\sigma(b)/b\). The linear return \(T^f\) acts by \(N(a)=\prod_{i=0}^{f-1}\sigma^i(a)\), which is basis-independent and, by reduction directly from a lift to the unramified ring, lies in \((\mathbb Z/p^h)^\times\).

In fact the norm gives exactly the isomorphism classes of these unframed lines, at every depth: it is surjective, and its kernel is the image of \(b\mapsto\sigma(b)/b\). In the residue field this follows from cyclicity of the multiplicative group. For the induction from one depth to the next, the two maps on \(1+p^j x\) modulo \(p^{j+1}\), \(j\ge1\), are respectively
\[
 1+p^j\operatorname{Tr}(\bar x),\qquad
 1+p^j(\sigma(\bar x)-\bar x).
\]
The finite-field trace is onto (it is a nonzero linear map: the trace polynomial has degree smaller than the residue field size). The image of \(\sigma-1\) is precisely its kernel by the dimension count, since the fixed subfield is \(\mathbb F_p\). Lift a chosen preimage or frame and correct the remaining error in that layer. This proves the assertion, including when \(p\mid f\), and the same successive corrections also work over the complete \(O\). Here this argument is used only for the unramified finite-orbit model.

## A literal marked test

Over \(\mathbb F_{7^3}\) with Frobenius \(x\mapsto x^7\), the scalars \(2\) and \(4\) in the prime field both have norm \(1\). The corresponding semilinear lines are isomorphic and their linear returns are the identity. Explicitly, in \(\mathbb F_7[b]/(b^3-2)\), the change of frame \(b^2\) multiplies the scalar by \(b^{12}=2\), so it takes \(2\) to \(4\). Yet the literal Witt parameter comparison of \(q=2\) and \(q=4\) has weight-one multipliers \(3\) and \(5\) at index two, for both marks. The characteristic series of the two literal scalars differ; the characteristic series of the two full linear returns agree.

Thus if a candidate supplies only the unframed semilinear line, or only this linear return, it cannot recover the *specified one-step scalar* in this example. A comparison must instead explain which scalar is to be the Witt parameter and retain extra information when necessary: for instance a canonical frame on the overlap, a genuinely linear marked return with that parameter as its scalar, or a separate line-element construction. A closed-return norm can be used as a different parameter, but it does not recover the original marked points in this test.

The [exact replay](check-semilinear-lines.js) verifies the norm and frame classification by enumeration over the first four unramified dyadic depths, and checks the odd-prime reciprocal example. No absolute-shtuka overlap is constructed here.

The [ordered transport comparison](parallel-transports.md) gives a way around this obstruction without a chosen frame, provided the actual overlap supplies two ordered maps with shared endpoints.
