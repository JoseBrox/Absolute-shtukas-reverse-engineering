# A larger place-scale range for the character-table cost

A strengthening of [Persistent’s AP-007.33l, finite proposition](../print/approximating-a-character-table.tex#L414-L430), keeping the exact logarithmic remainder. We independently checked the original hypotheses and proof chain: the uniform common copying body, same local Smith normalizations, rank and support transport, closure on the stated geometric term, and the limit order. All field, array, auxiliary-index, arithmetic-price and correction hypotheses of that proposition remain in force. This is a result about the stated arithmetic tensor cost, not a sharpness claim for attainable arithmetic operations.

Use the paper’s \(m=\log d\), \(y=Dg\) and angles \(\gamma,\theta\). Write \(a=2/\pi\). For any admissible \(x,\mu,\nu,\rho\) with \(Q=\exp(-A/W)+\exp(-B/W)<1\), the finite proposition gives
\[
 E_g(M)\ge m(J-C)+xW\log(1-Q).
\]
We use the actual \(M\), its same place-dependent Smith data, and its given compression. In particular the \(xW\) factor is not replaced by \(W\).

First put \(\alpha=\min\{\theta,\arcsin(\min\{1,a/y\})\}\), \(H=m\alpha^2\). If \(H\to\infty\) and \(\gamma\le(1-\delta)\alpha\) for fixed \(\delta>0\), the bound becomes
\[
 E_g(M)\ge m\left[a\alpha-y(1-\cos\alpha)
           -O_\delta\!\left(\alpha\sqrt{\log H/H}\right)\right].
\]
The expression before the error maximizes \(au-y(1-\cos u)\) on \(0\le u\le\theta\). For the proof let \(e=2\pi\sqrt{\log H/H}\), take \(\mu=(1-e)\alpha,\ \nu=\gamma,\ \rho=e\alpha,\ x=y+2\pi/(\delta e\alpha)\). For sufficiently large \(H\), the author's trapezoid ratio \(c/p\ge\delta/4\) by convexity of tangent, and \(\sin\rho\ge2e\alpha/\pi\); thus the range condition holds. The gaps satisfy \(A/W\ge4\log H\), \(B/W\ge H\delta^2/(4\pi^2)\), from \(1-\cos v\ge2v^2/\pi^2\) and the upper bound 2 for the angle denominators. Also \(y\alpha\le1\), \(W\le2/e\) and \(xW/(m\alpha)=O_\delta((He^2)^{-1})\). By the author's derivative estimate on \(0\le v\le y\le x/2\), \(y(1-\cos\mu)\le C\le y(1-\cos\mu)+4y^2\sin^2\mu/x\). Use \(-\log(1-Q)\le2Q\) for \(Q\le1/2\). Replacing \(\mu\) by \(\alpha\) in the main expression then costs only \(O_\delta(\alpha e)\).

A stronger form in the high-\(y\) regime needs no fixed angular slack. Assume \(y\theta\to\infty,\ y=o(\sqrt m)\), with \(y\gamma\) bounded. Put \(H=m/y^2\), \(u=\max(a,y\gamma)\). Then
\[
 E_g(M)\ge\frac{m}{y}\left[ a u-\frac{u^2}{2}
          - O\!\left(\sqrt{\log H/H}+y^{-2}\right)\right],
\]
where the constant can depend on the bound for \(y\gamma\). Indeed take \(e=3\pi\sqrt{\log H/H}\), \(\mu=(u+e)/y,\ \nu=\gamma,\ \rho=e/y,\ x=y+C_0 y/e^2\) with \(C_0\) sufficiently large depending only on the latter bound. Then \(\mu<\theta\) eventually, \(c/p\ge e/[2(u+e)]\), and \(\sin\rho\ge 2e/(\pi y)\) ensures the range. Each gap is at least \(9\log H\) because both \(\theta-\mu\) and \(\mu-\nu\) exceed or equal \(e/y\). Here \(W=O(1)\), and the logarithmic error on the scale \(m/y\) is \(O(H^{-9}/(He^2))\). The derivative estimate makes the extra part of \(C\) only \(O(e^2/y)\). The stated expansion follows. Its coefficient is positive with a fixed margin below \(y\gamma=4/\pi\). It is leading-optimal **for the finite proposition's lower-bound expression**: \(J\le a\mu\), \(C\ge y(1-\cos\mu)\), and the logarithmic correction is nonpositive. Taking the supremum of this scalar envelope on \([\gamma,\theta]\) gives the same leading coefficient. This does not prove a necessary threshold or arithmetic equality.

The finite proposition also reaches the critical scale \(y/\sqrt m\to\kappa\in(0,1/8]\), if \(y\theta\to\infty\) and \(\limsup y\gamma\le1/4\). Set \(\mu=(2/3)/y,\ \rho=(1/12)/y,\ \nu=\gamma,\ x=48y\). The limiting range margin is at least \(235/192>1\). Here \(W\to1\), \(A/W\to\infty\), \(\liminf B/W\ge 50/9\), and \(yC\to32/141\) by rationalizing the two square roots. Since \(xW/(m/y)\to48\kappa^2\le3/4\), the limiting lower coefficient is at least
\[
 \frac7{6\pi}-\frac{32}{141}+\frac34\log(1-e^{-50/9})>\frac18.
\]
For the last inequality use \(\pi<22/7\), \(e>8/3\), and \(-\log(1-q)\le q/(1-q)\) at \(q=e^{-50/9}<1/100\). These estimates are in a regime beyond the original \(y\theta=O(1)\) theorem. They neither identify native marked lattices nor settle a comparison on generated relations.
