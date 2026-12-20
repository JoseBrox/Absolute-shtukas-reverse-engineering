# Six primitive Schur directions with the same marked arrows

**Result (F0.7a).** The [fixed rank-four normal-1 return](sixteen-letter-max11-or1-four-unit-returns.md) already contains two further split primitive directions after clearing against its four test coordinates. No raw arrow, mark, solved comparison, or physical stock is changed. The conclusion is a rank-six block, not a unit on the whole remaining defect.

On the third already charged negative pair use the following two extra test rows, with zero-based raw coordinates:
\[
\begin{aligned}
 v_1&=e_{21}+e_{30}+e_{39}+e_{44}-e_{23}-e_{28}-e_{37}-e_{46},\\
 v_2&=4484(-e_{11}+e_{13}-e_{35}+e_{37}+e_{43}-e_{45})\\
    &\quad+5747(-e_1-e_4+e_5-e_{25}-e_{28}+e_{29}).
\end{aligned}
\]
They are negative natural kernel rows; as reads on the positive target they annihilate the natural image and its \(W\)-target. The actual row solves use \(p_i A=u_i C\) in the original bases and evaluate \(-\langle p_i B_j,u_j\rangle\).

In the original four coordinates followed by \(v_1,v_2\), the exact raw return is
\[
 F_6=\begin{pmatrix}
 0&1&0&0&0&395\\
 -1&0&5&0&-4&-10799\\
 0&-5&0&1&0&-160\\
 0&0&-1&0&-1&10231\\
 0&4&0&1&0&3396\\
 -395&10799&160&-10231&-3396&0
 \end{pmatrix}.
\]
Write \(A_0\) for its upper-left block and \(E_0\) for its upper-right block. The integral basis change \(T=\left(\begin{smallmatrix}I_4&-A_0^{-1}E_0\\0&I_2\end{smallmatrix}\right)\) fixes the first four axes and gives
\[
 T^{\mathsf T}F_6T=A_0\oplus\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\]
The two terms of \(v_2\) have cleared coefficients \(-76340,59563\) against \(v_1\), and the displayed Bézout weights give exactly 1. This proves independence modulo the original four directions and splitting over the integers and at every residue depth. It makes no bound on the norms of the extra test vectors.

The [exact replay](sixteen-letter-max11-or1-six-unit-returns.js) preserves the old four pinned inputs and all 58,772 carried raw checks. It independently verifies the matrix of six solved rows, the signs, and determinant 1. Run `node sixteen-letter-max11-or1-six-unit-returns.js .` in this directory.

The [full frozen natural-defect computation](sixteen-letter-max11-or1-eight-unit-returns.md) gives two further unit directions and proves that these eight exhaust this fixed return.
