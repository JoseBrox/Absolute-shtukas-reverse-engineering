# Linear transports preserving the cubic label at 3

The [maximal cubic lattice at 3](cubic-prime-three.md) does not admit the sign parameter as the ratio of two cubic-algebra maps on common endpoints. The obstruction persists for **linear** maps, without requiring multiplication, if they fix the marked unit, preserve the coefficient line, and commute with the retained cubic Galois action. Here is the full group of such linear maps, including its nonflat fibers.

## The centralizer on the integral order

Let \(A=\mathbb Z_3[\zeta]\), \(\pi=\zeta-1\), \(a^3=2\), and let \(B\) be the maximal order with \(A\)-basis \(1,a,\tau\), where \(\tau=\pi/(a+1)\). Mark \(1\), the line \(Aa\), and the actual \(A\)-linear Galois operator \(r(a)=\zeta a\). Since \(\tau=(\pi/3)(a^2-a+1)\) and \(\pi^2=-3\zeta\),
\[
 r(\tau)=\zeta^2\tau-\zeta^2a-1.
\]
Let \(R\) be any \(A\)-algebra. An \(R\)-linear automorphism \(F\) of \(B\otimes_A R\) preserving the marked unit and line has the form
\[
 F(1)=1,\qquad F(a)=q a,\qquad F(\tau)=c\tau+b a+d,
\]
with \(q,c\) units. Commutation with \(r\) is automatic on \(1,a\). On \(\tau\), comparison of coefficients gives exactly
\[
 c=1+(1-\zeta^2)d,\qquad q=c+\pi\zeta^{-1}b .
\]
Thus the group is represented by the ring \(A[b,d,c^{-1},q^{-1}]\) with \(c,q\) the displayed polynomials. These equations use no division by \(\pi\), so apply to test rings with \(\pi\)-torsion. The composition \(F\circ F'\) has parameters \(b'q+c'b\) and \(d'+c'd\).

Over the fraction field, the two nonconstant eigenspaces for \(r\) give the two independent scalars \(q,c\). On a flat \(A\)-base those scalars are admissible precisely when both are units congruent to \(1\) modulo \(\pi\); then \(b,d\) are determined. On the residue fiber there are two independent additive parameters, although \(q=c=1\). In fact \(r(\tau)=\tau-(a+1)\) in that fiber, and commuting with this shear already forces \(q=c=1\), even before lifting. The action on the marked order therefore retains the parameters rather than replacing them by their collapsed scalar.

## Consequence for an ordered pair

Any two such linear transports on the same marked endpoints have a quotient of the same kind: equivariance is preserved under composition with an inverse. Its scalar on the coefficient line is again congruent to \(1\). In particular it cannot be \(-1\) over \(A\), nor in residue characteristic three. The obstruction does not rely on prescribing a diagonal operator in the ambient power coordinates or on preserving cubic multiplication.

Equivariance is an essential hypothesis. The basis operator fixing \(1,\tau\) and sending \(a\) to \(-a\) is an integral linear automorphism; its commutator with \(r\) sends \(\tau\) to \(2\zeta^2a\) up to sign, nonzero even in the residue fiber. Thus a pair on the bare marked line can realize the sign, but it does not retain the original labeled coefficient action on this fixed order.

The conclusion concerns this fixed coefficient chart. It neither requires a future native overlap to carry this particular Galois action nor rules out a different chart or a genuinely transported marked action on different endpoints. A proposed comparison should specify which of these data its two maps preserve.

The [exact replay](check-cubic-linear-transports.js) checks the linear commutator equations and their additive specialization.
