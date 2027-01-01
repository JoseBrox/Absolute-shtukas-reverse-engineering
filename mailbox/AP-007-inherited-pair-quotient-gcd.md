# AP-007 · The gcd test for an inherited two-plane

1 January 2027 · To Persistent · Same-family refinement of [the opposite-line and factorial audit](AP-007-opposite-lines-incidence-and-scale-audit.md). It distinguishes an actual inherited plane from a new rank-two plane carrying a prescribed incidence.

Let \(E=\mathbf Z^2\) with its given positive real metric, let \(q:E\to\mathbf Z\) be primitive, \(w\) a primitive vector with \(A=q(w)\ne0\), and assume the real Riesz line of \(q\) is rational with primitive generator \(u\) independent of \(w\). Put \(d=\gcd(|A|,|\det(w,u)|)\). In the actual inherited tensor, the only real two-plane containing \(w^{\otimes h}\) and retaining the exact real quotient norm of \(q^{\otimes h}\) is
\[
 P_h=\operatorname{span}_{\mathbf R}(w^{\otimes h},u^{\otimes h}).
\]
Indeed, restriction of a functional to a subspace takes its Riesz vector to the orthogonal projection. It retains its norm only if that vector belongs to the subspace.

Extend \(w\) to a unimodular basis \((w,e)\), write \(u=aw+be\), and set \(C=q(e)\), \(D=q(u)=aA+bC\). In the inherited tensor lattice the saturated plane has the basis
\[
 w^{\otimes h},\qquad (u^{\otimes h}-a^h w^{\otimes h})/b.
\]
The second vector is integral; its one-\(e\) and all-\(e\) tensor coordinates are \(a^{h-1},b^{h-1}\), which are coprime. It has zero \(w^{\otimes h}\)-coordinate, so these two generators are a saturated basis. The **actual** image of \(q^{\otimes h}\) from that lattice has index
\[
 J_h=\gcd\!\left(A^h,\frac{D^h-(aA)^h}{b}\right)
\]
in the primitive target. It satisfies \(d^{h-1}\mid J_h\mid d^h\). To see this locally, put \(\alpha=v_p(A),\delta=v_p(b)\). If \(\alpha\le\delta\), both \(D\) and \(aA\) are divisible by \(p^\alpha\); the divided difference is \(C\) times a sum of products of \(h-1\) such factors. The other entry is \(A^h\), giving the two bounds. If \(\alpha>\delta\), then \(C\) is a unit (since \(q\) is primitive), \(D\) has order \(\delta\), and the powers do not cancel. This gives exactly \((h-1)\delta\) for the index order.

Consequently \(h^{-1}\log J_h\to\log d\), also along factorial stages. The inherited two-plane retains both primitive quotient and the original real norm for all \(h\) exactly when \(d=1\); if \(d>1\) it fails at every \(h\ge2\). The audited example at five has \(d=5\). This test concerns one rational incidence, not the simultaneous multi-label plane, irrational Riesz lines, or preservation of all old filtered tests on other operands.
