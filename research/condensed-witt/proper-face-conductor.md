# The conductor of the proper-face Witt order

On the supplied Laurent overlap, passing every proper-face evaluation creates a larger order with one additional direction. The conductor describes exactly which multiplicative congruence cuts it back to the native order, and classifies the intermediate lattices. It does not derive the proper-face system or this congruence from absolute shtukas.

## The two orders over the Laurent ring

Use \(R=\mathbb Z[q,q^{-1}]\), \(d=q-1\), and \(n\ge3\). Let \(A\subset R^n\) be the polynomial evaluation order on \(z_i=q^i\), \(0\le i<n\), and \(B\) the tuples interpolable by a polynomial on each proper subset. Write \(x=q^{n-1}\) and
\[
 E(X)=\prod_{i=0}^{n-2}(X-q^i),\qquad
 U=(0,\ldots,0,E(x)/d).
\]
Then \(B=A+RU\). To prove this, subtract a lift on the first \(n-1\) nodes, leaving only a last-coordinate residual \(w\). On a face containing \(x\), a polynomial vanishing at its other nodes is divisible by the product of the corresponding linear factors. This follows by repeated monic division and cancellation of nonzero root differences in the domain \(R\). The face omitting \(q^{n-2}\) therefore requires \(w\) divisible by \(E(x)/(x-q^{n-2})\), a unit times \(E(x)/d\). This also suffices on all other faces: every difference \(x-q^i\) is a multiple of \(d\), so \(E(x)/(x-q^i)\) divides \(E(x)/d\). A full interpolation instead requires divisibility by \(E(x)\). In the original Newton basis, \(B\) thus replaces only the last column \(E\) with \(U\), with \(E=dU\) on the named nodes. In particular \(B/A\simeq R/(d)\).

## The boundary algebra and all intermediate orders

The conductor \(\mathfrak f=\{b\in B:bB\subset A\}\) is
\[
 \mathfrak f=\{a\in A:a(x)\in dR\}.
\]
Indeed a conductor element belongs to \(A\) by multiplication by \(1\); multiplication by the additional generator \(U\) gives \(a(x)U\), which lies in \(A\) exactly when \(a(x)\in dR\). The quotient \(A/\mathfrak f=R/(d)\) consists of constants modulo \(d\). Also
\[
 B/\mathfrak f \;\simeq\; (R/(d))[\epsilon]/(\epsilon^2),
 \qquad U\longmapsto\epsilon.
\]
The additional generator is free over \(R/(d)\) in this quotient, since \(dU=E\in\mathfrak f\) and any smaller annihilator modulo \(d\) would put the generator in \(A\). Its square is \((E(x)/d)U\), which is zero modulo \(\mathfrak f\) since \(E(x)\) is divisible by \(d^{n-1}\) and \(n\ge3\). For \(n=2\) that ratio is \(1\), and the boundary generator is idempotent rather than square-zero.

In particular \(A\) is the pullback of the inclusion of constants \(R/(d)\hookrightarrow B/\mathfrak f\) along \(B\to B/\mathfrak f\). Equivalently the coefficient of \(\epsilon\) must vanish. This is precisely the final shared interpolation condition on the supplied order, not a reconstruction rule from the separate faces. The [normalized weighted functional](integral-pushforward.md) reads the same coordinate: \(\lambda(U)=1/d\) and \(\lambda(A)\subset R\). Thus its fractional value detects the whole defect, not just a nonzero example.

Every intermediate \(R\)-order \(A\subset C\subset B\) contains \(\mathfrak f\), and corresponds to a subring of the boundary algebra containing its constants. Such subrings are exactly the constants plus \(I\epsilon\), where \(I\) is an ideal of \(R/(d)=\mathbb Z\), since \(\epsilon^2=0\). Thus
\[
 C=A+kRU,\qquad k\ge0,
\]
with the integer \(k\) uniquely determined. In the displayed Newton coordinates this replaces the last coefficient module by \((d,k)\subset R\). For \(k\ge2\) these are finite torsion-free but not locally free at \((p,d)\) for any prime \(p\mid k\): the localized ideal is proper and cannot be principal since \(d,k\) have no common nonunit factor in the localized unique factorization domain. A direct summand of a finite free module over a local ring would be free. Nevertheless, for \(k>0\) these orders agree with \(B\) at every height-one localization, since \(k\) is a unit at \((d)\) and \(d\) is a unit at every other height-one prime. This is a concrete mixed-characteristic distinction between different candidate extensions. It does not contradict [recognition of the native free order by height-one tests](proper-subset-evaluation.md#several-residue-clusters-and-the-laurent-base), which compares an order containing \(A\) with \(A\) itself, not with an arbitrary non-free order.

The [exact replay](check-proper-face-conductor.js) checks the named coordinates, the two generators of the boundary algebra, and the \(n=2\) control on several split progressions. The proof over the Laurent ring is integral and does not rely on those specializations.
