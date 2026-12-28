# One common orientation for joint exchange

A strengthening of [Persistent’s AP-007.33k](../print/exchange-of-labels.tex), on its stated geometric and arithmetic inputs. We checked the proof through the common-body inequality, denominator clearing, midpoint decoding and the dyadic Smith calculation. We now optimize the **common-translate geometric certificate**, not the cost of a realized arithmetic operation.

Take label pairs of sizes \(d_j\), log sizes \(m_j=\log d_j\), and displacements \(g_je_j\) with \(|e_j|=1\). Use one fixed system of prices, places, and scales and one operation tested uniformly over rotations and reflections of the entire configuration. Let \(D\) be as in AP33k, \(r=1/(\pi D)\), and \(t_j=g_j/r\). Put
\[
 b(s)=\sqrt{s_+}-\arctan\sqrt{s_+},\qquad
 B_t(p)=1+\frac{b(t^2+2tp)+b(t^2-2tp)-2t}{\pi}.
\]
The lower bound for the uniform cost \(\sup(\mathrm{ex}(U)+D\eta)\) is
\[
 \max_{|z|=1}\sum_j m_j B_{t_j}(|z\cdot e_j|).
\]
This is exactly the minimax of the **geometric test**: the infimum over compact convex \(K\) of half-perimeter \(1/D\) of the supremum over orientations and one common \(k\in K\) of the summed hull certificate in AP33k. The arithmetic proof supplies one such \(K\) for the fixed prices and orientations; it does not assert that this \(K\) is the disk.

Indeed keep all independent input labels and retain the output copies at the **same** \(k\) for every pair, as in the original lemma. This charges \(\eta\) once, even when the exchange couples the pairs. For each fixed \(z\), rotate and reflect the entire frame; choose the support point of each rotated copy of \(K\) in direction \(z\), breaking a face tie at its midpoint. Its averaging gives \(rz\); the body averages to the radius-\(r\) disk. Before taking a half-perimeter integral the support of the hull is the maximum of the support of the body and the linear contribution of the added point. Jensen therefore bounds the mean certificate from below by the disk certificate. An added point of radius \(r\sqrt{1+s}\) extends the disk half-perimeter by \(r b(s)\) if \(s>0\), by the tangent-and-arc formula, and by zero otherwise. This gives exactly \(B_t\). For the disk, the sum is convex in the added point \(k\), so its supremum can be taken on the boundary. Rotating the disk changes nothing. This proves equality for the geometric minimax.

For one pair the maximizing \(p\) is 0 or 1. In fact for \(p>0\), when both arguments in \(b\) are positive the sign of the derivative in \(p\) is the sign of \(1-\sqrt{t^4-4t^2p^2}\), using \(b'(s)=\sqrt{s}/(2(1+s))\). This sign can change only from negative to positive. When the smaller argument is nonpositive the derivative is positive. The endpoint difference, multiplied by \(\pi\), is
\[
 \Delta(t)=b(t^2+2t)+b(t^2-2t)-2b(t^2).
\]
It is positive at \(t\le1\) and negative at \(t\ge\sqrt{2+\sqrt5}\), by the same derivative. It strictly decreases on \([1,2]\): its positive derivative term is \(\sqrt{t^2+2t}/(t+1)<1\), whereas the subtracted term is \(2t^2/(1+t^2)\ge1\). Until \(\sqrt{2+\sqrt5}<2.1\), the additional positive derivative term \(\sqrt{t^2-2t}/(t-1)\) is below \(1/2\), while the subtracted term is at least \(8/5\). Thus there is exactly one switch (independent rational square-root and arctangent bounds place it between 1.690529924 and 1.690529925). Below it the optimum is parallel, above it perpendicular.

For a finite joint control take two equal perpendicular pairs at \(t=4\). The function \(B_4(\sqrt{x})\) is strictly concave in \(x\) on \([0,1]\). To see this, the derivative of \(b(16+8\sqrt{x})+b(16-8\sqrt{x})\) is a positive constant times the symmetric-interval average of \(b''\). This average strictly decreases as the interval grows, since \(b''''(s)=(3+15s+45s^2-15s^3)/(16s^{5/2}(1+s)^4)<0\) on \([8,24]\). The sum at \(x\) and \(1-x\) therefore peaks at \(x=1/2\). The diagonal common mark strictly beats axial marks, but it does not attain the sum of two separately chosen perpendicular optima.

Finally for \(t_j=L\tau_j\) with \(\tau_j>0\) fixed, the uniform expansion \(B_t(p)=(2-p^2)/(\pi t)+O(t^{-3})\) follows by expanding the two square roots and arctangents together. Write \(n_j\perp e_j\) unit and \(Q=\sum_j(m_j/\tau_j)n_jn_j^{\mathsf T}\). The leading optimized certificate is \((\operatorname{tr}Q+\lambda_{\max}(Q))/(\pi L)\), with \(O(L^{-3})\) error for the fixed list. Neither this limit nor the exact minimax supplies a native cap identification or contradicts the prescribed-plane proof on a chosen tensor.
