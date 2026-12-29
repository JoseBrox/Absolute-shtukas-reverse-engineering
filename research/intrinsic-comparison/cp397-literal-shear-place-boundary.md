# CP397: the exact place boundary for one literal shear graph

This strengthens the [literal-plane graph](cp397-literal-shear-primitive-graph.md) on the same original strict five source-tag holds. A single rational graph fixes the actual \(U,V\) plane, retains both original short crossed entries, and splits the literal aggregate at **all five tested places \(2,7,11,19,23\)**. Its real least \(A\) and \(C\) arrows are both integral at \(2,7,11,19\); at 23 the \(A\) arrow is integral and the \(C\) arrow has an exact index-23 integral domain. The loss of one digit for the latter arrow is best possible. The original full cap image at 23 is unchanged.

## Why the \(C\) arrow cannot be full at 23

Every pair of locally integral raw vectors has locally integral inherited pairing: the original physical coordinates have integral Euclidean Gram, with tied-copy weights \(4,4,4,3\) and free weights \(1\) in the independent coordinates. The two original \(C\) target unit vectors have required pairing \(-4/23\). In fact **neither** unit vector has a 23-integral real least lift on any admissible primitive graph with this cross. If one least lift were integral, pair it with an arbitrary integral raw lift of the other unit, which exists by the full cap map. Replacing the second least lift by that lift changes it by a vector in the real observer kernel, orthogonal to the first least lift. Their pairing would still be \(-4/23\), impossible for two integral raw vectors. In this example the whole original \(C\) cap is full at 23; the obstruction is to the real least arrow, not the raw marked image or a lack of available labels. The same integrality argument applies to the \(A\) cross at 17, which is not on the five-place list.

## One graph, not separate local solutions

Let \(r_0\) be the two unpadded strict \(A\)-least raw columns used in the literal-plane graph, and \(T\) the strict full-aggregate real least lift. Both are taken on the old carrier. Write \(A,C\) also for the aggregate maps. To prepare an 11-local anchor choose the aggregate columns \(x_{11}\) by \(A x_{11}=C x_{11}=I_2\); the determinant of the full four-row map is a unit at 11. The two original tag differences
\[
  w_1=\mathrm{src}_{2103}-\mathrm{src}_{2130},\qquad
  w_2=\mathrm{src}_{2031}-\mathrm{src}_{2130}
\]
kill the aggregate and the strict holds. Their pairings with \((U,V)\) are respectively \((16,0),(0,-8)\). Subtract the corresponding multiples from \(T(x_{11})\) to make the two columns \(r_{11}\) orthogonal to the literal \(U,V\); this operation is integral at 11 and uses only original tags. No old \(U,V\) coordinate is altered.

Set \(L=(2\cdot7\cdot19\cdot23)^{16}\), \(J_0=11^{16}\), and let \(m\) be the least nonnegative representative of \(L^{-1}\pmod{J_0}\). Use the single explicit rational
\[
 t=\frac{L m}{1+10^6 L J_0},\qquad r=(1-t)r_0+t r_{11}.
\]
It is close to zero at the four old reference places and over the reals, and close to one at 11. More importantly the exact rational replay checks all integrality conclusions for this very \(t\). The raw anchor columns are locally integral at the five places, satisfy \(A r=I_2\), and are orthogonal to the original \(U,V\). The four aggregates of \(r,U,V\) are a basis over the localization at these five places: \(A\) splits and \(X(U),X(V)\) are a basis of its integral kernel. Thus a single graph obtained by modifying these columns in the held aggregate kernel will remain a split graph at the five places.

Write \(K\) for the actual \(U,V\) Gram, \(Q=C r\), \(J=C[U,V]\), \(P=J K^{-1}J^{\mathsf T}\), \(b=-1/17\). Specify the two active columns' Gram as \(B=\bigl(\begin{smallmatrix}g&b\\b&h\end{smallmatrix}\bigr)\) with \(g=(1-t)(145062/790075+10^8)\). If \(d_B=\det B\), \(Z=Q\operatorname{adj}(B)Q^{\mathsf T}\), the exact requirement for the second original cross is
\[
 23(d_BP_{12}+Z_{12})
 -4\bigl(d_B\det P+\operatorname{tr}(\operatorname{adj}(P)Z)+(\det Q)^2\bigr)=0 .
\]
This follows by inverting \(P+Q B^{-1}Q^{\mathsf T}\). The equation is affine in \(h\) and the displayed rational data give a nonzero coefficient, so choose the exact rational root. At 11 the patch has \(Q=I_2\), \(P=\bigl(\begin{smallmatrix}9&5\\5&10\end{smallmatrix}\bigr)\), \(g=0,b=9,h=6\) in the residue field. The cleared coefficient of \(h\) is 4 there, and the short \(C\) Gram reduces to \(\bigl(\begin{smallmatrix}4&7\\7&3\end{smallmatrix}\bigr)\). This is an integral real least arrow rather than just an integral cap map.

To realize \(B\) on the original raw coordinates put \(E=B-r^{\mathsf T}G_{\rm raw}r\). On one unused physical unit axis add the row \((1,E_{12})\) to the two active columns. The remaining diagonal increments \(E_{11}-1,E_{22}-E_{12}^2\) are positive rational numbers integral at all five places, as checked exactly. Each is a sum of four squares in this localization: for positive reduced \(a/d\) with \(d\) a unit, apply the integer four-square theorem to \(ad\) and divide the four coordinates by \(d\). Use two separate four-axis groups, so there are no unwanted new cross terms. For all nine ports one may use the eight opposite-site unit axes \(0213,0231,0312,0321\) at \(/2/0,/2/1\), and \(1023/3/0\); these are actual free coordinates on the original carrier, outside the two old \(U,V\) free slots. The nine rows do not change original aggregates or strict holds, and \(U,V\) are unchanged pointwise. The common raw Gram is therefore exactly \(B\oplus K\), not two locally selected forms.

## What descends, and the minimum loss at 23

Compute the two least sections from this one Gram and the literal aggregate-basis read matrices. The exact replay checks their graph coefficients integral at \(2,7,11,19\), and those of the \(A\) section also integral at 23. The graph columns are integral at all five places by construction. Thus the literal marked projections descend to all depths there, and the real least arrows descend at the places just specified. At 2 both roundtrip defects are still the identity modulo 2; at 7 they have the [previous literal-plane residues](cp397-literal-shear-primitive-graph.md) and cyclic index 49. Adjoining \(7R_7^2\) gives the actual hidden index-seven lattice on each side.

In contrast, at 23 the \(C\) least section in graph coordinates has only a simple pole, with numerator residue matrix
\[
 23D_C\bmod23=
 \begin{pmatrix}7&6\\21&18\\14&12\\13&21\end{pmatrix}.
\]
It has rank one. The graph is split by its original aggregate read, so 23-integrality of a lifted raw vector is equivalent to integrality of its graph coordinates. Hence the exact maximal \(C\) domain of the integral real least arrow is
\[
 \{(c,d)\in\mathbf Z_{(23)}^2:7c+6d\equiv0\pmod{23}\}.
\]
It is index 23, the smallest possible index for a proper 23-local sublattice. The original full graph still has the full literal cap at 23; it is only this least-arrow domain that loses a digit. In the same example the scaled short Gram \(23Q_C\bmod23\) has matrix \(\bigl(\begin{smallmatrix}3&19\\19&13\end{smallmatrix}\bigr)\), of rank one with the same radical. Thus the lost direction is visible in the inherited metric as well as in the actual lift. More generally the orthogonality argument shows that \(Q_C z\) must be 23-integral whenever the least lift of \(z\) is; for this explicit witness the equal radicals make that test sufficient as well. No basis substitution or cap saturation is being passed off as full least-arrow integrality.

This is a finite original marked construction, not a simultaneous compatibility theorem at all primes, a strong exchange of the two short observers, or an identification with the source digit-point metric. Exact rational replay verifies the anchor, cross equation, positivity, section denominators, and prime residues. Physical padding uses the integer four-square theorem, not an unverified numerical decomposition. Independent constructive and hostile checks; no Lean compilation.

Replay with `node computations/support/cp397-literal-shear-place-boundary.js`.
