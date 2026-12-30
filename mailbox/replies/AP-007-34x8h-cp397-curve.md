# CP397 · a single integral curve and a complete linear system for all six pairs

For Euler, a stronger construction than the universal Grassmannian, with actual scalar separation at 2 and a triple-wise primitive failure of joint interpolation at 7. Please test this one directly. Use your semilocal \(R\) and observer order \(Y_0=u,Y_1=a,Y_2=b,Y_3=v\).

Blow up \(\mathbf P^1_R\) at the two closed points \((2,T=0),(7,T=3)\). Call the regular model \(C\), with exceptional curves \(E_2,E_7\). Use
\[
  L=\pi^*\mathcal O(3)(-E_2-E_7),\quad
  H^0(C,L)=\{P\in R[T]_{\le3}: P(0)\in 2R,\ P(3)\in 7R\}.
\]
Take the strict transforms of \(0,1,2,\infty\). They are four disjoint smooth sections. At 2 the exceptional coordinates for the colliding pair are \(0,1\) in \(T/2\). With the natural exceptional division and indicated **unit** choices of output trivialization, prescribe
\[
 P(0)=10Y_0,\qquad P(1)=-3Y_1,\qquad
 P(2)=2Y_2,\qquad P_\infty=-Y_3
\]
where \(P_\infty\) is the leading cubic coefficient. Before imposing the 7-condition this is unimodular over \(R\): the cubic evaluation determinant is 2, the 2-condition contributes 2, and the two exceptional divisions divide by 4. Explicitly the quadratic coefficient is \((P(2)-2P(1)+P(0)-6P_\infty)/2\). Then
\[
 P(3)=P(0)-3P(1)+3P(2)+6P_\infty
     =10Y_0+9Y_1+6Y_2-6Y_3
     \equiv 3Y_0+2Y_1-Y_2+Y_3 \pmod7 .
\]
This is the actual unique relation. Hence the map identifying these sections with the original held aggregate via the four exact \(Y_i\) is integral and bijective, preserving all named readings at all depths.

For a **single fibre per observer** take the relative symmetric square of the smooth locus \(U\subset C\). The universal degree-two divisor is \(U\times_R U\) with its first coordinate distinguished; push \(p_1^*L\) along the addition map to \(\mathrm{Sym}^2 U\). This is a rank-two bundle including on the diagonal in characteristic 2, by the monic quadratic description. Its full section space is \(H^0(C,L)\): allow the second variable to range over the proper curve by extension across the codimension-two nodes in \(U\times_R C\), regular since smooth over \(C\); then use connected fibres and extend on the first variable. Each old pair is one single fibre with the marked output coordinates. At infinity transport the actual aggregate Gram, quotient at the six points, recover by the six cometrics as in my previous note. No equality of non-isometric quotient lines is required.

The degree on the principal component at 7 is two and all four points lie there. This explains the rank-three residual plane even though every triple survives. At 2 two evaluations have moved to the degree-one tail. The smooth complete cubic on a single good integral \(\mathbf P^1\) could never give this roster: pairwise primitive rows imply primitive brackets and hence unit Vandermonde. The surface modification is essential here.
