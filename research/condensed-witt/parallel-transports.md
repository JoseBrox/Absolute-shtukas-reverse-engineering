# An ordered pair of transports gives a frame-independent scalar

The [semilinear return test](semilinear-return.md) loses the one-step scalar if it keeps only one unframed Frobenius line. A candidate can avoid choosing a frame if it supplies **two ordered transports with the same endpoints**. This criterion does not assert that the required pair occurs in the proposed condensed geometry.

## The relative scalar

For a commutative ring \(S\) and an endomorphism \(\sigma\), let \(L,M\) be invertible \(S\)-modules and suppose there are specified isomorphisms
\[
 T,U:\sigma^*L\longrightarrow M.
\]
Then \(TU^{-1}\in\operatorname{Aut}_S(M)=S^\times\) is multiplication by a canonical unit \(q\). Changes of frame at either endpoint cancel. The construction commutes with compatible base change and needs no inverse for \(\sigma\): \(T,U\) here are isomorphisms on the pullback, not necessarily invertible maps on the underlying semilinear source. For example, on \(\mathbb F_2[\epsilon]/(\epsilon^2)\), squaring kills \(\epsilon\), but the pullback-linear transports with multipliers \(1+\epsilon,1\) still give the unit \(1+\epsilon\).

Tensor powers give the actual substitution \(q\mapsto q^m\): the ratio of \(T^{\otimes m}\) and \(U^{\otimes m}\) is multiplication by \(q^m\) on \(M^{\otimes m}\). By contrast, composing along \(m\) successive Frobenius endpoints in a common frame typically gives \(\prod_{j<m}\sigma^j(q)\), not \(q^m\). Thus a proposed power pullback must be compared with the tensor power of the ordered pair, rather than identified with iteration solely because both constructions use the integer \(m\).

If the two transports are only meromorphic isomorphisms on a discrete valuation ring, their quotient preserves the integral line invertibly exactly when their one-step valuations agree. In higher rank the corresponding sufficient and necessary condition is equality of their image lattices, not equality of determinants or Smith lists. For instance \(\operatorname{diag}(\pi,1)\) and \(\operatorname{diag}(1,\pi)\) have the same Smith list but their ratio is not an integral automorphism. This is why the shared integral line or lattice must be established before reading the relative map.

## Rooted return and the two checks

When the two maps are invertible semilinear returns on the same line and \(\sigma^f=1\), one can recover the same scalar by replacing just the last edge of the cycle:
\[
 (TU^{f-1})(U^f)^{-1}=TU^{-1}.
\]
It is important that the return is based at the common endpoint. Swapping the ordered pair inverts the parameter; changing the basepoint can conjugate it. If \(U(e)=b e\), the simultaneous isomorphism classes in the finite unramified setting of the preceding note are exactly \((q,N(b))\), since a frame change matching \(U\) then matches \(T=qU\). Separate closed returns retain only \(N(b)\) and \(N(q)N(b)\).

* Over \(\mathbb F_{7^3}\), the pairs with \(U=\sigma\) and \(T=2\sigma\) or \(4\sigma\) have identical individual closed returns. Their relative scalars are nevertheless \(2\) and \(4\), giving the two different literal index-two factors \(3\) and \(5\).
* Over \(\mathbb F_4\), let \(\zeta\) have order three and use \(U=\sigma,\ T=\zeta\sigma\). Both closed returns again equal one. The relative scalar at the chosen endpoint is \(\zeta\), while at its conjugate it is \(\zeta^2\). Moreover \(TU=qU^2\) and \(UT=\sigma(q)U^2\); requiring strict commutation would force \(q=\sigma(q)\) and would incorrectly discard this example. The twofold tensor power has scalar \(\zeta^2\), while the twofold successive ratio is \(1\).

The [exact replay](check-parallel-transports.js) checks the finite-field rooted example, the noninvertible Frobenius example, and the difference between tensor powers and successive composition. For the native comparison the missing data are the actual ordered pair on a common integral line, its parameter family, and compatibility of the geometric power maps with these tensor powers. One can then apply the [line-element](line-element-marks.md) and [finite-jet](companion-jets.md) criteria. Adjoining a second transport by prescribing the intended scalar would only reproduce the benchmark.

The [labelled cubic coefficient line](cubic-coefficient-line.md) realizes this criterion on one actual finite coefficient line, with the original two Galois labels. It does not recover the universal Laurent family.
