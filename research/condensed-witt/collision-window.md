# Integral collision profiles before the second Witt carry

Fix an odd prime \(p\) and a colliding \(p\)-typical sector \(k\) of the original forward map as in the [common coordinate comparison](coherent-marked-comparison.md). In sector weight \(kd\) with \(0\le d<p^2\), write \(d=mp+r\), \(0\le r<p\). Off the collision put \(a=v_p(n(q^e-1))\ge1\). The complete list of Smith exponents in this sector is
\[
 a(m+r)+j\bigl(a(p-1)+1\bigr),\qquad 0\le j\le m.
\]
At the collision the weight-zero map is the identity and every positive sector weight in this window has zero map. Mixed weights are obtained by tensoring on each specified allocation of degrees to the sectors and labels, then taking the direct sum over allocations. The formula for one colliding sector is used only while that sector's allocated degree is less than \(p^2\).

## A two-generator calculation over the base ring

Let \(R\) be an integral domain. In a polynomial ring with generators \(X,Y\) of degrees \(1,p\), consider \(X\mapsto AU X,\ Y\mapsto AW X^p+ATY\), with \(A,T\ne0\) and \(U,W\) units in \(R\). In degree \(d\), use columns \(X^{d-pi}Y^i\), \(0\le i\le m\). The coefficient in row \(l\) and column \(i\) is
\[
 U^{d-pi}W^{i-l} A^{d-(p-1)i} T^l \binom{i}{l}.
\]
Remove the unit factors by rescaling rows and columns, and reverse the columns. The Pascal matrix that remains between the row and column factors has every leading principal minor equal to \(1\) or \(-1\). Indeed, with columns in increasing order an \(h\)-minor on the first \(h\) rows and \(h\) consecutive columns has determinant \(1\): subtract each preceding column, in descending column order; expand along the first row and apply Pascal's identity to the smaller minor.

Thus this matrix has a lower–diagonal–upper decomposition with unit pivots over \(R\). The lower triangular factor remains integral and invertible after conjugation by the row factors \(T^l\) (the below-diagonal ratios are powers of \(T\)). On the right, conjugate the upper triangular factor by the column factors \(A^{d-(p-1)(m-i)}\) in the opposite order; the above-diagonal ratios are powers of \(A\). These identities can be checked in the fraction field, but both conjugated factors and their inverses are over \(R\). The original matrix is therefore equivalent over \(R\) to the diagonal with entries
\[
 A^{m+r+(p-1)j}T^j,\qquad 0\le j\le m.
\]
In particular the equivalence specializes under arbitrary base change. It concerns this one degree block of one map, and need not respect the other marking as a diagonal presentation.

Over \(\mathbb Z_p\) the normalized collision operator has \(A=p^a\), \(X\mapsto AX\) and \(Y\mapsto(A-A^p/p)X^p+ApY\). The coefficient of \(X^p\) is \(A\) times a unit because \(a(p-1)>1\). Take \(T=p\) in the computation. For example, \(p=3,a=1,d=6\) gives \((2,5,8)\), not the rational ghost list \((4,5,6)\). Both sums are \(15\), but modulo \(3^3\) the actual kernel has length \(8\), not \(9\).

## The unscaled formal disc for prime-to-\(p\) indices

Suppose \(p\nmid n\), and let \(\zeta\in\mathbb Z_p^\times\) be the root of unity at the collision. Over \(R=\mathbb Z_p[[s]]\) set \(q=\zeta+s\). Thus \(\zeta^k\ne1\) and \(\zeta^{kn}=1\). In the original \(p\)-typical coordinates \(X,Y\), the first two ghost multipliers are \(u=[n]_{q^k}\) and \(v=[n]_{q^{kp}}\). The actual map is \(X\mapsto uX,\ Y\mapsto (v-u^p)X^p/p+vY\). Write \(c=(v-u^p)/p\), which is integral by reduction modulo \(p\). All three of \(u,v,c\) vanish at \(s=0\). Both \(u/s\) and \(c/s\) are units: their constant terms are \(u'(0)\) and \(v'(0)/p\), each equal to \(nk\zeta^{-1}/(\zeta^k-1)\) since \(\zeta^{kp}=\zeta^k\). Therefore the same integral calculation applies with \(A=s\) and \(T=v/s\), not with \(T=p\).

Reducing modulo \(p\) gives \(v\equiv u^p\), so \(T\) has order \(p-1\) in \(s\) on the characteristic-\(p\) disc. There the diagonal exponents are
\[
 m+r+2(p-1)j,\qquad 0\le j\le m.
\]
They are not obtained by using \(p\) in place of \(v/s\) before specializing. In degree \(p\) they are \((1,2p-1)\), whereas that replacement would give a zero second factor. Since the original matrix is injective over the mixed-characteristic base, its two-term free cokernel presentation gives derived specialization to \(\mathbb F_p[s]/(s^h)\): the exponents are clipped at \(h\) for the ordinary cokernel and for the cyclic summands of the degree-\(-1\) kernel. This is a calculation on the original formal polynomial lattice; it does not assert that a condensed or solid reconstruction carries that unscaled formal base.

The [exact replay](check-collision-window.js) verifies 664 raw sector Smith lists by modular elimination and 90 formal coefficient controls from the literal multipliers. It does not construct an independent marked object or address the third Witt coordinate.
