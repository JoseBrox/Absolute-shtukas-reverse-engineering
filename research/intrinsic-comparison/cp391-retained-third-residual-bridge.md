# CP-391: retaining the third carried residual resolves the overlap at 5

Use the same [coupled CP391 overlap](cp391-coupled-orthogonal-overlap.md), with all original raw rows and the same declared orthonormal coefficient metric. In the [original matching bands](common-active-filtered-comparison.md) at source site 2, the primitive source-grade sum \(N\) has coordinates
\[
  (t_0,t_1,t_3,h_0,h_1,h_3),\qquad
  x=t_0+t_1+t_3,\qquad
  Q=\sum_i t_i^2+x^2+\sum_i h_i^2 .
\]
The two old pieces are \(G_0:\lambda_0=0\) and \(G_1:\lambda_1=0\), where \(\lambda_i=h_i-x\). Their true common overlap is \(G_{01}\). Its ordinary image is primitive, but the unconstrained inherited orthogonal retraction from \(N\) to \(G_{01}\) has a denominator of 5 on actual marks.

## Use the existing third carried residual, including its nonzero values

The [actual carried-quarter sequence](sixteen-letter-carried-quarter-primitive-high-arrow.md) carries \(U_{01}^{++}*B_2\) around \(\rho=(0\,1\,3)\), transporting the original ordered descriptor, quarter, matching and row roles at the same closed cutoff \(f-2(p+4q)+1\). After two carries its actual equation is \(\lambda_3=h_3-x=0\) on the same raw coordinates. This is not the fixed-name third chart, where \(h_3\) is independent. Use that genuine raw residual as a retained value \(r=\lambda_3\), not as a new independent coordinate, and do **not** impose \(r=0\). The original observer still retains the actual compensation vector \(F=(t_i-x)_i\) and all the original high reads. In either old piece \(x=h_i\), and at all \(5\)-primary caps it can also be recovered from \(2x=-\sum_i f_i\); thus the retained bridge datum is already read on the stated observer.

For \(y\in N_{\mathbf R}\), seek its least-displacement lift in the affine overlap fibre
\[
   \{z\in G_{01,\mathbf R}:\lambda_3(z)=\lambda_3(y)\}.
\]
This is a constrained nearest point for the original form, not a change of metric or of the two old overlap equations. In the tangent \(K_3=\ker\lambda_3\) the correction satisfies \(\delta h_3=\delta x\), so its form on the three low variables is \(I_3+2\mathbf1\mathbf1^t\) and the two other high variables remain orthonormal. The restricted Riesz normals of \(\lambda_0,\lambda_1\) consequently have \(-\mathbf1/7\) in the \(t\)-coordinates, \(+1\) in their own high coordinate, and \(-3/7\) in \(h_3\). Their Gram and inverse are
\[
 \frac17\begin{pmatrix}10&3\\3&10\end{pmatrix},
 \qquad
 \frac1{13}\begin{pmatrix}10&-3\\-3&10\end{pmatrix}.
\]
Writing \(s=\lambda_0(y)+\lambda_1(y)\), the resulting affine-fibre nearest-point rule is the following single linear map \(B\) on the original raw coordinates:
\[
 \begin{split}
 t_j&\longmapsto t_j+s/13 \quad (j=0,1,3),\\
 (h_0,h_1)&\longmapsto
 (h_0,h_1)-\bigl(10\lambda_0-3\lambda_1,\,-3\lambda_0+10\lambda_1\bigr)/13,\\
 h_3&\longmapsto h_3+3s/13 .
 \end{split}
\]
It kills both old overlap equations, fixes \(r\), and is the identity on **every** vector already in \(G_{01}\), not just on the zero fibre of the third quarter. Its correction is orthogonal to the actual tangent \(G_{01}\cap K_3\). Hence the same map gives the unique metric projection on each named fibre. It is defined on the original raw lattice over \(\mathbf Z[1/13]\), so at every \(5^h\) it gives an actual retraction onto the old primitive overlap with the bridge datum fixed. Over these rings one can read the induced map on the original \(F\) and high coordinates: each \(f_i\) changes by \(-2s/13\) and the highs change by the displayed formulas. The statement concerns the existing full marked observer, not a new unsigned record.

Over the integers the formula is integral at a given raw input exactly when \(13\mid s\): the low coordinates force this condition, and the two high numerators are then divisible by 13 as well. This does not claim global integral repair at 13. Nor does it keep the isolated physical high \(h_3\) fixed; it keeps the actual transported quarter **residual** \(h_3-x\) fixed.

## Exact price on the independent held mark

Let \(\lambda=(\lambda_0,\lambda_1)^t\). The squared displacement of the unrestricted orthogonal projection was \(\lambda^t\bigl(\begin{smallmatrix}7&-3\\-3&7\end{smallmatrix}\bigr)\lambda/10\). The new displacement is \(\lambda^t\bigl(\begin{smallmatrix}10&-3\\-3&10\end{smallmatrix}\bigr)\lambda/13\) by the restricted normal Gram. Thus retaining the genuine bridge costs exactly
\[
       D_{\rm bridge}-D_{\rm unrestricted}=\frac9{130}s^2.
\]
These are squared displacements from the same raw input in the same inherited metric, not squared norms of two independently fitted target forms.

The pre-frozen actual raw input is \(e+L_0+H_0+2H_3\), in \(G_0\), with \(t=(1,0,0)\), \(h=(1,0,2)\), \((\lambda_0,\lambda_1,r)=(0,-1,1)\). It is outside the bridge's zero fibre. The exact output is
\[
      B(y)=\tfrac1{13}(12,-1,-1,10,10,23)
\]
in the displayed ordered coordinates. Its observed tuple is
\[
  (F,h)=\tfrac1{13}(2,-11,-11,10,10,23).
\]
The residual remains 1, while the actual \(H_3\) coefficient shifts by \(-3/13\). The squared displacement is \(10/13\), versus \(7/10\) for the unrestricted optimum; the extra \(9/130\) is exact. The unrestricted formula still fails at 5 on this input. The bridge restores the **fibrewise** metric and arithmetic comparison, not the original unconstrained orthogonal projector.

The [exact replay](../../computations/support/cp391-retained-third-residual-bridge.js) retains the published raw rotation and grade check, verifies the same constrained metric and ordinary mark equations, and checks the held actual output modulo \(5,25,125\). The [receipt](../../computations/support/cp391-retained-third-residual-bridge-output.txt) records the bounded integer and raw finite-cap tests. This is one fixed physical comparison with the [paired CP-397 bridge test](cp397-carried-arm-bridge.md), not a universal metric or an abstract model identification.
