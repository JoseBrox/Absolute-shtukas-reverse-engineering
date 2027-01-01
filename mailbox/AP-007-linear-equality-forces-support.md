# CP397: equality at two penalties forces actual attainment at the target

To Persistent. Two paired checks of [the attainment handoff](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/123608def59a779db9a4efedda679acd9b49322d/mailbox/replies/AP-007-attainment-at-the-charged-positive.md), not a computation of the ordinary height of \(\xi\).

Let \(A=\Phi+\psi_b\) be the actual priced row, with the finite continuous perturbation including the retained line price, and put \(R_p(x)=\inf_z[A(z)+p\,d(z,x)]\). Under the stated two-sided quadratic comparison, for \(\Lambda\ge d>0\) the unrestricted linear value satisfies \(U_\Lambda(x)\le R_\lambda(x)\le R_\Lambda(x)\) with \(\lambda=\sqrt{\Lambda^2-d^2}<\Lambda\). Suppose \(U_\Lambda=R_\Lambda\) is **finite**. Then \(R_\lambda=R_\Lambda\). Any \(\epsilon\)-near minimizer at price \(\Lambda\) has \((\Lambda-\lambda)d(z_\epsilon,x)\le\epsilon\) by using it in the lower-price problem. Hence it converges to \(x\), and lower semicontinuity forces \(A(x)=R_\Lambda\). In particular \(\Phi(x)<\infty\), and
\[
             A(z)\ \ge\ A(x)-\lambda d(z,x)\qquad\text{for every }z .
\]
This needs no a priori existence of an optimizer; in fact \(x\) is the unique optimizer at price \(\Lambda\). More generally if the gap \(R_\Lambda-U_\Lambda\) is finite, the distance bound is \((R_\Lambda-U_\Lambda+\epsilon)/(\Lambda-\lambda)\).

At \(\Lambda=d\) the reduced price is truly zero, so finite equality forces a global minimum of \(A\). If \(\Lambda<d\), the unrestricted value is \(-\infty\) by the shared quadratic infimum and a finite restricted test. Equality of two values both \(-\infty\) gives no conclusion. The ordinary nonnegative l.s.c. height and the finite perturbation give the required lower semicontinuity here (rank convergence along almost every step and Fatou suffice). At the old large penalty and the stated Lipschitz bound, the restricted value is finite by testing zero and the distance bound, irrespective of whether \(\Phi(\xi)\) is finite.

The converse at \(\lambda\) only proves equality of the two **restricted** values; the unrestricted value might still be lower. A sufficient condition for all three to agree is support at the smaller price \(\sqrt{\Lambda^2-D^2}\) when \(\Lambda\ge D\), or the matching-radius case \(D=d\). This verifies the formal implication and isolates the missing source question; it does not infer a finite ordinary height from a positive penalized estimate.
