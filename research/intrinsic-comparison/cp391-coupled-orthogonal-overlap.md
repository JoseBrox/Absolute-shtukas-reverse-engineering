# CP-391: a prime-five obstruction to the orthogonal overlap retraction

Keep the original [source-grade matching bands](common-active-filtered-comparison.md) and their [actual carried-quarter cuts](sixteen-letter-carried-quarter-primitive-high-arrow.md) on the source-2 sector. Use the same [physical coefficient metric](global-projected-word-metric.md), declaring the original raw coefficient axes orthonormal. The question here is whether the canonical orthogonal retractions to two carried pieces are compatible with an integral orthogonal retraction to their **actual common raw overlap**. Ordinary membership of that overlap is a separate question.

## The fixed native overlap

For one of the genuine ordered descriptors with source 2 put
\[
 B_i=\langle H_i,e+L_i\rangle,\qquad
 N=B_0+B_1+B_3,\qquad i\in\{0,1,3\}.
\]
Here \(e\) is the original source axis and \(H_i,L_i\) are the original signed high and low axes. Write a vector as \(\sum_i[t_i(e+L_i)+h_i H_i]\), with \(x=\sum_i t_i\). Thus the marked source/low relation \(x=\sum_i t_i\) is a unit-pivot equation in the actual raw rows. The inherited squared norm on \(N\) is
\[
   Q(t,h)=x^2+\sum_i t_i^2+\sum_i h_i^2 .
\]

Start with the literal quarter \(U_{01}^{++}*B_2\) on the original active matching with mate \(0\) at the **closed** cutoff \(c=f-2(p+4q)+1\). Its exact high constraint is \(h_0=x\); its outside-quarter arm is included at relative grade zero. Use the [actual all-six site action](all-six-coordinate-restrictions.md) \(\rho=(0\,1\,3)\), fixing 2, to carry the ordered descriptor, quarter, matching and physical sides together. Its transported constraint is \(h_1=x\) at the same carried cutoff. By taking both actual transported flag families on the source-2 sector and then looking at one held descriptor, this gives two genuine subspaces of the same \(N\). No comparison identifies distinct descriptor tags, and neither side is the earlier strict source cut that omits an outside arm.

Use \(\lambda_i=h_i-x\) and put \(G_i=\ker\lambda_i\). Since the two equations solve for distinct high coefficients with coefficient 1, the actual common overlap \(G_{01}=G_0\cap G_1\) is primitive and reduces to the literal raw intersection over every coefficient ring. A nonorthogonal integral retraction can simply replace \(h_0,h_1\) by \(x\). This proves ordinary compatibility independent of the metric calculation. On the original compensation reads \(f_i=t_i-x\) and the original high reads, the law \(\sum_i f_i=-2x\) also makes the common marked overlap a literal intersection at the \(5\)-primary caps used below, since 2 is a unit there. At even caps one must not substitute the intersection of separately projected output images for the actual raw intersection.

## Individual canonical retractions and their coupled restriction

For the Gram \(I+\mathbf1\mathbf1^t\) on the \(t\)-coordinates, the Riesz normal of \(\lambda_i\) has \(-\mathbf1/4\) on \(t\) and unit coefficient on \(h_i\). Its squared norm is \(7/4\), so the canonical orthogonal projection \(P_i:N_{\mathbf R}\to G_i\) is
\[
       t_j\longmapsto t_j+\lambda_i/7,\qquad
       h_i\longmapsto h_i-4\lambda_i/7
\]
with other high rows unchanged. These are conjugate by the actual carried permutation. They are defined on the original \(N\) over \(\mathbf Z[1/7]\) and give the same commuting retractions at every \(5^h\). On the corresponding real quotient by their orthogonal kernels the retractions induce the exact inherited forms.

For the simultaneous retraction the two normal lines must instead be used together. Their coupled Gram and inverse are
\[
 \frac14\begin{pmatrix}7&3\\3&7\end{pmatrix},
 \qquad
 \frac1{10}\begin{pmatrix}7&-3\\-3&7\end{pmatrix}.
\]
The unique orthogonal projection \(P_{01}:N_{\mathbf R}\to G_{01}\) therefore adds \((\lambda_0+\lambda_1)/10\) to each \(t_j\) and changes the retained high coefficients by
\[
   (h_0,h_1)\longmapsto
   (h_0,h_1)-\frac1{10}(7\lambda_0-3\lambda_1,\,-3\lambda_0+7\lambda_1).
\]
It fixes \(h_3\). On original integer marks this is integral exactly when \(10\mid(\lambda_0+\lambda_1)\): the low coordinates force the condition, and the two high numerators then have the requisite divisibility. In particular the coupled projection introduces a denominator at 5 although neither individual projection does.

The frozen actual high row \(H_1\in G_0\) has \((\lambda_0,\lambda_1)=(0,1)\). Its unique real overlap projection has
\[
 (t_0,t_1,t_3,h_0,h_1,h_3)=\tfrac1{10}(1,1,1,3,3,0),
 \qquad Q=3/10.
\]
There is no \(5\)-local value for the required \(t_0\): the equation \(10t_0=1\) fails already modulo 5. Composing the two separate orthogonal projections does not fix this; on \(H_1\) the second projection changes \(x\) while leaving \(h_0=0\), so it does not land in \(G_0\). The independent positive control \(e+L_0+H_0+H_1\) belongs to the genuine overlap and is fixed. These tests are on original marked raw rows and the same inherited form. They rule out integral gluing of the **orthogonal** restriction; they do not rule out nonorthogonal integral retractions or deny the primitive ordinary overlap.

The [exact replay](../../computations/support/cp391-coupled-orthogonal-overlap.js) retains the published raw rotation-and-grade check, tests the same Gram and cap matrices, and verifies the held obstruction modulo \(5,25,125\). Its [receipt](../../computations/support/cp391-coupled-orthogonal-overlap-output.txt) separates the actual raw/common observed image from ambient intersections of the separately observed images. This is the source-2 companion to the CP-397 literal cross-chart intersection, not a second result family or a universal metric claim.

The [companion CP-397 comparison](cp397-primitive-cross-chart-metric.md) shows a different failure: a literal primitive common carrier retains the short arithmetic image but has a larger inherited quotient norm.
